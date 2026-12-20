# 2022–2026 擴充分類

[查詢資料](../data/coverage-2022-26.json) 以 2026-12-19 對帳的 15 批 3,189 個公開項目為分母。依[前期](../docs/yc-public-directory-reconciliation-2022-2024.md)與[後期核對](../docs/yc-public-directory-reconciliation-2025-2026.md)，保留舊 slug 作鍵，directory_slug 標出改名，排除只在歷史名單出現的 standard-gaussian。非完整入選名單。W27 的 34 家另計。

646 家沿用研究樣本，2,543 家依 [YC-OSS](https://yc-oss.github.io/api/companies/all.json) 的分類、標籤與簡介訊號自動推論，未逐頁複核。2026-12-20 以專案快照日期記錄。使用同版授權輸入可執行 `python tools/coverage_yc.py EXPORT.json` 重建。請勿提交原始匯出檔。新檢視沿用 v1 分類欄位，另含公司名稱、來源層及目錄別名。原始抽樣與趨勢報告維持獨立。

產業已判定 2,992，客群 2,398。B2B 類別或企業標籤支持企業客群假設，Consumer 支持消費者，衝突保留未知。Agent 角色僅以明示詞初篩，命中一律標邊界，未知 2,361。自動層不推論訓練供應。原樣本中 172 家有收費類型，474 家依據不足。

## P13 收費證據

[新增 2,543 筆](../sources/commercial/extension.json)。用已取得的 YC-OSS 簡介篩查交易、訂閱及按量訊號，16 家有明確自述，另 6 家參照供應商公開方案。僅按已觀察到的計費方式推論，未涵蓋所有方案。2,509 家資料不足、12 家無簡介，均保留 unknown。未逐一訪查所有官網。profile 是原始資料鍵，pages 的 YC 連結為識別用，未重新查頁。whip 因已篩查從 null 轉為 unknown，同步更新評測答案。抽樣報告維持原口徑。
