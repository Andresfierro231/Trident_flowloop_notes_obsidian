#!/usr/bin/env python3
"""Read-only contextual review candidates for Dr. Cole's nine writing questions.
Usage: python3 audit_prose.py PROPOSAL_ROOT --output NEW_OR_REPLACED_JSON
No scientific execution, mutation of source, visual inspection or style score.
"""
import argparse
import hashlib
import json
from pathlib import Path
import re
import subprocess

QUESTIONS = [
 ('1_argument', 'Am I starting in the wrong place or interrupting the argument?', r'experimentalist operating|connect a circuit|highlighted red|Reynolds.averaged|large.eddy'),
 ('2_actions', 'Am I making a simple action sound complicated?', r'inverse/forward meaning|inference.{0,8}prediction loop|transferred product|interface example|provide the connection'),
 ('3_terminology', 'Am I using awkward or imprecise technical terminology?', r'forecast\w*|gravitational driving|resistance demand|pressure demand|finite cooling|heated records|heated measurements|eliminated steady secondary'),
 ('4_headings', 'Do headings or claims read like taglines?', r'\\(?:sub)*section\{|Conservation determines|informative experiments|clearer operating'),
 ('5_repetition', 'Am I repeating statements or saying something that adds little?', r'heating and cooling to drive|sensing tip inside|relevant observation|Each comparison begins|three aims'),
 ('6_decisions', 'Am I promising to make technical decisions later?', r'baseline Nusselt|Numeric bounds will|will state whether|target error tolerance|tolerance will|refinement.{0,20}checks|target of seconds|stated operating.update|stated horizon'),
 ('7_meaning', 'Does phrasing change or obscure technical meaning?', r'forecasts specified|with conventional relations|converted through|inner film boundary|velocity.weighted|Every term on the right|sampling will'),
 ('8_internal', 'Am I carrying internal project or code language into the report?', r'Jin.labeled|author direction|must be pinned|revision.qualified|first child|executable guard'),
 ('9_names', 'Am I naming collaborators or internal tools instead of explaining work?', r'Luciano|Ben Booth|NeutronOS|recorded replay|live measurements'),
]

def source_files(root):
    seen = set()
    def visit(path):
        path = path.resolve()
        path.relative_to(root)
        if path in seen:
            return
        seen.add(path)
        text = path.read_text()
        for line in text.splitlines():
            active = re.split(r'(?<!\\)%', line)[0]
            for target in re.findall(r'\\input\{([^}]+)\}', active):
                child = root / target
                if not child.suffix:
                    child = child.with_suffix('.tex')
                visit(child)
    visit(root/'main.tex')
    return sorted(p for p in seen if p.name == 'main.tex' or
                  (p.relative_to(root).parts[0] == 'sections' and p.parent.name != 'refs'))

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('proposal_root', type=Path)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    root = args.proposal_root.resolve()
    files = source_files(root)
    hits = []
    for p in files:
        for number, line in enumerate(p.read_text().splitlines(), 1):
            active = re.split(r'(?<!\\)%', line)[0]
            if not active.strip():
                continue
            for category, question, pattern in QUESTIONS:
                matches = list(re.finditer(pattern, active, re.IGNORECASE))
                if matches:
                    m = matches[0]
                    hits.append(dict(category=category, file=str(p.relative_to(root)), line=number,
                                     matched=[v.group() for v in matches],
                                     context=active[max(0,m.start()-80):m.end()+160],
                                     disposition='needs contextual review; match is not a defect verdict'))
    revision = subprocess.check_output(['git','rev-parse','HEAD'],cwd=root,text=True).strip()
    result = dict(proposal_revision=revision, limits='Candidate search only; inspect full paragraphs/equations and unflagged prose. No style score, scientific verification or completeness claim.',
                  questions=[dict(category=c,question=q) for c,q,_ in QUESTIONS],
                  files=[dict(path=str(p.relative_to(root)),sha256=hashlib.sha256(p.read_bytes()).hexdigest()) for p in files], candidates=hits)
    args.output.write_text(json.dumps(result, indent=2, ensure_ascii=False)+'\n')
    print(json.dumps(dict(files=len(files),candidates=len(hits),output=str(args.output),proposal_revision=revision)))

if __name__ == '__main__':
    main()
