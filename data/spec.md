# 開口練 · 單字卡資料格式規格（Step 1 產出）

> 建立：2026-07-09 ｜ 依據參考檔《AI記憶教練-指令、提示詞與實作範例》的卡片範本
> ⚠️ 格式敏感：背面欄位順序與換行位置要一致，否則 App 抓不到例句就不會發音。

---

## 1. 卡片內容範本（人看的樣子）

- **正面**：單字本身
  ```
  arrive
  ```
- **背面**（依序分行）：
  ```
  arrive (v.) 到達、抵達
  【詞性變化】
  arrival (n.) 到達、抵達
  【搭配詞】
  arrive at the airport 到達機場
  arrive in London 抵達倫敦
  【例句】
  We arrived at the hotel very late at night.（我們在深夜很晚才到達飯店。）
  ```

四塊固定順序：**主詞條（詞性＋中文）→【詞性變化】→【搭配詞】→【例句】**。例句一律「英文（中譯）」，App 會朗讀括號前的英文。

---

## 2. App 內部資料格式（JSON，我們自己寫用這個）

單字包一個檔：`data/decks/<id>.json`

```json
{
  "meta": {
    "id": "ceec-basic-01",
    "name": "大考中心基礎級 · 第 1 包",
    "source": "大考中心高中英文參考詞彙表（基礎級）",
    "level": "基礎級",
    "count": 100
  },
  "cards": [
    {
      "word": "arrive",
      "pos": "v.",
      "zh": "到達、抵達",
      "forms": ["arrival (n.) 到達、抵達"],
      "collocations": ["arrive at the airport 到達機場", "arrive in London 抵達倫敦"],
      "examples": [
        { "en": "We arrived at the hotel very late at night.", "zh": "我們在深夜很晚才到達飯店。" }
      ],
      "image": null,
      "audio": null
    }
  ]
}
```

欄位說明：

| 欄位 | 內容 | 何時填 |
|:--|:--|:--|
| `word` | 正面單字 | Step 1 |
| `pos` | 詞性（v./n./adj./adv. 等） | Step 1 |
| `zh` | 中文翻譯 | Step 1 |
| `forms` | 詞性變化（字串陣列） | **Step 2 內容工廠** |
| `collocations` | 搭配詞（字串陣列） | **Step 2 內容工廠** |
| `examples` | 例句（{en, zh} 陣列） | **Step 2 內容工廠** |
| `image` | 圖片（預設 null，執行時依 word 從 LoremFlickr 抓） | Step 2 / 執行時 |
| `audio` | 真人發音音檔連結（免費字典 API），null 時退回瀏覽器 TTS | **Step 2 內容工廠** |

---

## 3. 相容影片作者的 CSV 匯入格式

App 會提供「匯入 CSV」，吃影片作者 NotebookLM 生出來的兩欄格式：

- **第 1 欄**：單字（正面）
- **第 2 欄**：背面全文（含詞性、中文、【詞性變化】、【搭配詞】、【例句】，內含換行）

匯入時 App 依 §1 的固定順序解析回 §2 的 JSON 結構。

⚠️ **中文亂碼處理**：NotebookLM 下載的 CSV 中文常亂碼。匯入器需自動偵測並以 **UTF-8 (含 BOM)** 讀取；也在說明裡教使用者用記事本另存為「使用 BOM 的 UTF-8」。

---

## 4. 單字包切分原則（擴量時）

- 一次 **100–200 字** 一包（NotebookLM 單次超過約 100 張會漏字、格式跑掉）。
- 按 **主題或難度** 切包（基礎、進階、旅遊、醫療…），學起來有層次、系統也更順。
- 檔名慣例：`<來源>-<層級>-<序號>.json`，例：`ceec-basic-01.json`。
