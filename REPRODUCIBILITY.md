# Reproduce

- Run `python3 -IB verification/check.py` and compare with `receipts/finite.txt`.
- Run `python3 -IB verification/check_row_runs.py` and compare with `receipts/row-runs.txt`.
- Enter `formalization/` and run `lean -DwarningAsError=true Supporting.lean`. Compare with `receipts/lean-axioms.txt`.
- Build `paper/main.tex` with BibTeX using `latexmk -pdf main.tex` in `paper/`. The supplied PDF was built with Tectonic using an existing offline TeX bundle.
- Open `figures/guide.html` in a browser. The GIF and guide use the geometry in `figures/diagram.py`.
- Verify the files with `shasum -a 256 -c SHA256SUMS.txt`.
