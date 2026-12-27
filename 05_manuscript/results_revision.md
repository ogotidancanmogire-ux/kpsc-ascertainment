# Results revision, 27 December 2026

Four reclassifications applied to `master_table_v4.tsv`, each from a published
methods section read in full on 27 December 2026:

1. **ET_referral_sepsis** selection `ESBL_carbapenemase_selected` -> `unselected`.
   10.1128/aac.00534-22 states all 301 Enterobacteriaceae isolated from 1,416
   sepsis patients were sequenced, and names PRJNA787062. No conflict with the
   2026 companion paper.
2. **CHAMPS_Ethiopia** design `sepsis_cohort` -> `mortality_surveillance`.
   10.1016/S2666-5247(23)00290-2: post-mortem surveillance of deaths under five,
   minimally invasive tissue sampling. Not a cohort of living patients.
3. **unknown_carriage** design `carriage_survey` -> `one_health`, selection
   `ESBL_selected` -> `ESBL_and_4GC_selected`. 10.1186/s12866-026-05232-z:
   double screen, ESBL-positive then cefepime-resistant; human, animal,
   environmental and surface swabs.
4. **KE_XDR_ST147_case** merged into **KE_carbapenem_nonsusceptible**.
   10.1371/journal.pone.0246937 deposits to both PRJNA555206 and PRJNA636771.

Before any change, the published Result 9 reproduced exactly (0.603, 0.730,
9.538, 10.059, 88.889 per cent), so these figures are comparable.


## Result 9 revised: carbapenemase by selection stratum

| stratum | n | carb+ | % | 95% CI |
|---|---|---|---|---|
| ESBL_and_4GC_selected | 27 | 0 | 0.00 | 0.00-12.77 |
| ESBL_and_FQ_selected | 16 | 0 | 0.00 | 0.00-20.59 |
| colistin_selected | 1 | 0 | 0.00 | 0.00-97.50 |
| not_applicable | 6 | 0 | 0.00 | 0.00-45.93 |
| ESBL_selected | 384 | 3 | 0.78 | 0.16-2.27 |
| unselected | 1163 | 22 | 1.89 | 1.19-2.85 |
| MDR_selected | 975 | 93 | 9.54 | 7.77-11.56 |
| unclear | 44 | 5 | 11.36 | 3.79-24.56 |
| carbapenem_selected | 18 | 16 | 88.89 | 65.29-98.62 |
| ESBL_carbapenemase_selected | 1 | 1 | 100.00 | 2.50-100.00 |
| lineage_selected_ST147 | 1 | 1 | 100.00 | 2.50-100.00 |

Was: 147-fold (88.9% carbapenem_selected vs 0.6% unselected).

Now: **47-fold** against unselected (1.89%), or **114-fold** against ESBL_selected (0.78%), the lowest
non-zero stratum with n>=15.

Two strata now hold a single genome each (`lineage_selected_ST147`,
and the residue of `ESBL_carbapenemase_selected`). Both read 100% and neither
may enter a fold statement. Restrict any ratio to strata with n>=15.

The top stratum is 16/18 = 88.9%, 95% CI 65.3-98.6%. Of those 18 genomes only
one has a confirmed source publication; nine are KE_NairobiRiver_CRE, which has
none. Report the interval and that limitation together.


## Result 10 revised: design x selection

Cramer's V 0.661 -> **0.637** (chi2 10,683, df 150, 16x11 table).
The aliasing is unchanged. This result survives all four reclassifications.


## Result 11 revised: ESBL across unselected sepsis cohorts

CHAMPS_Ethiopia leaves (mortality surveillance); ET_referral_sepsis joins.
Still five cohorts, now all cohorts of living patients with clinically
suspected sepsis.


| cohort | n | ESBL+ | % | 95% CI |
|---|---|---|---|---|
| TZ_BSI | 118 | 57 | 48.3 | 39.0-57.7 |
| NeoOBS | 17 | 13 | 76.5 | 50.1-93.2 |
| KE_neonatal_invasive | 227 | 190 | 83.7 | 78.2-88.3 |
| ET_referral_sepsis | 168 | 141 | 83.9 | 77.5-89.1 |
| MBIRA | 192 | 177 | 92.2 | 87.4-95.6 |

Was: 5 cohorts, n=802, 48.3-92.7%, chi2=130.4, df=4, p=3.15e-27.
Now: **5 cohorts, n=722, 48.3-92.2%, chi2=95.8, df=4, p=7.68e-20**.

The finding survives and is cleaner: the design category is now genuinely
uniform. Note that the mortality cohort had the highest ESBL prevalence of the
original five (92.7%), consistent with sampling on death being sampling on
severity - worth one sentence, since it is evidence for the reclassification.


## Result 6: study counts

KE_XDR_ST147_case contributes no assemblies, so the assembly-based count stays
at **53**. The corpus-wide study-group count falls **65 -> 64**. Any sentence
giving 65 needs changing; the rarefaction and leave-one-study-out analyses,
which run on the 53, do not.


## Text to change

- Every instance of `147-fold` in README, Results and Discussion.
- Result 9 stratum table and the 0.6% unselected figure (now 1.89%).
- Result 11: cohort list, n, range, chi-square and p.
- Result 10: Cramer's V 0.661 -> 0.637.
- Any `65 study groups` -> 64.
- Discussion, 'Why better reporting is not sufficient': the claim that design
  and selection were 'held fixed' was wrong for CHAMPS. Replace with the
  stronger point - the published methods did disclose the difference, and a
  controlled vocabulary with one `sepsis_cohort` category collapsed two
  incompatible sampling frames into one.
