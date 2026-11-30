# Casevoras 衛生缺失追蹤助手（品牌名稱統一為 Casevoras）

## 兩個版本，每次修改都要一起更新

| 版本 | 位置 | 說明 |
|---|---|---|
| 網址版 | GitHub 倉庫 `NUVYROTH/Casevora-Inspect` 的 `main` → https://nuvyroth.github.io/Casevora-Inspect/ | 公開，沒有 AI 分析 |
| claude.ai 版 | https://claude.ai/artifact/LyD33BcGzozJwyHXEVQG77 | 私人，只給擁有者與品管使用（不分享給朋友），有「產生分析」 |

- 原始檔只有一份：`index.html`。
- **每次修改都要兩邊一起更新。claude.ai 版一律用上面同一個網址更新（Artifact 工具帶 `url`），不要建立新的 artifact。**
- 更新 claude.ai 版的步驟：
  1. `python3 tools/build_claude_html.py <暫存資料夾>/hygiene-claude.html`
  2. 用 Artifact 工具發布該檔案，`url` 填上面的 claude.ai 版網址。
  3. capabilities 維持 `{"sample": {}, "downloads": true}`。**不要宣告 `db`**（資料只存在各自瀏覽器）。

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
- 頁面上的誠實文案（本機儲存、僅在此裝置此瀏覽器有效）不能拿掉。
- 照片存在 IndexedDB（資料庫名稱 `qaHygienePhotos`），案件資料只記 `ph:編號`；備份檔要放照片本身（data URL），還原時再搬回 IndexedDB。照片不可存到雲端（不用 `assets`／`db`）。
- 安安的條件：claude.ai 版只給擁有者與品管使用；要給朋友時另外做工具包（提示詞＋說明），不分享這個工具。

## 待辦

- 工具包（販售版 PDF）已定稿，由擁有者自行保管，**不要放進這個公開倉庫**（任何分支都不要）。
- 「缺失類別」清單有變動時，`index.html` 的 `TYPES` 要改，並提醒擁有者同步更新工具包。
