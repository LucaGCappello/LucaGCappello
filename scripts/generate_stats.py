"""Refresh public GitHub metrics. No PAT, private repositories or external widgets."""
import argparse
from collections import Counter
from datetime import datetime, timezone
import json
import os
from pathlib import Path
from urllib.request import Request, urlopen
from generate_assets import ASSETS, THEMES, panel, svg, txt

API = 'https://api.github.com'
USER = 'LucaGCappello'


def request(path, payload=None):
    headers = {'Accept':'application/vnd.github+json','User-Agent':'luca-profile-stats','X-GitHub-Api-Version':'2022-11-28'}
    if os.environ.get('GITHUB_TOKEN'):
        headers['Authorization'] = f'Bearer {os.environ["GITHUB_TOKEN"]}'
    body = None if payload is None else json.dumps(payload).encode('utf-8')
    if body: headers['Content-Type'] = 'application/json'
    with urlopen(Request(API+path, data=body, headers=headers),timeout=30) as response:
        return json.load(response)


def public_repos():
    repos=[]
    for page in range(1,21):
        batch=request(f'/users/{USER}/repos?type=owner&per_page=100&page={page}')
        repos.extend(r for r in batch if not r['private'] and not r['fork'] and not r['archived'])
        if len(batch)<100: break
    return repos


def calendar():
    query='''query($login:String!){user(login:$login){contributionsCollection{contributionCalendar{totalContributions weeks{contributionDays{date contributionCount}}}}}}'''
    result=request('/graphql',{'query':query,'variables':{'login':USER}})
    if result.get('errors') or not result.get('data',{}).get('user'):
        raise RuntimeError('Contribution calendar is not available to the workflow token')
    return result['data']['user']['contributionsCollection']['contributionCalendar']


def render(t, repos=None, cal=None, updated=None):
    w,h=896,308
    b=panel(w,h,t,18)
    b+=txt(23,34,'ACTIVITY OVERVIEW',t['blue'],12,700,1.4)
    b+=txt(23,68,'Public development activity',t['text'],24,720,-.65)
    if updated: b+=txt(608,33,'SYNCED  '+updated,t['muted'],11,600,.5)
    else: b+=txt(615,33,'AWAITING FIRST SYNC',t['muted'],11,600,.5)
    stats=[('Public source repos',str(len(repos)) if repos is not None else '—'),('GitHub-visible contributions',str(cal['totalContributions']) if cal else '—'),('Active days',str(sum(d['contributionCount']>0 for week in cal['weeks'] for d in week['contributionDays'])) if cal else '—')]
    for i,(label,val) in enumerate(stats):
        x=24+i*285
        b+=f'<rect x="{x}" y="84" width="267" height="73" rx="12" fill="{t["panel"]}" stroke="{t["line"]}"/>'
        b+=txt(x+14,108,label,t['muted'],12,550)
        b+=txt(x+14,143,val,t['text'],27,720,-.7)
    b+=txt(24,184,'PAST 12 MONTHS  /  CONTRIBUTION CALENDAR',t['muted'],11,680,1)
    if cal:
        days=[d for week in cal['weeks'] for d in week['contributionDays']]
        mx=max([d['contributionCount'] for d in days]+[1])
        palette=[t['soft'],t['blue'],t['cyan']]
        for wi,week in enumerate(cal['weeks'][-54:]):
            for d in week['contributionDays']:
                # GitHub's weeks start Sunday.
                di=(datetime.fromisoformat(d['date']).weekday()+1)%7
                count=d['contributionCount']
                fill=palette[0] if count==0 else palette[1] if count < max(2,mx*.6) else palette[2]
                opacity=1 if count==0 else max(.45,min(1,.4+.6*count/max(1,mx*.6)))
                b+=f'<rect x="{24+wi*10.4:.1f}" y="{195+di*10.5:.1f}" width="8" height="8" rx="1.7" fill="{fill}" opacity="{opacity:.2f}"><title>{d["date"]}: {count}</title></rect>'
        b+=txt(24,286,'GitHub-visible activity · contribution visibility follows account settings',t['muted'],10,500)
    else:
        b+=txt(24,219,'Calendar not available to the workflow yet.',t['text'],17,600)
        b+=txt(24,243,'GitHub’s native contribution graph remains available below.',t['muted'],13,450)
    b+=f'<path d="M598 180V278" stroke="{t["line"]}"/>'
    b+=txt(615,184,'TOP PUBLIC REPO LANGUAGES',t['muted'],10.5,680,.7)
    langs=Counter(r.get('language') for r in (repos or []) if r.get('language'))
    if langs:
        total=sum(langs.values())
        for i,(lang,count) in enumerate(langs.most_common(4)):
            y=205+i*20
            b+=txt(615,y,lang if len(lang)<19 else lang[:17]+'…',t['text'],12,500)
            b+=f'<rect x="755" y="{y-8}" width="107" height="5" rx="2.5" fill="{t["soft"]}"/><rect x="755" y="{y-8}" width="{max(4,107*count/total):.1f}" height="5" rx="2.5" fill="{t["blue"]}"/>'
    else: b+=txt(615,215,'Updated after first sync',t['muted'],13,500)
    b+=txt(615,286,'Primary language by repository count',t['muted'],10,450)
    return svg(w,h,b,'Public GitHub activity','Public source repository count, GitHub-visible annual contributions, active days, contribution calendar and primary repository languages. '+('Updated '+updated if updated else 'Awaiting first sync.'))


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--initial',action='store_true',help='Create a clearly labeled placeholder, without requiring network access')
    parser.add_argument('--output-dir',type=Path,default=ASSETS)
    args=parser.parse_args()
    repos=cal=updated=None
    if not args.initial:
        repos=public_repos()  # A failed repository query aborts rather than publishing inaccurate metrics.
        try: cal=calendar()
        except Exception as exc: print(f'Calendar unavailable: {type(exc).__name__}; publishing repository metrics only.')
        updated=datetime.now(timezone.utc).strftime('%Y-%m-%d')
    args.output_dir.mkdir(parents=True,exist_ok=True)
    for name,t in THEMES.items():
        (args.output_dir/f'activity-{name}.svg').write_text(render(t,repos,cal,updated),encoding='utf-8')


if __name__=='__main__': main()
