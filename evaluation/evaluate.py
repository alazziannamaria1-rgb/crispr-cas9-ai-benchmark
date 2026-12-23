"""Validate rubric and aggregate explicitly human-entered scores. Python standard library only."""
import csv,json
from pathlib import Path
base=Path(__file__).resolve().parents[1]
rubric={r['id']:r['max_points'] for r in json.loads((base/'benchmark/grading_rubric.json').read_text())}
assert sum(rubric.values())==100
truth=json.loads((base/'benchmark/ground_truth.json').read_text())
print('Ground truth calculations:')
for key,value in truth.items():
    if isinstance(value,list):print(f'  {key}: {value[0]}/{value[1]} = {100*value[0]/value[1]:.2f}%')
    else:print(f'  {key}: {value}')
rows=list(csv.DictReader((base/'evaluation/manual_grading.csv').open(newline='')))
models=sorted(set(r['model'] for r in rows))
with (base/'evaluation/results.csv').open('w',newline='') as f:
    writer=csv.writer(f);writer.writerow(['model','score_out_of_100','status','unreviewed_criteria'])
    for model in models:
        subset=[r for r in rows if r['model']==model]
        assert len(subset)==len(rubric) and set(r['criterion'] for r in subset)==set(rubric)
        total=0
        for r in subset:
            assert int(r['max_points'])==rubric[r['criterion']]
            score=float(r['awarded']);assert 0<=score<=rubric[r['criterion']]
            total+=score
        pending=sum(r['review_status'].strip().lower()!='verified' for r in subset)
        status='verified' if pending==0 else 'PROVISIONAL'
        writer.writerow([model,f'{total:g}',status,pending]);print(f'{model}: {total:g}/100 ({status}; {pending} unverified criteria)')
