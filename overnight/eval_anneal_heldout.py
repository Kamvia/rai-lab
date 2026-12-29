#!/usr/bin/env python3
"""Phase 2.5: Held-Out Romanian Factual Evaluation for RAI-100M Annealing (>= 30 disjoint facts).

Programmatically scans ALL 81 Wikipedia articles used during WSD annealing
(`CORE_IDENTITY_TITLES`) and keeps ONLY candidate factual probes where:
  1. The probe's subject is NOT in `CORE_IDENTITY_TITLES`, AND
  2. Across every paragraph of all 81 annealing articles, no subject term
     co-occurs with any expected answer term (preferring 0 article-level
     co-occurrences when >= 32 qualify).

Evaluates both pre-annealing (`rai100m_champion`) and post-annealing
(`rai100m_annealed`) safetensors checkpoints on all verified held-out facts
(with and without diacritics) using word-boundary regex grading.
"""

from __future__ import annotations

import argparse
import gzip
import json
import re
import time
from pathlib import Path
from typing import Any

import torch
from tokenizers import Tokenizer

from anneal_rai100m import (
    CORE_IDENTITY_TITLES,
    STRIP_DIACRITICS,
    greedy_complete,
    load_rai_checkpoint,
    norm_match,
    normalize_article,
)
from train_rai100m import ModelConfig, RAILanguageModel

