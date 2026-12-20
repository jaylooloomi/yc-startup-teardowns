# 商業模式與客群交叉分析 · 2026-12-20

每家公司一列。客群指推估的購買方，公開報價不代表成交、營收占比或獲利。橫向 mixed 是企業和個人都有方案，縱向 mixed 是多種收費方式。

本輪 663 筆待查收費中，177 筆可分類。另更新 Tesser，加上原有 Melso，共 179/680 筆可判定。184 筆原未知客群中有 105 筆新增推論。財務證據有限，不能外推全體 YC。

## 如何讀取證據

以 [YC-OSS](https://github.com/yc-oss/api) 的網址及分類標籤作線索，對照原摘要、公司首頁、可見方案及部分搜尋結果。只檢視公開文字，動態頁與議價合約可能漏列。613 筆有限頁面檢視、44 筆無法取得、6 筆缺站址、4 筆僅搜尋結果、2 筆產品身分有疑義。這些是查閱狀態，無法取得不代表沒有付費產品。

新增客群推論中 28 筆採用第三方標籤或公司介紹，其餘採官網定位或方案，均未查驗實際付款。例如開發工具有企業方案可判為商用，不能據此斷言企業占收入多數。公開月費含固定配額歸訂閱；另列超額用量、硬體加月費等歸混合。交易抽成與按 API 呼叫量收費分開。未知包含證據不足、只見免費額度或無法辨識收費週期。

## 收費方式 × 客群

|分類|business|consumer|government|mixed|unknown|合計|
|---|---:|---:|---:|---:|---:|---:|
|unknown|383|33|7|1|77|501|
|subscription|82|14|0|11|1|108|
|mixed|18|3|0|5|1|27|
|usage|23|0|0|2|0|25|
|transaction|8|0|0|0|0|8|
|sales|1|5|0|0|0|6|
|services|2|1|0|0|0|3|
|licensing|1|0|0|0|0|1|
|other|1|0|0|0|0|1|
|總計|519|56|7|19|79|680|

## 產業 × 客群

|分類|business|consumer|government|mixed|unknown|合計|
|---|---:|---:|---:|---:|---:|---:|
|software|151|3|0|5|22|181|
|horizontal|82|11|0|3|6|102|
|finance|83|7|0|3|5|98|
|manufacturing|63|2|0|0|7|72|
|healthcare|36|10|0|0|14|60|
|commerce|15|5|0|0|0|20|
|other|6|6|2|1|5|20|
|construction|16|1|0|0|0|17|
|logistics|15|0|1|0|0|16|
|media|3|4|0|7|2|16|
|aerospace|9|0|0|0|5|14|
|legal|12|0|1|0|0|13|
|real_estate|11|0|0|0|1|12|
|defense|0|0|3|0|8|11|
|hospitality|7|2|0|0|0|9|
|education|2|4|0|0|2|8|
|energy|5|1|0|0|0|6|
|unknown|1|0|0|0|2|3|
|agriculture|2|0|0|0|0|2|
|總計|519|56|7|19|79|680|

## 待查證項目

先核對有報價但付款方不明的公司，再補報價缺口。用公司方案、採購案例或合約確認，不能把免費使用者當成付費客戶。

- 收費可判定、客群未知 2 家
- 收費未知、客群可判定 424 家
- 收費未知、客群未知 77 家

## 下一步：驗證台灣小團隊的收費假設

在有報價的樣本中，訂閱占 108/179。這個比例受公開定價的選擇偏差影響。優先測試[工廠訂單差異檢查](opportunities.md)的兩種報價。月費參考 Brickanta 的席位模式，按量參考 Graphide 的計量方式。跨產業只借用計費單位，金額是測試假設。

提案，尚未執行。兩週內請 10 名不同工廠的採購決策者使用合成訂單，交替展示每廠每月 NT$1,500 與每張 NT$5，兩者在每月 300 張時持平。先問現行每月單量，再讓對方選方案或拒絕。至少 3 家同意具體試用日期且其中 2 家接受同一報價才進入試點。若發生金額或數量錯誤即暫停；不用真實訂單、不收款、不把意願當成交。


## 可核對的收費方式

本輪來源見[調查紀錄](../sources/commercial/2026-12-20.json)。W27 另查六家客群時，也更新了 Tesser 的收費方式。

|公司|批次|模式|客群|判斷依據|
|---|---|---|---|---|
|[21st](https://21st.dev/pricing)|W26|subscription|consumer|個人年繳方案|
|[absurd](https://absurd.com/pricing)|F25|subscription|business|個人月繳方案|
|[adialante](https://adialante.com/)|SP26|usage|business|診所按完成掃描件數|
|[afternoon-co](https://www.afternoon.co/pricing)|F24|subscription|business|按企業規模列月費|
|[agentmail](https://www.agentmail.to/pricing)|S25|subscription|business|開發者月費|
|[aleph-lab](https://alephlab.ai/onboarding/trial)|F25|subscription|consumer|家長試用後月費|
|[alex](https://www.alexcodes.app/pricing)|F24|mixed|mixed|個人與團隊月費，可加購點數|
|[alice-tech](https://alice.tech/pricing)|W25|subscription|consumer|按年繳|
|[amboras](https://www.amboras.com/pricing)|SP26|subscription|business|月費|
|[ample-computer](https://ample.computer/pricing)|F26|subscription|business|公司與團隊月費|
|[andi](https://AndiAI.com)|W22|subscription|mixed|個人及團隊方案，團隊月費|
|[answerthis](https://answerthis.io/our-pricing)|F25|subscription|mixed|公開月繳研究方案|
|[apoxy](https://apoxy.dev/pricing)|S23|mixed|business|月費加超額用量|
|[archil](https://archil.com/pricing)|F24|subscription|business|各方案月最低費|
|[archilabs](https://archilabs.ai/pricing)|F24|subscription|business|桌面版月費含點數|
|[armature](https://armature.tech/pricing)|SP26|mixed|business|月費加額外點數費|
|[arroyo](https://www.ycombinator.com/companies/arroyo)|W23|usage|business|公司介紹明載純用量|
|[astor](https://www.astor.app/)|S25|subscription|consumer|按月或年繳|
|[atlia](https://www.atlia.com)|S26|transaction|business|代管按比例抽成|
|[autarc](https://www.autarc.energy/global/pricing)|S24|mixed|business|月費加點數儲值|
|[avoice](https://www.avoice.co/pricing)|W26|subscription|business|先按月再按季收費|
|[blacksmith](https://www.blacksmith.sh/pricing)|W24|usage|business|按運算分鐘及儲存量|
|[blaze-2](https://blaze.money/pricing)|S24|subscription|mixed|企業月費或年費|
|[brickanta](https://www.brickanta.com/pricing)|F25|subscription|business|每人月費|
|[button-computer](https://buttoncomputer.com)|W26|mixed|consumer|個人裝置預購與進階月費|
|[byteport](https://byteport.com/pricing)|W26|subscription|business|傳輸方案月費|
|[canos](https://www.canos.ai)|F26|sales|consumer|飼主購買檢測套件|
|[capy](https://capy.ai/pricing)|F24|subscription|business|首週後月費|
|[cardboard](https://www.cardboard.ai/pricing)|W26|subscription|mixed|首月後按月續費|
|[carecycle](https://carecycle.ai/pricing)|W25|subscription|business|按有效保單計算月費|
|[caretta](https://www.caretta.so/pricing)|W26|subscription|business|按席月費|
|[cargo](https://www.getcargo.ai/pricing)|S23|usage|business|按用量|
|[carrot-labs](https://superpenguin.ai/pricing)|W26|subscription|business|團隊月費|
|[cartage](https://cartage.ai)|S24|subscription|business|依貨量訂定固定月費|
|[cashboard](https://cashboard.co/pricing)|S22|subscription|business|公司月費加席次月費|
|[cekura-ai](https://www.cekura.ai/pricing)|F24|usage|business|語音測試按分鐘|
|[channel3](https://channel3.ai/docs/pricing)|S25|usage|business|超過免費額度按點|
|[cheers](https://www.cheers.tech/plans)|S24|subscription|business|品牌按月收費|
|[clara-2](https://askclara.com/pricing)|SP26|subscription|consumer|個人醫療會員月費|
|[clearest-health](https://clearesthealth.com/pricing)|S23|transaction|business|按追回金額比例計費|
|[clearline](https://www.useclearline.com/pricing)|S22|other|business|按據點報價另有設定費，週期未明|
|[clodo](https://clodo.ai/demo)|S25|mixed|business|企業月繳或年繳，另有按量API|
|[codag](https://codag.ai/)|S26|usage|business|按點數|
|[coldreach](https://coldreach.ai/pricing)|W23|subscription|business|月費有合約期|
|[compresr](https://compresr.ai/machine)|W26|usage|business|每百萬詞元計費|
|[confetti](https://confetti.build/pricing)|F26|subscription|business|月費點數|
|[confident-ai](https://www.confident-ai.com/pricing)|W25|mixed|business|月費加超額評估費|
|[coval](https://www.coval.ai/pricing)|S24|subscription|business|模擬測試月費|
|[craze](https://www.craze.ai/pricing)|S22|subscription|unknown|創作月費附點數|
|[cubic](https://www.cubic.dev/)|SP25|subscription|business|按開發者年繳|
|[cuckoo-labs](https://www.cuckoo.so/pricing)|W25|subscription|business|按使用者月費|
|[cumulus-labs](https://cumuluslabs.io/pricing)|W26|usage|business|按GPU小時|
|[databuddy](https://www.databuddy.cc/pricing)|F26|mixed|business|月費加超額事件費|
|[devfast](https://whiteboard.build/)|W26|subscription|business|預告每人月費|
|[dexto](https://www.dexto.ai/pricing/)|W25|subscription|business|月繳|
|[diffusion-studio](https://diffusion.studio/pricing)|F24|subscription|mixed|剪輯方案含每月點數|
|[drafted](https://www.drafted.ai/pricing)|SP26|subscription|consumer|每月生成配額|
|[dreamscale-labs](https://www.dreamscalelabs.com/)|F26|usage|business|訓練按GPU小時|
|[elbic](https://elbic.com/pricing/)|SP26|usage|business|按生成音訊分鐘|
|[empirical-health](https://www.empirical.health/)|S23|services|consumer|消費者單次檢測費|
|[finta](https://www.finta.com/pricing)|W23|subscription|business|創辦人記帳方案月費|
|[flint-2](https://flintk12.com/pricing)|S23|subscription|business|依人數月繳或年繳|
|[floworks](https://www.floworks.ai/pricing)|W23|subscription|business|月費|
|[fluid](https://fluid.sh/pricing)|W27|usage|business|依GPU小時|
|[fuse-ai](https://fuseai.com/pricing)|W25|subscription|business|月費|
|[gbrain](https://gbrain.io/pricing)|SP26|subscription|mixed|團隊每月方案|
|[glade](https://www.gladekit.com/)|S23|subscription|mixed|個人遊戲開發者及團隊月費|
|[gojiberry-ai](https://gojiberry.ai/)|SP26|subscription|business|月繳或年繳|
|[grade](https://usegrade.com/pricing)|W26|transaction|business|按撥款抽成|
|[graphide](https://graphide.com/pricing)|F26|mixed|business|按運算分鐘或固定月費|
|[harnessrouter](https://harnessrouter.ai/pricing)|S23|subscription|business|月費級距|
|[helicone](https://www.helicone.ai/pricing)|W23|subscription|business|公司團隊月費|
|[hemut](https://hemut.com/pricing)|SP25|subscription|business|企業月費|
|[hevn-inc](https://gethevn.com/pricing)|SP26|subscription|business|企業月費|
|[hexclave](https://www.hexclave.com/pricing)|S24|subscription|business|新創月費方案|
|[honeydew](https://honeydew.ai/pricing/)|W23|subscription|business|平台月費|
|[humanlayer](https://www.humanlayer.com/)|F24|subscription|business|團隊版按席月費|
|[hyperbeam](https://hyperbeam.com)|W22|usage|business|超過免費分鐘按用量|
|[hyperprobe](https://www.hyperprobe.co/pricing)|S26|subscription|business|按服務月費|
|[infinite](https://infinite.net/pricing)|W25|transaction|business|交易比例費|
|[instabox](https://instabox.sh/)|SP26|mixed|business|月費加用量|
|[interfere](https://interfere.com/pricing)|S25|subscription|business|團隊月費|
|[jog](https://usejog.com/docs/pricing/)|W27|usage|business|按執行分鐘|
|[juno-chat](https://junocompanion.com/)|SP26|subscription|consumer|個人健康助理進階訂閱|
|[kernel](https://www.kernel.sh/pricing)|S25|mixed|business|月費另計用量|
|[korso](https://korsoai.com/pricing)|SP26|subscription|business|月費或年費|
|[krave-mart](https://www.kravemart.com)|S22|sales|consumer|雜貨購物車結帳|
|[langfuse](https://langfuse.com/pricing)|W23|mixed|business|團隊月費含配額，超量加收|
|[lemonslice](https://lemonslice.com/pricing)|W24|subscription|business|創作者月費|
|[letter-dev](https://letter.dev)|F26|subscription|business|團隊按人按年結算|
|[loops](https://loops.so/pricing)|W22|subscription|business|成長版月費|
|[lucebox](https://www.lucebox.com/)|W27|sales|business|工作站硬體訂購|
|[magma](https://magmahq.ai)|S26|licensing|business|資料授權分潤|
|[melso](../batches/W27/melso.md)|W27|subscription|business|既有拆解記錄|
|[memory-store](https://mem.store/)|SP26|subscription|business|按團隊人數月費|
|[misprint](https://www.misprint.com/subscription)|W25|subscription|consumer|會員按年繳|
|[modelence](https://modelence.com/pricing)|S25|mixed|business|月費加超量費|
|[moritz](https://www.moritzlegal.com/pricing)|W26|services|business|法律服務固定費|
|[nanocorp](https://www.nanocorp.so/pricing)|W24|subscription|business|創辦人月費|
|[nautilus](https://www.nautilus.co/pricing)|S25|subscription|business|按據點月費|
|[nessie](https://nessielabs.com/pricing)|F25|subscription|business|按年結算月費|
|[nodus-compute](https://www.nodus-compute.ai/pricing/)|F26|usage|business|運算按小時計價|
|[nomi](https://www.nomi.so/pricing)|SP25|subscription|business|席位按年繳|
|[novaflow](https://www.novaflow.ai/pricing)|S25|subscription|business|進階工作量月費|
|[numeral](https://www.numeral.com/pricing)|W23|services|business|按報稅件數另收設定費|
|[odin-robotics](https://odin-robotics.com)|F26|mixed|business|導入費加每台機器人月費|
|[offdeal](https://offdeal.io)|W24|transaction|business|成交後抽成|
|[oki](https://okihome.ai/)|W25|sales|consumer|家用設備單次售價|
|[oncactus](https://oncactus.com/pricing)|SP25|subscription|business|月費方案|
|[opencrawl](https://getopencrawl.com)|F26|subscription|business|團隊按月配額|
|[opusense-ai](https://www.opusense.com/pricing)|SP25|subscription|business|按使用者月費|
|[os3](https://os3robotics.com/)|S26|mixed|business|機器人單次購買或月租|
|[palette-2](https://palettelabs.com/)|S26|usage|mixed|個人按點，另提供組織方案|
|[pally](https://pally.com/pricing)|S25|subscription|consumer|邀請制月費或年費|
|[pango](https://pango.ai/resources/pango-pricing-explained)|S26|usage|business|按訂單量定價|
|[papaya](https://papaya.fyi/pricing)|F26|subscription|business|企業月費|
|[pinnacle](https://pinnacle.sh/pricing)|S24|usage|business|按訊息|
|[pocket](https://heypocket.com/pages/now)|W26|mixed|consumer|個人硬體購買與進階月費|
|[polymet](https://polymet.ai/for/startups)|S24|subscription|business|新創方案月費|
|[prized](https://prized.dev/pricing)|S26|usage|mixed|開發機按時數計費|
|[protoflow-ai](https://www.protoflow.ai/pricing)|W27|mixed|business|訂閱或單買點數|
|[quivly-ai](https://www.quivly.ai/pricing)|F26|subscription|business|代理團隊按月收費|
|[ravion](https://www.ravion.com/pricing)|W22|subscription|business|按模組月費|
|[reason](https://reason.bot/pricing)|F26|subscription|business|月費配點數|
|[relace](https://relace.ai/pricing)|W23|usage|business|按模型詞元|
|[render](https://tryrender.ai/pricing)|W27|subscription|business|月繳或年繳|
|[replicas](https://replicas.dev/pricing)|SP26|mixed|business|團隊月費加超額運算分鐘|
|[reticular](https://reticular.com/pricing)|F24|sales|consumer|檢測套件一次結帳，可分期|
|[reviving-mind](https://www.revivingmind.com/terms-of-service)|W22|subscription|consumer|個人團體課月費|
|[riveter](https://www.riveterhq.com/pricing)|F24|usage|business|團隊按動作購買點數|
|[ronanrx-inc](https://ronanrx.com/)|S26|subscription|consumer|處方方案每月列價|
|[ryse](https://www.rysemarket.com/pricing)|W24|transaction|business|按預支款收費|
|[rystic](https://www.rystic.ai/pricing)|F26|subscription|business|按席月費|
|[salvy](https://salvy.com.br/)|W24|subscription|business|電信月費|
|[screenpipe](https://screenpipe.com/onboarding)|S26|subscription|business|個人與企業月費|
|[sentrial](https://www.sentrial.com/)|W26|subscription|business|開發者月費|
|[sherpa](https://www.withsherpa.ai/pricing)|SP26|subscription|business|月繳或年繳|
|[shor](https://shorpay.com)|S25|transaction|business|外匯換匯價差比例|
|[silkchart](https://www.silkchart.com/pricing)|S22|subscription|business|按年結算|
|[sim](https://www.sim.ai/pricing)|SP25|subscription|business|每人月費按年結算|
|[skillsync](https://skillsync.com/pricing)|W26|transaction|business|技能售出抽成|
|[smarthelio](https://smarthelio.com/pricing/)|W22|usage|business|依偵測量|
|[smooth](https://www.smooth.sh/pricing)|F24|mixed|business|月費搭配瀏覽步數價格|
|[sotto](https://sottoring.com)|S25|subscription|consumer|硬體進階功能月費|
|[sourcebot](https://www.sourcebot.dev/pricing)|F25|subscription|business|按使用者月費|
|[spinach-ai](https://www.spinach.ai/pricing)|W22|subscription|business|按人月費|
|[spine-ai](https://www.getspine.ai/pricing)|S23|subscription|business|入門版年繳或月繳|
|[spott](https://spott.io/pricing)|W25|subscription|business|每人月費按年繳|
|[starsling](https://starsling.dev/pricing)|SP25|usage|business|按運算分鐘|
|[stasis](https://www.wearstasis.com/terms)|F26|mixed|consumer|眼鏡購買加選購月費|
|[stilta](https://stilta.com)|W26|subscription|business|固定年費|
|[subtrace](https://subtrace.dev/pricing)|W25|subscription|business|企業可按年訂閱|
|[sunset](https://www.hellosunset.com/pricing)|F24|mixed|mixed|家庭按遺產收費，專業版另有月費|
|[superlog](https://superlog.sh/pricing)|SP26|mixed|mixed|單人及團隊月費另加超額發現費|
|[sweep](https://sweep.dev/pricing)|S23|mixed|unknown|月費搭配額外點數|
|[sync-2](https://sync.so/pricing)|W24|mixed|mixed|按使用量搭配選購訂閱|
|[taanai](https://taan.ai/)|F26|subscription|business|團隊音樂月費|
|[tesser](https://tesser.sh/pricing)|W27|mixed|mixed|月費附額度，另按虛擬機秒數計費|
|[texel-ai](https://texel.ai)|W23|usage|business|按用量|
|[trainy](https://www.trainy.ai/pricing)|S23|mixed|business|按席月費，另有平台加節點費|
|[trellistech](https://www.trellistech.com/pricing)|SP26|subscription|business|按房源分級月費|
|[trepo](https://hellotrepo.com/)|F26|subscription|consumer|會員按月續訂|
|[trylatent](https://runlatent.ai/pricing)|F26|subscription|business|按月提供評分配額|
|[twenty](https://twenty.com/pricing)|S23|subscription|business|按人月費|
|[typewise](https://www.typewise.app/pricing)|S22|subscription|business|月費或年費|
|[unbound](https://www.getunbound.ai/pricing)|S24|subscription|business|按席月費|
|[userlens](https://userlens.io/pricing)|SP26|subscription|business|入門月費|
|[verbiflow](https://verbiflow.com/pricing)|W25|subscription|business|按月點數配額|
|[vexo](https://www.vexoai.com/)|F26|sales|consumer|手環單件預購價|
|[vortexify](https://www.vortexify.ai/pricing)|F24|subscription|business|工作區月費|
|[voyager](https://voyager.so/pricing)|F26|subscription|mixed|月費|
|[voygr](https://voygr.tech)|W26|usage|business|按成功結果|
|[wakeshift](https://wakeshift.ai/pricing)|SP26|mixed|business|基本月費加送達量費|
|[weave-3](https://weaveos.com/pricing)|W25|subscription|business|個人開發者月費|
|[wideframe](https://try.wideframe.com/pricing/)|W26|subscription|business|試用後月費|
|[willow](https://willowvoice.com/pricing)|SP25|subscription|mixed|按人月費|
|[wondering](https://wondering.app/compare/brilliant)|S26|subscription|consumer|學習者月繳或年繳|
|[woz](https://www.wozcode.com/)|W25|subscription|mixed|個人與團隊按週訂閱|
|[youart](https://youart.ai/pricing)|SP26|subscription|mixed|業餘創作者年繳|

## 尚缺證據的優先核對清單

完整缺口可用 `python tools/research.py query --revenue-model unknown` 查詢。此處優先列出買方不明或網站無法核對者。

|公司|批次|客群|模式|核對線索|
|---|---|---|---|---|
|[craze](https://www.ycombinator.com/companies/craze)|S22|unknown|subscription|limited_review|
|[sweep](https://www.ycombinator.com/companies/sweep)|S23|unknown|mixed|search_only|
|[actipulse-neuroscience](https://www.ycombinator.com/companies/actipulse-neuroscience)|W22|unknown|unknown|limited_review|
|[agentin-ai](https://www.ycombinator.com/companies/agentin-ai)|W25|unknown|unknown|limited_review|
|[agentweb](https://www.ycombinator.com/companies/agentweb)|W27|business|unknown|prior|
|[aice](https://www.ycombinator.com/companies/aice)|SP26|unknown|unknown|limited_review|
|[alma](https://www.ycombinator.com/companies/alma)|S22|consumer|unknown|unavailable|
|[alt-x](https://www.ycombinator.com/companies/alt-x)|W26|unknown|unknown|limited_review|
|[altair-health](https://www.ycombinator.com/companies/altair-health)|F26|unknown|unknown|limited_review|
|[ambral](https://www.ycombinator.com/companies/ambral)|S25|business|unknown|identity_conflict|
|[arc-prize-foundation](https://www.ycombinator.com/companies/arc-prize-foundation)|W26|unknown|unknown|limited_review|
|[archon](https://www.ycombinator.com/companies/archon)|W25|business|unknown|unavailable|
|[ares-industries](https://www.ycombinator.com/companies/ares-industries)|S24|unknown|unknown|limited_review|
|[argovox](https://www.ycombinator.com/companies/argovox)|S22|business|unknown|unavailable|
|[arlo-industries](https://www.ycombinator.com/companies/arlo-industries)|SP26|unknown|unknown|limited_review|
|[asterline](https://www.ycombinator.com/companies/asterline)|W27|unknown|unknown|limited_review|
|[atla](https://www.ycombinator.com/companies/atla)|S23|business|unknown|unavailable|
|[atlas-discovery](https://www.ycombinator.com/companies/atlas-discovery)|S26|unknown|unknown|limited_review|
|[augment-inc](https://www.ycombinator.com/companies/augment-inc)|S24|unknown|unknown|limited_review|
|[automorphic](https://www.ycombinator.com/companies/automorphic)|S23|unknown|unknown|limited_review|
|[baseline-ai](https://www.ycombinator.com/companies/baseline-ai)|S24|business|unknown|unavailable|
|[baserun](https://www.ycombinator.com/companies/baserun)|S23|business|unknown|unavailable|
|[before-health](https://www.ycombinator.com/companies/before-health)|W27|unknown|unknown|limited_review|
|[brown-foods](https://www.ycombinator.com/companies/brown-foods)|W22|unknown|unknown|limited_review|
|[calmea](https://www.ycombinator.com/companies/calmea)|W27|business|unknown|prior|
|[candor](https://www.ycombinator.com/companies/candor)|W25|business|unknown|unavailable|
|[cardinal](https://www.ycombinator.com/companies/cardinal)|W23|business|unknown|unavailable|
|[celest](https://www.ycombinator.com/companies/celest)|W24|business|unknown|no_site|
|[codeparrot-ai](https://www.ycombinator.com/companies/codeparrot-ai)|W23|unknown|unknown|unavailable|
|[codestory](https://www.ycombinator.com/companies/codestory)|S23|unknown|unknown|limited_review|
|[colony](https://www.ycombinator.com/companies/colony)|W27|unknown|unknown|limited_review|
|[complif](https://www.ycombinator.com/companies/complif)|W22|business|unknown|unavailable|
|[compyle](https://www.ycombinator.com/companies/compyle)|F25|unknown|unknown|identity_conflict|
|[costream](https://www.ycombinator.com/companies/costream)|S25|unknown|unknown|limited_review|
|[daivin](https://www.ycombinator.com/companies/daivin)|W26|unknown|unknown|limited_review|
|[diffuse-bio](https://www.ycombinator.com/companies/diffuse-bio)|W23|unknown|unknown|limited_review|
|[ditto-biosciences](https://www.ycombinator.com/companies/ditto-biosciences)|W26|unknown|unknown|limited_review|
|[downlink](https://www.ycombinator.com/companies/downlink)|W24|unknown|unknown|unavailable|
|[draft-the-record](https://www.ycombinator.com/companies/draft-the-record)|S24|business|unknown|unavailable|
|[elessar](https://www.ycombinator.com/companies/elessar)|S22|unknown|unknown|unavailable|
|[engage-bio](https://www.ycombinator.com/companies/engage-bio)|W22|unknown|unknown|unavailable|
|[engines](https://www.ycombinator.com/companies/engines)|W24|unknown|unknown|limited_review|
|[entvin](https://www.ycombinator.com/companies/entvin)|S22|business|unknown|unavailable|
|[eris-biotech](https://www.ycombinator.com/companies/eris-biotech)|W24|unknown|unknown|limited_review|
|[ethos-space-resources](https://www.ycombinator.com/companies/ethos-space-resources)|S26|unknown|unknown|limited_review|
|[exonic](https://www.ycombinator.com/companies/exonic)|F25|unknown|unknown|limited_review|
|[fastgen](https://www.ycombinator.com/companies/fastgen)|W23|business|unknown|unavailable|
|[fluid-markets](https://www.ycombinator.com/companies/fluid-markets)|W23|unknown|unknown|unavailable|
|[fragment](https://www.ycombinator.com/companies/fragment)|S23|business|unknown|unavailable|
|[freebuff](https://www.ycombinator.com/companies/freebuff)|F24|unknown|unknown|limited_review|
|[freestyle-ai](https://www.ycombinator.com/companies/freestyle-ai)|F24|unknown|unknown|limited_review|
|[fuell](https://www.ycombinator.com/companies/fuell)|W22|business|unknown|unavailable|
|[gait](https://www.ycombinator.com/companies/gait)|F24|business|unknown|unavailable|
|[godpack](https://www.ycombinator.com/companies/godpack)|W27|consumer|unknown|prior|
|[greypoint-industries](https://www.ycombinator.com/companies/greypoint-industries)|S26|unknown|unknown|limited_review|
|[guide-labs](https://www.ycombinator.com/companies/guide-labs)|W24|unknown|unknown|limited_review|
|[habu](https://www.ycombinator.com/companies/habu)|F26|unknown|unknown|limited_review|
|[halmos-labs](https://www.ycombinator.com/companies/halmos-labs)|F26|unknown|unknown|limited_review|
|[hiro-industries](https://www.ycombinator.com/companies/hiro-industries)|W27|unknown|unknown|limited_review|
|[hop-aero](https://www.ycombinator.com/companies/hop-aero)|S26|unknown|unknown|limited_review|
|[impact-drones](https://www.ycombinator.com/companies/impact-drones)|S26|unknown|unknown|limited_review|
|[infinilearn](https://www.ycombinator.com/companies/infinilearn)|W27|unknown|unknown|limited_review|
|[kairox-systems](https://www.ycombinator.com/companies/kairox-systems)|F26|unknown|unknown|limited_review|
|[kemnet](https://www.ycombinator.com/companies/kemnet)|S22|business|unknown|unavailable|
|[kyten-technologies](https://www.ycombinator.com/companies/kyten-technologies)|W26|business|unknown|unavailable|
|[lakonia](https://www.ycombinator.com/companies/lakonia)|F25|government|unknown|no_site|
|[luminary](https://www.ycombinator.com/companies/luminary)|W27|business|unknown|prior|
|[lumona](https://www.ycombinator.com/companies/lumona)|W24|consumer|unknown|unavailable|
|[makeasite](https://www.ycombinator.com/companies/makeasite)|S22|consumer|unknown|unavailable|
|[manatee](https://www.ycombinator.com/companies/manatee)|S22|business|unknown|unavailable|
|[memoir](https://www.ycombinator.com/companies/memoir)|SP26|unknown|unknown|limited_review|
|[milliray](https://www.ycombinator.com/companies/milliray)|W26|unknown|unknown|limited_review|
|[minicor](https://www.ycombinator.com/companies/minicor)|SP26|unknown|unknown|limited_review|
|[miso-labs](https://www.ycombinator.com/companies/miso-labs)|SP26|unknown|unknown|limited_review|
|[mogara](https://www.ycombinator.com/companies/mogara)|W23|business|unknown|unavailable|
|[national-finance-olympiad](https://www.ycombinator.com/companies/national-finance-olympiad)|W22|unknown|unknown|limited_review|
|[nuanced](https://www.ycombinator.com/companies/nuanced)|W24|unknown|unknown|limited_review|
|[nuum-robotics](https://www.ycombinator.com/companies/nuum-robotics)|W27|business|unknown|prior|
|[omanta](https://www.ycombinator.com/companies/omanta)|S26|unknown|unknown|limited_review|
|[operon](https://www.ycombinator.com/companies/operon)|W27|business|unknown|prior|
|[origami-robotics](https://www.ycombinator.com/companies/origami-robotics)|W26|unknown|unknown|limited_review|
|[origami-therapeutics-inc](https://www.ycombinator.com/companies/origami-therapeutics-inc)|W22|unknown|unknown|unavailable|
|[pancake](https://www.ycombinator.com/companies/pancake)|W27|business|unknown|prior|
|[parasma](https://www.ycombinator.com/companies/parasma)|S26|unknown|unknown|limited_review|
|[ping](https://www.ycombinator.com/companies/ping)|S22|consumer|unknown|unavailable|
|[plek-ai](https://www.ycombinator.com/companies/plek-ai)|F26|business|unknown|unavailable|
|[ploomber](https://www.ycombinator.com/companies/ploomber)|W22|unknown|unknown|unavailable|
|[plyxl](https://www.ycombinator.com/companies/plyxl)|W27|business|unknown|prior|
|[ponyrun](https://www.ycombinator.com/companies/ponyrun)|W22|business|unknown|unavailable|
|[proception-inc](https://www.ycombinator.com/companies/proception-inc)|W25|unknown|unknown|limited_review|
|[realroots](https://www.ycombinator.com/companies/realroots)|S25|consumer|unknown|unavailable|
|[relari](https://www.ycombinator.com/companies/relari)|W24|unknown|unknown|limited_review|
|[remade](https://www.ycombinator.com/companies/remade)|S24|consumer|unknown|unavailable|
|[remix-3](https://www.ycombinator.com/companies/remix-3)|W26|unknown|unknown|limited_review|
|[riften](https://www.ycombinator.com/companies/riften)|S26|unknown|unknown|limited_review|
|[rook-space](https://www.ycombinator.com/companies/rook-space)|W27|business|unknown|no_site|
|[rovr](https://www.ycombinator.com/companies/rovr)|F25|business|unknown|unavailable|
|[rubber-ducky-labs](https://www.ycombinator.com/companies/rubber-ducky-labs)|W23|business|unknown|unavailable|
|[runtime-si](https://www.ycombinator.com/companies/runtime-si)|F26|unknown|unknown|limited_review|
|[sage-ai](https://www.ycombinator.com/companies/sage-ai)|W23|business|unknown|unavailable|
|[sava-trust-company](https://www.ycombinator.com/companies/sava-trust-company)|F25|business|unknown|unavailable|
|[scalar-field](https://www.ycombinator.com/companies/scalar-field)|SP25|unknown|unknown|limited_review|
|[sensorsurf](https://www.ycombinator.com/companies/sensorsurf)|W23|unknown|unknown|no_site|
|[serra](https://www.ycombinator.com/companies/serra)|S23|business|unknown|unavailable|
|[signatur-biosciences](https://www.ycombinator.com/companies/signatur-biosciences)|S22|unknown|unknown|limited_review|
|[silurian](https://www.ycombinator.com/companies/silurian)|S24|unknown|unknown|limited_review|
|[sisyphus-labs](https://www.ycombinator.com/companies/sisyphus-labs)|W27|unknown|unknown|limited_review|
|[spadeworks](https://www.ycombinator.com/companies/spadeworks)|W22|business|unknown|unavailable|
|[sparkles](https://www.ycombinator.com/companies/sparkles)|W26|business|unknown|no_site|
|[spita-labs](https://www.ycombinator.com/companies/spita-labs)|W27|unknown|unknown|unavailable|
|[standard-signal](https://www.ycombinator.com/companies/standard-signal)|SP26|unknown|unknown|limited_review|
|[struct](https://www.ycombinator.com/companies/struct)|W23|business|unknown|unavailable|
|[surtr-defense-systems](https://www.ycombinator.com/companies/surtr-defense-systems)|SP26|unknown|unknown|limited_review|
|[tableflow](https://www.ycombinator.com/companies/tableflow)|W23|unknown|unknown|limited_review|
|[tarebio](https://www.ycombinator.com/companies/tarebio)|S26|unknown|unknown|limited_review|
|[terraferma](https://www.ycombinator.com/companies/terraferma)|S22|unknown|unknown|limited_review|
|[thomas](https://www.ycombinator.com/companies/thomas)|SP26|unknown|unknown|limited_review|
|[unhaze](https://www.ycombinator.com/companies/unhaze)|S23|business|unknown|unavailable|
|[uxduck](https://www.ycombinator.com/companies/uxduck)|F26|unknown|unknown|limited_review|
|[vera-health](https://www.ycombinator.com/companies/vera-health)|S24|unknown|unknown|limited_review|
|[vernius-systems-inc](https://www.ycombinator.com/companies/vernius-systems-inc)|S26|unknown|unknown|limited_review|
|[vespin](https://www.ycombinator.com/companies/vespin)|SP26|unknown|unknown|limited_review|
|[vibe-robotics](https://www.ycombinator.com/companies/vibe-robotics)|W27|business|unknown|prior|
|[watto-ai](https://www.ycombinator.com/companies/watto-ai)|S23|unknown|unknown|unavailable|
|[winter](https://www.ycombinator.com/companies/winter)|W22|business|unknown|no_site|
|[wondertx](https://www.ycombinator.com/companies/wondertx)|S26|unknown|unknown|limited_review|
|[xulux](https://www.ycombinator.com/companies/xulux)|W27|business|unknown|prior|
|[zeroentropy](https://www.ycombinator.com/companies/zeroentropy)|W25|unknown|unknown|unavailable|
|[zoa-research](https://www.ycombinator.com/companies/zoa-research)|S24|unknown|unknown|limited_review|
