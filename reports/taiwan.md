# 台灣競品與替代方案

2026-12-20 選查預設榜與範例創辦人榜前十名及相鄰流程。[資料](../sources/taiwan/2026-12-20.json) 收錄台灣市場可比較的產品、模組和替代服務。功能及標價來自供應商頁面或通路介紹，未實測或詢價。direct 為主要功能重疊，adjacent 為相鄰流程，substitute 為替代方式。關聯皆為推論。未取價保留 null，未查得案例不能解讀為沒有競爭。價格不自動調整評分。

|來源|功能摘要|比較關係|新台幣與計價條件|候選題目|
|---|---|---|---|---|
|[滿房寶](https://room.fullinn.tw/pms/)|房間與訂單管理|adjacent|9900 民宿控房專家／年|房務交班清單|
|[TRAIWAN](https://pms.traiwan.com/price.php)|旅宿管理、訂房與通路整合|adjacent|7200 通路整合 1–4 房／年|房務交班清單|
|[戰國策 AI 客服](https://livechat.com.tw/pricing/)|對話路由及客服指派|direct|5000 經濟型 5 席／月繳|客服工單分流|
|[Kufu 酷服](https://kufu.io/pricing)|跨平台訊息收件匣|adjacent|20000 企業版／年，頁面優惠|客服工單分流|
|[好好台灣](https://www.haohaotw.com/employer/subscription)|外籍人才職缺與面試進度追蹤|adjacent|4800 標準型 10 職缺／月|招募面試排程整理、招募履歷欄位核對|
|[XtracT 360 電商](https://www.infolink.com.tw/ec-mob/)|多通路商品、訂單與庫存整合|adjacent|700 加購起價／月，含 900 筆訂單|電商退貨原因歸類、零售庫存預警、電商商品描述校對|
|[XtracT 360 會計](https://www.infolink.com.tw/accounting/)|銀行對帳、應收應付及會計傳票|adjacent|700 公司加購模組／月，未稅|對帳異常清單、應付帳款重複檢查、應收逾期提醒、財務月結清單|
|[Asbie](https://www.asbie1.com/zh-tw/pricing)|商機提醒及客戶紀錄|adjacent|245 專業版年繳折算／月|商機階段整理、業務會後追蹤草稿、銷售名單去重|
|[HR Daily](https://www.hrdaily.tw/price/)|出勤報表與選配薪資結算|adjacent|35 單模組／人月|薪資異動核對|
|[Jobdone](https://home.jobdone.cc/features/drawing-management.html)|施工圖版本發布及差異辨識|direct|未取價|營建圖說版本比對|
|[InstaTMS](https://experthub.asus.com/solution/detail/308)|依車型與交期派車，追蹤貨態|adjacent|未取價|貨運約車衝突檢查、物流配送例外清單、供應鏈交期追蹤|
|[阿摩](https://yamol.tw/pricing)|線上題庫及測驗模式|adjacent|140 VIP／30 天|課程錯題整理、學習教材出題|
|[Pensieve AI](https://pensieve.staruptech.com/pricing)|解析文獻及資料庫提問|adjacent|未取價|研究報告摘要、內部知識問答引用|
|[BiZPRO ERP](https://www.bizpro.com.tw/wms_erp_pos_tms-erp.html)|客戶報價條件、訂單與採購管理|adjacent|未取價|工廠訂單差異檢查、報價提案核對、採購詢價比對|
|[速可打](https://www.eztype.cc/%E9%A6%96%E9%A0%81)|人工聽打字幕並斷行|substitute|未取價|影音文字校對、語音逐字稿校訂|
|[104 職場力入職清單](https://blog.104.com.tw/employer-brand-21-1/)|依階段規劃新人報到事項|substitute|未取價|員工到職清單|

房務交班應先確認現有旅宿系統能否直接匯出備註，測量額外節省的換班時間。客服分派與圖說差異已有功能重疊，先以相同案例測漏件率，再評估是否值得另購。

## P14 擴大比較

新增 52 筆參考項目。taiwan_reference 為在地產品或流程，localized_reference 為可查繁中或台灣版介紹的國際工具。部分是手動替代、企業內部案例或其他地區工具，未確認在台銷售、採用、價格或完整功能相符。新增資料的價格欄為 null。100 題都可找到比較起點，不能視為 100 題都有台灣直接競品。

|來源|可參考功能|範圍|關係|題目|
|---|---|---|---|---|
|[Speak](https://www.speak.com/tw/one-coin)|AI 口說練習|taiwan_reference|adjacent|語言口說練習|
|[iClinic](https://www.iclinic.com.tw/)|診所 LINE 預約與來訊|taiwan_reference|adjacent|診所預約改期分流、診所行政來訊排程|
|[富邦行動產險](https://www.fubon.com/insurance/b2c/content/app/index.html)|查閱保單期間及保障內容|taiwan_reference|adjacent|保單續期提醒|
|[國泰人壽理賠服務](https://www.cathaylife.com.tw/cathaylife/services/claim)|理賠文件準備與案件進度|taiwan_reference|substitute|保險文件缺件預檢、保險理賠案件追蹤|
|[享效資訊](https://www.sslawinfo.tw/)|法律案件進度與合約管理|taiwan_reference|adjacent|合約條款差異摘要、法律案件時程|
|[朋程 QMS](https://www.ponchen.com/QMS.html)|製程及來料檢驗紀錄|taiwan_reference|adjacent|製造品檢紀錄|
|[去趣 chicTrip](https://play.google.com/store/apps/details?hl=zh-TW&id=com.hotaimotor.chicTrip)|旅遊行程規劃|taiwan_reference|adjacent|旅遊行程衝突檢查|
|[Bananas](https://www.bananas.com.tw/services/estate-agent)|仲介物件管理與租約提醒|taiwan_reference|adjacent|租賃到期追蹤、房仲物件摘要|
|[Jobdone 施工日誌](https://www.jobdone.cc/features/public-construction-diary)|工程進度計算與施工報表|taiwan_reference|adjacent|工地進度日報|
|[智神農](https://karwee.com.tw/products/zhishennong)|農務排程與紀錄|taiwan_reference|adjacent|農場作業日誌|
|[iCHEF](https://support.ichefpos.com/?page_id=19104)|外送訂單整合|taiwan_reference|adjacent|餐飲訂單彙總|
|[雲端 HIS](https://www.nhi.gov.tw/ch/dl-90653-4731e39f73ba48a3b5051ffb4d2d1d27-1.pdf#page=4)|健保費用申報流程|taiwan_reference|substitute|醫療請款退件整理|
|[MediStructured](https://smart-healthcare.com.tw/medistructured/)|病歷表單欄位與範本|taiwan_reference|adjacent|醫療紀錄缺欄檢查|
|[中華電信智慧建築](https://www.cht.com.tw/home/campaign/intelligent-building/service.html)|用電監控與營建碳盤查|taiwan_reference|adjacent|能源帳單趨勢、碳盤查憑證整理|
|[104 HR Max 教育訓練](https://ehr.104.com.tw/products/HRMax/lms/)|員工學習進度追蹤|taiwan_reference|adjacent|員工訓練進度|
|[聯準 ISMS](https://icsda.org.tw/isms-pims-consulting/)|控制項、稽核及文件管理|taiwan_reference|adjacent|法遵證據清冊、稽核抽樣工作底稿、資安問卷佐證整理|
|[文中費用管理](https://www.winton.com.tw/248-products/merp/merp-202109)|憑證辨識、費用傳票與申報|taiwan_reference|adjacent|稅務附件歸檔、費用報銷分類|
|[綠界金流](https://support.ecpay.com.tw/31408/)|定期交易失敗代碼查表|taiwan_reference|substitute|支付失敗彙整、訂閱帳單用量核對|
|[玉山貸款補件平台](https://www.esunbank.com/zh-tw/about/faq/content?q=online_account%2F072)|補件清單及進度查詢|taiwan_reference|substitute|貸款文件進度追蹤|
|[QSearch](https://www.qsearch.cc/zh-tw/solutions/community-management)|網紅篩選與品牌輿情|taiwan_reference|adjacent|網紅合作名單、品牌評論整理|
|[Tagtoo DXP](https://www.tagtoo.com/products/data-exchange-platform)|素材分類與廣告分析|taiwan_reference|adjacent|行銷廣告素材檢查|
|[南山業務員智能對練](https://www.ithome.com.tw/news/176100)|企業內部銷售情境模擬|taiwan_reference|substitute|銷售演練回饋|
|[Excel Power Query](https://support.microsoft.com/zh-tw/excel/import-data-from-data-sources-power-query)|匯入及整理 PDF 資料表|localized_reference|adjacent|試算表欄位標準化、PDF 表格轉錄|
|[叡揚 Vital Knowledge](https://www.gsscloud.com/tw/vital-knowledge/)|內部知識建檔與搜尋|taiwan_reference|adjacent|文件索引補標、企業搜尋結果去重、員工福利問答|
|[Azure DevOps](https://learn.microsoft.com/zh-tw/azure/devops/pipelines/test/requirements-traceability?view=azure-devops)|需求、測試結果與缺陷關聯|localized_reference|adjacent|軟體測試案例整理、產品錯誤回報分群、開發需求規格整理|
|[Azure 成本管理](https://learn.microsoft.com/zh-tw/azure/cost-management-billing/costs/cost-mgt-alerts-monitor-usage-spending)|用量與支出警示|localized_reference|adjacent|雲端費用歸戶|
|[Microsoft Purview](https://learn.microsoft.com/zh-tw/purview/governance-solutions-overview)|資料資產目錄|localized_reference|adjacent|資料庫欄位字典|
|[Visual Studio Copilot](https://learn.microsoft.com/zh-tw/visualstudio/ide/copilot-chat-context)|程式碼檢閱|localized_reference|adjacent|程式碼審查摘要|
|[Power Automate](https://learn.microsoft.com/zh-tw/power-automate/get-started-approvals)|工作流程核准|localized_reference|adjacent|代理操作前核准與收據、流程步驟盤點|
|[Azure API Management](https://learn.microsoft.com/zh-tw/azure/api-management/visual-studio-code-tutorial)|匯入並管理 API|localized_reference|adjacent|API 文件範例核對|
|[Microsoft Entra](https://learn.microsoft.com/zh-tw/entra/id-governance/review-your-access)|應用程式與群組存取權複核|localized_reference|adjacent|權限複核清單|
|[Azure Monitor](https://learn.microsoft.com/zh-tw/azure/azure-monitor/essentials/activity-log-schema)|事件活動記錄|localized_reference|adjacent|服務異常事件摘要|
|[Azure Data Factory](https://learn.microsoft.com/zh-tw/azure/data-factory/monitor-visually)|管線執行監視|localized_reference|adjacent|資料管線排程監測|
|[Outlook Copilot](https://support.microsoft.com/zh-tw/outlook/copilot-pages/draft-an-email-message-with-copilot-in-outlook)|電子郵件草稿|localized_reference|adjacent|電子郵件回覆待辦、業務外聯草稿|
|[威力導演](https://tw.cyberlink.com/stat/edms/pdr_training/cht/basic_03.html)|時間軸與音軌編輯|taiwan_reference|adjacent|音訊剪輯標記|
|[Copilot Studio](https://learn.microsoft.com/zh-tw/microsoft-copilot-studio/analytics-overview)|對話工作階段分析|localized_reference|adjacent|客服聊天機器人回放|
|[Power BI](https://learn.microsoft.com/zh-tw/power-bi/visuals/power-bi-visualization-anomaly-detection)|時間序列異常偵測|localized_reference|adjacent|資料報表異常標記|
|[Microsoft Planner](https://support.microsoft.com/zh-tw/planner/teams/advanced-capabilities-with-premium-plans-in-planner)|專案任務規劃|localized_reference|adjacent|專案延誤預警|
|[Microsoft Forms](https://support.microsoft.com/zh-tw/forms/format-your-survey-or-quiz-questions)|問卷欄位設定|localized_reference|adjacent|表單缺漏檢查|
|[Microsoft Teams 語音信箱](https://support.microsoft.com/zh-tw/teams/calls-devices/check-your-voicemail-in-microsoft-teams)|語音留言查閱|localized_reference|adjacent|電話留言歸檔|
|[PowerPoint](https://support.microsoft.com/zh-tw/powerpoint/insert-and-update-excel-data-in-powerpoint)|同步更新試算表資料|localized_reference|adjacent|簡報數字核對|
|[Teams 會議](https://support.microsoft.com/zh-tw/teams/education/quick-start/schedule-and-join-a-meeting)|會議排程與討論|localized_reference|adjacent|會議議程彙整|
|[Cloud Translation](https://docs.cloud.google.com/translate/docs/advanced/glossary?hl=zh-TW)|翻譯詞彙表|localized_reference|adjacent|翻譯術語一致性|
|[Publer](https://moge.ai/tw/product/publer)|跨平台社群排程|localized_reference|substitute|社群貼文排程|
|[Rankking](https://ranking.works/help/keyword-research/)|搜尋關鍵字規劃|taiwan_reference|adjacent|搜尋排名監測、內容行銷選題|
|[證交所公開資訊觀測站](https://academy.twse.com.tw/page/library/tips/6.html)|上市公司資訊檢索|taiwan_reference|substitute|投資研究來源核對|
|[SharePoint 文件庫](https://support.microsoft.com/zh-tw/sharepoint/documents-and-library/what-is-a-document-library)|共享文件與索引|localized_reference|adjacent|融資資料室索引|
|[FleetCare](https://bubbletown.tw/ai/services/litron-fleetcare)|車輛與設備維護排程|taiwan_reference|adjacent|車隊保養提醒、維修工單排程|
|[iTEC ERP](https://www.itecerp.com/%E8%B2%A1-%E8%B2%A1%E5%8B%99%E7%AE%A1%E7%90%86/%E8%B2%A1%E5%8B%99%E6%9C%83%E8%A8%88.html)|財務及現金流量報表|taiwan_reference|adjacent|現金流情境比較|
|[iPhone 照片](https://support.apple.com/zh-tw/guide/iphone/iph1978d9c23/27/ios/27)|辨識重複照片與影片|localized_reference|adjacent|圖片素材重複檢查|
|[Azure OpenAI 評分器](https://learn.microsoft.com/zh-tw/azure/foundry/concepts/evaluation-evaluators/azure-openai-graders)|模型輸出評估|localized_reference|adjacent|模型評測結果比對|
|[SharePoint 版本歷程](https://support.microsoft.com/zh-tw/sharepoint/documents-and-library/restore-a-previous-version-of-an-item-or-file-in-sharepoint)|以文件歷程保存提示詞版本|localized_reference|substitute|提示詞版本紀錄|
