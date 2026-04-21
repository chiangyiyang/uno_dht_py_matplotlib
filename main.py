import serial
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from collections import deque

# --- 設定參數 ---
SERIAL_PORT = 'COM11'  # 請修改為你的連接埠
BAUD_RATE = 9600
MAX_DATA_POINTS = 50  # 圖表顯示最近的 50 筆資料

# 初始化資料暫存容器 (使用 deque 可以自動彈出舊資料)
times = range(MAX_DATA_POINTS)
temp_data = deque([0.0] * MAX_DATA_POINTS, maxlen=MAX_DATA_POINTS)
humi_data = deque([0.0] * MAX_DATA_POINTS, maxlen=MAX_DATA_POINTS)

# 初始化 Serial 連線
try:
    ser = serial.Serial(SERIAL_PORT, BAUD_RATE, timeout=1)
    print(f"成功連接至 {SERIAL_PORT}")
except Exception as e:
    print(f"連線失敗: {e}")
    exit()

# 設定圖表
fig, (ax1, ax2) = plt.subplots(2, 1, sharex=True)
fig.suptitle('Real-time DHT11 Sensor Data')

line1, = ax1.plot(times, temp_data, color='r', label='Temperature (°C)')
line2, = ax2.plot(times, humi_data, color='b', label='Humidity (%)')

ax1.set_ylabel('Temp (°C)')
ax1.legend(loc='upper right')
ax2.set_ylabel('Humi (%)')
ax2.set_xlabel('Recent Samples')
ax2.legend(loc='upper right')

def update(frame):
    if ser.in_waiting > 0:
        try:
            # 讀取一行數據並解碼
            line = ser.readline().decode('utf-8').strip()
            
            # 忽略標題列或空行
            if "temperature" in line or not line:
                return line1, line2
            
            # 解析數據 (格式: 25.00,60.00)
            t, h = map(float, line.split(','))
            
            # 更新資料數組
            temp_data.append(t)
            humi_data.append(h)
            
            # 更新線條數據
            line1.set_ydata(temp_data)
            line2.set_ydata(humi_data)
            
            # 自動調整 Y 軸縮放
            ax1.relim()
            ax1.autoscale_view()
            ax2.relim()
            ax2.autoscale_view()
            
        except ValueError:
            pass # 忽略解析錯誤的行
            
    return line1, line2

# 啟動動畫 (每 200 毫秒更新一次)
ani = FuncAnimation(fig, update, interval=200, blit=False)

plt.tight_layout()
plt.show()

# 關閉連線
ser.close()