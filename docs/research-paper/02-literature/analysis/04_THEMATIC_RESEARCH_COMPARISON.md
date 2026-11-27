> Literature analysis, 12 November 2026. Citations use 1-based local PDF pages. Literature results are author-reported and not independently reproduced. This is not the final Springer manuscript.

# Thematic research comparison

| Theme | Papers and primary page evidence | Convergence | Differences / boundary |
|---|---|---|---|
| Acoustic stutter events | 06 pp. 3-5;07 pp. 2-4;09 pp. 2-4;12 pp. 2-5;20 pp. 4-6;21 pp. 5-10 | Acoustic/temporal features and class imbalance matter | Binary, type, multi-label and proxy regression endpoints differ; not one accuracy leaderboard |
| Dataset/task diversity | 05 pp. 2-4;12 pp. 2,5;04 pp. 14-19;22 pp. 11-12 | Speaker/language/task generalization is unresolved | Cross-corpus testing differs from randomly split corpus mixtures |
| Pronunciation evidence | 02 pp. 3-5;01 pp. 3-6;23 pp. 2-3 | Users need specific understandable feedback | Formants, ASR text agreement and generic reported recognition are different constructs |
| Contextual practice | 08 pp. 2-3;18 pp. 3-6;13 pp. 3-6 | Scenarios and personalization are attractive design patterns | Expert impressions, surveys, examples and clinical outcomes have different strength |
| Multimodal reflection | 19 pp. 4-9;14 pp. 2-4;16 pp. 4-6;11 pp. 2-5 | Visual and audio cues can support reflective feedback | Actual expression inference versus fixed placeholder; classification versus factor exploration |
| Educational outcomes | 10 pp. 2,5-6;23p.3;02p.5 | Practice benefits are claimed | Tiny samples, adjusted outcomes, unspecified tests and graph-only values prevent unqualified efficacy claims |
| Clinical validity | 04 pp. 14-19;22 pp. 11-12;08p.3;17p.5 | Need independent references and real-world validation | A symptom proxy or engagement score is not diagnosis or validated therapy |
| Culture/language | 03 pp. 3-5;01 pp. 3-7;05 pp. 2-4;15 pp. 3-4 | Underrepresented contexts need more appropriate data | GNN culture classification, Malayalam ASR, Indian stutter data and Kannada encoding are not interchangeable |

## Apparent conflicts and their interpretation

1. **CNN versus recurrent models.** PAPER_07 (pp. 3-4) favors CNN with weighted MFCC in its setting; PAPER_06 (pp. 4-6) favors CNN-BiLSTM. Their data, targets, feature construction and splits differ. Neither establishes architecture dominance.
2. **Feature fusion and staging.** PAPER_09 (pp. 3-4) reports feature/corpus-dependent effects; PAPER_12 (p. 5) shows that gating improves selected metrics while others decrease. Additional modalities and stages require ablation.
3. **Pace and gaze.** SpeechMirror Table 1 does not find significance for some commonly valued factors in its contest corpus (PAPER_19, p. 4). The AI/VR study treats them as rubric outcomes (PAPER_10, pp. 4-5). Observational association and rubric definition answer different questions.
4. **Fluency and participation.** Detection systems often emphasize fewer events, while EaseTalk permits voluntary stuttering and emphasizes reduced avoidance (PAPER_08, pp. 1-3). Better participation need not mean zero stutters.
5. **Narrative and numbers.** Internal metric/reporting issues in PAPER_11 pp. 4-5, PAPER_14 p. 4, PAPER_17 p. 5 and PAPER_21 pp. 8-10 remain unresolved. This uncertainty must not be resolved by choosing the most favorable number.

## Trends bounded to this collection

Pretrained model reuse appears in papers 01, 11, 12 and 19. Engineered acoustic features remain important in papers 05-07, 09, 14 and 20-21. Scenario/API practice appears in 08, 13, 18 and 23. Several prototypes document interfaces more clearly than independent model tests or controlled benefits. Reviews 04/22 emphasize diversity, clinical targets, interpretability and deployment limits. A user-selected collection cannot establish field-wide publication trends or global novelty.
