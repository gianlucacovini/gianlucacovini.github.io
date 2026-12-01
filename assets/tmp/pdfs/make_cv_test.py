from pathlib import Path
p=Path('files/CV/extended/academic_cv.tex')
s=p.read_text(encoding='utf-8')
preamble=s[:s.index('\\begin{document}')]
preamble=preamble.replace('scale=0.75','scale=0.79').replace('{3cm}','{2.7cm}')
preamble=preamble.replace('\\usepackage{iftex}', '\\usepackage{needspace}\n\\usepackage{iftex}')
preamble=preamble.replace('  \\par\n  \\vspace{0.9em}', '  \\par\n  \\Needspace{5\\baselineskip}\n  \\vspace{0.9em}')
def between(a,b):
 return s[s.index(a):s.index(b)]
education=between('\\cvsubsection{Education}','\\newpage')
teaching=between('\\cvsubsection{Teaching Experience}','%----------------------------------------------------------------------------------\n% Advanced schools')
schools=between('\\cvsubsection{Attended Schools and Workshops}','\\section{Research}')
projects=between('\\cvsubsection{Current Research Projects}','%----------------------------------------------------------------------------------\n% Publications')
pubs=between('\\cvsubsection{Publications and Preprints}','%----------------------------------------------------------------------------------\n% Talks')
talks=between('\\cvsubsection{Talks and Presentations}','\\cvsubsection{Software}')
software=between('\\cvsubsection{Software}','\\newpage\n%----------------------------------------------------------------------------------\n% Research experience')
experience=between('\\cvsubsection{Undergraduate Research Experience}','\\section{Recognition}')
awards=between('\\cvsubsection{Scholarships, Honors and Awards}','\\newpage\n\n%----------------------------------------------------------------------------------\n% Certifications')
certs=between('\\cvsubsection{Certifications}','\\section{Skills}')
languages=between('\\cvsubsection{Languages}','%----------------------------------------------------------------------------------\n% Computer skills')
skills=between('\\cvsubsection{Computer Skills}','%----------------------------------------------------------------------------------\n% Professional and organizational experience')
additional=between('\\section{Additional Experience}','%----------------------------------------------------------------------------------\n% References')
# Use readable dates throughout, preserving the dates supplied in the original.
import re
months=['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec']
def timeline(m):
 y1,mo1,y2,mo2=m.groups()
 if y1=='2025' and mo1=='9' and y2=='2030':
  return '\\cventry{Sep 2025 -- present}'
 return '\\cventry{'+months[int(mo1)-1]+' '+y1+' -- '+months[int(mo2)-1]+' '+y2+'}'
def dates(t):
 t=re.sub(r'\\tlcventry\{(\d{4})/(\d+)\}\{(\d{4})/(\d+)\}',timeline,t)
 return re.sub(r'(\d{2})/(\d{4}) -- (\d{2})/(\d{4})',lambda m:months[int(m[1])-1]+' '+m[2]+' -- '+months[int(m[3])-1]+' '+m[4],t)
