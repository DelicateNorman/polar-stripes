# Biased domains in a film of finite thickness

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), proposers, 50% each including equal supervision and computing resources.

[19-page note](proof.pdf) · [Text and references](proof.md) · [Interval calculation](disks.py) · [Independent checks](spectra.py)

Is there a nonzero interval of mean polarizations around zero where the optimized stripe energy is a lower bound for **every** periodic pattern, uniformly in the wall cost? Section 3 gives the question, including the period convention. This is a new question motivated by work on domain arrays and recent theorems on other kernels. The supporting results are offered for review.

- §§4–7: decompose the exact two-face interaction and choose a wall cost for each screened kernel to match a common period. The sharp screened theorem of Reggiani gives the global comparison at balance. The one-dimensional result at general composition follows from an interval variational estimate.
- §8: bound any energy advantage by a multiple of the square of the bias times the balanced saving.
- §§9–13: test smooth graph displacements of the walls. The optimized stripe has positive second variation except for translation on each fixed periodic rectangle. This is not a uniform stability theorem for unrestricted sets.
- §§14–16: for minority fraction 17/50 an explicit disk array beats even the unrestricted-period stripe benchmark. This limits the possible interval; it does not rule out a smaller one.
- §§17–17a: checks, strict convexity in mean polarization and the limit of finitely many macroscopic stripe patches.

## Reproduction

Run from this directory with assertions enabled. Tested with Python 3.12.3.

~~~sh
python3 -m pip install python-flint==0.9.0 numpy==2.5.5 scipy==1.18.1
python3 -I disks.py
python3 -I spectra.py
~~~

The first script uses only python-flint. It evaluates inequalities (12) and (13) with directed Arb enclosures, including both signs of each frequency, and uses Parseval for the remainder. Energies below exclude the common zero mode. With 192 bits, 900 stripe terms and disk cutoff 135, expect 50,102 nonzero modes, a stripe lower bound above 0.0102885529, disk upper bound below 0.0102846123, and certified separation above 0.00000394. A coarser run also separates the bounds. The final two cases intentionally use a wrong multiplicity and a wrong wall term, respectively. Both should print a rejection; the last negative margin is intentional.

The second script uses NumPy and SciPy. It checks 256 wall matrices and their lowest modes by direct diagonalization, the tension by a differentiated Fourier series, the disk energy in an oblique one-disk cell and four integrals of chord lengths. The maximum discrepancy in the lowest eigenvalue was about 3.25e-15 in our run. The fine primitive-cell partial energy was about 0.010284508. These floating-point checks do not replace the interval proof or the analytic comparison with all parallel profiles. Neither script adjudicates the open problem.

The PDF was built with Pandoc and TeX Live:

~~~sh
pandoc proof.md -o proof.pdf -H layout.tex --pdf-engine=pdflatex -V geometry:margin=1.15in -V papersize:a4 -V fontsize=12pt -V colorlinks=true -V fontfamily=newtxtext
~~~

## Development record

[Selected development excerpts](development.jsonl) include public progress messages in Chinese, the English drafts in technical tool inputs and [16 sets of technical checks](trace.jsonl). Entries with start/end times give summaries and output excerpts, sometimes with command excerpts. Entries with a single timestamp are selected messages or portions of input. Times are UTC. Early trial scales and truncated estimates are exploratory; the proof and scripts specify the final parameters. This is a partial record. We checked nearby results on asymmetric composition, screened interactions, magnetic and ferroelectric stripes, and citation records. We did not find an earlier statement or resolution of this precise uniform two-face problem; the search is not exhaustive.

Prepared with OpenAI Codex (gpt-6.3-astra xhigh), Python, python-flint/Arb, NumPy, SciPy, Ruff, Pandoc, TeX Live, Poppler, ImageMagick and literature and repository tools. Text and data: CC BY 4.0. Code: Apache-2.0.
