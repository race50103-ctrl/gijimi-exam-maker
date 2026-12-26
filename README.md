# Gijimi Exam Maker｜國中週考與輔導

**公開版 v1.1.0**　國一至國三 · 英文、數學、自然 · 繁體中文

先拍教材出週考，再用匿名錯題做輔導。學生卷與教師詳解分開，頁首可換校名和 Logo。只想試用時，可以先用下方的模擬成績，不需要學生個資。

## 選擇你用的 AI

| 平台 | 複製到對話 | 下載完整技能包 |
| --- | --- | --- |
| ChatGPT | [建立個人技能](#chatgpt) | [下載 ChatGPT ZIP](https://github.com/race50103-ctrl/gijimi-exam-maker/raw/refs/heads/main/downloads/v1.1.0/gijimi-exam-kit-chatgpt.zip) |
| Claude | [建立技能或當次使用](#claude) | [下載 Claude ZIP](https://github.com/race50103-ctrl/gijimi-exam-maker/raw/refs/heads/main/downloads/v1.1.0/gijimi-exam-kit-claude.zip) |
| Gemini | [在對話中建立技能](#gemini) | [下載 Gemini ZIP](https://github.com/race50103-ctrl/gijimi-exam-maker/raw/refs/heads/main/downloads/v1.1.0/gijimi-exam-kit-gemini.zip) |
| Codex | [貼一行安裝指令](#codex) | [下載 Codex ZIP](https://github.com/race50103-ctrl/gijimi-exam-maker/raw/refs/heads/main/downloads/v1.1.0/gijimi-exam-kit-codex.zip) |

**手機先試用**　點上表中間那一欄，複製程式碼框內的整段文字，貼到對應平台。前三段自帶基本規則，讀不到 GitHub 也能在對話中試用。若有建立或安裝提示，請檢視後按確認。僅貼文字不保證附帶程式、永久儲存或檔案輸出。

**要用完整工具**　請選右欄的單一平台 ZIP，免手動拆包重壓。上傳前可先[檢視技能和三支程式](gijimi-exam-kit/)。請勿上傳整個專案的「Download ZIP」。已安裝過同名技能的人請先檢查現有版本，避免重複建立或覆蓋自訂內容。

### ChatGPT

```text
請建立可重複使用的個人技能「吉吉米 AI 出卷助手」。
來源 https://github.com/race50103-ctrl/gijimi-exam-maker/tree/main/gijimi-exam-kit
若能讀取完整資料夾，請先檢查 SKILL.md 和 scripts，再依原檔建立技能，提示我確認安裝。不要覆蓋現有技能。
若讀不到來源，請先用以下文字規則，並說明未載入程式。
使用繁體中文。國一至國三英文、數學、自然，依教材照片及已教範圍出週考，預設滿分 100 分，逐題驗答。提供 A4 學生卷和教師答案詳解兩份 Word。輔導只取未滿 80 分者的實際錯題，先示範再練習，最後獨立檢核，不計分，英文不另考單字。缺資料不猜。不能儲存或輸出 Word 時請說明，並提供可複製文字。
```

有技能上傳功能時，在電腦開啟 [ChatGPT](https://chatgpt.com/)，選「外掛程式 → 技能 → 新增 → 從電腦上傳」，選 ChatGPT ZIP。掃描後依提示確認。這是單一技能包，請使用技能上傳入口。若只看到外掛程式 ZIP 入口，可先用上方對話方式。[官方說明](https://help.openai.com/zh-hant/articles/20001066-skills-in-chatgpt)

### Claude

```text
請幫我建立 Claude 自訂技能 gijimi-exam-kit，顯示為「吉吉米 AI 出卷助手」。
來源 https://github.com/race50103-ctrl/gijimi-exam-maker/tree/main/gijimi-exam-kit
能讀取時請先檢查 SKILL.md 與 scripts，保留原檔並提供儲存或加入技能的選項。不要覆蓋現有技能。
若無法匯入，請先在本對話照下列規則執行，並清楚說明未匯入。
以繁體中文依國一至國三英數自然教材照片、已教範圍出 100 分週考，逐題驗答，A4 學生卷與教師詳解各一份 Word。以匿名成績篩選未滿 80 分者，只用其錯題出不計分的輔導卷，先示範再練習及獨立檢核，英文不另考單字。看不清的題目列出待確認處。若無法建立檔案，請提供兩份可複製文字。
```

在 [Claude 外掛程式](https://claude.ai/plugins) 選「新增 → 上傳外掛程式」，選 Claude ZIP。若側欄顯示「自訂」，改用「自訂 → 技能 → ＋ → 建立技能 → 上傳技能」。確認已啟用程式碼執行與檔案建立，並開啟該技能。[官方說明](https://support.claude.com/en/articles/12512180-use-skills-in-claude)

### Gemini

```text
請協助我在 Gemini 建立並儲存技能 gijimi-exam-kit，讓我在新對話也能使用。若需要我確認，請顯示建立選項。不要覆蓋現有技能。
來源 https://github.com/race50103-ctrl/gijimi-exam-maker/tree/main/gijimi-exam-kit
可讀取時請核對 SKILL.md 和 scripts。若未能載入程式，請說明並先按下列規則協助。
依國一到國三英文、數學、自然教材照片和已教範圍，用繁體中文出滿分 100 分的週考，逐題驗答。批改後只統計未滿 80 分者的實際錯題，做不計分的示範、練習、獨立檢核，英文不另考單字。資料不足不推測。每種卷分成 A4 學生卷與教師詳解，能產生 Word 時交付兩個檔案，否則分開提供文字。
```

用電腦開啟 [Gemini 網頁版](https://gemini.google.com/)，前往「技能 → 建立 → 上傳」，選 Gemini ZIP。確認內容後按「建立」。此包最外層就是 SKILL.md。Gemini 會限制腳本連網，若缺 Python 套件可改用文字流程。[官方匯入說明](https://support.google.com/gemini/answer/18977944?hl=zh-Hant)

### Codex

在有安裝工具且能連線 GitHub 的 Codex 對話貼上這一行。

```text
$skill-installer install https://github.com/race50103-ctrl/gijimi-exam-maker/tree/main/gijimi-exam-kit
```

此指令取得主分支當前版本。若要固定使用 v1.1.0，可將 Codex ZIP 解壓到指定專案的 `.agents/skills/` 下，確認路徑為 `.agents/skills/gijimi-exam-kit/SKILL.md`，再開新對話輸入 `$gijimi-exam-kit`。若已有同名資料夾，先備份並比較版本。[官方安裝示例](https://github.com/openai/skills#installing-a-skill) · [技能目錄說明](https://learn.chatgpt.com/docs/build-skills)

## 確認安裝

先在平台的技能清單確認已儲存並啟用，再開**新對話**，貼上這段測試。

```text
請使用 gijimi-exam-kit。這是模擬資料，不要存入正式紀錄。
四人週考成績分別為 100 分全對、80 分錯第 1 題、75 分錯第 2 題、45 分錯第 2 題且第 4 題空白。
依預設門檻，列出輔導人數、優先檢討題號和各題錯誤率。若實際執行了 diagnose.py，請標明，否則說明計算方式。
```

應有 **2 人**進輔導。先講第 2 題（2/2，100%），再講第 4 題（1/2，50%）。第 1 題不列入。答對只能驗證分組規則，是否安裝請看技能清單。要測試 Word 輸出，請再試下方的週考指令，確認能開啟兩份檔案。

## 拍照出卷

圖片辨識、安裝權限和 Word 輸出取決於所用平台、方案與工作區設定。開源程式免費，AI 服務費用另計。若只有一般 AI 對話，也可直接貼上 [SKILL.md](gijimi-exam-kit/SKILL.md) 的內容。

**第一次，出週考。** 拍清楚題幹、選項、頁碼和圖表。只上傳有權使用的內容。可以這樣下指令。

> 國二數學，這次只考照片中教過的因式分解。出一份 30 分鐘、滿分 100 分的週考。學生卷留計算空間，教師版用同一張表放答案和詳解，分成兩份 Word。

**第二次，做輔導。** 在同一個對話上傳遮住個資的已批改試卷，或提供匿名分數及錯題號。換對話時也附上原卷。可以這樣交代。

> 只統計未滿 80 分的錯題。先列優先補強的觀念，再出一份不計分的共同輔導卷。每個觀念先示範，再練習，最後留兩題獨立檢核。教師版標出對應的週考題號。

80 分已達標。若只有全班逐題統計，可做全班檢討，無法推算未達標組錯在哪裡。英文輔導預設不另考單字拼寫。補考可另指定題數與門檻。請老師在印製前核對題源、解答、圖形與分頁。

## 不用學生資料就能試跑

[四題週考](examples/week.json) 與 [四筆模擬作答](examples/records.json) 對應。100、80、75、45 分中，後兩人需要輔導。兩人第 2 題都錯，其中一人第 4 題空白。[六題輔導卷](examples/tutor.json) 因此先練保留零解，再練移項分解。第 1 題只有 80 分的學生答錯，未列入共同輔導。

在解壓縮後的專案根目錄使用 Python 3.10 以上，建議先建立虛擬環境。

```sh
python -m pip install -r requirements.txt
python gijimi-exam-kit/scripts/paper.py examples/week.json output/week
python gijimi-exam-kit/scripts/diagnose.py examples/records.json
python gijimi-exam-kit/scripts/paper.py examples/tutor.json output/tutor
python -m unittest discover -s tests -v
```

每個新輸出目錄會有 `student.docx` 和 `teacher.docx`。重跑請更換目錄名稱，程式不覆寫舊檔。要用自己的頁首，可在 JSON 最外層加 `"school": "自己的校名"`，並在出卷指令末尾加 `--logo private/logo.png`。

## 各步驟的分工

| 工作 | 做法 |
| --- | --- |
| 看照片、選題、編寫詳解與補救題 | 由看得懂圖片的 AI 配合老師完成。單獨執行 Python 不會辨識照片或自動命題。 |
| 依成績分組 | `diagnose.py` 讀取百分制分數與逐題標記。C 正確、W 答錯、B 空白、X 未施測。錯誤率分母排除 X，分子包含 B。 |
| 追蹤錯題 | 首次加 `--save private/first.json`，下一次加 `--prior private/first.json --save private/second.json`。先建立 private 目錄。只合併同班、同科、同學期的不同考次。 |
| 編排試卷 | `paper.py` 讀取整理好的 JSON。每題須有題目、答案、詳解。週考填正整數配分，輔導不配分。簡單代數用 `$x²+3x=4$`，複雜分式、根號及圖形需另用文件工具處理。 |
| 檢查公式 | `python gijimi-exam-kit/scripts/formula.py draft.docx fixed.docx` 可調整原生代數公式的運算符號。匯出 PDF 後用 `python gijimi-exam-kit/scripts/formula.py fixed.pdf` 供初查。圖片和轉曲符號仍需目視。 |

## 版本與測試

v1.1.0 加入四個平台的下載入口、可複製指令及工具不足時的文字流程。ChatGPT 與 Claude 使用相同的資料夾封裝，因此兩份 ZIP 的校驗值相同。Gemini 採根目錄封裝，Codex 另附介面設定。可從 [校驗值清單](downloads/v1.1.0/SHA256SUMS.txt) 核對下載檔。使用 Python 3.10 以上執行 `python tools/build_packages.py` 可由公開原始檔重建安裝包。

本機測試涵蓋 ZIP 結構、解壓後的分組運算、Word 產出與公式檢查。未在四個平台逐一登入實測匯入，實際介面和相依套件可能不同。

## 隱私與授權

教材、作答照片和真實成績請留在自己的受控環境，不要提交至公開儲存庫或 Issues。請用虛構案例回報問題。範例題與資料皆為示範，專案不附學校標誌、出版教材或真實學生資料。

本專案採用 [MIT 授權](LICENSE)。修改與散布時請保留著作權聲明及授權文字。
