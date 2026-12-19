# YC public-directory reconciliation: 2025–2026

Checked on 2026-12-19 (Taipei). This compares all company profile links shown by the live YC public directory for these eight batches against the repo's frozen 2026-12-14 catalogue plus the current verified supplements. It is not a count of privately funded or unpublished companies, nor a reproduction of company descriptions or launch posts.

The official directory progressively loads cards. Ordinary scrolling continued until “Showing X of X companies” and the distinct profile link count matched X. Each cohort's sorted slug set was compared against the indexed set; actual differences were isolated and checked against official profile pages. The comparison retains historical snapshot rows.

| Batch | Live directory fully shown | Indexed slug count | Reconciliation |
| --- | ---: | ---: | --- |
| [W25](https://www.ycombinator.com/companies?batch=Winter+2025) | 166/166 | 166 | Matched; includes verified supplement Bindwell. |
| [SP25](https://www.ycombinator.com/companies?batch=Spring+2025) | 143/143 | 143 | Matched. |
| [S25](https://www.ycombinator.com/companies?batch=Summer+2025) | 168/168 | 168 | All accounted for after one verified canonical redirect. |
| [F25](https://www.ycombinator.com/companies?batch=Fall+2025) | 146/146 | 146 | Matched. |
| [W26](https://www.ycombinator.com/companies?batch=Winter+2026) | 198/198 | 198 | All accounted for after two verified canonical redirects; includes verified supplement Protent. |
| [SP26](https://www.ycombinator.com/companies?batch=Spring+2026) | 191/191 | 192 | Every displayed slug is indexed; one historical indexed slug is not currently shown. |
| [S26](https://www.ycombinator.com/companies?batch=Summer+2026) | 226/226 | 226 | Matched. |
| [F26](https://www.ycombinator.com/companies?batch=Fall+2026) | 239/239 | 239 | Matched. |
| **Total** | **1,477/1,477** | **1,478** | **No additional company identified.** |

## Exact deviations

- S25: historical [edenhq](https://www.ycombinator.com/companies/edenhq) redirects to current [Jevonian](https://www.ycombinator.com/companies/jevonian), whose profile says Summer 2025. Do not add as a second company.
- W26: historical [agentmart](https://www.ycombinator.com/companies/agentmart) redirects to current [Veriad](https://www.ycombinator.com/companies/veriad), whose profile says Winter 2026.
- W26: historical [sparkles](https://www.ycombinator.com/companies/sparkles) redirects to current [Taskhorse](https://www.ycombinator.com/companies/taskhorse) in the live browser. The current Winter 2026 profile also preserves the prior Sparkles W26 launch. Do not add as a second company.
- SP26: historical `standard-gaussian` is the only index-only slug. No displayed slug is missing. The historical row remains untouched; the filter result does not establish why it is now absent.

No change to the frozen catalogue or the searchable supplement is proposed by this pass. Consider a separate canonical-name/alias layer if current URL display is required.
