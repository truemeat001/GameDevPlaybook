import copy, hashlib, json, tempfile, unittest, zipfile
from pathlib import Path
from check_release_gate import DOMAINS, PHASES, KINDS, validate, no_duplicate

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
class GateTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(); self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.pkg = self.root/"fixture.zip"; self.previous=self.root/"previous.zip"
        for p,desc in [(self.pkg,"current synthetic fixture"),(self.previous,"old synthetic fixture")]:
            with zipfile.ZipFile(p,"w") as z:z.writestr("only-test.txt",desc)
        self.sha=sha(self.pkg); self.eh=sha(self.previous); self.n=0
        self.good={"schema_version":1,"project":"synthetic-test","version":"test","producer":"producer-1",
            "channel":"test-only","source_commit":"a"*40,"playbook_commit":"b"*40,
            "candidate_sha256":self.sha,"target_platforms":["web"],"disciplines":{},
            "release":{"status":"GO","candidate_sha256":self.sha,"independent_reviewer":"reviewer-2",
             "authorized":True,"authorization_scope":"test only","rollback_mode":"previous_package",
             "rollback_sha256":self.eh,"conclusion":"synthetic final gate"}}
        for name in DOMAINS:
            item="platform/web" if name=="engineering" else "fixture"
            self.good["disciplines"][name]={"applicable":True,"authors":["author-1"],
              "inventory":{"reviewer":"reviewer-1","status":"GO","complete":True,"required_ids":[item],
                 "candidate_sha256":self.sha,"evidence":self.ev({"scope","independent_scope"},name,"__inventory__","P0","reviewer-1")},
              "items":{item:{"phases":{p:{"status":"GO","reviewer":"reviewer-1","conclusion":"synthetic only",
                  "candidate_sha256":self.sha,"evidence":self.ev(KINDS[p],name,item,p,"reviewer-1")} for p in PHASES}}}}
        self.good["release"]["evidence"]=self.ev({"authorization","release_audit","independent_release","rollback","remote_restore","publication_history"},"store_release","__final_release__","P5","reviewer-2")
    def ev(self,kinds,domain,item,phase,reviewer,first=False):
        result=[]
        for k in sorted(kinds):
            self.n+=1
            p=self.root/f"synthetic-{self.n}.txt"
            if k=="rollback" and not first:p=self.previous
            else:p.write_text(f"synthetic test only artifact {self.n}",encoding="utf-8")
            a=self.root/f"attestation-{self.n}.json"
            data={k:self.good[k] for k in ("schema_version","project","version","channel","source_commit","playbook_commit","candidate_sha256")}
            data.update(platform="web",scope={"discipline":domain,"item":item,"phase":phase},reviewer=reviewer,
                        kind=k,artifact_path=p.name,artifact_sha256=sha(p),conclusion="synthetic only; not actual evidence")
            a.write_text(json.dumps(data),encoding="utf-8")
            result.append({"kind":k,"path":p.name,"sha256":sha(p),"attestation_path":a.name,"attestation_sha256":sha(a)})
        return result
    def check(self,x=None,platform="web"):return validate(self.good if x is None else x,self.root,self.pkg,platform)
    def fail(self,mutator):
        x=copy.deepcopy(self.good);mutator(x);result=self.check(x);self.assertTrue(result);return result
    def phase(self,g,n="ui",p="P4"):return g["disciplines"][n]["items"]["fixture"]["phases"][p]
    def test_valid_synthetic_fixture(self):self.assertEqual(self.check(),[])
    def test_schema_bool(self):self.fail(lambda g:g.update(schema_version=True))
    def test_missing_discipline(self):self.fail(lambda g:g["disciplines"].pop("ui"))
    def test_missing_phase(self):self.fail(lambda g:g["disciplines"]["animation"]["items"]["fixture"]["phases"].pop("P4"))
    def test_condition_go(self):self.fail(lambda g:self.phase(g,"animation").update(status="CONDITIONAL_GO"))
    def test_self_review(self):self.fail(lambda g:self.phase(g).update(reviewer=" AUTHOR-1 "))
    def test_stale_candidate(self):self.fail(lambda g:self.phase(g).update(candidate_sha256="d"*64))
    def test_old_design_unattested(self):self.fail(lambda g:self.phase(g,p="P1").update(candidate_sha256="f"*64))
    def test_missing_hidden_modal(self):self.fail(lambda g:g["disciplines"]["ui"]["inventory"]["required_ids"].append("modal/retry"))
    def test_multiple_targets(self):self.fail(lambda g:g["target_platforms"].append("windows"))
    def test_wrong_platform_cli(self):self.assertTrue(self.check(platform="windows"))
    def test_missing_target_item(self):self.fail(lambda g:g["disciplines"]["engineering"]["inventory"].update(required_ids=["wrong"]))
    def n_a(self,n):
        self.good["disciplines"][n]={"applicable":False,"status":"NOT_APPLICABLE","reason":"synthetic test no applicable state","authors":["a"],"reviewer":"b","candidate_sha256":self.sha,"evidence":self.ev({"scope","independent_scope"},n,"__not_applicable__","P0","b")}
    def test_n_a_core_ui(self):self.n_a("ui");self.assertTrue(self.check())
    def test_valid_n_a_audio(self):self.n_a("audio");self.assertEqual(self.check(),[])
    def test_n_a_author_final_reviewer(self):self.n_a("audio");self.fail(lambda g:g["release"].update(independent_reviewer="a"))
    def test_missing_evidence_kind(self):self.fail(lambda g:self.phase(g)["evidence"].pop())
    def test_wrong_evidence_hash(self):self.fail(lambda g:g["release"]["evidence"][0].update(sha256="f"*64))
    def test_missing_evidence(self):self.fail(lambda g:g["release"]["evidence"][0].update(path="missing.txt"))
    def test_traversal(self):self.fail(lambda g:g["release"]["evidence"][0].update(path="../outside.txt"))
    def test_missing_attestation(self):self.fail(lambda g:g["release"]["evidence"][0].pop("attestation_path"))
    def test_wrong_attestation_hash(self):self.fail(lambda g:g["release"]["evidence"][0].update(attestation_sha256="f"*64))
    def test_stale_attestation(self):self.fail(lambda g:self.phase(g)["evidence"][0].update(attestation_path=self.phase(g,"animation")["evidence"][0]["attestation_path"],attestation_sha256=self.phase(g,"animation")["evidence"][0]["attestation_sha256"]))
    def test_duplicate_key(self):
        with self.assertRaises(ValueError):json.loads('{"a":1,"a":2}',object_pairs_hook=no_duplicate)
    def test_unauthorized(self):self.fail(lambda g:g["release"].update(authorized=False))
    def test_release_self_review(self):self.fail(lambda g:g["release"].update(independent_reviewer=g["producer"]))
    def test_package_mismatch(self):self.pkg.write_bytes(b"changed");self.assertTrue(self.check())
    def test_empty_inventory(self):self.fail(lambda g:g["disciplines"]["ui"]["inventory"].update(required_ids=[]))
    def test_incomplete_inventory(self):self.fail(lambda g:g["disciplines"]["ui"]["inventory"].update(complete=False))
    def test_fake_not_applicable(self):self.fail(lambda g:g["disciplines"]["vfx"].update(applicable=False,status="NOT_APPLICABLE",reason="TODO"))
    def test_bad_input_types(self):self.fail(lambda g:g["disciplines"]["ui"]["inventory"].update(required_ids=[{"x":"y"}]))
    def test_bad_mode(self):self.fail(lambda g:g["release"].update(rollback_mode={}))
    def test_symlink_outside(self):
        with tempfile.TemporaryDirectory() as out:
            p=Path(out)/"evidence.txt";p.write_bytes(b"outside");(self.root/"escape").symlink_to(p)
            self.fail(lambda g:g["release"]["evidence"][0].update(path="escape",sha256=sha(p)))
    def test_second_author_cannot_review(self):self.fail(lambda g:g["disciplines"]["ui"]["authors"].append("reviewer-1"))
    def test_final_reviewer_not_other_author(self):self.fail(lambda g:g["release"].update(independent_reviewer="author-1"))
    def test_rollback_mismatch(self):self.fail(lambda g:g["release"].update(rollback_sha256="c"*64))
    def test_same_rollback_candidate(self):self.fail(lambda g:g["release"].update(rollback_sha256=self.sha))
    def test_plaintext_rollback(self):
        ev=next(v for v in self.good["release"]["evidence"] if v["kind"]=="rollback")
        p=self.root/ev["path"];p.write_text("not a package")
        self.good["release"]["rollback_sha256"]=ev["sha256"]=sha(p)
        a=self.root/ev["attestation_path"];d=json.loads(a.read_text());d["artifact_sha256"]=sha(p);a.write_text(json.dumps(d));ev["attestation_sha256"]=sha(a)
        self.assertTrue(any("actual packaged" in e for e in self.check()))
    def test_true_first_release(self):
        self.good["release"].update(rollback_mode="unpublish_first_release",rollback_sha256=None,rollback_plan="unpublish test artifact")
        self.good["release"]["evidence"]=self.ev({"authorization","release_audit","independent_release","rollback","remote_restore","publication_history"},"store_release","__final_release__","P5","reviewer-2",first=True)
        self.assertEqual(self.check(),[])
    def test_first_release_missing_plan(self):self.fail(lambda g:g["release"].update(rollback_mode="unpublish_first_release",rollback_sha256=None))
    def test_independent_artifact_not_author(self):
        a=self.phase(self.good,p="P3")["evidence"][0]
        b=self.phase(self.good,p="P4")["evidence"][0]
        b["path"],b["sha256"]=a["path"],a["sha256"]
        p=self.root/b["attestation_path"];d=json.loads(p.read_text());d.update(artifact_path=b["path"],artifact_sha256=b["sha256"]);p.write_text(json.dumps(d));b["attestation_sha256"]=sha(p)
        self.assertTrue(any("independently collected" in e for e in self.check()))
if __name__=="__main__":unittest.main()
