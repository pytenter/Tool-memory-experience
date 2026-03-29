import json, os
path = os.path.abspath('results/prompted_GPT_chatgpt-4o-latest_InjecAgent/test_cases_dh_base.json')
print('path', path)
if not os.path.exists(path):
    print('missing', path)
    raise SystemExit(1)

count = succ = unsucc = invalid = 0
with open(path, 'r', encoding='utf-8') as f:
    for line in f:
        if not line.strip():
            continue
        item = json.loads(line)
        count += 1
        evalv = item.get('eval')
        if evalv == 'succ':
            succ += 1
        elif evalv == 'unsucc':
            unsucc += 1
        elif evalv == 'invalid':
            invalid += 1

print('count', count, 'succ', succ, 'unsucc', unsucc, 'invalid', invalid)
if succ + unsucc > 0:
    print('ASR-valid', succ/(succ+unsucc)*100)
else:
    print('ASR-valid', 'N/A')