# 108 specific Romanian factual probes strictly outside CORE_IDENTITY_TITLES
CANDIDATE_HELDOUT_PROBES: list[dict[str, Any]] = [
    # --- Monasteries, fortresses, palaces & historic monuments (20) ---
    {"id": "mon_putna", "subject_terms": ["manastirea putna"], "prompt": "Mănăstirea Putna din Bucovina a fost ctitorită de domnitorul", "expected_any": ["stefan cel mare"]},
    {"id": "mon_cozia", "subject_terms": ["manastirea cozia"], "prompt": "Mănăstirea Cozia de pe valea Oltului a fost ctitorită de domnitorul", "expected_any": ["mircea cel batran"]},
    {"id": "mon_curtea_arges", "subject_terms": ["manastirea curtea de arges"], "prompt": "Mănăstirea Curtea de Argeș a fost ctitorită de domnitorul", "expected_any": ["neagoe basarab"]},
    {"id": "mon_horezu", "subject_terms": ["manastirea horezu", "manastirea hurezi"], "prompt": "Mănăstirea Horezu a fost ctitorită de domnitorul", "expected_any": ["constantin brancoveanu", "brancoveanu"]},
    {"id": "mon_sucevita", "subject_terms": ["manastirea sucevita"], "prompt": "Mănăstirea Sucevița este situată în județul", "expected_any": ["suceava"]},
    {"id": "mon_moldovita", "subject_terms": ["manastirea moldovita"], "prompt": "Mănăstirea Moldovița a fost ctitorită de domnitorul", "expected_any": ["petru rares"]},
    {"id": "mon_tismana", "subject_terms": ["manastirea tismana"], "prompt": "Mănăstirea Tismana este situată în județul", "expected_any": ["gorj"]},
    {"id": "mon_barsana", "subject_terms": ["manastirea barsana"], "prompt": "Mănăstirea Bârsana este situată în județul", "expected_any": ["maramures"]},
    {"id": "mon_prislop", "subject_terms": ["manastirea prislop"], "prompt": "Mănăstirea Prislop este situată în județul", "expected_any": ["hunedoara"]},
    {"id": "mon_snagov", "subject_terms": ["manastirea snagov"], "prompt": "Mănăstirea Snagov este situată pe o insulă din județul", "expected_any": ["ilfov"]},
    {"id": "fort_neamt", "subject_terms": ["cetatea neamt"], "prompt": "Cetatea Neamț se află în apropierea orașului", "expected_any": ["targu neamt", "targu-neamt"]},
    {"id": "fort_rasnov", "subject_terms": ["cetatea rasnov"], "prompt": "Cetatea Râșnov este situată în județul", "expected_any": ["brasov"]},
    {"id": "fort_rupea", "subject_terms": ["cetatea rupea"], "prompt": "Cetatea Rupea este situată în județul", "expected_any": ["brasov"]},
    {"id": "fort_fagaras", "subject_terms": ["cetatea fagaras"], "prompt": "Cetatea Făgărașului este situată în județul", "expected_any": ["brasov"]},
    {"id": "fort_enisala", "subject_terms": ["cetatea enisala"], "prompt": "Cetatea medievală Enisala este situată în județul", "expected_any": ["tulcea"]},
    {"id": "fort_histria", "subject_terms": ["cetatea histria"], "prompt": "Cetatea antică Histria a fost întemeiată pe țărmul Mării Negre de coloniștii din", "expected_any": ["milet", "greci"]},
    {"id": "fort_poenari", "subject_terms": ["cetatea poenari"], "prompt": "Cetatea Poenari este situată în județul", "expected_any": ["arges"]},
    {"id": "pal_brukenthal", "subject_terms": ["palatul brukenthal", "muzeul brukenthal"], "prompt": "Muzeul Național Brukenthal se află în orașul", "expected_any": ["sibiu"]},
    {"id": "pal_mogosoaia", "subject_terms": ["palatul mogosoaia"], "prompt": "Palatul Mogoșoaia a fost construit de domnitorul", "expected_any": ["constantin brancoveanu", "brancoveanu"]},
    {"id": "pal_biserica_neagra", "subject_terms": ["biserica neagra"], "prompt": "Biserica Neagră este un monument gotic situat în orașul", "expected_any": ["brasov"]},
    # --- Caves, dams, lakes, gorges & peaks (24) ---
    {"id": "geo_salina_turda", "subject_terms": ["salina turda"], "prompt": "Salina Turda este situată în județul", "expected_any": ["cluj"]},
    {"id": "geo_salina_praid", "subject_terms": ["salina praid"], "prompt": "Salina Praid este situată în județul", "expected_any": ["harghita"]},
    {"id": "geo_salina_slanic", "subject_terms": ["salina slanic"], "prompt": "Salina Slănic Prahova este situată în județul", "expected_any": ["prahova"]},
    {"id": "geo_cimitirul_vesel", "subject_terms": ["cimitirul vesel"], "prompt": "Cimitirul Vesel este situat în localitatea", "expected_any": ["sapanta"]},
    {"id": "geo_castelul_peles", "subject_terms": ["castelul peles"], "prompt": "Castelul Peleș a fost construit în orașul", "expected_any": ["sinaia"]},
    {"id": "geo_castelul_corvinilor", "subject_terms": ["castelul corvinilor"], "prompt": "Castelul Corvinilor este situat în orașul", "expected_any": ["hunedoara"]},
    {"id": "geo_castelul_bran", "subject_terms": ["castelul bran"], "prompt": "Castelul Bran se află în județul", "expected_any": ["brasov"]},
    {"id": "geo_barajul_vidraru", "subject_terms": ["barajul vidraru"], "prompt": "Barajul Vidraru este construit pe râul", "expected_any": ["arges"]},
    {"id": "geo_barajul_bicaz", "subject_terms": ["barajul bicaz", "izvorul muntelui"], "prompt": "Lacul de acumulare Izvorul Muntelui de la Bicaz se află pe râul", "expected_any": ["bistrita"]},
    {"id": "geo_pestera_scarisoara", "subject_terms": ["pestera scarisoara", "ghetarul de la scarisoara"], "prompt": "Peștera Scărișoara adăpostește un ghețar subteran și se află în Munții", "expected_any": ["apuseni", "bihor"]},
    {"id": "geo_pestera_ursilor", "subject_terms": ["pestera ursilor"], "prompt": "Peștera Urșilor din localitatea Chișcău se află în județul", "expected_any": ["bihor"]},
    {"id": "geo_pestera_muierilor", "subject_terms": ["pestera muierilor", "pestera muierii"], "prompt": "Peștera Muierilor din Baia de Fier se află în județul", "expected_any": ["gorj"]},
    {"id": "geo_pestera_polovragi", "subject_terms": ["pestera polovragi"], "prompt": "Peștera Polovragi este situată în județul", "expected_any": ["gorj"]},
    {"id": "geo_lacul_sfanta_ana", "subject_terms": ["lacul sfanta ana"], "prompt": "Lacul Sfânta Ana este singurul lac vulcanic din România și se află în județul", "expected_any": ["harghita"]},
    {"id": "geo_lacul_rosu", "subject_terms": ["lacul rosu"], "prompt": "Lacul Roșu este un lac de baraj natural situat în județul", "expected_any": ["harghita"]},
    {"id": "geo_lacul_balea", "subject_terms": ["lacul balea"], "prompt": "Lacul glaciar Bâlea se află în Munții", "expected_any": ["fagaras"]},
    {"id": "geo_lacul_techirghiol", "subject_terms": ["lacul techirghiol"], "prompt": "Lacul salin Techirghiol este situat în județul", "expected_any": ["constanta"]},
    {"id": "geo_cheile_turzii", "subject_terms": ["cheile turzii"], "prompt": "Rezervația naturală Cheile Turzii se află în județul", "expected_any": ["cluj"]},
    {"id": "geo_cheile_bicazului", "subject_terms": ["cheile bicazului"], "prompt": "Cheile Bicazului fac legătura între județele Neamț și", "expected_any": ["harghita"]},
    {"id": "geo_cheile_nerei", "subject_terms": ["cheile nerei"], "prompt": "Parcul Național Cheile Nerei-Beușnița se află în județul", "expected_any": ["caras-severin", "caras severin"]},
    {"id": "geo_vulcanii_noroiosi", "subject_terms": ["vulcanii noroiosi"], "prompt": "Rezervația Vulcanii Noroioși de la Pâclele Mari se află în județul", "expected_any": ["buzau"]},
    {"id": "geo_varful_omu", "subject_terms": ["varful omu"], "prompt": "Vârful Omu este cel mai înalt vârf din Munții", "expected_any": ["bucegi"]},
    {"id": "geo_varful_toaca", "subject_terms": ["varful toaca"], "prompt": "Vârful Toaca se află în masivul muntos", "expected_any": ["ceahlau"]},
    {"id": "geo_transalpina", "subject_terms": ["transalpina"], "prompt": "Șoseaua montană Transalpina poartă indicativul de drum național", "expected_any": ["dn67c", "dn 67c", "67c"]},
    # --- Romanian literary works, plays & journals (30) ---
    {"id": "lit_ion", "subject_terms": ["romanul ion", "ion (roman)"], "prompt": "Romanul «Ion» din literatura română a fost scris de", "expected_any": ["liviu rebreanu", "rebreanu"]},
    {"id": "lit_rascoala", "subject_terms": ["romanul rascoala"], "prompt": "Romanul «Răscoala» din 1932 a fost scris de", "expected_any": ["liviu rebreanu", "rebreanu"]},
    {"id": "lit_padurea_spanzuratilor", "subject_terms": ["padurea spanzuratilor"], "prompt": "Romanul «Pădurea spânzuraților» a fost scris de", "expected_any": ["liviu rebreanu", "rebreanu"]},
    {"id": "lit_morometii", "subject_terms": ["morometii"], "prompt": "Romanul «Moromeții» din literatura română a fost scris de", "expected_any": ["marin preda", "preda"]},
    {"id": "lit_cel_mai_iubit", "subject_terms": ["cel mai iubit dintre pamanteni"], "prompt": "Romanul «Cel mai iubit dintre pământeni» a fost scris de", "expected_any": ["marin preda", "preda"]},
    {"id": "lit_baltagul", "subject_terms": ["baltagul"], "prompt": "Romanul «Baltagul» a fost scris de", "expected_any": ["mihail sadoveanu", "sadoveanu"]},
    {"id": "lit_fratii_jderi", "subject_terms": ["fratii jderi"], "prompt": "Trilogia istorică «Frații Jderi» a fost scrisă de", "expected_any": ["mihail sadoveanu", "sadoveanu"]},
    {"id": "lit_hanu_ancutei", "subject_terms": ["hanu ancutei"], "prompt": "Volumul de povestiri «Hanu Ancuței» a fost scris de", "expected_any": ["mihail sadoveanu", "sadoveanu"]},
    {"id": "lit_enigma_otiliei", "subject_terms": ["enigma otiliei"], "prompt": "Romanul «Enigma Otiliei» a fost scris de", "expected_any": ["george calinescu", "calinescu"]},
    {"id": "lit_ultima_noapte", "subject_terms": ["ultima noapte de dragoste"], "prompt": "Romanul «Ultima noapte de dragoste, întâia noapte de război» a fost scris de", "expected_any": ["camil petrescu"]},
    {"id": "lit_patul_lui_procust", "subject_terms": ["patul lui procust"], "prompt": "Romanul «Patul lui Procust» a fost scris de", "expected_any": ["camil petrescu"]},
    {"id": "lit_mara", "subject_terms": ["romanul mara"], "prompt": "Romanul «Mara» din literatura română a fost scris de", "expected_any": ["ioan slavici", "slavici"]},
    {"id": "lit_moara_cu_noroc", "subject_terms": ["moara cu noroc"], "prompt": "Nuvela «Moara cu noroc» a fost scrisă de", "expected_any": ["ioan slavici", "slavici"]},
    {"id": "lit_maitreyi", "subject_terms": ["maitreyi"], "prompt": "Romanul «Maitreyi» a fost scris de", "expected_any": ["mircea eliade", "eliade"]},
    {"id": "lit_nunta_in_cer", "subject_terms": ["nunta in cer"], "prompt": "Romanul «Nuntă în cer» a fost scris de", "expected_any": ["mircea eliade", "eliade"]},
    {"id": "lit_plumb", "subject_terms": ["volumul plumb"], "prompt": "Volumul de poezii simboliste «Plumb» a fost scris de", "expected_any": ["george bacovia", "bacovia"]},
    {"id": "lit_flori_de_mucigai", "subject_terms": ["flori de mucigai"], "prompt": "Volumul de versuri «Flori de mucigai» a fost scris de", "expected_any": ["tudor arghezi", "arghezi"]},
    {"id": "lit_cuvinte_potrivite", "subject_terms": ["cuvinte potrivite"], "prompt": "Volumul de debut «Cuvinte potrivite» din 1927 a fost scris de", "expected_any": ["tudor arghezi", "arghezi"]},
    {"id": "lit_poemele_luminii", "subject_terms": ["poemele luminii"], "prompt": "Volumul de debut «Poemele luminii» a fost scris de", "expected_any": ["lucian blaga", "blaga"]},
    {"id": "lit_necuvintele", "subject_terms": ["necuvintele"], "prompt": "Volumul de poezii «Necuvintele» a fost scris de", "expected_any": ["nichita stanescu", "stanescu"]},
    {"id": "lit_iona", "subject_terms": ["tragedia iona", "piesa iona"], "prompt": "Piesa de teatru «Iona» din literatura română a fost scrisă de", "expected_any": ["marin sorescu", "sorescu"]},
    {"id": "lit_craii_curtea_veche", "subject_terms": ["craii de curtea-veche", "craii de curtea veche"], "prompt": "Romanul «Craii de Curtea-Veche» a fost scris de", "expected_any": ["mateiu caragiale", "mateiu i. caragiale"]},
    {"id": "lit_ciocoii_vechi", "subject_terms": ["ciocoii vechi si noi"], "prompt": "Romanul «Ciocoii vechi și noi» a fost scris de", "expected_any": ["nicolae filimon", "filimon"]},
    {"id": "lit_alexandru_lapusneanul", "subject_terms": ["alexandru lapusneanul"], "prompt": "Nuvela istorică «Alexandru Lăpușneanul» a fost scrisă de", "expected_any": ["costache negruzzi", "negruzzi"]},
    {"id": "lit_chirita_iasi", "subject_terms": ["chirita in iasi"], "prompt": "Comedia «Chirița în Iași» a fost scrisă de", "expected_any": ["vasile alecsandri", "alecsandri"]},
    {"id": "lit_dacia_literara", "subject_terms": ["dacia literara"], "prompt": "Revista «Dacia literară» a fost fondată în 1840 la Iași de", "expected_any": ["mihail kogalniceanu", "kogalniceanu"]},
    {"id": "lit_convorbiri_literare", "subject_terms": ["convorbiri literare"], "prompt": "Revista «Convorbiri literare» a fost organul de presă al societății literare", "expected_any": ["junimea"]},
    {"id": "lit_scrisoare_pierduta", "subject_terms": ["o scrisoare pierduta"], "prompt": "Comedia «O scrisoare pierdută» a fost scrisă de", "expected_any": ["caragiale"]},
    {"id": "lit_noapte_furtunoasa", "subject_terms": ["o noapte furtunoasa"], "prompt": "Comedia «O noapte furtunoasă» a fost scrisă de", "expected_any": ["caragiale"]},
    {"id": "lit_harap_alb", "subject_terms": ["povestea lui harap-alb", "harap-alb"], "prompt": "Basmul «Povestea lui Harap-Alb» a fost scris de", "expected_any": ["ion creanga", "creanga"]},
    # --- Romanian scientists, artists, musicians, athletes & battles (34) ---
    {"id": "sci_emil_racovita", "subject_terms": ["emil racovita"], "prompt": "Biologul român Emil Racoviță este considerat fondatorul științei numite", "expected_any": ["biospeologie", "speologie"]},
    {"id": "sci_ana_aslan", "subject_terms": ["ana aslan"], "prompt": "Medicul român Ana Aslan a fost specialistă în gerontologie și a creat produsul", "expected_any": ["gerovital", "aslavital"]},
    {"id": "sci_traian_vuia", "subject_terms": ["traian vuia"], "prompt": "Inventatorul român Traian Vuia este un pionier al domeniului", "expected_any": ["aviatiei", "aviatie", "aeronauticii"]},
    {"id": "sci_aurel_vlaicu", "subject_terms": ["aurel vlaicu"], "prompt": "Inginerul român Aurel Vlaicu a fost un pionier al", "expected_any": ["aviatiei", "aviatie", "aeronauticii"]},
    {"id": "sci_anghel_saligny", "subject_terms": ["anghel saligny"], "prompt": "Inginerul român Anghel Saligny a proiectat podul feroviar peste Dunăre de la", "expected_any": ["cernavoda"]},
    {"id": "sci_victor_babes", "subject_terms": ["victor babes"], "prompt": "Savantul român Victor Babeș a fost un pionier în domeniul microbiologiei și", "expected_any": ["bacteriologiei", "bacteriologie", "anatomiei"]},
    {"id": "sci_ioan_cantacuzino", "subject_terms": ["ioan cantacuzino"], "prompt": "Medicul român Ioan Cantacuzino a fondat institutul bucureștean de seruri și", "expected_any": ["vaccinuri", "microbiologie"]},
    {"id": "sci_grigore_antipa", "subject_terms": ["grigore antipa"], "prompt": "Naturalistul român Grigore Antipa a condus și reorganizat Muzeul Național de", "expected_any": ["istorie naturala"]},
    {"id": "sci_spiru_haret", "subject_terms": ["spiru haret"], "prompt": "Matematicianul și ministrul Spiru Haret este cunoscut drept reformatorul sistemului românesc de", "expected_any": ["invatamant", "educatie"]},
    {"id": "sci_petrache_poenaru", "subject_terms": ["petrache poenaru"], "prompt": "Inventatorul român Petrache Poenaru a brevetat la Paris în 1827 primul", "expected_any": ["stilou", "toc rezervor", "condei"]},
    {"id": "sci_gheorghe_marinescu", "subject_terms": ["gheorghe marinescu"], "prompt": "Medicul român Gheorghe Marinescu este considerat fondatorul școlii românești de", "expected_any": ["neurologie"]},
    {"id": "sci_stefan_odobleja", "subject_terms": ["stefan odobleja"], "prompt": "Medicul român Ștefan Odobleja este considerat un precursor al științei numite", "expected_any": ["cibernetica", "ciberneticii"]},
    {"id": "sci_hermann_oberth", "subject_terms": ["hermann oberth"], "prompt": "Fizicianul sas născut la Sibiu Hermann Oberth este unul dintre fondatorii", "expected_any": ["astronauticii", "rachetelor"]},
    {"id": "sci_elisa_leonida", "subject_terms": ["elisa leonida zamfirescu"], "prompt": "Elisa Leonida Zamfirescu este cunoscută drept una dintre primele femei", "expected_any": ["inginer", "inginere"]},
    {"id": "art_nicolae_grigorescu", "subject_terms": ["nicolae grigorescu"], "prompt": "Artistul român Nicolae Grigorescu a fost un renumit", "expected_any": ["pictor"]},
    {"id": "art_stefan_luchian", "subject_terms": ["stefan luchian"], "prompt": "Artistul român Ștefan Luchian a fost un renumit", "expected_any": ["pictor"]},
    {"id": "art_nicolae_tonitza", "subject_terms": ["nicolae tonitza"], "prompt": "Artistul român Nicolae Tonitza a fost un renumit", "expected_any": ["pictor"]},
    {"id": "art_theodor_aman", "subject_terms": ["theodor aman"], "prompt": "Artistul român Theodor Aman a fost fondatorul Școlii de Belle-Arte din București și un celebru", "expected_any": ["pictor"]},
    {"id": "art_ciprian_porumbescu", "subject_terms": ["ciprian porumbescu"], "prompt": "Compozitorul român Ciprian Porumbescu a compus celebra lucrare pentru vioară intitulată", "expected_any": ["balada"]},
    {"id": "art_sergiu_celibidache", "subject_terms": ["sergiu celibidache"], "prompt": "Muzicianul român Sergiu Celibidache a fost un celebru", "expected_any": ["dirijor"]},
    {"id": "art_dinu_lipatti", "subject_terms": ["dinu lipatti"], "prompt": "Muzicianul român Dinu Lipatti a fost un celebru", "expected_any": ["pianist"]},
    {"id": "art_maria_tanase", "subject_terms": ["maria tanase"], "prompt": "Artista română Maria Tănase a fost o celebră interpretă de", "expected_any": ["muzica populara", "folclor", "cantece"]},
    {"id": "art_ion_mincu", "subject_terms": ["ion mincu"], "prompt": "Ion Mincu a fost întemeietorul școlii naționale românești de", "expected_any": ["arhitectura"]},
    {"id": "spo_nadia_comaneci", "subject_terms": ["nadia comaneci"], "prompt": "Gimnasta Nadia Comăneci a obținut prima notă de 10 la Jocurile Olimpice din 1976 de la", "expected_any": ["montreal"]},
    {"id": "spo_ilie_nastase", "subject_terms": ["ilie nastase"], "prompt": "Sportivul român Ilie Năstase a fost numărul 1 mondial la", "expected_any": ["tenis"]},
    {"id": "spo_ivan_patzaichin", "subject_terms": ["ivan patzaichin"], "prompt": "Multiplul campion olimpic român Ivan Patzaichin a concurat la", "expected_any": ["canoe", "caiac"]},
    {"id": "spo_gheorghe_hagi", "subject_terms": ["gheorghe hagi"], "prompt": "Sportivul român Gheorghe Hagi este considerat cel mai mare jucător român de", "expected_any": ["fotbal"]},
    {"id": "spo_simona_halep", "subject_terms": ["simona halep"], "prompt": "Sportiva română Simona Halep a fost numărul 1 mondial la", "expected_any": ["tenis"]},
    {"id": "his_posada", "subject_terms": ["batalia de la posada"], "prompt": "Bătălia de la Posada din anul 1330 a fost câștigată de domnitorul Țării Românești", "expected_any": ["basarab"]},
    {"id": "his_rovine", "subject_terms": ["batalia de la rovine"], "prompt": "Bătălia de la Rovine a fost purtată de oastea Țării Românești condusă de", "expected_any": ["mircea cel batran"]},
    {"id": "his_vaslui", "subject_terms": ["batalia de la vaslui", "podul inalt"], "prompt": "Bătălia de la Vaslui (Podul Înalt) din 1475 a fost câștigată de", "expected_any": ["stefan cel mare"]},
    {"id": "his_calugareni", "subject_terms": ["batalia de la calugareni"], "prompt": "Bătălia de la Călugăreni din 1595 a fost condusă de", "expected_any": ["mihai viteazul"]},
    {"id": "his_marasesti", "subject_terms": ["batalia de la marasesti"], "prompt": "Bătălia de la Mărășești din Primul Război Mondial a avut loc în anul", "expected_any": ["1917"]},
    {"id": "his_adrianopol", "subject_terms": ["tratatul de la adrianopol", "pacea de la adrianopol"], "prompt": "Tratatul de pace de la Adrianopol, care a desființat monopolul otoman asupra comerțului principatelor, a fost semnat în anul", "expected_any": ["1829"]},
]


