# 開口練 · AI 英文陪練

手機優先的英文學習網頁 App。靈感來自兩支 YouTube 影片（NotebookLM+Gemini 記憶教練、Gemini 口說教練），但做成自己掌握、可離線、好分享的單一網頁工具。

## 功能

- **📚 背單字（多感官記憶卡）**
  - 正面單字自動朗讀、翻面看詞性變化／搭配詞／情境例句（含中譯）＋語義示意圖
  - 間隔複習（簡化 ANKI SRS）：Again 插第 2 張、Hard 插中間、Good 移末端、Easy 移除
  - 快捷鍵：空白鍵翻面、數字 1/2/3/4 對應評分
- **🎤 練口說（口說教練）**
  - 照句子唸，瀏覽器語音辨識評分，口音友善（給基本分、容許小誤差），破除完美發音迷思
  - 單字級高亮（唸對綠／漏掉灰），即時回饋
- **🎮 遊戲化**：經驗值、等級、每日目標、連續天數 🔥、達標彩帶＋音效
- **💾 進度自動儲存**（localStorage），關掉再開接續；跨日自動重置每日進度

## 發音來源

App 執行時在瀏覽器端向免費字典 API（dictionaryapi.dev）抓真人發音音檔；抓不到時退回系統語音（SpeechSynthesis TTS）。免金鑰、免後端。

## 建議環境

- **口說教練**需要瀏覽器支援語音辨識，建議用 **Chrome**（電腦或 Android）。iOS Safari 目前不支援語音辨識，背單字功能仍可正常使用。

## 檔案結構

```
speakup/
  index.html                    單一檔 App（樣式＋邏輯全包）
  data/
    spec.md                     單字卡資料格式規格
    build_deck.py               內容工廠（批次補齊例句/搭配詞/詞性變化）
    decks/
      ceec-basic-01.json        大考中心基礎級 · 第 1 包（100 字）
```

## 擴充單字包

1. 準備新單字清單（word/pos/zh），或用影片作者格式的 CSV。
2. 在 `build_deck.py` 的 `CONTENT` 加入內容、換 `DECK_FILE`，執行 `python build_deck.py` 補齊。
3. 或直接在 App 首頁「匯入 CSV 單字包」載入（相容 NotebookLM 產出的兩欄格式，自動處理 UTF-8 BOM）。
4. 每包建議 100–200 字、按主題或難度切分。

## 本機預覽

```
npx serve -l 5509 speakup
# 開 http://localhost:5509
```
