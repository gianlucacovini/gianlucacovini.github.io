from pathlib import Path
import re,json
root=Path('files/CV')
changed=[]
for p in root.glob('*/*.tex'):
 s=p.read_text(encoding='utf-8')
 old=s
 for a,b in [
  ('{Mar 2024 -- Sep 2024}','{Mar 2024 -- Jul 2024}'),
  ('{Mar -- Sep 2024}','{Mar -- Jul 2024}'),
  ('{03/2024 -- 09/2024}','{03/2024 -- 07/2024}'),
  (r'\tlcventry{2024/3}{2024/9}',r'\tlcventry{2024/3}{2024/7}'),
 ]:s=s.replace(a,b)
 if s!=old:
  p.write_text(s,encoding='utf-8');changed.append(str(p))
print('LIP6 dates updated:',changed)
p=root/'short/shortCV_test.tex'
s=p.read_text(encoding='utf-8')
Path('tmp/pdfs/shortCV_test_before_revision.tex').write_text(s,encoding='utf-8')
s=s.replace('  \\item Expected completion: 2030.', '  \\item \\textbf{Advisor:} \\href{https://hugolav.github.io/}{Hugo Lavenant}.\n  \\item \\textbf{GPA: A}. Expected completion: 2030.')
s=s.replace(r'\textit{110/110 cum laude}',r'110/110 \emph{cum laude}; \textbf{GPA: 29.5/30}',1)
s=s.replace(r'\textit{110/110 cum laude}',r'110/110 \emph{cum laude}; \textbf{GPA: 29.8/30}',1)
s=s.replace('Dynamic Parameter Policies for LeadingOnes on Enhanced State Spaces','Dynamic Parameter Policies for LeadingOnes in Enhanced State Spaces')
s=s.replace(r'\textbf{Thesis:} Dynamic Parameter Policies for LeadingOnes in Enhanced State Spaces',r'\textbf{Thesis:} \emph{Dynamic Parameter Policies for LeadingOnes in Enhanced State Spaces}')
s=s.replace(r'\textbf{Thesis:} Ewens Sampling Formula and its Applications to the Study of Population Biodiversity',r'\textbf{Thesis:} \emph{Ewens Sampling Formula and its Applications to the Study of Population Biodiversity}')
s=s.replace('}, with \\href{https://hugolav.github.io/}{Hugo Lavenant}.','}, \\emph{joint with} \\href{https://hugolav.github.io/}{Hugo Lavenant}.')
s=s.replace(' and Giulia Luise','')
s=s.replace(r'\cvsection{Advanced Training}',r'\cvsection{Attended Schools\\and Workshops}')
s=s.replace('Funded participation in international schools and workshops','Funded participation in attended schools and workshops')
s=s.replace('Probability and Stochastic Processes; Statistical Theory.','Probability Theory and Stochastic Processes; Statistical Theory.')
s=s.replace('My background is in mathematics, with broader interests in statistics and optimization.','My background is in mathematics, with broader interests in statistics, optimization, and differential geometry.')
# Maintain the same emphasis for supervisors and collaborators throughout.
for name,prefix in [('Hugo Lavenant','Prof. '),('Carola Doerr','Prof. '),('Stefano Gualandi','Prof. '),('Emanuele Dolera','Prof. '),('Carlo Ciliberto','Prof. '),('Angelos Georghiou','Prof. '),('Rosario Paradiso','Prof. '),('Qingyuan Zhao','Prof. '),('Tobias Freidling','Dr. ')]:
 s=s.replace('}{'+name+'}', '}{\\textbf{'+prefix+name+'}}')
