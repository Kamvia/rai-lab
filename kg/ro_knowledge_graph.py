"""Romanian Knowledge Graph & Multi-Hop GraphRAG Engine (zero external deps, SQLite).

Builds a provenance-tracked Romanian Property Graph combining:
  1. Corpus-extracted entities & relations from verified Romanian texts (e.g. Creanga works)
  2. Structured Romanian AI Initiative (RAI) & Romanian civic/legal domain facts
Supports:
  - Diacritic-invariant entity resolution ("Humulesti" == "Humulești", "Iasi" == "Iași")
  - K-hop BFS subgraph retrieval for GraphRAG grounding
  - Automated generation of verifiable 2-hop Romanian QA eval pairs (with & without diacritics)
  - Export to JSON and GraphML
"""

from __future__ import annotations

import json
import re
import sqlite3
import xml.etree.ElementTree as ET
from collections import deque
from pathlib import Path
from typing import Any

STRIP_DIACRITICS = str.maketrans("ăâîșțĂÂÎȘȚşţŞŢ", "aaistAAISTstST")


def canonical_key(text: str) -> str:
    """Casefolded, diacritic-stripped, single-spaced lookup key."""
    return re.sub(r"\s+", " ", text.translate(STRIP_DIACRITICS)).strip().casefold()


