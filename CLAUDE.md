# Casevoras 品質衛生管理助手（品牌名稱統一為 Casevoras；2026-12-07 由「衛生缺失追蹤助手」改名）

**回覆擁有者一律用繁體中文，不要用英文**（2026-12-07 擁有者指定）。

## 兩個版本，每次修改都要一起更新

| 版本 | 位置 | 說明 |
|---|---|---|
| 網址版 | GitHub 倉庫 `NUVYROTH/Casevora-Inspect` 的 `main` → https://nuvyroth.github.io/Casevora-Inspect/ | 公開，沒有 AI 分析 |
| claude.ai 版 | https://claude.ai/artifact/LyD33BcGzozJwyHXEVQG77 | 私人，公司內部共用資料（管理者、被授權者、品管人員、管衛人員、組長、品研組長；不分享給公司外的人），有「產生分析」 |
| 共用測試版 | https://claude.ai/artifact/5XbQDSGaZF2ZeSw2j9TrG4 | 只用來測試共用資料功能（假資料），QR 會連到測試版，不能貼現場 |

- 原始檔只有一份：`index.html`。
- **每次修改都要兩邊一起更新。claude.ai 版一律用上面同一個網址更新（Artifact 工具帶 `url`），不要建立新的 artifact。**
- 更新 claude.ai 版的步驟：
  1. `python3 tools/build_claude_html.py <暫存資料夾>/hygiene-claude.html`
  2. 用 Artifact 工具發布該檔案，`url` 填上面的 claude.ai 版網址。
  3. capabilities 維持（要整組寫出來，少寫的會被收回）：
     `{"sample":{}, "downloads":true, "assets":{}, "user":{"scopes":["profile"]}, "db":{"rules":[{"path":"cfg","read":"view","write":"admin"},{"path":"req","read":"admin","write":"admin"},{"path":"req/{self}","read":"view","write":"interact"},{"path":"aud","read":"view","write":"interact"},{"path":"phm","read":"view","write":"interact"},{"path":"case","read":"view","write":"interact"},{"path":"dly","read":"view","write":"interact"}]}}`
     （2026-12-07 擁有者同意、老闆同意改用共用資料。）
     `dly` 是日常巡檢（2026-12-07 上線）。日常巡檢的表單內容、品名溫度標準、常用選項、Word 範本存在 `cfg/dform`、`cfg/dformx`、`dly/_opts`，只在 claude.ai，不放倉庫；匯入檔由擁有者保管。
  - 測試版：`python3 tools/build_claude_html.py <暫存資料夾>/hygiene-staging.html https://claude.ai/artifact/5XbQDSGaZF2ZeSw2j9TrG4`，再把第一個 `<title>` 改成「共用測試版」，發布到測試版網址。

## 修改流程

1. 一律用**固定的 `preview` 分支**修改並推上去，不要再開新的 `preview-xxx`（擋不掉也刪不掉會越積越多）。每次開始前先 `git checkout -B preview main`，推送用 `git push --force-with-lease origin preview`。GitHub Pages 只發布 `main`，所以不影響網站。
2. 用假資料測試（例：王小明、作業員 A、包裝區積水），電腦與手機尺寸都測。
3. 擁有者確認「可以上線」後才合併到 `main`，並同步更新 claude.ai 版（擁有者寫「直接上線」「並上線」時，測完可直接上線）。
4. **每次加功能都要同步更新使用說明**（每一頁都要有使用說明），跟功能一起上線。
5. 上線後在 **`docs/開發紀錄.md`** 最下面補一行（日期、內容、main commit、claude.ai Version）。不要只記在倉庫外的檔案：雲端工作環境會重開，倉庫外的檔案會消失。

## 完整紀錄

- **截點：2026-11-30。之後每次開工，都從 `docs/開發紀錄.md` 開始讀**（擁有者指定），再接著做新的需求。
- `docs/開發紀錄.md` 內容：兩個版本、合作習慣、目前功能總覽、擁有者決定不做的事、技術筆記、從 2026-10-24 起的完整更新紀錄。

## 不能改變的原則

- 程式碼裡不能有任何金鑰（API key、`service_role` 等）。
- AI 分析用「使用者自己的 Claude 帳號」（`claude.use('sample')`），不串 API 金鑰；照片不送給 AI。
- AI 分析建議只顯示在右欄，**不自動儲存**；「套用這張缺失單」會套用類別、描述、等級，要使用者按鈕並確認，再按儲存。
- AI 依「缺失等級判定規則」（寫在 `index.html` 的 AI 提示詞裡）**建議**缺失等級並說明依據，最終由品管人員確認；建議改善期限不自動填入；AI 不判定結案、不寫人名。
- claude.ai 不顯示 alert／confirm 視窗、不能列印：一律用頁面內的 `ask()`／`say()`；列印功能在 claude.ai 版提示改用網址版。
- 頁面上的誠實文案不能拿掉，要依模式說實話：網址版寫「本機儲存、僅在此裝置此瀏覽器有效」；claude.ai 版寫「共用資料存在 claude.ai（Anthropic 的伺服器），分享名單上的人看得到、不送給 AI」。
  - 2026-12-08 擁有者決定：claude.ai 版各頁上方（缺失清單、統計、地圖、日常巡檢）不顯示這段說明（任何身分都不顯示）；說明保留在使用說明、人員設定、常用選項頁與「改成共用」確認視窗。網址版的紅框保留。
- 照片：網址版存在 IndexedDB（資料庫名稱 `qaHygienePhotos`）；claude.ai 版存在該 artifact 的照片空間（`assets`，`phm/ph:編號` 記對照），本機 IndexedDB 只當快取。案件資料只記 `ph:編號`；備份檔要放照片本身（data URL）。照片不送給 AI。
- 身分限制（組長只看自己單位、管衛只填③、品研組長只看日常巡檢…）是「畫面上不給按」；所有人都是 Pro 的「編輯者」，平台上仍能讀寫共用資料、改寫工具本身，要跟擁有者講清楚。
- Email 通知只用寄件人自己的信箱（Gmail／Outlook 網頁或郵件軟體），寄件人按「傳送」才寄；收件人信箱由管理者在人員設定手填公司信箱。
- 安安的條件：claude.ai 版只給公司內部人員使用（2026-12 起含組長、管衛人員、被授權者、品研組長，老闆同意）；要給公司外的朋友時另外做工具包（提示詞＋說明），不分享這個工具。
- **公司的表單內容（例：每日加工管制督導記錄表的欄位、品項、溫度範圍）不能放進這個公開倉庫**（任何分支都不要）：程式只放通用的表單引擎，表單內容做成匯入檔，只匯入到 claude.ai 版的共用資料。

## 待辦

- 工具包（販售版 PDF）已定稿，由擁有者自行保管，**不要放進這個公開倉庫**（任何分支都不要）。
- 「缺失類別」清單有變動時，`index.html` 的 `TYPES` 要改，並提醒擁有者同步更新工具包。