def _matches_term(haystack_norm: str, term: str) -> bool:
    t = norm_match(term).strip()
    if not t:
        return False
    return re.search(rf"(?<![a-z0-9]){re.escape(t)}(?![a-z0-9])", haystack_norm) is not None


def load_annealing_articles(gz_path: Path) -> list[tuple[str, str]]:
    wanted = {norm_match(t) for t in CORE_IDENTITY_TITLES}
    articles: list[tuple[str, str]] = []
    with gzip.open(gz_path, "rt", encoding="utf-8", errors="replace") as fh:
        for line in fh:
            if '"index"' in line[:20]:
                continue
            try:
                obj = json.loads(line)
            except json.JSONDecodeError:
                continue
            title = str(obj.get("title") or "").strip()
            nt = norm_match(title)
            if nt not in wanted and not nt.startswith("112 (numar"):
                continue
            text = obj.get("text")
            if isinstance(text, str) and len(text) >= 200:
                articles.append((title, normalize_article(title, text)))
    return articles


def filter_strictly_heldout(
    candidates: list[dict[str, Any]],
    anneal_articles: list[tuple[str, str]],
) -> tuple[list[dict[str, Any]], list[dict[str, Any]], str]:
    core_titles_norm = {norm_match(t) for t in CORE_IDENTITY_TITLES}
    article_paras = [
        (title, norm_match(text), [norm_match(p) for p in text.split("\n") if p.strip()])
        for title, text in anneal_articles
    ]

    zero_article: list[dict[str, Any]] = []
    zero_para: list[dict[str, Any]] = []
    excluded: list[dict[str, Any]] = []
    for probe in candidates:
        subj_terms = [norm_match(s) for s in probe["subject_terms"]]
        exp_terms = [norm_match(e) for e in probe["expected_any"]]

        title_hit = any(s in core_titles_norm for s in subj_terms)
        para_overlaps: list[str] = []
        art_overlaps: list[str] = []
        for title, art_norm, paras in article_paras:
            if any(_matches_term(art_norm, s) for s in subj_terms) and any(
                _matches_term(art_norm, e) for e in exp_terms
            ):
                art_overlaps.append(title)
            for para in paras:
                if any(_matches_term(para, s) for s in subj_terms) and any(
                    _matches_term(para, e) for e in exp_terms
                ):
                    para_overlaps.append(title)
                    break

        if title_hit or para_overlaps:
            excluded.append(
                {
                    "id": probe["id"],
                    "title_hit": title_hit,
                    "paragraph_overlap_articles": para_overlaps[:5],
                }
            )
        else:
            item = {**probe, "article_level_cooccurrences": len(art_overlaps)}
            zero_para.append(item)
            if len(art_overlaps) == 0:
                zero_article.append(item)

    if len(zero_article) >= 32:
        return zero_article, excluded, "zero_article_cooccurrence_across_all_81_articles"
    return zero_para, excluded, "zero_paragraph_cooccurrence_across_all_81_articles"


