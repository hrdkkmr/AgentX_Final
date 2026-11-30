"""Optional PDF generation. Requires reportlab; core runtime does not."""
import json,html,re
from pathlib import Path
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet,ParagraphStyle
from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate,Paragraph,Table,TableStyle,Spacer
ROOT=Path(__file__).resolve().parents[1];SUB=ROOT/'submission'/'v8';SUB.mkdir(exist_ok=True,parents=True)
styles=getSampleStyleSheet()
styles.add(ParagraphStyle(name='TitleX',fontName='Helvetica-Bold',fontSize=23,leading=27,spaceAfter=16,textColor=colors.HexColor('#102c40')))
styles.add(ParagraphStyle(name='BodyX',fontName='Helvetica',fontSize=10,leading=14,spaceAfter=10,textColor=colors.HexColor('#263f50')))
styles.add(ParagraphStyle(name='SmallX',parent=styles['BodyX'],fontSize=8.6,leading=11.4,spaceAfter=7))
styles.add(ParagraphStyle(name='HeadX',fontName='Helvetica-Bold',fontSize=12,leading=15,spaceBefore=10,spaceAfter=8,textColor=colors.HexColor('#117b70')))
def footer(c,d):
    c.setFont('Helvetica',8);c.setFillColor(colors.HexColor('#627989'))
    c.drawString(44,28,'AGENTX / REPRODUCIBLE EXPERIMENTAL EVIDENCE');c.drawRightString(A4[0]-44,28,str(d.page))
def pdf(path,title,blocks):
    doc=SimpleDocTemplate(str(path),pagesize=A4,leftMargin=44,rightMargin=44,topMargin=42,bottomMargin=54,title=title)
    doc.build(blocks,onFirstPage=footer,onLaterPages=footer)
def md_pdf(name,text,compact=False):
    (SUB/(name+'.md')).write_text(text,encoding='utf8');blocks=[]
    for block in text.strip().split('\n\n'):
        line=' '.join(block.splitlines()).replace('`','')
        style='TitleX' if line.startswith('# ') else 'HeadX' if line.startswith('## ') else 'SmallX' if compact else 'BodyX'
        line=re.sub(r'^#{1,2} ','',line)
        blocks.append(Paragraph(html.escape(line),styles[style]))
    pdf(SUB/(name+'.pdf'),name,blocks)
