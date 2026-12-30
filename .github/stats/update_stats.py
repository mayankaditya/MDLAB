#!/usr/bin/env python3
"""Collects the GitHub traffic of MDLAB and writes badge data for the README and the website.

GitHub keeps repository views and clones for 14 days only, so this script (run daily by
.github/workflows/stats.yml) adds each day to traffic.json on the branch "stats", which keeps
the full record and the badge files, so that the daily updates do not add commits to main.
Release downloads are summed from the release assets.

Needs a token that can read the repository traffic, in the environment variable TRAFFIC_TOKEN
(a fine-grained token with "Administration: read" on this repository).
"""
import json, os, sys, urllib.request
from pathlib import Path

REPO = os.environ.get('GITHUB_REPOSITORY', 'mayankaditya/MDLAB')
HERE = Path(os.environ.get('STATS_DIR', '.')).resolve()   # a checkout of the branch "stats"
DATA = HERE / 'traffic.json'


def api(path, token):
    req = urllib.request.Request(f'https://api.github.com/repos/{REPO}/{path}',
                                 headers={'Authorization': f'Bearer {token}',
                                          'Accept': 'application/vnd.github+json',
                                          'X-GitHub-Api-Version': '2022-11-28'})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def badge(name, label, value, color):
    # shields.io "endpoint" format: https://img.shields.io/endpoint?url=<raw url of this file>
    (HERE / f'{name}.json').write_text(json.dumps(
        {'schemaVersion': 1, 'label': label, 'message': f'{value:,}', 'color': color}) + '\n')


def main():
    token = os.environ.get('TRAFFIC_TOKEN', '').strip()
    if not token:
        print('::notice::TRAFFIC_TOKEN is not set (Settings > Secrets and variables > Actions); '
              'the traffic numbers were not updated.')
        return 0
    rec = json.loads(DATA.read_text()) if DATA.exists() else {'views': {}, 'clones': {}}
    for kind in ('views', 'clones'):
        for day in api(f'traffic/{kind}', token)[kind]:
            d = day['timestamp'][:10]
            old = rec[kind].get(d, {'count': 0, 'uniques': 0})
            # the latest day is still counting: keep the larger value
            rec[kind][d] = {'count': max(old['count'], day['count']),
                            'uniques': max(old['uniques'], day['uniques'])}
    downloads = sum(a['download_count'] for r in api('releases?per_page=100', token) for a in r['assets'])
    rec['release_downloads'] = downloads
    rec['since'] = min(list(rec['views']) + list(rec['clones']) or [''])
    for kind in ('views', 'clones'):
        rec[f'total_{kind}'] = sum(v['count'] for v in rec[kind].values())
    rec['views'] = dict(sorted(rec['views'].items())); rec['clones'] = dict(sorted(rec['clones'].items()))
    DATA.write_text(json.dumps(rec, indent=1) + '\n')
    badge('views', 'repository views', rec['total_views'], '2a1a5e')
    badge('clones', 'clones', rec['total_clones'], '0f9d76')
    badge('downloads', 'downloads', rec['total_clones'] + downloads, '475569')   # git clones + release downloads
    print(f"since {rec['since']}: {rec['total_views']} views, {rec['total_clones']} clones, {downloads} release downloads")
    return 0


if __name__ == '__main__':
    sys.exit(main())