def eval_checkpoint(
    model: RAILanguageModel,
    tok: Tokenizer,
    probes: list[dict[str, Any]],
    device: torch.device,
) -> dict[str, Any]:
    rows: list[dict[str, Any]] = []
    ro_hits = 0
    plain_hits = 0
    for probe in probes:
        for variant, prompt_text in (
            ("diacritics", probe["prompt"]),
            ("plain", probe["prompt"].translate(STRIP_DIACRITICS)),
        ):
            comp = greedy_complete(model, tok, prompt_text, device, max_new=40)
            window = comp.split("\n", 1)[0][:160]
            norm_w = norm_match(window)
            hit = any(_matches_term(norm_w, e) for e in probe["expected_any"])
            if hit:
                if variant == "diacritics":
                    ro_hits += 1
                else:
                    plain_hits += 1
            rows.append(
                {
                    "id": probe["id"],
                    "variant": variant,
                    "expected_any": probe["expected_any"],
                    "hit": hit,
                    "completion": comp.strip()[:200],
                }
            )
    n = len(probes)
    return {
        "facts_count": n,
        "total_probes": 2 * n,
        "diacritics_hits": ro_hits,
        "plain_hits": plain_hits,
        "total_hits": ro_hits + plain_hits,
        "rows": rows,
    }


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--data-dir", type=Path, default=Path("/work/data/rowiki_bpe32k"))
    p.add_argument("--dump-path", type=Path, default=Path("/work/data/rowiki-20251229-cirrussearch-content.json.gz"))
    p.add_argument("--before-ckpt", type=Path, default=Path("/work/results/rai100m_champion/best_model.safetensors"))
    p.add_argument("--after-ckpt", type=Path, default=Path("/work/results/rai100m_annealed/best_model.safetensors"))
    p.add_argument("--out-json", type=Path, default=Path("/work/results/rai100m_annealed/anneal_heldout_report.json"))
    args = p.parse_args()

    t0 = time.perf_counter()
    print("1) Loading all 81 annealing articles to verify zero overlap...", flush=True)
    anneal_articles = load_annealing_articles(args.dump_path)
    kept, excluded, filter_mode = filter_strictly_heldout(CANDIDATE_HELDOUT_PROBES, anneal_articles)
    print(
        f"   annealing articles={len(anneal_articles)} | candidates={len(CANDIDATE_HELDOUT_PROBES)} "
        f"| strictly held-out kept={len(kept)} ({filter_mode}) | excluded={len(excluded)}",
        flush=True,
    )
    if len(kept) < 30:
        raise RuntimeError(f"Only {len(kept)} strictly held-out probes survived (< 30 required)")

    tok = Tokenizer.from_file(str(args.data_dir / "tokenizer.json"))
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    cfg = ModelConfig(vocab_size=tok.get_vocab_size())
    model = RAILanguageModel(cfg).to(device)

    print("2) Evaluating BEFORE annealing checkpoint...", flush=True)
    before_sha = load_rai_checkpoint(model, args.before_ckpt, device)
    before_res = eval_checkpoint(model, tok, kept, device)

    print("3) Evaluating AFTER annealing checkpoint...", flush=True)
    after_sha = load_rai_checkpoint(model, args.after_ckpt, device)
    after_res = eval_checkpoint(model, tok, kept, device)

    report = {
        "annealing_articles_scanned": len(anneal_articles),
        "candidates_checked": len(CANDIDATE_HELDOUT_PROBES),
        "strictly_heldout_facts": len(kept),
        "filter_mode": filter_mode,
        "excluded_overlap_candidates_count": len(excluded),
        "kept_fact_ids": [k["id"] for k in kept],
        "before_checkpoint_sha256": before_sha,
        "after_checkpoint_sha256": after_sha,
        "before": before_res,
        "after": after_res,
        "deltas": {
            "diacritics_hits_delta": after_res["diacritics_hits"] - before_res["diacritics_hits"],
            "plain_hits_delta": after_res["plain_hits"] - before_res["plain_hits"],
            "total_hits_delta": after_res["total_hits"] - before_res["total_hits"],
        },
        "elapsed_sec": round(time.perf_counter() - t0, 2),
    }
    args.out_json.parent.mkdir(parents=True, exist_ok=True)
    args.out_json.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(
        f"HELDOUT_DONE: {len(kept)} facts ({2*len(kept)} probes, {filter_mode}) | "
        f"BEFORE {before_res['total_hits']}/{before_res['total_probes']} "
        f"(ro {before_res['diacritics_hits']}/{len(kept)}, plain {before_res['plain_hits']}/{len(kept)}) -> "
        f"AFTER {after_res['total_hits']}/{after_res['total_probes']} "
        f"(ro {after_res['diacritics_hits']}/{len(kept)}, plain {after_res['plain_hits']}/{len(kept)})",
        flush=True,
    )


if __name__ == "__main__":
    main()
