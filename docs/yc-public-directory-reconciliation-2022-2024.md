# YC public-directory reconciliation: 2022–2024

This pass compares public YC directory evidence with the December 14 frozen catalog. It does not use private feeds or publish a copy of YC's directory. Directory counts, counts at admission/funding, and complete name-by-name reconciliation are three different claims.

| Batch | Frozen | Current public-directory evidence | Historical official batch count |
| --- | ---: | --- | --- |
| W22 | 397 | [60 of 397 shown](https://www.ycombinator.com/companies/?batch=Winter+2022); 60 displayed company labels matched | [414 funded](https://www.ycombinator.com/blog/meet-the-yc-winter-2022-batch) |
| S22 | 233 | [60 of 233 shown](https://www.ycombinator.com/companies/?batch=Summer+2022); 58 normalized label matches + 2 manually verified aliases | [240 funded](https://www.ycombinator.com/blog/meet-the-yc-summer-2022-batch) |
| W23 | 274 | Selected official directory cards were visible via public category search, but the batch page did not expose its full roster in the read-only view | [282 funded](https://www.ycombinator.com/blog/meet-the-yc-winter-2023-batch) |
| S23 | 219 | [60 of 219 shown](https://www.ycombinator.com/companies/?batch=Summer+2023); 60 displayed company labels matched | [229 funded](https://www.ycombinator.com/blog/meet-the-yc-summer-2023-batch) |
| W24 | 248 | Selected official directory cards were visible via public category search, but the batch page did not expose its full roster in the read-only view | [260 joined](https://www.ycombinator.com/blog/meet-the-yc-winter-2024-batch) |
| S24 | 247 | Selected official directory cards were visible via public category search, but the batch page did not expose its full roster in the read-only view | No comparable official total established |
| F24 | 94 | [60 of 94 shown](https://www.ycombinator.com/companies/?batch=Fall+2024); 60 displayed company labels matched | No comparable official total established |

Two S22 candidates were rebrands, not additions. The old official [Blockscope profile](https://www.ycombinator.com/companies/blockscope) redirects to [Substrate](https://www.ycombinator.com/companies/substrateco); [Superbar](https://www.ycombinator.com/companies/superbar) redirects to [Lumier](https://www.ycombinator.com/companies/lumier). Both canonical slugs already exist in `data/catalog/S22.json`. No catalog change was warranted on this evidence.

The exact batch-page sample is 240 company cards; 238 normalized label matches and two official canonical redirects. Displayed labels can be cached and evidence for an unchanged count is weaker than proof of an unchanged slug set. Four comparable public-directory counts match the frozen counts; the nominal unseen portions of those result sets are W22 337, S22 173, S23 159, and F24 34. None of the seven cohorts is marked complete. The historical count differentials W22 17, S22 7, W23 8, S23 10, and W24 12 are not established as missing public entries.


## Follow-up: full live public directory for 2023–2024

This supersedes the sample-only status above **for W23, S23, W24, S24, and F24**. The official public directory was rendered in a normal browser and scrolled until it displayed all records. For each batch the company-link count and unique company slug count both matched the on-page total. The sorted official canonical slug sets were checked against the frozen sets using FNV-1a 128 over newline-separated sorted slugs with no final newline. The values below are for the observed official slug set; every frozen set matched after the listed substitutions.

| Batch | Loaded / displayed total | Canonical changes (old official URL → current official profile) | Matching fingerprint |
| --- | ---: | --- | --- |
| [W23](https://www.ycombinator.com/companies/?batch=Winter+2023) | 274 / 274 | [Overlord](https://www.ycombinator.com/companies/overlord) → [Forfeit](https://www.ycombinator.com/companies/forfeit) | `abc2f33417ca99cfd8e7c72b436dd086` |
| [S23](https://www.ycombinator.com/companies/?batch=Summer+2023) | 219 / 219 | [Certainly Health](https://www.ycombinator.com/companies/certainly-health) → [Shoparoo AI](https://www.ycombinator.com/companies/shoparoo-ai); [Reworkd](https://www.ycombinator.com/companies/reworkd) → [Docket](https://www.ycombinator.com/companies/docket-2) | `47969242bc406e4738203f439b2c5296` |
| [W24](https://www.ycombinator.com/companies/?batch=Winter+2024) | 248 / 248 | [Whip](https://www.ycombinator.com/companies/whip) → [Tensorfuse](https://www.ycombinator.com/companies/tensorfuse) | `a2f6174a7e59a7f8ba451ae959fba23b` |
| [S24](https://www.ycombinator.com/companies/?batch=Summer+2024) | 247 / 247 | [Opslane](https://www.ycombinator.com/companies/opslane) → [Macbox](https://www.ycombinator.com/companies/macbox) | `885ee076453b3b6098b35c2bfe6efab9` |
| [F24](https://www.ycombinator.com/companies/?batch=Fall+2024) | 94 / 94 | None; direct set comparison also matched | `d491b8d2ae7d68c134efbdc3de760e49` |

Five cohorts and **1,082** public-directory identities were reconciled. These are five canonical URL changes, each individually verified via YC redirects and the current profile's batch. They are not additions or deletions of companies, and should not be implemented as independent rows that double-count both aliases. These results cover the visible official directory at check time, not stealth or unpublished companies or complete historical admission/funding cohorts. W22 and S22 remain sample-only in this document; their live follow-up was assigned separately. No main-branch catalog change was made by this verification.
