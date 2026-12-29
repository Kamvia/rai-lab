#!/usr/bin/env python3
"""Generate and validate 108 original Romanian reading-comprehension pairs for diacritics evaluation.

All 108 items are authored locally under Apache 2.0 (zero external dataset dependency),
spanning 9 everyday/institutional Romanian domains (12 items each). Every item is
validated with `run_multi.load_pairs_jsonl()`.
"""

from __future__ import annotations

import json
import sys
import unicodedata
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from run_multi import load_pairs_jsonl  # noqa: E402


def build_108_pairs() -> list[dict[str, str]]:
    rows: list[dict[str, str]] = []

    def add(item_id: str, passage: str, question: str, answer: str) -> None:
        rows.append(
            {
                "id": unicodedata.normalize("NFC", item_id.strip()),
                "passage": unicodedata.normalize("NFC", passage.strip()),
                "question": unicodedata.normalize("NFC", question.strip()),
                "answer": unicodedata.normalize("NFC", answer.strip()),
            }
        )

    # 1. Transport feroviar și rutier (12)
    transport = [
        ("rai108_tr_01", "Trenul IR 1521 către Ploiești pleacă de la linia 4 la 06:18, iar trenul R 3003 către Buzău pleacă de la linia 7 la 06:45.", "La ce oră pleacă trenul către Ploiești?", "06:18"),
        ("rai108_tr_02", "Autocarul de Cluj oprește în peronul B la 09:10. Autocarul de Sibiu oprește în peronul D la 09:35.", "În ce peron oprește autocarul care merge spre Sibiu?", "peronul D"),
        ("rai108_tr_03", "Microbuzul spre Sinaia circulă din 30 în 30 de minute. Primul pleacă la 07:00, iar ultimul la 20:30.", "La ce oră pleacă ultimul microbuz spre Sinaia?", "20:30"),
        ("rai108_tr_04", "Pe ruta Iași-Bacău, biletul întreg costă 42 de lei, iar biletul cu reducere pentru pensionari costă 21 de lei.", "Cât costă biletul cu reducere pentru pensionari pe ruta Iași-Bacău?", "21 de lei"),
        ("rai108_tr_05", "Cursele de bac de la Brăila se opresc când vântul depășește 55 km/h. Joi s-au înregistrat rafale de 48 km/h, iar vineri de 62 km/h.", "În ce zi s-au înregistrat rafale peste limita de oprire?", "vineri"),
        ("rai108_tr_06", "Tramvaiul 14 circulă deviat pe strada Lalelelor până pe 19 mai. Din 20 mai revine pe bulevardul Unirii.", "Pe ce arteră revine tramvaiul 14 începând din 20 mai?", "bulevardul Unirii"),
        ("rai108_tr_07", "Trenul din Timișoara a acumulat 12 minute întârziere la Lugoj și încă 8 minute la Caransebeș, ajungând la 14:25.", "Câte minute de întârziere a acumulat trenul la Caransebeș?", "8 minute"),
        ("rai108_tr_08", "Zborul spre Oradea decolează de la poarta 11, iar cel spre Suceava de la poarta 16. Îmbarcarea începe cu 40 de minute înainte.", "De la ce poartă decolează zborul spre Suceava?", "poarta 16"),
        ("rai108_tr_09", "Abonamentul lunar pe toate liniile urbane costă 95 de lei. Abonamentul pe o singură linie costă 58 de lei.", "Cât costă abonamentul lunar pe o singură linie?", "58 de lei"),
        ("rai108_tr_10", "Podul rutier de la Giurgiu intră în revizie marți între 01:00 și 04:00. Traficul greu este redirecționat prin Călărași.", "Prin ce oraș este redirecționat traficul greu în timpul reviziei?", "Călărași"),
        ("rai108_tr_11", "Autobuzul 335 leagă aeroportul de Piața Romană, în timp ce linia 100 merge direct spre Piața Unirii.", "Ce număr are linia care merge direct spre Piața Unirii?", "100"),
        ("rai108_tr_12", "Vagonul restaurant se află între vagonul 3 și vagonul 4. Locurile pentru biciclete sunt rezervate exclusiv în vagonul 6.", "În ce vagon sunt rezervate locurile pentru biciclete?", "vagonul 6"),
    ]
    for item in transport:
        add(*item)

    # 2. Administrație publică și servicii locale (12)
    admin = [
        ("rai108_ad_01", "Ghișeul de stare civilă are program cu publicul luni și miercuri până la 16:30, iar joi până la 18:00.", "Până la ce oră are program cu publicul ghișeul de stare civilă joi?", "18:00"),
        ("rai108_ad_02", "Taxa pentru eliberarea certificatului fiscal în regim normal este 0 lei, iar în regim de urgență este 25 de lei.", "Cât costă certificatul fiscal în regim de urgență?", "25 de lei"),
        ("rai108_ad_03", "Cererile pentru locurile de parcare de reședință se depun online între 3 martie și 28 martie. Rezultatele se afișează pe 4 aprilie.", "Până la ce dată se pot depune cererile pentru locurile de parcare?", "28 martie"),
        ("rai108_ad_04", "Dosarele de urbanism se ridică de la camera 14, iar avizele de mediu de la camera 22, la etajul doi.", "De la ce cameră se ridică avizele de mediu?", "camera 22"),
        ("rai108_ad_05", "Colectarea selectivă a sticlei are loc în prima joi din lună, iar a hârtiei în a doua marți din lună.", "Când are loc colectarea selectivă a hârtiei?", "în a doua marți din lună"),
        ("rai108_ad_06", "Primăria a aprobat reabilitarea a 18 străzi în cartierul Nord și 11 străzi în cartierul Sud pentru acest an.", "Câte străzi au fost aprobate pentru reabilitare în cartierul Sud?", "11"),
        ("rai108_ad_07", "Persoanele care achită impozitul pe clădiri înainte de 31 martie beneficiază de o bonificație de 10%. Pentru terenuri bonificația este 5%.", "Ce procent de bonificație se acordă pentru impozitul pe terenuri?", "5%"),
        ("rai108_ad_08", "Buletinul provizoriu este valabil 1 an, în timp ce cartea electronică de identitate pentru adulți are valabilitate de 10 ani.", "Cât timp este valabil buletinul provizoriu?", "1 an"),
        ("rai108_ad_09", "Audiențele la viceprimar se programează vineri dimineață la secretariatul de la parter, iar cele la arhitectul-șef marți după-amiază.", "În ce zi se programează audiențele la arhitectul-șef?", "marți după-amiază"),
        ("rai108_ad_10", "Apa caldă va fi oprită pe strada Castanilor pentru 6 ore, începând de la 08:30. Pe strada Teilor oprirea durează 4 ore.", "Câte ore durează oprirea apei calde pe strada Castanilor?", "6 ore"),
        ("rai108_ad_11", "Registratura acceptă petiții tipărite la sediul central din Piața Victoriei nr. 5 și petiții electronice prin portalul municipal.", "Unde se află sediul central al registraturii?", "Piața Victoriei nr. 5"),
        ("rai108_ad_12", "În cadrul bugetării participative au fost depuse 64 de proiecte, dintre care 47 au fost declarate eligibile și 9 au primit finanțare.", "Câte proiecte au fost declarate eligibile?", "47"),
    ]
    for item in admin:
        add(*item)

    # 3. Școală, universitate și bibliotecă (12)
    edu = [
        ("rai108_ed_01", "Sala de lectură a bibliotecii județene oferă 45 de locuri cu prize și 20 de locuri fără prize la etajul întâi.", "Câte locuri cu prize există în sala de lectură?", "45"),
        ("rai108_ed_02", "Cărțile de beletristică se împrumută pe 14 zile, iar manualele universitare se pot păstra până la 30 de zile.", "Pe câte zile se pot împrumuta manualele universitare?", "30 de zile"),
        ("rai108_ed_03", "Laboratorul de fizică a fost mutat din corpul A în corpul C, sala 208. Cursul de chimie rămâne în corpul A, sala 104.", "În ce sală a fost mutat laboratorul de fizică?", "sala 208"),
        ("rai108_ed_04", "Examenul de analiză matematică începe la 09:00 și durează 120 de minute. Examenul de informatică începe la 13:00.", "Câte minute durează examenul de analiză matematică?", "120 de minute"),
        ("rai108_ed_05", "La concursul de robotică participă 14 echipe din Brașov, 19 din Cluj și 9 din Iași.", "Câte echipe din Cluj participă la concursul de robotică?", "19"),
        ("rai108_ed_06", "Bursele de merit se acordă studenților cu media peste 8,75, iar bursele de performanță celor cu media peste 9,60.", "Ce medie minimă este necesară pentru bursa de performanță?", "9,60"),
        ("rai108_ed_07", "În vacanța de primăvară, clubul de șah se reunește miercuri la 11:00, iar atelierul de pictură joi la 10:30.", "La ce oră începe atelierul de pictură în vacanța de primăvară?", "10:30"),
        ("rai108_ed_08", "Pentru înscrierea la masterat, interviul contează 40% din nota finală, iar media de licență contează 60%.", "Cât la sută contează media de licență în nota finală?", "60%"),
        ("rai108_ed_09", "Profesoara Elena Dumitru coordonează cercul de istorie, iar profesorul Mihai Stoica coordonează cercul de astronomie.", "Cine coordonează cercul de astronomie?", "Mihai Stoica"),
        ("rai108_ed_10", "Permisul de bibliotecă se vizează gratuit anual. În caz de pierdere, eliberarea unui duplicat costă 12 lei.", "Cât costă eliberarea unui duplicat pentru permisul de bibliotecă?", "12 lei"),
        ("rai108_ed_11", "Sesiunea de restanțe are loc între 7 septembrie și 14 septembrie. Contestațiile se depun în termen de 24 de ore.", "Până la ce dată durează sesiunea de restanțe?", "14 septembrie"),
        ("rai108_ed_12", "Colegiul a achiziționat 32 de tablete pentru clasele a cincea și 28 de laptopuri pentru laboratorul de informatică.", "Câte laptopuri au fost achiziționate pentru laboratorul de informatică?", "28"),
    ]
    for item in edu:
        add(*item)

    # 4. Comerț, facturi și garanții (12)
    retail = [
        ("rai108_re_01", "Factura de energie electrică nr. 4812 are scadența pe 22 octombrie, iar factura de gaze pe 27 octombrie.", "Pe ce dată are scadența factura de energie electrică?", "22 octombrie"),
        ("rai108_re_02", "Pentru comenzile sub 150 de lei, transportul costă 19 lei. Peste 150 de lei livrarea la locker este gratuită.", "Cât costă transportul pentru o comandă sub 150 de lei?", "19 lei"),
        ("rai108_re_03", "Aspiratorul vertical beneficiază de garanție comercială de 24 de luni, iar acumulatorul său are garanție de 12 luni.", "Câte luni de garanție are acumulatorul aspiratorului?", "12 luni"),
        ("rai108_re_04", "Reducerea de 15% se aplică exclusiv produselor cu etichetă albastră. Produsele cu etichetă roșie au reducere de 30%.", "Ce reducere au produsele cu etichetă roșie?", "30%"),
        ("rai108_re_05", "Magazinul din cartier acceptă returul hainelor în 30 de zile cu bonul fiscal, iar al încălțămintei în 14 zile.", "În câte zile se poate face returul pentru încălțăminte?", "14 zile"),
        ("rai108_re_06", "Kilogramul de mere ionatan costă 6,50 lei, iar kilogramul de pere conferință costă 11,20 lei la taraba din colț.", "Cât costă un kilogram de mere ionatan?", "6,50 lei"),
        ("rai108_re_07", "Pachetul promoțional include două cutii de cafea boabe de 500 g și un filtru de apă de 200 g.", "Ce gramaj are o cutie de cafea boabe din pachetul promoțional?", "500 g"),
        ("rai108_re_08", "Service-ul autorizat din strada Oltului repară laptopuri în 5 zile lucrătoare și imprimante în 8 zile lucrătoare.", "În câte zile lucrătoare repară service-ul imprimantele?", "8 zile lucrătoare"),
        ("rai108_re_09", "Abonamentul anual de telefonie include 80 GB de internet național și 14 GB în roaming SEE.", "Câți GB de internet sunt incluși în roaming SEE?", "14 GB"),
        ("rai108_re_10", "Bonul cadou seria B-204 poate fi folosit până pe 15 decembrie. După această dată, soldul rămas expiră.", "Până la ce dată poate fi folosit bonul cadou?", "15 decembrie"),
        ("rai108_re_11", "Depozitul central păstrează 340 de lăzi cu portocale și 215 lăzi cu lămâi pentru livrările de luni.", "Câte lăzi cu lămâi se află în depozitul central?", "215"),
        ("rai108_re_12", "La comanda de 4 anvelope de iarnă, montajul costă 120 de lei, iar echilibrarea este inclusă în preț.", "Cât costă montajul pentru comanda de 4 anvelope de iarnă?", "120 de lei"),
    ]
    for item in retail:
        add(*item)

    # 5. Sănătate, clinică și farmacie (12)
    health = [
        ("rai108_he_01", "Recoltarea analizelor de sânge se face între 07:30 și 10:00. Eliberarea rezultatelor tipărite are loc după ora 15:00.", "După ce oră se eliberează rezultatele tipărite?", "15:00"),
        ("rai108_he_02", "Cabinetul de oftalmologie este la etajul 2, camera 205, iar cel de ORL este la etajul 1, camera 112.", "În ce cameră se află cabinetul de oftalmologie?", "camera 205"),
        ("rai108_he_03", "Siropul se păstrează la temperaturi sub 25°C și trebuie consumat în maximum 28 de zile de la deschidere.", "În câte zile de la deschidere trebuie consumat siropul?", "28 de zile"),
        ("rai108_he_04", "Farmacia de gardă din sectorul 3 este deschisă non-stop, iar punctul din sectorul 2 închide la 22:00.", "La ce oră închide punctul farmaceutic din sectorul 2?", "22:00"),
        ("rai108_he_05", "Biletul de trimitere pentru boli cronice este valabil 90 de zile, iar cel pentru afecțiuni acute este valabil 30 de zile.", "Câte zile este valabil biletul de trimitere pentru boli cronice?", "90 de zile"),
        ("rai108_he_06", "Doctorul Andrei Ionescu consultă luni și joi, iar doctorița Mara Popescu consultă marți și vineri.", "În ce zile consultă doctorița Mara Popescu?", "marți și vineri"),
        ("rai108_he_07", "Pentru ecografia abdominală nu trebuie să mâncați cu 6 ore înainte, iar apa plată poate fi băută până cu 1 oră înainte.", "Cu câte ore înainte de ecografia abdominală nu trebuie să mâncați?", "6 ore"),
        ("rai108_he_08", "Centrul de donare de sânge primește donatori între 07:30 și 13:30. Greutatea minimă necesară este 50 kg.", "Care este greutatea minimă necesară pentru donare?", "50 kg"),
        ("rai108_he_09", "Ședința de kinetoterapie durează 45 de minute, urmată de 15 minute de fizioterapie cu ultrasunete.", "Câte minute durează ședința de kinetoterapie?", "45 de minute"),
        ("rai108_he_10", "Rețeta compensată are 3 poziții: două medicamente compensate 50% și unul compensat 90%.", "Câte medicamente de pe rețetă sunt compensate 50%?", "două"),
        ("rai108_he_11", "Programările la stomatologie pot fi anulate fără taxă cu cel puțin 12 ore înainte. Reprogramarea se face telefonic.", "Cu câte ore înainte trebuie anulată programarea la stomatologie fără taxă?", "12 ore"),
        ("rai108_he_12", "Spitalul orășenesc are 6 paturi la terapie intensivă și 24 de paturi în secția de chirurgie generală.", "Câte paturi sunt în secția de chirurgie generală?", "24"),
    ]
    for item in health:
        add(*item)

    # 6. Meteo, munte și mediu (12)
    weather = [
        ("rai108_we_01", "La stația meteo Bâlea Lac temperatura minimă a fost -7°C, iar la Sinaia 1500 a fost -2°C.", "Ce temperatură minimă s-a înregistrat la Bâlea Lac?", "-7°C"),
        ("rai108_we_02", "Traseul marcat cu bandă albastră spre cabana Mălăiești durează 3 ore și 30 de minute. Cel cu triunghi roșu durează 4 ore.", "Cât durează traseul marcat cu bandă albastră spre cabana Mălăiești?", "3 ore și 30 de minute"),
        ("rai108_we_03", "Avertizarea de cod galben de ploi intră în vigoare sâmbătă la 14:00 și expiră duminică la 08:00.", "Când expiră avertizarea de cod galben de ploi?", "duminică la 08:00"),
        ("rai108_we_04", "Stratul de zăpadă măsoară 44 cm pe pârtia Lupului și 29 cm pe pârtia Bradul.", "Câți centimetri măsoară stratul de zăpadă pe pârtia Bradul?", "29 cm"),
        ("rai108_we_05", "Telecabina din Bușteni urcă la Babele doar când vântul este sub 60 km/h. Luni vântul a bătut cu 35 km/h.", "Cu ce viteză a bătut vântul luni?", "35 km/h"),
        ("rai108_we_06", "În luna august au căzut 52 l/mp de precipitații în județul Gorj și 38 l/mp în județul Olt.", "Câte precipitații au căzut în județul Olt în luna august?", "38 l/mp"),
        ("rai108_we_07", "Refugiul montan de la Șaua Strunga are 16 locuri pe priciuri și se află la altitudinea de 1909 m.", "La ce altitudine se află refugiul de la Șaua Strunga?", "1909 m"),
        ("rai108_we_08", "Cota de atenție pe râul Someș este de 250 cm, iar marți dimineață nivelul măsurat era de 218 cm.", "Care a fost nivelul măsurat pe râul Someș marți dimineață?", "218 cm"),
        ("rai108_we_09", "Parcul natural permite camparea exclusiv în zona Poiana Brazilor. Focul deschis este interzis pe toată suprafața parcului.", "În ce zonă este permisă camparea în parcul natural?", "Poiana Brazilor"),
        ("rai108_we_10", "Răsăritul soarelui la Constanța are loc la 05:31, iar la Arad are loc la 06:02 în aceeași zi.", "La ce oră răsare soarele la Arad?", "06:02"),
        ("rai108_we_11", "Senzorul de calitate a aerului a înregistrat 18 µg/m³ dimineața și 31 µg/m³ seara pe bulevardul central.", "Ce valoare a înregistrat senzorul de calitate a aerului seara?", "31 µg/m³"),
        ("rai108_we_12", "Rezervația de bujori se vizitează gratuit în luna mai, pe poteca tematică de 2,4 km lungime.", "Ce lungime are poteca tematică din rezervația de bujori?", "2,4 km"),
    ]
    for item in weather:
        add(*item)

    # 7. Cultură, muzee și evenimente (12)
    culture = [
        ("rai108_cu_01", "Muzeul Satului este închis lunea pentru mentenanță. De marți până duminică se deschide la 09:00 și se închide la 19:00.", "În ce zi a săptămânii este închis Muzeul Satului?", "lunea"),
        ("rai108_cu_02", "Concertul simfonic de vineri începe la 19:30 în Sala Mare, iar recitalul de pian de sâmbătă începe la 18:00 în Sala Studio.", "În ce sală are loc recitalul de pian de sâmbătă?", "Sala Studio"),
        ("rai108_cu_03", "Târgul de carte reunește 85 de edituri românești și 12 edituri străine în pavilionul B2.", "Câte edituri străine participă la târgul de carte?", "12"),
        ("rai108_cu_04", "Turul ghidat în limba română pornește la ora fixă, iar turul în limba engleză pornește la și jumătate.", "Când pornește turul ghidat în limba engleză?", "la și jumătate"),
        ("rai108_cu_05", "Expoziția de fotografie veche rămâne deschisă până pe 24 noiembrie și include 74 de clișee restaurate.", "Câte clișee restaurate include expoziția de fotografie veche?", "74"),
        ("rai108_cu_06", "Piesa de teatru are două acte și o pauză de 15 minute. Durata totală a spectacolului este de 2 ore și 10 minute.", "Cât durează pauza piesei de teatru?", "15 minute"),
        ("rai108_cu_07", "Accesul la cetatea medievală este gratuit în prima miercuri din fiecare lună. În rest, biletul de adult costă 20 de lei.", "Când este gratuit accesul la cetatea medievală?", "în prima miercuri din fiecare lună"),
        ("rai108_cu_08", "Festivalul de film documentar proiectează 16 lungmetraje la cinema Dacia și 22 de scurtmetraje în curtea muzeului.", "Câte scurtmetraje sunt proiectate în curtea muzeului?", "22"),
        ("rai108_cu_09", "Corul de cameră are 28 de membri conduși de dirijorul Victor Munteanu, iar orchestra are 46 de instrumentiști.", "Cine conduce corul de cameră?", "Victor Munteanu"),
        ("rai108_cu_10", "Atelierul de ceramică tradițională are 10 locuri pentru copii și 8 locuri pentru adulți în fiecare sâmbătă.", "Câte locuri pentru adulți are atelierul de ceramică tradițională?", "8"),
        ("rai108_cu_11", "Catalogul tipărit al bienalei are 196 de pagini și poate fi cumpărat de la librăria din hol cu 45 de lei.", "Câte pagini are catalogul tipărit al bienalei?", "196 de pagini"),
        ("rai108_cu_12", "În noaptea muzeelor, intrarea la galeria de artă modernă este deschisă până la 01:00, iar la secția de arheologie până la 23:30.", "Până la ce oră rămâne deschisă secția de arheologie în noaptea muzeelor?", "23:30"),
    ]
    for item in culture:
        add(*item)

    # 8. Tehnică, atelier și jurnal operațional (12)
    tech = [
        ("rai108_te_01", "Serverul de backup pornește sincronizarea la 02:15 și verificarea sumelor de control la 03:40.", "La ce oră pornește verificarea sumelor de control?", "03:40"),
        ("rai108_te_02", "Generatorul auxiliar funcționează la 230 V și are un rezervor de motorină de 45 de litri.", "Ce capacitate are rezervorul de motorină al generatorului auxiliar?", "45 de litri"),
        ("rai108_te_03", "Pe linia de asamblare 2 s-au produs 410 piese conforme și 7 piese rebutate în schimbul de noapte.", "Câte piese rebutate au fost înregistrate în schimbul de noapte?", "7"),
        ("rai108_te_04", "Presiunea nominală a compresorului este 8 bar, dar supapa de siguranță declanșează automat la 10 bar.", "La ce presiune declanșează automat supapa de siguranță?", "10 bar"),
        ("rai108_te_05", "Bateria panourilor solare a furnizat 14,5 kWh luni și 18,2 kWh marți, cu un vârf de putere de 4,8 kW.", "Câți kWh a furnizat bateria panourilor solare marți?", "18,2 kWh"),
        ("rai108_te_06", "Revizia liftului din blocul M4 a fost făcută pe 9 februarie, iar următoarea verificare tehnică este programată pe 9 august.", "Pe ce dată este programată următoarea verificare tehnică a liftului?", "9 august"),
        ("rai108_te_07", "Cablul de fibră optică de rezervă are o lungime de 120 m, iar cel principal are 95 m între cele două hale.", "Ce lungime are cablul de fibră optică de rezervă?", "120 m"),
        ("rai108_te_08", "Temperatura maximă admisă în camera serverelor este 24°C. Alarma sonoră pornește automat la 27°C.", "La ce temperatură pornește automat alarma sonoră?", "27°C"),
        ("rai108_te_09", "În atelierul mecanic, cheia dinamometrică se păstrează în sertarul 3, iar șublerul digital în sertarul 5.", "În ce sertar se păstrează șublerul digital?", "sertarul 5"),
        ("rai108_te_10", "Actualizarea firmware-ului versiunea 3.4.2 a redus latența medie de la 48 ms la 31 ms pe placa de test.", "Care este latența medie după actualizarea firmware-ului?", "31 ms"),
        ("rai108_te_11", "Senzorul de umiditate din sera B raportează date la fiecare 5 minute, iar cel din sera A la fiecare 15 minute.", "La câte minute raportează date senzorul din sera B?", "5 minute"),
        ("rai108_te_12", "Schimbul de ulei pentru motopompă se face după primele 20 de ore, apoi la fiecare 100 de ore de funcționare.", "După câte ore se face primul schimb de ulei al motopompei?", "20 de ore"),
    ]
    for item in tech:
        add(*item)

    # 9. Logistică, curierat și agricultură (12)
    logistics = [
        ("rai108_lo_01", "Expedierea AWB-702 a plecat din Oradea spre Arad și a fost redirecționată către depozitul din Deva.", "Către ce depozit a fost redirecționată expedierea AWB-702?", "Deva"),
        ("rai108_lo_02", "Camionul frigorific menține 4°C în compartimentul din față și -18°C în compartimentul din spate.", "Ce temperatură este menținută în compartimentul din spate?", "-18°C"),
        ("rai108_lo_03", "Livada din deal a dat 620 kg de prune și 480 kg de caise în prima săptămână de recoltare.", "Câte kilograme de caise s-au recoltat în prima săptămână?", "480 kg"),
        ("rai108_lo_04", "Curierul ridică pachetele din centrul logistic la 11:30 și livrează în zona industrială până la 16:00.", "La ce oră ridică curierul pachetele din centrul logistic?", "11:30"),
        ("rai108_lo_05", "Silozul 1 are capacitatea de 1200 de tone de grâu, iar silozul 2 păstrează 850 de tone de porumb.", "Câte tone de porumb păstrează silozul 2?", "850 de tone"),
        ("rai108_lo_06", "Livrarea prin curier rapid durează 24 de ore în orașele reședință și 48 de ore în comunele izolate.", "Cât durează livrarea prin curier rapid în comunele izolate?", "48 de ore"),
        ("rai108_lo_07", "În stupina de la marginea pădurii sunt 34 de stupi activi și 6 stupi de rezervă pentru roiuri noi.", "Câți stupi activi sunt în stupina de la marginea pădurii?", "34"),
        ("rai108_lo_08", "Paletul cu piese grele cântărește 310 kg, iar limita maximă a transpaletului manual este 500 kg.", "Care este limita maximă a transpaletului manual?", "500 kg"),
        ("rai108_lo_09", "Irigarea prin picurare pe parcela 4 pornește la 05:00 și se oprește automat la 06:40.", "La ce oră se oprește automat irigarea pe parcela 4?", "06:40"),
        ("rai108_lo_10", "Coletul fragil are eticheta portocalie cu numărul 19 și trebuie înmânat exclusiv domnului Dan Marinescu.", "Cui trebuie înmânat exclusiv coletul fragil?", "Dan Marinescu"),
        ("rai108_lo_11", "Pe platforma de sortare, benzile 1 și 2 procesează plicuri, iar banda 3 procesează cutii peste 5 kg.", "Ce bandă procesează cutiile peste 5 kg?", "banda 3"),
        ("rai108_lo_12", "Ferma a semănat 42 de hectare cu floarea-soarelui și 65 de hectare cu orz de toamnă.", "Câte hectare au fost semănate cu floarea-soarelui?", "42 de hectare"),
    ]
    for item in logistics:
        add(*item)

    assert len(rows) == 108, f"Expected 108 rows, got {len(rows)}"
    return rows


def main() -> None:
    out_path = Path(__file__).resolve().parent / "pairs_108.jsonl"
    rows = build_108_pairs()
    with out_path.open("w", encoding="utf-8", newline="\n") as fh:
        for row in rows:
            fh.write(json.dumps(row, ensure_ascii=False, separators=(",", ":")) + "\n")
    loaded = load_pairs_jsonl(out_path)
    assert len(loaded) == 108
    print(f"Wrote and validated {len(loaded)} original Romanian pairs -> {out_path}")


if __name__ == "__main__":
    main()
