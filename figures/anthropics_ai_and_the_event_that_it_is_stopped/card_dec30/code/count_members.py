"""python3 -I count_members.py STATUS_9925.xml STATUS_9917.xml [members.tsv]
Counts the names on the two bills out of the official status files (addresses in EVIDENCE.tsv) and prints the table members.tsv. With a third argument it holds that table against the files. Only the standard library."""
import sys,xml.etree.ElementTree as E
from pathlib import Path
M={}
for path in sys.argv[1:3]:
    b=E.parse(path).getroot().find('bill');bill='H.R. '+b.findtext('number')
    for s,d in [(s,b.findtext('introducedDate')) for s in b.findall('sponsors/item')]+[(s,s.findtext('sponsorshipDate')) for s in b.findall('cosponsors/item') if not s.findtext('sponsorshipWithdrawnDate')]:
        m=M.setdefault(s.findtext('bioguideId'),[s.findtext('fullName'),s.findtext('party'),d,[],s.findtext('lastName')]);m[2]=min(m[2],d);m[3].append(bill)
L=sorted(M.values(),key=lambda m:(m[1],m[2],m[4]))
out='\n'.join('\t'.join(r) for r in [('name','party','first_signed','bills')]+[(m[0],m[1],m[2],' + '.join(m[3])) for m in L])+'\n'
print(out);print(len(L),'members,',sum(m[1]=='D' for m in L),'Democrats,',sum(m[1]=='R' for m in L),'Republicans,',sum(len(m[3])==2 for m in L),'on both')
if len(sys.argv)>3: print('members: SAME' if Path(sys.argv[3]).read_text(encoding='utf-8').splitlines()==out.splitlines() else 'members: DIFFERENT')
