"""Regression for channel-neutral editorial and delivery helpers."""
import importlib.util
import unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]/"plugins"/"channel-studio"/"skills"
def module(name,path):
    spec=importlib.util.spec_from_file_location(name,ROOT/path)
    m=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m
approval=module("approval","publicacao-multiplataforma/scripts/approval_gate.py")
pacing=module("pacing","revisao-de-roteiro/scripts/review_pacing.py")
captions=module("captions","shorts/scripts/captions.py")
class GateTests(unittest.TestCase):
    def test_auto_vs_manual(self):
        gates={g:{"status":"APROVADO","evidence":"fixture","package_fingerprint":"v2"} for g in approval.GATES}
        gates["legendas"]["status"]="NAO_APLICAVEL"
        r={"production_id":"P100","mode":"automatico","package_fingerprint":"v2",
           "captions_required":False,"gates":gates}
        self.assertEqual(approval.evaluate(r)["pending"],[])
        self.assertFalse(approval.evaluate(r)["publication_authorized"])
        self.assertEqual(approval.evaluate({**r,"mode":"normal"})["pending"],[{"gate":"criador","status":"PENDENTE"}])
        decision={"approved":True,"evidence":"test","package_fingerprint":"v2"}
        self.assertEqual(approval.evaluate({**r,"mode":"normal","creator_decision":decision})["pending"],[])
        self.assertTrue(approval.evaluate({**r,"package_fingerprint":"v3"})["pending"])
        with self.assertRaises(ValueError): approval.evaluate({**r,"captions_required":True})
    def test_editorial_context(self):
        d={"format":"SHORT","fps":30,"total_frames":600,"mode":"automatico","scenes":[
            {"id":"S01","start_frame":0,"duration_frames":300,"role":"HOOK","narration":"A","visual_change":True},
            {"id":"S02","start_frame":300,"duration_frames":300,"role":"PAYOFF","narration":"B","visual_change":True}]}
        self.assertEqual(pacing.review(d)["issues"],[])
        self.assertFalse(pacing.review(d)["creator_approval_required"])
        self.assertEqual({x["code"] for x in pacing.review({**d,"min_ctas":1,"preferred_short_seconds":60})["issues"]},{"CTA_MISSING","SHORT_BELOW_PREFERENCE"})
    def test_caption_frame_boundary(self):
        words=[{"text":"Primeiro.","start_ms":0,"end_ms":501},{"text":"Segundo.","start_ms":501,"end_ms":1000}]
        cues=captions.build_captions(words)["cues"]
        self.assertEqual(cues[0]["start_frame"]+cues[0]["duration_frames"],cues[1]["start_frame"])
        self.assertEqual(cues[1]["start_ms"],501)
if __name__=="__main__":unittest.main()
