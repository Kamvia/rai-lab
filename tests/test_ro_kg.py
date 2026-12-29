"""Tests for the Romanian Knowledge Graph, diacritic-invariant retrieval, and 2-hop eval generator."""

from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

from kg.ro_knowledge_graph import RomanianKnowledgeGraph, populate_romanian_pilot_kg


class RomanianKGTests(unittest.TestCase):
    def setUp(self):
        self.kg = RomanianKnowledgeGraph(":memory:")
        populate_romanian_pilot_kg(self.kg)

    def tearDown(self):
        self.kg.close()

    def test_diacritic_invariant_subgraph_retrieval(self):
        sg_ro = self.kg.retrieve_subgraph("Ce a scris Ion Creangă despre Humulești?", hops=2)
        sg_plain = self.kg.retrieve_subgraph("Ce a scris Ion Creanga despre Humulesti?", hops=2)
        self.assertEqual(sg_ro["seed_entities"], sg_plain["seed_entities"])
        self.assertIn("Ion Creangă", sg_ro["seed_entities"])
        self.assertIn("Humulești", sg_ro["seed_entities"])
        self.assertEqual(len(sg_ro["triples"]), len(sg_plain["triples"]))
        ctx = self.kg.format_graphrag_context(sg_ro)
        self.assertIn("Amintiri din copilărie", ctx)
        self.assertIn("Neamț", ctx)

    def test_multihop_eval_generation_and_graphml_export(self):
        pairs = self.kg.generate_multihop_eval_pairs()
        self.assertGreaterEqual(len(pairs), 10)
        for p in pairs:
            self.assertNotEqual(p["question_ro"], p["question_plain"])
            self.assertEqual(len(p["path"]), 2)
            self.assertTrue(p["answer"])

        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "ro_kg.graphml"
            self.kg.export_graphml(out)
            xml_text = out.read_text(encoding="utf-8")
            self.assertIn("<graphml", xml_text)
            self.assertIn("Humulești", xml_text)


if __name__ == "__main__":
    unittest.main()
