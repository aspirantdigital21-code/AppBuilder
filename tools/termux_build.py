#!/usr/bin/env python3
"""Termux delivery; no package installation. Requires authenticated gh and Python."""
import base64, hashlib, json, os, re, secrets, shutil, subprocess, sys, tempfile, time, zipfile
from pathlib import Path

REPO = "aspirantdigital21-code/AppBuilder"
BASE = "repos/" + REPO
KEYDIR = Path.home() / ".techwadh-signing"
NAMES = {"TW_SIGNING_P12", "TW_SIGNING_PASSWORD", "TW_SIGNER_SHA256"}

def gh(*args, data=None):
    return subprocess.check_output(["gh", *args], input=data, text=True)

def api(path):
    return json.loads(gh("api", path))

def ask(msg):
    with open("/dev/tty", "w") as out, open("/dev/tty", "r") as inp:
        out.write(msg + " [y/yes or n/no]: ")
        out.flush()
        return inp.readline().strip().lower() in ("y", "yes")

def sha256(p):
    h = hashlib.sha256()
    with p.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()

def ensure_signing():
    present = {x["name"] for x in json.loads(gh("secret", "list", "-R", REPO, "--json", "name"))} & NAMES
    fingerprint = KEYDIR / "fingerprint.txt"
    if present == NAMES:
        if not fingerprint.is_file():
            print("Existing remote signing secrets preserved. Local signer pin unavailable.")
        return
    if present:
        raise SystemExit("Partial signing secrets exist; refusing to rotate or overwrite. Recover original key first.")
    if not shutil.which("openssl"):
        raise SystemExit("Existing openssl required for first signing setup. No package installed.")
    if not ask("Create/reuse your permanent private signing key and upload encrypted GitHub secrets?"):
        raise SystemExit("Signing setup cancelled.")
    os.umask(0o077)
    KEYDIR.mkdir(mode=0o700, exist_ok=True)
    if KEYDIR.is_symlink():
        raise SystemExit("Unsafe key directory.")
    KEYDIR.chmod(0o700)
    p12 = KEYDIR / "techwadh.p12"
    password = KEYDIR / "password.txt"
    if any(p.exists() for p in (p12, password, fingerprint)):
        if not all(p.is_file() for p in (p12, password, fingerprint)):
            raise SystemExit("Incomplete local signing backup; refusing to replace it.")
    else:
        with tempfile.TemporaryDirectory(dir=KEYDIR) as td:
            t = Path(td)
            pw = t / "password.txt"
            pw.write_text(secrets.token_hex(32))
            subprocess.run(["openssl","req","-x509","-newkey","rsa:3072","-sha256","-nodes","-days","10000","-subj","/CN=TECHWADH Android Release","-keyout",str(t/"key.pem"),"-out",str(t/"cert.pem")],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
            subprocess.run(["openssl","pkcs12","-export","-name","techwadh","-inkey",str(t/"key.pem"),"-in",str(t/"cert.pem"),"-out",str(t/"key.p12"),"-passout","file:"+str(pw),"-keypbe","AES-256-CBC","-certpbe","AES-256-CBC","-macalg","sha256"],check=True)
            cert = subprocess.check_output(["openssl","x509","-in",str(t/"cert.pem"),"-outform","DER"])
            (t/"fingerprint.txt").write_text(hashlib.sha256(cert).hexdigest())
            for src,dst in ((t/"key.p12",p12),(pw,password),(t/"fingerprint.txt",fingerprint)):
                src.rename(dst)
    pin = fingerprint.read_text().strip()
    if not re.fullmatch("[0-9a-f]{64}",pin):
        raise SystemExit("Invalid local signer pin.")
    for name, value in (
        ("TW_SIGNING_P12",base64.b64encode(p12.read_bytes()).decode()),
        ("TW_SIGNING_PASSWORD",password.read_text().strip()),
        ("TW_SIGNER_SHA256",pin),
    ):
        gh("secret","set",name,"-R",REPO,data=value)
    print("Signing secrets configured. Securely back up",KEYDIR,"outside this device; never share the files.")

def runs(sha):
    return api(f"{BASE}/actions/workflows/android.yml/runs?head_sha={sha}&per_page=100")["workflow_runs"]

def main():
    if not shutil.which("gh"):
        raise SystemExit("Existing gh required. No package installed.")
    subprocess.run(["gh","auth","status"],check=True)
    if "--run-id" in sys.argv:
        idx=sys.argv.index("--run-id")
        if idx+1>=len(sys.argv) or not sys.argv[idx+1].isdigit():
            raise SystemExit("Expected numeric --run-id.")
        selected=api(f"{BASE}/actions/runs/{sys.argv[idx+1]}")
        if selected.get("head_branch")!="main" or selected.get("event") not in ("push","workflow_dispatch") or selected.get("path","").split("@")[0]!=".github/workflows/android.yml" or selected.get("head_repository",{}).get("full_name")!=REPO:
            raise SystemExit("Unexpected build origin.")
        sha=selected["head_sha"]
        items=[selected]
        print("Selected build commit:",sha,flush=True)
    else:
        sha=api(f"{BASE}/commits/main")["sha"]
        print("Latest commit:",sha,flush=True)
        items=runs(sha)
    if ("--status-only" in sys.argv or "--run-id" in sys.argv) and not items:
        for _ in range(12):
            time.sleep(5)
            items=runs(sha)
            if items: break
    active=[r for r in items if r["status"]!="completed"]
    success=[r for r in items if r["status"]=="completed" and r["conclusion"]=="success"]
    if active:
        r=active[0]
    elif success:
        r=success[0]
    else:
        if items:
            print("Previous build:",items[0]["id"],items[0]["conclusion"])
        if "--status-only" in sys.argv or "--run-id" in sys.argv:
            if items:
                failed=items[0]
                print("Build details:",failed.get("html_url",""))
                try:
                    jobs=api(f"{BASE}/actions/runs/{failed['id']}/jobs")["jobs"]
                    for job in jobs:
                        for step in job.get("steps") or []:
                            if step.get("conclusion")=="failure": print("Failed step:",step["name"])
                except (subprocess.CalledProcessError, OSError, ValueError, KeyError):
                    print("Job details unavailable")
            raise SystemExit("No successful or active build for this commit. No new build dispatched.")
        print("Check https://github.com/settings/billing and confirm free Actions minutes/storage and no paid overage.")
        if not ask("Confirmed sufficient free quota, no paid overage, and allow this build (up to 45 runner minutes)?"):
            raise SystemExit("Build not started; zero-cost gate preserved.")
        ensure_signing()
        if api(f"{BASE}/commits/main")["sha"]!=sha:
            raise SystemExit("Main changed; rerun to target the new commit.")
        seen={r["id"] for r in runs(sha)}
        gh("workflow","run","android.yml","-R",REPO,"--ref","main","-f","free_quota_confirmed=true","-f","emulator_smoke=true")
        print("Dispatch requested; waiting for GitHub run ID.",flush=True)
        deadline=time.monotonic()+180
        while True:
            new=[r for r in runs(sha) if r["id"] not in seen and r["event"]=="workflow_dispatch"]
            if len(new)>1:
                raise SystemExit("Multiple new builds; rerun to select current build.")
            if new:
                r=new[0]; break
            if time.monotonic()>deadline:
                raise SystemExit("Dispatch not yet visible. Rerun status command; do not blindly dispatch again.")
            time.sleep(5)
    rid=r["id"]
    deadline=time.monotonic()+3600
    while True:
        r=api(f"{BASE}/actions/runs/{rid}")
        print("Build:",rid,r["status"],r["conclusion"],flush=True)
        if r["status"]=="completed": break
        if time.monotonic()>deadline: raise SystemExit("Monitoring timed out; rerun to resume.")
        time.sleep(20)
    if r["conclusion"]!="success":
        print("Build did not succeed:",r.get("html_url"))
        jobs=api(f"{BASE}/actions/runs/{rid}/jobs")["jobs"]
        for job in jobs:
            print("Job:",job["name"],job["conclusion"])
            for step in job.get("steps") or []:
                if step["conclusion"]=="failure": print("Failed step:",step["name"])
        subprocess.run(["gh","run","view",str(rid),"-R",REPO,"--log-failed"],check=False)
        raise SystemExit("No APK downloaded.")
    attempt=r["run_attempt"]
    name=f"TECHWADH-V14-{rid}-{attempt}"
    with tempfile.TemporaryDirectory() as tmp:
        subprocess.run(["gh","run","download",str(rid),"-R",REPO,"-n",name,"-D",tmp],check=True)
        p=Path(tmp)
        apk=p/"TECHWADH-V14-release.apk"
        report=json.loads((p/"verification.json").read_text())
        digest=sha256(apk)
        pin=report.get("signer_sha256","")
        if not (digest==(p/"SHA256SUMS.txt").read_text().split()[0]==report["sha256"] and report["repo"]==REPO and report["commit"]==sha and report["run_id"]==rid and report["run_attempt"]==attempt and report["signature"]=="PASS" and report["package"]=="com.techwadh.studio" and report["size"]==apk.stat().st_size and re.fullmatch("[0-9a-f]{64}",pin)):
            raise SystemExit("APK verification FAILED")
        if not str(report.get("emulator_smoke","")).startswith("PASS:"):
            raise SystemExit("Mandatory emulator test evidence missing; APK not delivered.")
        print(report["emulator_smoke"])
        local=KEYDIR/"fingerprint.txt"
        if local.is_file() and local.read_text().strip()!=pin:
            raise SystemExit("Signer pin mismatch")
        with zipfile.ZipFile(apk) as z:
            if z.testzip() is not None or "AndroidManifest.xml" not in z.namelist():
                raise SystemExit("APK ZIP integrity FAILED")
        if shutil.which("apksigner"):
            result=subprocess.check_output(["apksigner","verify","--verbose","--print-certs",str(apk)],text=True,stderr=subprocess.STDOUT)
            # SDK 37 names signature schemes rather than numbering signers.
            certs=set()
            for line in result.splitlines():
                match=re.fullmatch(r"\s*(?:Signer (?:#\d+|\([^)]*\))\s+|V[1234](?:\.\d+)? Signer(?: #\d+)?\s*:\s*)certificate SHA-256 digest:\s*([0-9a-fA-F:]+)\s*",line)
                if match:
                    value=match.group(1).replace(":","").lower()
                    if not re.fullmatch("[0-9a-f]{64}",value):
                        raise SystemExit("Malformed local certificate fingerprint.")
                    certs.add(value)
            if not certs:
                print(result)
                raise SystemExit("Could not parse local apksigner certificate output; no APK delivered.")
            if certs!={pin}:
                print("Expected signer:",pin,"Actual signers:",sorted(certs))
                raise SystemExit("Local signer mismatch; no APK delivered.")
            print("Local APK signature: PASS")
        else:
            print("CI signature report: PASS; independent local signature verification unavailable")
        dest=Path("/sdcard/Download")
        dest.mkdir(parents=True,exist_ok=True)
        out=dest/f"TECHWADH-V14-{rid}-{attempt}.apk"
        staging=out.with_suffix(".apk.part")
        shutil.copyfile(apk,staging)
        if sha256(staging)!=digest: raise SystemExit("Copy verification FAILED")
        staging.replace(out)
        print("APK DOWNLOADED:",out,"\nSHA256 VERIFIED:",digest,"\nSigner:",pin)

if __name__=="__main__":
    try:
        main()
    except (subprocess.CalledProcessError,OSError,ValueError,KeyError) as e:
        raise SystemExit("FAILED: "+str(e))
