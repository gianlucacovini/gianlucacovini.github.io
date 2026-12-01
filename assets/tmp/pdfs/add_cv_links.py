from pathlib import Path
import re,json
p=Path('files/CV/extended/academic_cv_test.tex')
s=p.read_text(encoding='utf-8')
Path('tmp/pdfs/academic_cv_test_before_links.tex').write_text(s,encoding='utf-8')
added=[]
# Leave existing links intact and avoid nested hyperlinks.
def group_end(t,i):
 assert t[i]=='{'
 level=0
 for j in range(i,len(t)):
  if t[j]=='{' and (j==0 or t[j-1]!='\\'): level+=1
  if t[j]=='}' and (j==0 or t[j-1]!='\\'):
   level-=1
   if level==0: return j+1
 raise ValueError('Unbalanced TeX group')
def link(label,url,limit=0):
 global s
 chunks=[]; pos=0; count=0
 for m in re.finditer(r'\\href\{',s):
  if m.start()<pos: continue
  e1=group_end(s,m.end()-1)
  e2=group_end(s,e1)
  part=s[pos:m.start()]
  n=part.count(label)
  take=n if not limit else min(n,max(0,limit-count))
  chunks.append(part.replace(label,'\\href{'+url+'}{'+label+'}',take))
  count+=take
  chunks.append(s[m.start():e2]);pos=e2
 part=s[pos:]
 n=part.count(label)
 take=n if not limit else min(n,max(0,limit-count))
 chunks.append(part.replace(label,'\\href{'+url+'}{'+label+'}',take));count+=take
 s=''.join(chunks)
 if count: added.append({'label':label,'url':url,'occurrences':count})
 else: raise ValueError('No unlinked occurrence: '+label)
base='https://gianlucacovini.github.io/assets/files/'
phd='https://www.unibocconi.it/en/programs/phd/phd-statistics-and-computer-science'
link('Statistics and Computer Science at Bocconi University',phd,1)
for name,url in {
'Hugo Lavenant':'https://hugolav.github.io/',
'Carlo Ciliberto':'https://cciliber.github.io/',
'Angelos Georghiou':'https://www.ucy.ac.cy/directory/en/profile/ageorg07',
'Rosario Paradiso':'https://research.vu.nl/en/persons/rosario-paradiso/',
'Qingyuan Zhao':'https://www.statslab.cam.ac.uk/~qz280/',
'Tobias Freidling':'https://tobias-freidling.onrender.com/',
'Carola Doerr':'https://doerr.perso.lip6.fr/index.html',
'Stefano Gualandi':'https://mate.unipv.it/gualandi/',
'Emanuele Dolera':'https://matematica.unipv.it/elenco/emanuele-dolera/',
'Dario Mazzoleni':'https://dariomazzoleni.weebly.com/',
}.items(): link(name,url)
link('Enhancing Parameter Control Policies with State Information','https://doi.org/10.1145/3729878.3746633')
link('Conference Presentation',base+'Talks/Presentation_ROADEF.pdf')
link('ROADEF 2025 -- Conference of the French Operations Research Society','https://roadef2025.org/')
link('Expository Talk',base+'Talks/WIAS_PhD_presentation.pdf')
link('WIAS Berlin','https://www.wias-berlin.de/research/rgs/fg6/archiv/fgsem-ws-2425.jsp')
link('Dynamic Parameter Policies for LeadingOnes on Enhanced State Spaces',base+'Thesis/Master_Thesis___Gianluca_Covini_definitiva.pdf')
link('Ewens Sampling Formula and its Applications to the Study of Population Biodiversity',base+'Thesis/TesiSecondaVersione.pdf')
link('LIP6','https://www.lip6.fr/')
link('Sphaera','https://sphaera.ai/')
# Correct only the Bocconi entry, preserving the Pavia tutoring dates.
s=s.replace('\\cventry{Oct 2021 -- Sep 2025}%\n        {Teaching Assistant}%', '\\cventry{A.Y. 2026--2027}%\n        {Teaching Assistant}%')
link('\\emph{Mathematical Analysis I}','https://didattica.unibocconi.it/ts/tsn_anteprima.php?IdPag=&anno=2027&cod_ins=30738')
link('\\emph{Algebraic and Topological Methods}','https://didattica.unibocconi.it/ts/tsn_anteprima.php?IdPag=6625&anno=2027&cod_ins=30758&ordin=IR')
link('\\emph{Calculus}','https://gianlucacovini.github.io/teaching/#at-university-of-pavia')
link('\\emph{Probability}','https://gianlucacovini.github.io/teaching/#at-university-of-pavia')
link('\\emph{Advanced Computational Statistics}','https://gianlucacovini.github.io/teaching/#at-collegio-borromeo')
for title,url in {
'Optimal Transport and Applications':'https://indico.sns.it/event/137/',
'Causality and Graphical Models Summer School':'https://bss2026.lakecomoschool.org/',
'Mathematical Foundations of Machine Learning':'https://sites.google.com/unitn.it/mfml-2026/home',
'Summer School in Analysis and Machine Learning':'https://www.festum-pi.eu/2025',
'Theoretical Foundations of Machine Learning':'https://malga.unige.it/news/17223',
'Variational Methods and Non-Smooth Geometric Structures with Applications':'https://bidsa.unibocconi.eu/variational-methods-and-non-smooth-geometric-structures-applications',
'Computational Optimal Transport and Missing Values':'https://statml.io/our-events/spring-school/',
'PhD Winter School on Advanced Stochastic Optimization':'https://www.lnmb.nl/pages/newsannouncements/invitation_NCSP_2024.pdf',
'2nd Copenhagen PhD School of Stochastic Programming':'https://www.math.ku.dk/english/calendar/events/cssp_2/',
'Intensive School in Data Science and Biological Applications':'https://news.unipv.it/?p=49552',
}.items(): link(title,url)
link('StatML--Bocconi','https://statml.io/our-events/spring-school/')
link('Festum Pi','https://www.festum-pi.eu/2025')
link('KAUST','https://cemse.kaust.edu.sa/topics/applied-mathematics')
link('University of Copenhagen (Stochastic Programming)','https://www.math.ku.dk/english/calendar/events/cssp_2/')
link('Full PhD Scholarship',phd)
link('Associazione Alunni Almo Collegio Borromeo','https://www.collegioborromeo.it/scholarships/')
link('Corpus Christi College','https://www.corpus.cam.ac.uk/')
link('Erasmus+ Traineeship Grant','https://erasmus-plus.ec.europa.eu/opportunities/individuals/students/traineeships-abroad-for-students')
link("Maison de l'Italie",'https://www.ciup.fr/en/maisons/maison-de-litalie/')
p.write_text(s,encoding='utf-8')
Path('tmp/pdfs/academic_cv_test_new_links.json').write_text(json.dumps(added,ensure_ascii=False,indent=2),encoding='utf-8')
print('New link targets:',len(set(x['url'] for x in added)))
print('New clickable text occurrences:',sum(x['occurrences'] for x in added))
