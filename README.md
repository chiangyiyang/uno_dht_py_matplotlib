# UNO + DHT11 + Python Matplotlib 即時圖表教學

這個專案會讓 Arduino UNO 讀取 DHT11 的溫度/濕度，透過序列埠送到電腦，再用 Python 即時畫出折線圖。

## 1. 專案內容

- `dht_csv.ino`: Arduino 程式，輸出 CSV 格式資料
- `main.py`: Python 程式，讀取序列資料並即時繪圖
- `env/`: Python 虛擬環境（已建立）

資料格式如下：

```text
temperature,humidity
25.00,60.00
25.00,59.00
...
```

## 2. 硬體需求

- Arduino UNO
- DHT11 感測器（模組版或裸件都可）
- 杜邦線
- USB 線

## 3. 接線方式

目前 Arduino 程式使用：

- DHT 資料腳接到 Arduino D2（`#define DHTPIN 2`）

常見接法（以 3-pin 模組版 DHT11 為例）：

- VCC -> 5V
- GND -> GND
- DATA -> D2

如果你使用裸件 DHT11，記得在 VCC 與 DATA 之間加上約 10k 上拉電阻。

## 4. Arduino 端設定

1. 安裝 Arduino IDE
2. 安裝函式庫：`DHT sensor library`（作者 Adafruit）
3. 開啟 `dht_csv.ino`
4. 板子選擇：Arduino UNO
5. 選對序列埠（Tools > Port）
6. 上傳程式

上傳後，若打開序列監控器（9600 baud），你應該看到：

```text
temperature,humidity
24.00,61.00
24.00,60.00
...
```

注意：如果要讓 Python 讀取序列埠，請先關閉 Arduino 序列監控器，避免埠被占用。

## 5. Python 端設定（Windows）

本專案已包含 `env` 虛擬環境。先進入專案目錄再啟用環境：

### PowerShell

```powershell
.\env\Scripts\Activate.ps1
```

### CMD

```bat
env\Scripts\activate.bat
```

### Git Bash

```bash
source env/Scripts/activate
```

如果你不使用現有環境，也可以自行建立：

```bash
python -m venv env
```

安裝套件（若尚未安裝）：

```bash
pip install pyserial matplotlib
```

## 6. 設定 COM Port

打開 `main.py`，修改這一行：

```python
SERIAL_PORT = 'COM11'
```

改成你的 Arduino 序列埠，例如 `COM3`、`COM5` 等。

查詢方式：

- 裝置管理員 -> 連接埠（COM 和 LPT）
- 找到 Arduino Uno 對應 COM 編號

## 7. 執行即時圖表

```bash
python main.py
```

正常情況下終端會印出：

```text
成功連接至 COMx
```

接著彈出 Matplotlib 視窗：

- 上方：溫度曲線（紅色）
- 下方：濕度曲線（藍色）
- 每 200ms 更新畫面
- 顯示最近 50 筆資料

## 8. 常見問題排除

### 1) 連線失敗: could not open port

可能原因：

- COM Port 設錯
- 序列監控器仍開著
- 其他軟體正在使用該埠

處理方式：

- 改對 `SERIAL_PORT`
- 關閉 Arduino IDE 的 Serial Monitor
- 重新插拔 USB 後再試

### 2) 視窗有開，但曲線都不動

可能原因：

- DHT11 沒接好
- 感測器讀值失敗（程式會直接略過）

處理方式：

- 先用 Arduino 序列監控器確認有連續輸出數值
- 檢查 DATA 是否真的接在 D2
- 檢查供電與接地

### 3) Activate 失敗

如果你在 Git Bash 之前用過絕對路徑 `source /d/.../activate` 失敗，通常是路徑格式或殼層差異導致。最簡單是先 `cd` 到專案後使用：

```bash
source env/Scripts/activate
```