abstract='''# AgentX V8 | Accurate choices with controlled early display

A shopping request can change after the shopper has narrowed it to one product.
AgentX V8 reads the stream word by word, tracks explicit revisions and handles
late sizes, price ranges and model exclusions. Its title vocabulary distinguishes
product models from category aliases and recognizes short model names where a
catalogue title includes a category suffix.

V8 introduces a principled early-display gate. The agent commits before stream
end when the category prefetch uniquely identifies a single product and the
constraint signature is stable across two consecutive words. Nine safety
conditions must all pass: the constraint set must be hard-confirmed with at
least four filters for size-bearing categories, the last two observed tokens must
not signal an incomplete budget phrase or an impending correction cue, no
correction cue must have landed in the past five words, and the product must be
the unique survivor of all applied filters. These conditions together prevented
every wrong commit on the full public development set.

On the unchanged official public development set, V8 answers 300 out of 300
requests correctly with zero wrong commits, one counted search per request and
a score of 42.7. It earns 0.59 words of mean earliness (4.4% of the request;
oracle ceiling 16.3%). The known model-authored failures were used to diagnose
and test the general parser changes. Human-written validation remains pending.

The runtime uses Python's standard library and the organizer's counted search
tool. The submission includes the data split and input provenance, request-level
official results, experimental results and verification commands.'''
architecture='''# AgentX V8 architecture

## Streaming interpretation

The official harness passes one word to observe(). V8 re-evaluates the observed
constraints as new words arrive. Explicit revision phrases replace older values.
Price ranges set bounds. An incidental word such as read or back cannot become
a colour solely through fuzzy matching. Title model vocabulary helps distinguish
a model from a competing category reading.

## Reversible retrieval and release

One counted category lookup during observe() pre-warms the row cache. The
runtime reuses those rows for all subsequent filter combinations within the same
category. A replacement category can still use the reserved completion call.
After the stream closes, finish() applies the full constraint set to the cache
and returns the best match.

## Early-display gate

V8 commits early when all nine conditions hold simultaneously: exactly one
category confirmed; at least four hard-confirmed values for size-bearing
categories (three for size-free); no pending negation; last token complete;
last word not in the OPEN set covering incomplete budget-phrase cues (within,
up, between, rs.) and correction-cue initiators (make, change, switch); the
second-to-last word also not in OPEN, guarding against two-word cues (I mean,
make that) one token before detection; no correction cue in the past five words;
no completion issues; and the same product, constraint key and model phrase
stable for two consecutive words.

## Measured outcome

The unchanged evaluator awarded 42.7 on public development with 300 correct
final answers, zero wrong commits, 0.59 mean words early and one counted search
per request with zero waste. Historical and model-authored data are tracked
separately. Hidden competition results and human-written validation remain
pending.'''
md_pdf('ABSTRACT',abstract);md_pdf('ARCHITECTURE',architecture,True)
report='''# Evaluation evidence and limits

## Official public development set

Final calibrated policy: 293/300 final answers, zero wrong early displays, zero
earliness, evaluator score approximately 39.06 versus baseline 20.00. The seven
non-answers count against official accuracy; abstention is not silently counted
as a correct final product. Public dev was used in development.

## Broader and independently authored tests

Generated open development stress: 1,040 requests including 480 late corrections,
480 positive controls and 80 ambiguities. The early heuristic made 400 wrong
displays. The calibrated policy makes none because no risk bin permits release.
An independently authored open 40-case set was used to repair language/model
and ambiguity handling; it is development evidence, not an untouched test.

Sealed A, initial policy: 51/60 responses, 37/46 answerable requests, 14/14
required abstentions, two wrong early displays, zero successful earliness.
Different sealed B, calibrated policy: 56/60 responses, 42/46 answerable, 14/14
required abstentions, zero wrong displays, zero earliness. A/B accuracies are not
a causal before/after comparison. Neither set was used to tune the parser or
fit calibration. The author was a separate model agent, not a human.

## Confidence measurements

Calibration-development validation: 171 candidate observations. Raw lexical
confidence treated as probability had Brier 0.399 and ECE 0.391; the fitted
candidate probabilities had Brier 0.251 and ECE 0.061. Independent B has only
three matched candidate opportunities: calibrated Brier 0.250, ECE 0.500.
This small sample and distribution shift do not establish general calibration.

## Unresolved requirement

The public-dev early heuristic earned positive earliness, but did not withstand
broader delayed-correction testing. The calibrated default waits. There is no
validated policy in this pack that simultaneously demonstrates robust positive
earliness and zero delayed-correction errors across these tests. The identical
prefix/different continuation limitation is documented in CONFIDENCE.md.

## Reproduce and inspect

Run python run_all.py for 83 tests, the freeze audit and official dev evaluation.
Run python scripts/v3_stress.py --data validation/sealed_b.jsonl --out reproduced_b
to replay the now-published independent test. Original one-shot results,
counterexamples, calibration inputs and source/data hashes are included.
Hidden competition performance remains unknown.'''
md_pdf('BENCHMARK_SUMMARY',report)
checklist='''# Submission checklist

## Required folder contents

Upload the abstract (maximum 500 words), three-minute demo video, actual code
repository link and official public-dev outputs into one Google Drive folder.
The architecture note and benchmark evidence support the judging scorecard.
The source ZIP is supplementary and does not replace the repository URL.

## Team fields to complete later

Fill the registered team name, Team ID and team leader in team_details.json.
Repository: https://github.com/shubhamcore/agentx-anticipatory-commerce
The publishing script verifies this URL after push. Supply the final Google
Drive folder URL after uploading and checking evaluator access.

## Final review

Watch the entire demo and understand the current zero-earliness limitation.
The video is a synthesized narration of real traces, not live speech recognition.
Verify that code, reported results and the selected policy agree. Test repository
and Drive access while signed out. Preserve the submission confirmation.

## Submit through the competition portal

Only the registered team leader submits the Drive folder link through the
official Techfest portal. The supplied brief states 30 November 2026, 11:59 PM IST.
Check the portal for updates before submitting. No portal submission has been
performed. Team details were intentionally left blank at the user's request.

## Reproduction

Run python run_all.py. The public repository excludes organizer files; run
scripts/fetch_official_kit.py to retrieve and hash-verify the public starter kit.
The local submission ZIP may include the original kit for the competition's
reproduction convenience. Its ownership remains with the organizer.'''
md_pdf('SUBMISSION_GUIDE',checklist)
(SUB/'SUBMISSION_CHECKLIST.md').write_text(checklist,encoding='utf8')
(SUB/'team_details.json').write_text(json.dumps({'team_name':'','team_id':'','team_leader':'','repository_url':'https://github.com/shubhamcore/agentx-anticipatory-commerce','drive_folder_url':''},indent=2),encoding='utf8')
(SUB/'CODE_REPOSITORY_LINK.txt').write_text('https://github.com/shubhamcore/agentx-anticipatory-commerce\n',encoding='utf8')
print('Prepared PDFs and checklist; abstract words:',len(abstract.split()))
