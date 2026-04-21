#include "DHT.h"

#define DHTPIN 2     
#define DHTTYPE DHT11   

DHT dht(DHTPIN, DHTTYPE);

void setup() {
  Serial.begin(9600);
  // 輸出標題列
  Serial.println(F("temperature,humidity"));

  dht.begin();
}

void loop() {
  // 等待兩秒進行下一次量測
  delay(2000);

  float h = dht.readHumidity();
  float t = dht.readTemperature();

  // 檢查讀取是否失敗
  if (isnan(h) || isnan(t)) {
    // 發生錯誤時保持沉默或輸出錯誤，這裡選擇跳過以維持格式整潔
    return;
  }

  // 格式化輸出： 溫度,濕度
  // Serial.println 會自動在結尾加上 \r\n (CRLF)
  Serial.print(t);
  Serial.print(F(","));
  Serial.println(h);
}