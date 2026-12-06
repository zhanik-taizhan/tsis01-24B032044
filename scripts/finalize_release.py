"""Run from the project root after reading the review and reflection. No Git push or tag is performed."""
from pathlib import Path
import json, subprocess, sys, hashlib
R=Path(__file__).resolve().parents[1]
def check(cmd): return subprocess.check_output(cmd,cwd=R,text=True).strip()
def confirm(prompt):
    if input(prompt+' [y/N]: ').strip().lower() not in ('y','yes'):
        raise SystemExit('Not confirmed. Correct the issue before tagging; no release was created.')
source='be50333a2ddc76607dd5eba421cdc527f5cf8ead'
subprocess.run(['git','diff','--exit-code',source,'--','src'],cwd=R,check=True)
run=json.loads((R/'docs/evidence/hosted/run.json').read_text(encoding='utf-8'))
if not all((R/'submission'/f).is_file() for f in ['01_Report.pdf','02_Source.txt','03_AI_Evidence.pdf','04_Demo.txt','05_presentation.pptx']):
    raise SystemExit('Missing submission artifacts; extract the complete update first.')
print('The website source matches the previously tested commit.')
confirm('I opened the repository and shared AI conversation in an incognito browser; both are accessible')
confirm('I opened the live HTTPS website and its GitHub contact link; both work')
confirm('I read docs/05_ai_review.md and checked the cited source findings; I agree with deferring untested changes')
confirm('I read docs/07_reflection.md and confirm it accurately describes my work, tests and limitations')
confirm('I checked profile facts and translations, and reviewed the repository contents/history for private data and credentials')
p=R/'docs/evidence/release_status.json';g=json.loads(p.read_text(encoding='utf-8'));g.update(public_repo_verified=True,reflection_reviewed=True,release_artifacts_verified=True)
p.write_text(json.dumps(g,indent=2)+'\n',encoding='utf-8')
meta_path=R/'submission.json';m=json.loads(meta_path.read_text(encoding='utf-8'));m['known_limitations']=[x.replace('External GitHub link reachability and broader browser compatibility not independently verified.','Broader browser compatibility not independently verified.') for x in m['known_limitations']];meta_path.write_text(json.dumps(m,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
for rel in ['docs/04_testing.md','docs/06_deployment.md','README.md']:
    f=R/rel;s=f.read_text(encoding='utf-8').replace('its reachability is not independently confirmed','its reachability was subsequently checked by the student').replace('A separate manual click of the GitHub profile and anonymous repository access still need confirmation.','The student subsequently confirmed the GitHub profile link and anonymous repository access.').replace('External GitHub link reachability and cross-browser compatibility beyond the observed tests are not fully established.','The student confirmed external GitHub link reachability; cross-browser compatibility beyond the observed tests is not fully established.');s+='\n## Student release verification\nThe student confirmed anonymous repository and shared AI conversation access, live HTTPS site and contact-link access, profile and translation review, AI decisions, reflection and review of repository contents/history. These are student confirmations, not additional automated test executions.\n';f.write_text(s,encoding='utf-8')
f=R/'submission/04_Demo.txt';f.write_text('URL: '+m['site_url']+'\nCommit: v1.0\nTest credentials: not required\nKnown limitations: '+'; '.join(m['known_limitations'])+'\nHosted tests: 19/19 on 2026-12-06; tested source commit '+source+'.\n',encoding='utf-8')
f=R/'docs/05_ai_review.md';s=f.read_text(encoding='utf-8').replace('The student must review these decisions before release','The student confirmed these decisions before release').replace('the student should inspect and confirm this decision','the student confirmed this decision');f.write_text(s,encoding='utf-8')
subprocess.run([sys.executable,str(R/'scripts/build_submission.py'),'--final'],cwd=R,check=True)
print('Release documents rebuilt. Inspect the five submission files, then commit and tag manually.')
