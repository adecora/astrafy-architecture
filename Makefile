.PHONY: pdf
pdf:
	quarto render

.PHONY: preview
preview:
	quarto preview index.qmd