s=s.replace('supervised by Mirko Messori and Giuseppe Roberto Marseglia.','supervised by \\textbf{Dr. Mirko Messori} and \\textbf{Dr. Giuseppe Roberto Marseglia}.')
s=s.replace('Training in functional analysis, probability, stochastic processes, and machine learning.','\\textbf{Selected coursework:} Functional Analysis; Advanced Probability; Stochastic Processes; Machine Learning.')
s=s.replace('Audited courses in advanced functional analysis, evolution equations, and calculus of variations.','\\textbf{Audited courses:} Advanced Functional Analysis; Evolution Equations; Calculus of Variations.')
s=s.replace('  \\item Selected coursework:', '  \\item \\textbf{Selected coursework:}')
s=s.replace('We study variational propagation problems on graphs involving \\emph{Sinkhorn divergences}', 'We study \\textbf{variational propagation problems on graphs} involving \\emph{Sinkhorn divergences}')
s=s.replace('a registered Julia package for sliced Wasserstein distances and applications to clustering. \\emph{Author and maintainer.}', 'a registered Julia package for \\emph{sliced Wasserstein distances} and applications to clustering. \\textbf{Author and maintainer.}')
s=s.replace('20358&ordin=IR','20358&ordin=IR')
s=s.replace('}{Algebraic and Topological Methods}.','}{\\emph{Algebraic and Topological Methods}};\n\\href{https://didattica.unibocconi.it/ts/tsn_anteprima.php?IdPag=5999&anno=2027&cod_ins=20355}{\\emph{Mathematics Preparatory Course}}.')
s=s.replace('}{Mathematical Analysis I} and','}{\\emph{Mathematical Analysis I -- Module 1}};')
s=s.replace('Calculus for Engineering; Probability for Artificial Intelligence and Mathematics.',r'\href{https://gianlucacovini.github.io/teaching/\#at-university-of-pavia}{\emph{Mathematical Analysis I and II}} for Engineering; \href{https://gianlucacovini.github.io/teaching/\#at-university-of-pavia}{\emph{Probability and Statistics}} for Artificial Intelligence; \href{https://gianlucacovini.github.io/teaching/\#at-university-of-pavia}{\emph{Probability Elements}} for Mathematics.')
s=s.replace('Developed \\textbf{parameter-control policies} in dynamic algorithm configuration','Developed \\textbf{parameter-control policies} for randomized search algorithms in dynamic algorithm configuration')
# Add the schools/workshops listed in the extended CV without adding descriptions.
s=s.replace('  \\item \\textbf{2025}:', '  \\item \\textbf{2025}: \\href{https://bidsa.unibocconi.eu/variational-methods-and-non-smooth-geometric-structures-applications}{Variational Methods and Non-Smooth Geometric Structures} (Bocconi);')
s=s.replace('Copenhagen PhD School of Stochastic Programming}.','2nd Copenhagen PhD School of Stochastic Programming}.\n  \\item \\textbf{2020}: \\href{https://news.unipv.it/?p=49552}{Data Science and Biological Applications} (ISAGS, Pavia).')
# More complete, still discreet links for talks, awards, and institutions.
s=s.replace('\\textbf{\\href{https://gianlucacovini.github.io/assets/files/Talks/Presentation_ROADEF.pdf}{ROADEF 2025}} (Feb 2025): MSc thesis research on dynamic parameter policies for randomized local search.', '\\textbf{\\href{https://roadef2025.org/}{ROADEF 2025}} (Feb 2025): MSc thesis research on \\emph{dynamic parameter policies} for randomized local search. \\href{https://gianlucacovini.github.io/assets/files/Talks/Presentation_ROADEF.pdf}{Slides}; \\href{https://roadef2025.org/wp-content/uploads/2025/02/ROADEF2025_resumes.pdf}{abstract}.')
s=s.replace('\\textbf{\\href{https://gianlucacovini.github.io/assets/files/Talks/WIAS_PhD_presentation.pdf}{WIAS Berlin}} (Jan 2025, online): expository talk on Lambert et al., \\emph{Variational Inference via Wasserstein Gradient Flows}.', '\\textbf{\\href{https://www.wias-berlin.de/research/rgs/fg6/archiv/fgsem-ws-2425.jsp}{WIAS Berlin}} (Jan 2025, online): expository talk on Lambert et al., \\emph{Variational Inference via Wasserstein Gradient Flows}. \\href{https://gianlucacovini.github.io/assets/files/Talks/WIAS_PhD_presentation.pdf}{Slides}.')
s=s.replace('  \\item \\textbf{Full PhD Scholarship}, Bocconi (2025).', '  \\item \\textbf{\\href{https://www.unibocconi.it/en/programs/phd/phd-statistics-and-computer-science}{Full PhD Scholarship}}, Bocconi University (2025).')
s=s.replace(r'\textbf{Erasmus+ Traineeship Grant}',r'\textbf{\href{https://erasmus-plus.ec.europa.eu/opportunities/individuals/students/traineeships-abroad-for-students}{Erasmus+ Traineeship Grant}}')
s=s.replace('Associazione Alunni Almo Collegio Borromeo (2024).',r'\href{https://www.collegioborromeo.it/scholarships/}{Associazione Alunni Almo Collegio Borromeo} (2024).')
s=s.replace('for research at Sorbonne Universit\\\'e/CNRS (2024).','for research at \\href{https://www.lip6.fr/}{LIP6}, Sorbonne Universit\\\'e/CNRS (2024).')
s=s.replace('Funded participation in attended schools and workshops (2024--2026).',r'\href{https://gianlucacovini.github.io/cv/}{Funded participation in attended schools and workshops} (2024--2026).')
s=s.replace(r'\emph{Research report}}; proprietary implementation.',r'\emph{Research report}}; proprietary implementation.')
# Match linked degree titles and remaining research outputs to the extended CV.
s=s.replace(r'\compactevent{MSc in Mathematics}{University of Pavia}',r'\compactevent{\href{https://matematica.unipv.it/didattica/corsi-di-laurea/laurea-magistrale-in-matematica/}{MSc in Mathematics}}{University of Pavia}')
s=s.replace(r'\compactevent{BSc in Mathematics}{University of Pavia}',r'\compactevent{\href{https://matematica.unipv.it/laurea-in-matematica/}{BSc in Mathematics}}{University of Pavia}')
s=s.replace('and the FOGA 2025 paper.',r'and the \href{https://doi.org/10.1145/3729878.3746633}{FOGA 2025 paper}.')
s=s.replace('D. Antipov, C. Doerr.',r'D. Antipov, \href{https://doerr.perso.lip6.fr/index.html}{C. Doerr}.')
s=s.replace('My background is in mathematics, with broader interests in statistics, optimization, and differential geometry.','My broader interests lie in statistics, optimization, and differential geometry.')
p.write_text(s,encoding='utf-8')
print('Short test updated.')
