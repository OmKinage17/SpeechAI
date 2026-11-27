# Stage 4 manuscript package

Prepared 12 November 2026 after a final evidence audit across Stages 1-3.

## Open the manuscript

In VS Code, open `research-paper/04-final-paper/` and choose:

- [SpeechAI_Manuscript.docx](SpeechAI_Manuscript.docx): editable single-column Word manuscript, with tables, embedded figures and native Office math objects. Word pagination has not been visually verified.
- [SpeechAI_Manuscript_PREVIEW.pdf](SpeechAI_Manuscript_PREVIEW.pdf): 12-page single-column reading preview. This is not a compiled Springer-template PDF.
- [SpeechAI_Manuscript.html](SpeechAI_Manuscript.html): browser reading version; keep the PNG figures alongside it.
- [SpeechAI_Manuscript.md](SpeechAI_Manuscript.md): readable text with LaTeX display equations and relative figure links.
- [SpeechAI_Manuscript.tex](SpeechAI_Manuscript.tex): single-column authoring source using the official Springer Nature `sn-jnl` class. Do not add the `iicol` option.
- [references.bib](references.bib): original verified 23 entries plus two official foundational model records. Existing bibliography files were not changed. The LaTeX manuscript embeds its numbered bibliography for stable cross-references; this BibTeX is the controlled editing companion.

The paper contains Abstract, Keywords, Introduction, Literature Survey, Methodology, Results and Discussion, Conclusion, and References; three figures, five tables, ten equations, and 25 cited references. The 23 supplied papers all inform the literature section. No unverified extra survey paper has been promoted to a verified reference.

## Evidence and reproducibility

[00_FINAL_EVIDENCE_AUDIT.md](00_FINAL_EVIDENCE_AUDIT.md) records the final audit and scope. [CLAIM_EVIDENCE_LEDGER.csv](CLAIM_EVIDENCE_LEDGER.csv) connects 22 major claim groups to files, functions, artifacts and limits. [evidence_audit_results.json](evidence_audit_results.json), [scoring_validation_results.json](scoring_validation_results.json) and [isolated_assertion_results.txt](isolated_assertion_results.txt) contain reproduced findings. [FINAL_VALIDATION.json](FINAL_VALIDATION.json) records integrity, structure and citation checks.

Run `python research-paper/04-final-paper/reproduce_evidence_audit.py` from the repository to repeat syntax, isolated assertions, synthetic scoring and read-only history/metadata checks. This does not train a model or exercise the server/database. Historical training results are re-read, not reproduced. The script reads prior saved harness definitions but does not change those files.

[manuscript_blocks.json](manuscript_blocks.json) is the controlled content source for all reading/authoring versions. [render_manuscript.py](render_manuscript.py) renders them using existing Matplotlib/Pillow. Set changes in that JSON before rendering to avoid versions drifting. Figures are supplied as PNG, SVG and vector PDF. Figure 3 replots only the saved training-history values; no curve is a hypothetical benchmark.

## Springer authoring and remaining formatting limits

The official journal template was downloaded from [Springer Nature author resources](https://www.springernature.com/gp/authors/campaigns/latex-author-support). Its ZIP, class, numeric bibliography style and user manual are included unchanged; [template_provenance.json](template_provenance.json) records the exact URL and SHA-256. The class uses single-column layout without `iicol`. Journal-specific instructions still need to be selected and checked; a proceedings venue may require a different template. See [official template support](https://support.nature.com/en/support/solutions/articles/6000081241-templates-and-style-files-for-journal-article-preparation).

No TeX engine is installed in this environment, so LaTeX compilation is NOT VERIFIED. With a suitable local TeX installation, change into this directory and run `pdflatex SpeechAI_Manuscript.tex` twice. The bibliography is embedded, so BibTeX execution is not required for this version. Review and resolve compilation warnings before any submission. The PDF reading preview was rendered separately from identical structured content; it is not proof of class compilation.

## Author decisions and outstanding research

This is a complete author-review draft of an implementation and evidence-audit paper, not a submission-ready clinical or comparative ML study. It accurately reports 41 syntax parses, seven isolated existing assertions, five synthetic scoring fixtures, and historical proxy-target validation. It does not claim model test-set accuracy, clinical efficacy, improved communication ability, fairness, superiority or real-time end-to-end performance.

The author team must confirm names/order/affiliations, corresponding author, venue, funding/conflicts, ethics determination, dataset permissions/licenses and code/data availability. Author placeholders are explicit, not inferred from an old manuscript. A full empirical paper additionally needs direct-label speaker-disjoint tests, independent human outcomes, appropriate controls, complete integration checks and measured end-to-end performance. Proposed streaming, grammar/vocabulary and learned emotion components remain future work.

The old survey PDF was not available; only DOCX was supplied. No page-specific old-survey claim is used in the manuscript, so the pagination limitation does not block this draft. Stage 3 preserves its paragraph/table-based source audit.

Application code, the original survey, and prior analyses are preserved. All Stage 4 outputs are confined to this directory. Source preservation is verified against [preservation_snapshot.json](preservation_snapshot.json).
