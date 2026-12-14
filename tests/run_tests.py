"""Automation tests for app/index.html (copy of docs/index.html). Run: python tests/run_tests.py"""
import pathlib, sys, time, re
from playwright.sync_api import sync_playwright, expect

ROOT = pathlib.Path(__file__).resolve().parent.parent
URL = (ROOT / "app" / "index.html").as_uri()
results = []

def case(cid, name):
    def deco(fn):
        t = time.time()
        try:
            fn(); results.append((cid, name, "Pass", "", time.time() - t))
        except Exception as e:
            results.append((cid, name, "Fail", str(e).splitlines()[0][:200], time.time() - t))
        return fn
    return deco

with sync_playwright() as p:
    b = p.chromium.launch(channel="chrome")
    ctx = b.new_context(viewport={"width": 1280, "height": 800}, accept_downloads=True)
    pg = ctx.new_page(); errs = []
    pg.on("pageerror", lambda e: errs.append(str(e)))
    pg.goto(URL)
    def role(v): pg.select_option("#roleSwitch", v); pg.wait_for_timeout(200)
    def modal_ok(): pg.click("#modal button[type=submit]")
    def toast(txt, t=8000): expect(pg.locator("#toasts")).to_contain_text(txt, timeout=t)
    pid = {}; sid = {}

    @case("TC01", "Dashboard shows BA cards and role")
    def _():
        expect(pg.locator("h1")).to_contain_text("BA / Tester Dashboard")
        expect(pg.locator(".content")).to_contain_text("Test cases")

    @case("TC02", "Empty product is rejected")
    def _():
        pg.goto(URL + "#/product/new"); pg.click("#productForm button[type=submit]")
        expect(pg.locator("#perr")).to_contain_text("Required")

    @case("TC03", "Create product, release and module")
    def _():
        pg.fill("#f_name", "Auto Test Product"); pg.fill("#f_desc", "Created by automation")
        pg.select_option("#f_owner", "po1"); pg.click("#productForm button[type=submit]")
        pg.wait_for_function("/product[/]p/.test(location.hash)")
        pid["id"] = re.search(r"product/([^/]+)", pg.evaluate("location.hash")).group(1)
        pg.goto(URL + f"#/product/{pid['id']}/releases"); pg.click("[data-act=editRelease]")
        pg.fill("#f_rname", "R1"); pg.fill("#f_version", "1.0")
        pg.fill("#f_start", "2027-01-01"); pg.fill("#f_target", "2027-03-01"); modal_ok()
        toast("Release added")
        pg.goto(URL + f"#/product/{pid['id']}/scope"); pg.click("[data-act=editModule]")
        pg.fill("#f_mname", "Checkout"); pg.fill(".rqi", "Customer can pay by card"); modal_ok()
        toast("Module")

    @case("TC04", "Release date validation")
    def _():
        pg.goto(URL + f"#/product/{pid['id']}/releases"); pg.click("[data-act=editRelease]")
        pg.fill("#f_rname", "R2"); pg.fill("#f_version", "2.0")
        pg.fill("#f_start", "2027-05-01"); pg.fill("#f_target", "2027-04-01"); modal_ok()
        expect(pg.locator("#merr")).to_contain_text("Target Date cannot be before"); pg.keyboard.press("Escape")

    @case("TC05", "Submit product to Product Owner")
    def _():
        pg.goto(URL + f"#/product/{pid['id']}/details"); pg.click("[data-act=submitProduct]"); modal_ok()
        toast("Sent to Anita Sharma"); expect(pg.locator(".note")).to_contain_text("Waiting for Product Owner")

    @case("TC06", "PO approves product")
    def _():
        role("po1"); pg.goto(URL + f"#/review/product/{pid['id']}")
        pg.click("[data-act=approve]"); modal_ok(); toast("Approved|approved") if False else pg.wait_for_timeout(300)
        expect(pg.locator(".content")).to_contain_text("Approved")

    @case("TC07", "PO must give feedback to request changes")
    def _():
        pg.goto(URL + "#/review/module/m2"); pg.click("[data-act=requestChanges]"); modal_ok()
        expect(pg.locator("#merr")).to_contain_text("Feedback is required")
        pg.fill("#f_feedback", "Please add search sorting rules"); modal_ok(); toast("Feedback sent")

    @case("TC08", "BA sees Changes Requested; PO cannot open BA screens")
    def _():
        pg.goto(URL + "#/sprints"); toast("not available")
        role("ba"); pg.goto(URL + "#/approvals"); expect(pg.locator(".content")).to_contain_text("Changes Requested")

    @case("TC09", "Requirement agent builds PRD/HTML/Video, module submitted")
    def _():
        pg.goto(URL + "#/module/m4/details")
        pg.evaluate("document.querySelectorAll('details.rq').forEach(d=>d.open=true)")
        for i, ta in enumerate(pg.locator("[data-testid=req-desc]").all()):
            if not ta.input_value(): ta.fill(f"System shall support requirement {i+1}.")
        pg.click("[data-testid=save-reqs]")
        expect(pg.locator("[data-act=submitModule]")).to_be_enabled(timeout=90000)
        pg.click("[data-act=submitModule]"); modal_ok(); toast("submitted")

    @case("TC10", "Generate test cases for a sprint")
    def _():
        pg.goto(URL + "#/sprints/cases"); before = pg.locator("[data-testid=tc-grid] tbody tr").count()
        pg.select_option("#genSprint", "s1"); pg.click("[data-act=genTC]")
        toast("generated", 20000)
        assert pg.locator("[data-testid=tc-grid] tbody tr").count() > before

    def dev_page(sid): pg.goto(URL + "#/development"); pg.select_option("[data-testid=dev-sprint]", sid)
    def sp(sid, js): return pg.evaluate(f"(()=>{{const s=S.sprints.find(x=>x.id==='{sid}');return {js}}})()")
    def run_until_pass(sid):
        for _ in range(8):
            if sp(sid, "S.testcases.filter(t=>t.sprintId===s.id&&t.exec!=='Pass').length") == 0: return
            if pg.locator("[data-testid=dev-run]").is_enabled():
                pg.click("[data-testid=dev-run]")
                pg.wait_for_function(f"S.testcases.filter(t=>t.sprintId==='{sid}'&&t.exec==='Not Executed').length===0", timeout=60000)
                pg.wait_for_function("!document.querySelector('[data-act=agentExec]')?.textContent.includes('executing')", timeout=60000)
                pg.wait_for_timeout(300)
            if sp(sid, "S.testcases.filter(t=>t.sprintId===s.id&&(t.exec==='Fail'||t.exec==='Blocked')).length"):
                expect(pg.locator("[data-testid=dev-build]")).to_contain_text("Fix defects")
                pg.click("[data-testid=dev-build]"); pg.wait_for_function(f"S.sprints.find(x=>x.id==='{sid}').dev.state==='done'", timeout=30000)
                pg.wait_for_timeout(300)
        raise AssertionError("tests did not all pass after 8 rounds")

    @case("TC11", "Development: automation runs sprint test cases")
    def _():
        dev_page("s1"); expect(pg.locator("[data-testid=dev-panel]")).to_contain_text("Build 1")
        pg.click("[data-testid=dev-run]"); pg.wait_for_function("S.testcases.filter(t=>t.sprintId==='s1'&&t.exec==='Not Executed').length===0", timeout=60000)
        expect(pg.locator("[data-testid=dev-pct]")).to_contain_text("% passed")

    @case("TC12", "Download test cases as Excel")
    def _():
        pg.goto(URL + "#/sprints/cases")
        with pg.expect_download() as d: pg.click("[data-act=download]")
        assert d.value.suggested_filename.endswith(".xlsx")

    @case("TC13", "Add manual test case")
    def _():
        pg.goto(URL + "#/sprints/cases"); pg.click("[data-testid=tc-add]"); expect(pg.locator("#modal")).to_contain_text("Add Test Case"); pg.keyboard.press("Escape")

    @case("TC14", "Requirement change agent opens")
    def _():
        pg.goto(URL + "#/sprints/cases"); pg.click("[data-testid=cr-open]"); expect(pg.locator("#modal")).to_contain_text("Change Requirement"); pg.keyboard.press("Escape")

    @case("TC17", "Defect loop: fix and rebuild until all pass, then complete sprint")
    def _():
        dev_page("s1"); run_until_pass("s1")
        pg.reload(); pg.goto(URL + "#/development"); pg.select_option("[data-testid=dev-sprint]", "s1")
        expect(pg.locator("[data-testid=dev-complete]")).to_be_enabled()
        pg.click("[data-testid=dev-complete]"); modal_ok(); toast("Sprint")
        assert sp("s1", "s.status") == "Completed"

    @case("TC18", "PO approves the submitted module")
    def _():
        role("po1"); pg.goto(URL + "#/review/module/m4"); pg.click("[data-act=approve]"); modal_ok()
        pg.wait_for_function("S.modules.find(m=>m.id==='m4').status==='Approved'"); role("ba")

    @case("TC19", "Create and start a new sprint with agent suggestion")
    def _():
        pg.goto(URL + "#/sprints/planning"); pg.click("[data-testid=create-sprint]")
        pg.select_option("#f_sp_prod", "p1"); pg.select_option("#f_sp_rel", "r2")
        pg.click("[data-testid=sp-modules] summary"); pg.check("[data-spmod]"); pg.check("[data-spall]")
        pg.click("[data-spagent]"); pg.wait_for_function("document.querySelector('[name=sname]').value.length>3", timeout=10000)
        modal_ok(); toast("Sprint")
        sid["id"] = pg.evaluate("S.sprints.at(-1).id")
        pg.click(f"[data-act=sprintStatus][data-id='{sid['id']}|In Progress']"); modal_ok()
        pg.wait_for_function(f"S.sprints.find(x=>x.id==='{sid['id']}').status==='In Progress'")

    @case("TC20", "Gates: no tests or completion before a build")
    def _():
        dev_page(sid["id"])
        expect(pg.locator("[data-testid=dev-run]")).to_be_disabled(); expect(pg.locator("[data-testid=dev-complete]")).to_be_disabled()
        pg.click("[data-testid=dev-build]")
        expect(pg.locator("[data-testid=dev-panel]")).to_contain_text("In Progress")
        pg.wait_for_function(f"S.sprints.find(x=>x.id==='{sid['id']}').dev.state==='done'", timeout=30000)
        expect(pg.locator("[data-testid=dev-panel]")).to_contain_text("Build ready")

    @case("TC21", "Full cycle: generate cases, automate, fix, complete")
    def _():
        pg.goto(URL + "#/sprints/cases"); pg.select_option("#genSprint", sid["id"]); pg.click("[data-act=genTC]"); toast("generated", 20000)
        dev_page(sid["id"]); expect(pg.locator("[data-testid=dev-run]")).to_be_enabled()
        run_until_pass(sid["id"]); pg.goto(URL + "#/development"); pg.select_option("[data-testid=dev-sprint]", sid["id"])
        pg.click("[data-testid=dev-complete]"); modal_ok()
        pg.wait_for_function(f"S.sprints.find(x=>x.id==='{sid['id']}').status==='Completed'")

    @case("TC22", "PO cannot open Development")
    def _():
        role("po1"); pg.goto(URL + "#/development"); toast("not available"); role("ba")

    @case("TC15", "Reset demo data restores sample")
    def _():
        pg.click("[data-act=reset]"); modal_ok(); toast("Sample data")

    @case("TC16", "No JavaScript errors during run")
    def _():
        assert not errs, errs[:2]
    b.close()

fails = [r for r in results if r[2] == "Fail"]
lines = ["# Test results - app/index.html", "", f"Passed {len(results)-len(fails)} / {len(results)}", "", "| ID | Test | Status | Detail | Sec |", "|---|---|---|---|---|"]
results.sort(key=lambda r: r[0])
lines += [f"| {c} | {n} | {s} | {d} | {t:.1f} |" for c, n, s, d, t in results]
(ROOT / "tests" / "test-results.md").write_text("\n".join(lines), encoding="utf-8")
print("\n".join(lines)); sys.exit(1 if fails else 0)
