# 2022–2026 擴充分類

[查詢資料](../data/coverage-2022-26.json) 以 2026-12-19 對帳的 15 批 3,189 個公開項目為分母。依[前期](../docs/yc-public-directory-reconciliation-2022-2024.md)與[後期核對](../docs/yc-public-directory-reconciliation-2025-2026.md)，保留舊 slug 作鍵，directory_slug 標出改名，排除只在歷史名單出現的 standard-gaussian。非完整入選名單。W27 的 34 家另計。

646 家沿用研究樣本，2,543 家依 [YC-OSS](https://yc-oss.github.io/api/companies/all.json) 的分類、標籤與簡介訊號自動推論，未逐頁複核。2026-12-20 以專案快照日期記錄。使用同版授權輸入可執行 `python tools/coverage_yc.py EXPORT.json` 重建。請勿提交原始匯出檔。新檢視沿用 v1 分類欄位，另含公司名稱、來源層及目錄別名。原始抽樣與趨勢報告維持獨立。

產業已判定 2,992，客群 2,398。B2B 類別或企業標籤支持企業客群假設，Consumer 支持消費者，衝突保留未知。Agent 角色僅以明示詞初篩，命中一律標邊界，未知 2,361。自動層不推論訓練供應或定價，null 為未研究。原樣本中 172 家有收費類型，474 家依據不足。
