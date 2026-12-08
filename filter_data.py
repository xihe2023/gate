import json
import pathlib

path = pathlib.Path('public/data.json')
if not path.exists():
    raise SystemExit('data.json missing')

data = json.loads(path.read_text(encoding='utf-8'))
countries = data.get('countries')
if not isinstance(countries, dict):
    raise SystemExit('data.json has no countries map')

keep = {'JP', 'KR'}
data['countries'] = {k: v for k, v in countries.items() if k in keep}

stats = data.get('stats', {})
nodes = [n for c in data['countries'].values() for n in c.get('nodes', [])]
stats['countries'] = len(data['countries'])
stats['success'] = len(nodes)
stats['residential_est'] = sum(1 for n in nodes if n.get('residential') is True)
stats['datacenter_est'] = sum(1 for n in nodes if n.get('residential') is False)
stats['unknown_est'] = len(nodes) - stats['residential_est'] - stats['datacenter_est']
data['stats'] = stats

path.write_text(json.dumps(data, ensure_ascii=False, separators=(',', ':')), encoding='utf-8')
print('DATA_FILTER_OK countries=%s nodes=%d' % (','.join(sorted(data['countries'])), len(nodes)))
