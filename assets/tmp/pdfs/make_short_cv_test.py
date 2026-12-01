from pathlib import Path
p=Path('files/CV/short/shortCV.tex')
s=p.read_text(encoding='utf-8')
preamble=s[:s.index('\\begin{document}')]
preamble=preamble.replace(r'\geometry{left=1cm,right=1cm,top=0.5cm,bottom=0.35cm}',r'\geometry{left=1.3cm,right=1.3cm,top=1.15cm,bottom=1.25cm}')
preamble=preamble.replace(r'\setlength{\columnsep}{0.5cm}',r'\setlength{\columnsep}{0.7cm}')
preamble=preamble.replace(r'\colorlet{body}{IFGrey}',r'\colorlet{body}{IFMediumGrey}')
preamble=preamble.replace(r'\renewcommand{\cvsectionfont}{\LARGE\bfseries}',r'\renewcommand{\cvsectionfont}{\Large\bfseries}')
preamble=preamble.replace(r'\vspace{0.28em}',r'\vspace{0.35em}')
preamble=preamble.replace(r'\begin{document}', '')
preamble += r'''
% Keep hyperlinks discreet and maintain a quiet running footer.
\hypersetup{hidelinks}
\usepackage{fancyhdr}
\pagestyle{fancy}
\fancyhf{}
\renewcommand{\headrulewidth}{0pt}
\fancyfoot[L]{\scriptsize\color{body}Gianluca Covini \enspace | \enspace Short CV}
\fancyfoot[R]{\scriptsize\color{body}\thepage/2}
\setlength{\footskip}{0.6cm}

'''
body=r'''\begin{document}
\makecvheader

\noindent
I am a \textbf{second-year PhD student} at Bocconi University, advised by
\href{https://hugolav.github.io/}{Hugo Lavenant}. My current research focuses on
\textbf{entropic optimal transport}, using tools from the \emph{calculus of variations and gradient flows}.
My background is in mathematics, with broader interests in statistics and optimization.

\medskip
\begin{paracol}{2}

% PAGE 1: background, current activities, and teaching.
\cvsection{Education}

\compactevent{PhD in Statistics and Computer Science}{\href{https://www.unibocconi.it/en/programs/phd/phd-statistics-and-computer-science}{Bocconi University}}{Sep 2025 -- present}{Milan, Italy}
\begin{itemize}
  \item Expected completion: 2030.
  \item Selected coursework: Measure Theory and Optimal Transport; Probability and Stochastic Processes; Statistical Theory.
\end{itemize}

\compactdivider

\compactevent{MSc in Mathematics}{University of Pavia}{Sep 2022 -- Feb 2025}{Pavia, Italy}
\textit{110/110 cum laude}
\begin{itemize}
  \item Training in functional analysis, probability, stochastic processes, and machine learning.
  \item Audited courses in advanced functional analysis, evolution equations, and calculus of variations.
  \item \href{https://gianlucacovini.github.io/assets/files/Thesis/Master_Thesis___Gianluca_Covini_definitiva.pdf}{\textbf{Thesis:} Dynamic Parameter Policies for LeadingOnes on Enhanced State Spaces}, supervised by \href{https://doerr.perso.lip6.fr/index.html}{Carola Doerr} and \href{https://mate.unipv.it/gualandi/}{Stefano Gualandi}.
\end{itemize}

\compactdivider

\compactevent{Merit-Based Programme}{\href{https://www.collegioborromeo.it/}{Almo Collegio Borromeo}}{Sep 2022 -- Jul 2024}{Pavia, Italy}
\begin{itemize}
  \item Advanced courses in optimal transport and stochastic differential equations; reading groups in analysis and geometry.
  \item Co-organized a mathematics seminar series and a machine-learning course.
\end{itemize}

\compactdivider

\compactevent{BSc in Mathematics}{University of Pavia}{Oct 2019 -- Sep 2022}{Pavia, Italy}
\textit{110/110 cum laude}
\begin{itemize}
  \item \href{https://gianlucacovini.github.io/assets/files/Thesis/TesiSecondaVersione.pdf}{\textbf{Thesis:} Ewens Sampling Formula and its Applications to the Study of Population Biodiversity}, supervised by \href{https://matematica.unipv.it/elenco/emanuele-dolera/}{Emanuele Dolera}.
\end{itemize}

\switchcolumn

\cvsection{Research}

\cvsubsection{Current Project}
\textbf{Sinkhorn Graph Propagation}, with \href{https://hugolav.github.io/}{Hugo Lavenant}.
We study variational propagation problems on graphs involving \emph{Sinkhorn divergences}, using variational methods, gradient-flow formulations, and numerical algorithms.

\cvsubsection{Publication}
\textbf{G. Covini}, D. Antipov, C. Doerr.
\href{https://doi.org/10.1145/3729878.3746633}{\textit{Enhancing Parameter Control Policies with State Information}}.
FOGA 2025. \href{https://arxiv.org/abs/2507.08368}{arXiv:2507.08368}.

\cvsubsection{Research Software}
\textbf{\href{https://github.com/gianlucacovini/SlicedWasserstein.jl}{SlicedWasserstein.jl}}:
a registered Julia package for sliced Wasserstein distances and applications to clustering. \emph{Author and maintainer.}

\cvsubsection{Selected Talks}
\textbf{\href{https://gianlucacovini.github.io/assets/files/Talks/Presentation_ROADEF.pdf}{ROADEF 2025}} (Feb 2025): MSc thesis research on dynamic parameter policies for randomized local search.

\smallskip
\textbf{\href{https://gianlucacovini.github.io/assets/files/Talks/WIAS_PhD_presentation.pdf}{WIAS Berlin}} (Jan 2025, online): expository talk on Lambert et al., \emph{Variational Inference via Wasserstein Gradient Flows}.

\cvsection{Teaching}

\compactevent{Teaching Assistant}{Bocconi University}{A.Y. 2026--2027}{}
\href{https://didattica.unibocconi.it/ts/tsn_anteprima.php?IdPag=&anno=2027&cod_ins=30738}{Mathematical Analysis I} and
\href{https://didattica.unibocconi.it/ts/tsn_anteprima.php?IdPag=6625&anno=2027&cod_ins=30758&ordin=IR}{Algebraic and Topological Methods}.

\smallskip
\compactevent{Academic Tutor}{University of Pavia}{Oct 2021 -- Sep 2025}{}
Calculus for Engineering; Probability for Artificial Intelligence and Mathematics.

\smallskip
\compactevent{Lecturer}{Almo Collegio Borromeo}{Oct -- Dec 2023}{}
Designed and taught \href{https://gianlucacovini.github.io/teaching/\#at-collegio-borromeo}{\emph{Advanced Computational Statistics}}, combining statistical theory and applications in \textbf{R}.

\end{paracol}

\newpage
\begin{paracol}{2}

% PAGE 2: early research experience and complementary training.
\cvsection{Undergraduate Research}

\compactevent{Research Collaboration in Optimal Transport}{with \href{https://cciliber.github.io/}{Carlo Ciliberto} and Giulia Luise}{May -- Dec 2025}{Remote}
Explored entropic approximations of the \emph{Knothe--Rosenblatt rearrangement} for posterior sampling in Bayesian inference.

\compactdivider

\compactevent{Survey on Distributionally Robust Optimization}{Remote collaboration}{Oct -- Dec 2024}{}
Studied \textbf{submodular functions} in distributionally robust optimization with
\href{https://www.ucy.ac.cy/directory/en/profile/ageorg07}{Angelos Georghiou} and
\href{https://research.vu.nl/en/persons/rosario-paradiso/}{Rosario Paradiso}.
\href{https://gianlucacovini.github.io/assets/files/Reports/DRO_report.pdf}{\emph{Survey report}.}

\compactdivider

\compactevent{Statistics Summer Research Intern}{Statistical Laboratory, University of Cambridge}{Jul -- Aug 2024}{Cambridge, UK}
Studied statistical properties of \textbf{stochastic optimization problems} in causal statistics, supervised by
\href{https://www.statslab.cam.ac.uk/~qz280/}{Qingyuan Zhao} and
\href{https://tobias-freidling.onrender.com/}{Tobias Freidling}.
\href{https://gianlucacovini.github.io/assets/files/Reports/stat_opt_report.pdf}{\emph{Research report}.}

\compactdivider

\compactevent{Research Intern in Operations Research}{\href{https://www.lip6.fr/}{LIP6 -- Sorbonne Universit\'e/CNRS}}{Mar -- Sep 2024}{Paris, France}
Developed \textbf{parameter-control policies} in dynamic algorithm configuration, supervised by
\href{https://doerr.perso.lip6.fr/index.html}{Carola Doerr}.
This work led to my \href{https://unitesi.unipv.it/handle/20.500.14239/28559}{MSc thesis} and the FOGA 2025 paper.

\compactdivider

\compactevent{Machine Learning Researcher}{\href{https://sphaera.ai/}{Sphaera}}{Aug 2023 -- Mar 2024}{Hybrid}
Developed a \textbf{computer-vision player-tracking algorithm} for five-a-side football, supervised by Mirko Messori and Giuseppe Roberto Marseglia.
\href{https://gianlucacovini.github.io/assets/files/Reports/Relazione_Sphaera_compressed.pdf}{\emph{Research report}}; proprietary implementation.

\switchcolumn

\cvsection{Advanced Training}
\begin{itemize}
  \item \textbf{2026}: \href{https://indico.sns.it/event/137/}{Optimal Transport and Applications} (CRM De Giorgi); \href{https://bss2026.lakecomoschool.org/}{Causality and Graphical Models} (Bocconi--StatML); \href{https://sites.google.com/unitn.it/mfml-2026/home}{Mathematical Foundations of Machine Learning} (CIRM).
  \item \textbf{2025}: \href{https://www.festum-pi.eu/2025}{Analysis and Machine Learning} (Festum Pi); \href{https://malga.unige.it/news/17223}{Theoretical Foundations of Machine Learning} (MaLGa); \href{https://statml.io/our-events/spring-school/}{Computational Optimal Transport and Missing Values} (Bocconi--StatML).
  \item \textbf{2024}: \href{https://www.lnmb.nl/pages/newsannouncements/invitation_NCSP_2024.pdf}{Advanced Stochastic Optimization} (NTNU); \href{https://www.math.ku.dk/english/calendar/events/cssp_2/}{Copenhagen PhD School of Stochastic Programming}.
\end{itemize}

\cvsection{Awards and Funding}
\begin{itemize}
  \item \textbf{Full PhD Scholarship}, Bocconi (2025).
  \item \textbf{Funded research stay}, \href{https://www.corpus.cam.ac.uk/}{Corpus Christi College, Cambridge} (2024).
  \item \textbf{Erasmus+ Traineeship Grant}, Sorbonne Universit\'e/CNRS (2024).
  \item \textbf{Merit-Based Scholarship}, Associazione Alunni Almo Collegio Borromeo (2024).
  \item Funded participation in international schools and workshops (2024--2026).
\end{itemize}

\cvsection{Skills and Languages}
\textbf{Programming:} Python, Julia, R, MATLAB.\par
\smallskip
\textbf{Scientific computing:} NumPy, pandas, PyTorch, OpenCV, Matplotlib.\par
\smallskip
\textbf{Optimization and tools:} Pyomo, Gurobi, CPLEX; Git, \LaTeX, Linux.\par
\smallskip
\textbf{Languages:} Italian (native), English (C1), French (B1).

\cvsection{Other Activities}
\textbf{Scientific Committee Member}, \href{https://www.alumnitaramelli.it/}{Associazione Alumni Taramelli} (2026): project for secondary-school students.

\smallskip
\textbf{IT Consultant; Head of IT}, \href{https://jecopavia.it/}{JECO Pavia} (2021--2023): digitalization for SMEs and team leadership.

\smallskip
\textbf{Auditor and Data Analyst}, \href{https://jeitaly.org/}{JE Italy} (2022--2023): data analysis and audit support for junior enterprises.

\end{paracol}

\vfill
\noindent{\footnotesize
\href{https://gianlucacovini.github.io/cv/}{\textbf{Extended CV}} and
\href{https://gianlucacovini.github.io/materials/}{research materials} on my website.
\hfill Last updated: \today}

\end{document}
'''
Path('files/CV/short/shortCV_test.tex').write_text(preamble+body,encoding='utf-8')
print('Created shortCV_test.tex')