class RomanianKnowledgeGraph:
    def __init__(self, db_path: Path | str = ":memory:") -> None:
        self.db_path = str(db_path)
        if self.db_path != ":memory:":
            Path(self.db_path).parent.mkdir(parents=True, exist_ok=True)
        self._conn = sqlite3.connect(self.db_path)
        self._conn.row_factory = sqlite3.Row
        self._init_schema()

    def close(self) -> None:
        self._conn.close()

    def _init_schema(self) -> None:
        self._conn.executescript(
            """
            CREATE TABLE IF NOT EXISTS nodes (
                id TEXT PRIMARY KEY,
                label TEXT NOT NULL,
                kind TEXT NOT NULL,
                canon TEXT NOT NULL,
                aliases_json TEXT NOT NULL DEFAULT '[]',
                props_json TEXT NOT NULL DEFAULT '{}'
            );
            CREATE INDEX IF NOT EXISTS idx_nodes_canon ON nodes(canon);

            CREATE TABLE IF NOT EXISTS edges (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                src TEXT NOT NULL REFERENCES nodes(id),
                rel TEXT NOT NULL,
                dst TEXT NOT NULL REFERENCES nodes(id),
                evidence TEXT NOT NULL,
                source_ref TEXT NOT NULL,
                license TEXT NOT NULL,
                UNIQUE(src, rel, dst, source_ref)
            );
            CREATE INDEX IF NOT EXISTS idx_edges_src ON edges(src);
            CREATE INDEX IF NOT EXISTS idx_edges_dst ON edges(dst);
            """
        )

    def upsert_node(
        self,
        node_id: str,
        label: str,
        kind: str,
        *,
        aliases: list[str] | None = None,
        props: dict[str, Any] | None = None,
    ) -> None:
        self._conn.execute(
            """
            INSERT INTO nodes (id, label, kind, canon, aliases_json, props_json)
            VALUES (?, ?, ?, ?, ?, ?)
            ON CONFLICT(id) DO UPDATE SET
                label = excluded.label,
                kind = excluded.kind,
                canon = excluded.canon,
                aliases_json = excluded.aliases_json,
                props_json = excluded.props_json
            """,
            (
                node_id,
                label,
                kind,
                canonical_key(label),
                json.dumps(aliases or [], ensure_ascii=False),
                json.dumps(props or {}, ensure_ascii=False),
            ),
        )
        self._conn.commit()

    def add_edge(
        self,
        src: str,
        rel: str,
        dst: str,
        *,
        evidence: str,
        source_ref: str,
        license_name: str,
    ) -> None:
        self._conn.execute(
            """
            INSERT OR IGNORE INTO edges (src, rel, dst, evidence, source_ref, license)
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (src, rel, dst, evidence, source_ref, license_name),
        )
        self._conn.commit()

    def stats(self) -> dict[str, Any]:
        nodes = self._conn.execute("SELECT COUNT(*) FROM nodes").fetchone()[0]
        edges = self._conn.execute("SELECT COUNT(*) FROM edges").fetchone()[0]
        kinds = {
            r["kind"]: r["c"]
            for r in self._conn.execute("SELECT kind, COUNT(*) AS c FROM nodes GROUP BY kind").fetchall()
        }
        rels = {
            r["rel"]: r["c"]
            for r in self._conn.execute("SELECT rel, COUNT(*) AS c FROM edges GROUP BY rel").fetchall()
        }
        return {"nodes": nodes, "edges": edges, "node_kinds": kinds, "edge_relations": rels}

    def match_query_entities(self, query: str) -> list[dict[str, Any]]:
        """Diacritic-invariant entity linker matching query text against graph nodes & aliases."""
        q_norm = f" {canonical_key(query)} "
        matched: list[dict[str, Any]] = []
        for row in self._conn.execute("SELECT * FROM nodes").fetchall():
            candidates = [row["canon"]] + [canonical_key(a) for a in json.loads(row["aliases_json"])]
            for c in candidates:
                if len(c) >= 3 and re.search(rf"(?<!\w){re.escape(c)}(?!\w)", q_norm):
                    matched.append(dict(row))
                    break
        return matched

    def retrieve_subgraph(self, query: str, hops: int = 2, max_edges: int = 25) -> dict[str, Any]:
        """Retrieve a grounded k-hop neighborhood around matched Romanian query entities."""
        seeds = self.match_query_entities(query)
        visited: set[str] = {s["id"] for s in seeds}
        frontier: deque[tuple[str, int]] = deque((s["id"], 0) for s in seeds)
        collected_edges: list[dict[str, Any]] = []
        seen_edge_ids: set[int] = set()

        while frontier and len(collected_edges) < max_edges:
            nid, depth = frontier.popleft()
            if depth >= hops:
                continue
            rows = self._conn.execute(
                """
                SELECT e.id, e.src, ns.label AS src_label, ns.kind AS src_kind,
                       e.rel, e.dst, nd.label AS dst_label, nd.kind AS dst_kind,
                       e.evidence, e.source_ref, e.license
                FROM edges e
                JOIN nodes ns ON ns.id = e.src
                JOIN nodes nd ON nd.id = e.dst
                WHERE e.src = ? OR e.dst = ?
                ORDER BY e.id ASC
                """,
                (nid, nid),
            ).fetchall()
            for r in rows:
                if r["id"] in seen_edge_ids:
                    continue
                seen_edge_ids.add(r["id"])
                collected_edges.append(dict(r))
                other = r["dst"] if r["src"] == nid else r["src"]
                if other not in visited:
                    visited.add(other)
                    frontier.append((other, depth + 1))
                if len(collected_edges) >= max_edges:
                    break

        return {
            "query": query,
            "seed_entities": [s["label"] for s in seeds],
            "hops": hops,
            "triples": collected_edges,
        }

    def format_graphrag_context(self, subgraph: dict[str, Any]) -> str:
        """Render retrieved triples with explicit source citations for grounded LLM prompting."""
        if not subgraph["triples"]:
            return "Nu există fapte verificate în graful de cunoștințe pentru această întrebare."
        lines = ["Fapte verificate din Graful de Cunoștințe (cu sursă):"]
        for t in subgraph["triples"]:
            lines.append(
                f"- ({t['src_label']}) --[{t['rel']}]--> ({t['dst_label']}) "
                f"| dovadă: {t['evidence']} | sursă: {t['source_ref']}"
            )
        return "\n".join(lines)

    def generate_multihop_eval_pairs(self) -> list[dict[str, Any]]:
        """Derive verifiable 2-hop Romanian QA pairs (with & without diacritics) directly from graph paths."""
        rows = self._conn.execute(
            """
            SELECT a.id AS a_id, a.label AS a_label, a.kind AS a_kind,
                   e1.rel AS rel1, b.id AS b_id, b.label AS b_label, b.kind AS b_kind,
                   e2.rel AS rel2, c.id AS c_id, c.label AS c_label, c.kind AS c_kind,
                   e1.source_ref AS src1, e2.source_ref AS src2
            FROM edges e1
            JOIN edges e2 ON e1.dst = e2.src
            JOIN nodes a ON a.id = e1.src
            JOIN nodes b ON b.id = e1.dst
            JOIN nodes c ON c.id = e2.dst
            WHERE a.id != c.id
            ORDER BY e1.id, e2.id
            """
        ).fetchall()

        pairs: list[dict[str, Any]] = []
        seen_q: set[str] = set()
        for r in rows:
            q_ro = None
            if r["rel1"] == "WROTE" and r["rel2"] == "SET_IN":
                q_ro = f"În ce loc este plasată opera „{r['b_label']}” scrisă de {r['a_label']}?"
            elif r["rel1"] == "WROTE" and r["rel2"] == "FEATURES":
                q_ro = f"Ce personaj apare în opera „{r['b_label']}” scrisă de {r['a_label']}?"
            elif r["rel1"] == "COORDINATES" and r["rel2"] == "MAPS_TO_SHEET":
                q_ro = f"Cărui departament din foaia de roluri îi corespunde grupul {r['b_label']} din {r['a_label']}?"
            elif r["rel1"] == "DELIVERS" and r["rel2"] == "USES_TOOL":
                q_ro = f"Ce unealtă open-source susține livrabilul „{r['b_label']}” al grupului {r['a_label']}?"
            elif r["rel1"] == "SET_IN" and r["rel2"] == "LOCATED_IN":
                q_ro = f"În ce regiune sau județ se află locul „{r['b_label']}” din „{r['a_label']}”?"

            if not q_ro or q_ro in seen_q:
                continue
            seen_q.add(q_ro)
            q_plain = q_ro.translate(STRIP_DIACRITICS)
            if q_plain == q_ro:
                continue
            pairs.append(
                {
                    "id": f"kg2hop-{len(pairs) + 1:02d}",
                    "question_ro": q_ro,
                    "question_plain": q_plain,
                    "answer": r["c_label"],
                    "path": [
                        f"{r['a_label']} --{r['rel1']}--> {r['b_label']}",
                        f"{r['b_label']} --{r['rel2']}--> {r['c_label']}",
                    ],
                    "sources": [r["src1"], r["src2"]],
                }
            )
        return pairs

    def export_graphml(self, dest: Path) -> None:
        graphml = ET.Element("graphml", xmlns="http://graphml.graphdrawing.org/xmlns")
        graph = ET.SubElement(graphml, "graph", id="rai_ro_kg", edgedefault="directed")
        for n in self._conn.execute("SELECT * FROM nodes ORDER BY id").fetchall():
            el = ET.SubElement(graph, "node", id=n["id"])
            ET.SubElement(el, "data", key="label").text = n["label"]
            ET.SubElement(el, "data", key="kind").text = n["kind"]
        for e in self._conn.execute("SELECT * FROM edges ORDER BY id").fetchall():
            el = ET.SubElement(graph, "edge", id=f"e{e['id']}", source=e["src"], target=e["dst"])
            ET.SubElement(el, "data", key="rel").text = e["rel"]
            ET.SubElement(el, "data", key="source_ref").text = e["source_ref"]
        dest.parent.mkdir(parents=True, exist_ok=True)
        ET.ElementTree(graphml).write(dest, encoding="utf-8", xml_declaration=True)


def populate_romanian_pilot_kg(kg: RomanianKnowledgeGraph, corpus_jsonl: Path | None = None) -> None:
    """Populate the KG with verified RAI governance/SOTA facts + Ion Creangă literary facts."""
    # 1. Literary & geographic subgraph (Public Domain: Ion Creangă / Wikisource RO)
    pd_lic = "Public Domain (Ion Creangă, d. 1889); Wikisource CC BY-SA 4.0"
    kg.upsert_node("author:creanga", "Ion Creangă", "Author", aliases=["Creanga"])
    kg.upsert_node("work:amintiri", "Amintiri din copilărie", "Work", aliases=["Amintiri din copilarie"])
    kg.upsert_node("work:harap-alb", "Povestea lui Harap-Alb", "Work", aliases=["Harap-Alb"])
    kg.upsert_node("work:ivan", "Ivan Turbincă", "Work", aliases=["Ivan Turbinca"])
    kg.upsert_node("loc:humulesti", "Humulești", "Location", aliases=["Humulesti", "satul Humulești"])
    kg.upsert_node("loc:iasi", "Iași", "Location", aliases=["Iasi", "Socola"])
    kg.upsert_node("loc:moldova", "Moldova", "Region")
    kg.upsert_node("loc:neamt", "Neamț", "Region", aliases=["Neamt", "apa Neamțului"])
    kg.upsert_node("char:smarandita", "Smărăndița", "Character", aliases=["Smarandita"])
    kg.upsert_node("char:badita-vasile", "Bădița Vasile", "Character", aliases=["Badita Vasile"])
    kg.upsert_node("char:spanul", "Spânul", "Character", aliases=["Spanul"])

    kg.add_edge("author:creanga", "WROTE", "work:amintiri", evidence="Autor: Ion Creangă (1880-1881)", source_ref="ro.wikisource.org?oldid=106333", license_name=pd_lic)
    kg.add_edge("author:creanga", "WROTE", "work:harap-alb", evidence="Autor: Ion Creangă", source_ref="ro.wikisource.org?oldid=152404", license_name=pd_lic)
    kg.add_edge("author:creanga", "WROTE", "work:ivan", evidence="Autor: Ion Creangă", source_ref="ro.wikisource.org?oldid=123527", license_name=pd_lic)
    kg.add_edge("work:amintiri", "SET_IN", "loc:humulesti", evidence="în satul Humulești, din târg drept peste apa Neamțului", source_ref="amintiri-din-copilarie-0002", license_name=pd_lic)
    kg.add_edge("work:amintiri", "SET_IN", "loc:iasi", evidence="am ajuns într-un târziu, noaptea, în cieriul Socolei", source_ref="amintiri-din-copilarie-end", license_name=pd_lic)
    kg.add_edge("loc:humulesti", "LOCATED_IN", "loc:neamt", evidence="satul Humulești, peste apa Neamțului", source_ref="amintiri-din-copilarie-0002", license_name=pd_lic)
    kg.add_edge("loc:iasi", "LOCATED_IN", "loc:moldova", evidence="ulițele Iașilor, toate județele Moldovei", source_ref="amintiri-din-copilarie-end", license_name=pd_lic)
    kg.add_edge("work:amintiri", "FEATURES", "char:smarandita", evidence="cea dintâi școlăriță a fost însăși Smărăndița popii", source_ref="amintiri-din-copilarie-0005", license_name=pd_lic)
    kg.add_edge("work:amintiri", "FEATURES", "char:badita-vasile", evidence="bădița Vasile a Ilioaei, dascălul bisericii", source_ref="amintiri-din-copilarie-0004", license_name=pd_lic)
    kg.add_edge("work:harap-alb", "FEATURES", "char:spanul", evidence="Spânul îl păcălește pe fiul craiului", source_ref="ro.wikisource.org?oldid=152404", license_name=pd_lic)

    # 2. Optional corpus co-occurrence enrichment if creanga_wikisource.jsonl is present
    if corpus_jsonl and corpus_jsonl.is_file():
        docs = [json.loads(line) for line in corpus_jsonl.read_text(encoding="utf-8").splitlines() if line.strip()]
        entity_patterns = [
            ("loc:humulesti", "humulesti"),
            ("loc:iasi", "iasi"),
            ("char:smarandita", "smarandita"),
            ("char:spanul", "spanul"),
        ]
        for doc in docs:
            norm = canonical_key(doc["text"])
            work_id = "work:amintiri" if doc["id"].startswith("amintiri") else (
                "work:harap-alb" if doc["id"].startswith("povestea-lui-harap-alb") else None
            )
            if not work_id:
                continue
            for eid, kw in entity_patterns:
                if kw in norm:
                    kg.add_edge(
                        work_id,
                        "MENTIONS",
                        eid,
                        evidence=doc["text"][:120],
                        source_ref=doc["id"],
                        license_name=pd_lic,
                    )

    # 3. RAI Governance & SOTA Stack subgraph (from wayfinding/working-groups/README.md)
    rai_src = "Romanian-AI-Initiative/wayfinding/working-groups/README.md"
    rai_lic = "Open community documentation"
    kg.upsert_node("org:rai", "Romanian AI Initiative", "Organization", aliases=["RAI"])
    for gid, glabel, s_id, s_label, deliv_id, deliv_label, tool_id, tool_label in (
        ("wg:g1", "G1 Model", "dept:02", "02 Foundation Model Research", "deliv:rai100m", "Arhitectura RAI-100M", "tool:torchtitan", "TorchTitan"),
        ("wg:g2", "G2 Data and tokenizer", "dept:03", "03 Data, NLP & Tokenizer", "deliv:corpus", "Strategia de date și tokenizer", "tool:datatrove", "Datatrove"),
        ("wg:g3", "G3 Compute", "dept:04", "04 HPC & Distributed Training", "deliv:telemetry", "Inventar GPU și telemetrie", "tool:dcgm", "DCGM + Prometheus + Grafana"),
        ("wg:g4", "G4 Evaluation", "dept:05", "05 Evaluation & Benchmarking", "deliv:eval", "Metoda de evaluare și benchmark-uri", "tool:openllm-ro", "OpenLLM-Ro lm-evaluation-harness"),
        ("wg:g5", "G5 Platform, security, applications", "dept:06", "06 Inference & AI Applications", "deliv:demo", "Infrastructura software și demonstratorul", "tool:vllm", "vLLM"),
        ("wg:g6", "G6 Language, licences, AI Act", "dept:07", "07 Governance, Legal & Security", "deliv:sft", "Pilotul de conversații SFT", "tool:collect", "Argilla SFT Review (CC BY 4.0)"),
    ):
        kg.upsert_node(gid, glabel, "WorkingGroup", aliases=[gid.split(":")[1].upper()])
        kg.upsert_node(s_id, s_label, "SheetDepartment")
        kg.upsert_node(deliv_id, deliv_label, "Deliverable")
        kg.upsert_node(tool_id, tool_label, "SOTATool")
        kg.add_edge("org:rai", "COORDINATES", gid, evidence=f"Working group {glabel}", source_ref=rai_src, license_name=rai_lic)
        kg.add_edge(gid, "MAPS_TO_SHEET", s_id, evidence=f"{glabel} -> {s_label}", source_ref=rai_src, license_name=rai_lic)
        kg.add_edge(gid, "DELIVERS", deliv_id, evidence=f"Sprint 01 deliverable: {deliv_label}", source_ref=rai_src, license_name=rai_lic)
        kg.add_edge(deliv_id, "USES_TOOL", tool_id, evidence=f"SOTA stack choice: {tool_label}", source_ref="rai-sota-blueprint/SOTA_STACK_AND_SPRINT01_PROPOSAL.md", license_name="Apache-2.0")