education=dates(education).replace('\\cvsubsection{Education}','\\section{Education}')
education=education.replace('\\item \\textbf{Current research topics:} entropic optimal transport, variational methods.', '\\item \\textbf{Expected completion:} 2030.')
education=education.replace('\\textbf{Selected PhD coursework topics:} (\\emph{GPA: A}):','\\textbf{Selected coursework} (GPA: A):')
education=education.replace('Student of the Merit-Based Programme','Merit-Based Programme')
education=education.replace('\\textit{110/110 \\emph{cum laude}; GPA: 29.5/30}','110/110 \\emph{cum laude}; GPA: 29.5/30').replace('\\textit{110/110 \\emph{cum laude}; GPA: 29.8/30}','110/110 \\emph{cum laude}; GPA: 29.8/30')
education=education.replace('\\textbf{Selected coursework topics:} Functional Analysis; Advanced Probability; Stochastic Processes; Foundations of Geometry; Mathematical Finance; Econometrics; Machine Learning; Finite Element Method; Dynamical Systems; Advanced Functional Analysis (audit); Evolution Equations (audit); Calculus of Variations (audit).','\\textbf{Selected coursework:} Functional Analysis; Advanced Probability; Stochastic Processes; Foundations of Geometry; Mathematical Finance; Econometrics; Machine Learning; Finite Element Method; Dynamical Systems.\n          \\item \\textbf{Audited courses:} Advanced Functional Analysis; Evolution Equations; Calculus of Variations.')
education=education.replace('Selected coursework topics:', 'Selected coursework:')
education=education.replace('\\item \\textbf{Selected coursework:} Mathematical Analysis;', '\\item \\textbf{Selected coursework:} Mathematical Analysis;')
projects=r'''\cvsubsection{Current Research}

\cvitem{}{\textbf{Sinkhorn Graph Propagation}\\
In collaboration with Hugo Lavenant, Bocconi University.\\[0.25em]
We study a \textbf{variational propagation problem on graphs} involving Sinkhorn divergences, using variational methods, gradient-flow formulations, and numerical algorithms.}

'''
pubs=pubs.replace('Gianluca Covini, Denis Antipov, Carola Doerr.', '\\textbf{Gianluca Covini}, Denis Antipov, Carola Doerr.')
software=software.replace('\\cvsubsection{Software}','\\cvsubsection{Research Software}').replace('a registered Julia package for sliced Wasserstein distances.\n  Author and maintainer.', '\\textbf{Author and maintainer} of a registered Julia package for \\emph{sliced Wasserstein distances}.')
talks=talks.replace('Conference Presentation','Dynamic Parameter Policies for Randomized Local Search')
talks=talks.replace('Seminar Talk','Variational Inference via Wasserstein Gradient Flows')
talks=talks.replace(' as part of a PhD interview process','')
talks=talks.replace("Presented master's thesis research on dynamic parameter policies for randomized local search on the LeadingOnes problem.","Presented master's thesis research on dynamic parameter policies for randomized local search on the \\emph{LeadingOnes} problem.")
experience=dates(experience).replace('Undergraduate Research Experience','Previous Research Experience')
experience=experience.replace('Informal Collaboration on Optimal Transport in Bayes\' Rule','Research Collaboration on Optimal Transport in Bayes\' Rule')
experience=experience.replace('\\item Worked collaboration on \\emph{Bayes\' Rule via Entropic Approximation of the Knothe--Rosenblatt Rearrangement}.\n          \\item Joint with Carlo Ciliberto (UCL).', '\\item Collaborated informally with Carlo Ciliberto (UCL) on \\emph{Bayes\' Rule via Entropic Approximation of the Knothe--Rosenblatt Rearrangement}.')
experience=experience.replace('Informal collaboration on \\emph{submodular functions for distributionally robust optimization}.','Surveyed \\textbf{submodular functions for distributionally robust optimization} in an informal research collaboration.')
experience=experience.replace('Worked on the study of statistical properties of stochastic optimization problems, in the context of causal statistics.','Studied \\textbf{statistical properties of stochastic optimization problems} arising in causal statistics.')
experience=experience.replace('Conducted research on dynamic algorithm configuration, developing optimal parameter policies for genetic algorithms.','Investigated \\textbf{dynamic algorithm configuration}, developing optimal parameter policies for genetic algorithms.')
experience=experience.replace('a player-tracking algorithm','a \\textbf{player-tracking algorithm}')
teaching=dates(teaching).replace('\\cvsubsection{Teaching Experience}','\\section{Teaching Experience}')
teaching=teaching.replace('Teaching assistant for Mathematical Analysis I and Algebraic and Topological Methods.', 'Teaching assistant for \\emph{Mathematical Analysis I} and \\emph{Algebraic and Topological Methods}.')
teaching=teaching.replace('Tutoring for Calculus in the Engineering Bachelor\'s program and Probability in the Artificial Intelligence and Mathematics Bachelor\'s programs.', 'Tutored \\emph{Calculus} for the Engineering bachelor\'s programme and \\emph{Probability} for the Artificial Intelligence and Mathematics bachelor\'s programmes.')
teaching=teaching.replace('theory and applications to real-world data in R','theory and applications to real-world data using \\textbf{R}')
schools=schools.replace('\\cvsubsection{Attended Schools and Workshops}','\\section{Advanced Schools and Workshops}').replace('{2026}\n  {Jul}', '{}\n  {Jul}')
awards=awards.replace('\\cvsubsection{Scholarships, Honors and Awards}','\\section{Scholarships, Honors and Awards}').replace('Selected funded participation','Funded participation in selected schools').replace(' in advanced schools and workshops, including', ' and workshops, including').replace('Mathematical Foundations of Machine Learning by CIRM','Mathematical Foundations of Machine Learning (CIRM)')
skills=r'''\section{Skills and Languages}

\cvitem{Programming}{\textbf{Python, Julia, R, MATLAB}.}
\cvitem{Scientific computing}{NumPy, pandas, PyTorch, OpenCV, Matplotlib; multiprocessing.}
\cvitem{Optimization}{Pyomo, Gurobi, CPLEX.}
\cvitem{Research tools}{Git, \LaTeX, Linux; basic experience with HPC and AWS.}
\cvitem{Other tools}{Excel, WordPress.}
\cvitem{Languages}{\textbf{Italian}: native; \textbf{English}: C1; \textbf{French}: B1.}

'''
additional=dates(additional).replace('managed area members and annual strategy planning using OKRs','led the IT team and coordinated annual planning using OKRs').replace('activities aimed at countering school dropout','activities supporting school engagement and dropout prevention')
# Keep recent roles first within additional experience.
a=additional.index('\\cventry{Jul 2022')
b=additional.index('\\cventry{May 2021')
c=additional.index('\\cventry{Oct 2020')
additional=additional[:b]+additional[a:c]+additional[b:a]+additional[c:]
profile=r'''\section{Research Profile}

My current research focuses on \textbf{entropic optimal transport}, with an emphasis on \emph{variational methods and gradient-flow formulations}. More broadly, I am interested in problems in statistics, optimization, and operations research that can be studied using tools from the calculus of variations and differential geometry.

'''
footer=r'''\vfill
\noindent{\scriptsize Last updated: \today}
\end{document}
'''
body='\\begin{document}\n\\color{cvtext}\n\\makecvtitle\n\n'+profile+projects+pubs+software+talks+'\n\\newpage\n'+education+'\n\\newpage\n\\section{Research Experience}\n'+experience.replace('\\cvsubsection{Previous Research Experience}','')+teaching+'\n\\newpage\n'+schools+awards+'\n\\newpage\n'+skills+certs+additional+footer
out=Path('files/CV/extended/academic_cv_test.tex')
out.write_text(preamble+body,encoding='utf-8')
print(out)
