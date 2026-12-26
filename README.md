# Gijimi Exam Maker｜國中週考與輔導

給國一至國三的英文、數學、自然老師。用教材照片準備週考，批改後再依未達標學生的錯題做共同輔導。學生題本和教師解答各一份，皆可用 Word 編輯。預設不放校名和 Logo。

## 老師從這裡開始

可在支援 Agent Skills 的工具中載入整個 `gijimi-exam-kit` 資料夾。若只有一般 AI 對話，可將 [SKILL.md](gijimi-exam-kit/SKILL.md) 的流程貼進對話，再上傳教材。讀照片需要支援圖片的 AI，直接產出 Word 需要檔案生成功能。開源程式本身免費，AI 服務的費用及用量限制另計。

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

## 隱私與授權

教材、作答照片和真實成績請留在自己的受控環境，不要提交至公開儲存庫或 Issues。請用虛構案例回報問題。範例題與資料皆為示範，專案不附學校標誌、出版教材或真實學生資料。

本專案採用 [MIT 授權](LICENSE)。修改與散布時請保留著作權聲明及授權文字。
