#include <DHT.h>

#define DHTPIN 4
#define DHTTYPE DHT11
#define LDR_PIN 34
#define PIR_PIN 27

DHT dht(DHTPIN, DHTTYPE);

const float TEMP_WARN_C = 29.0;
const float TEMP_FAIL_C = 32.0;
const int LIGHT_FAIL_ADC = 350;

bool firstReading = true;

String classifyStatus(float tempC, float humidityPct, int lightAdc) {
  if (isnan(tempC) || isnan(humidityPct)) return "FAIL";
  if (humidityPct < 0 || humidityPct > 100) return "FAIL";
  if (tempC >= TEMP_FAIL_C || lightAdc <= LIGHT_FAIL_ADC) return "FAIL";
  if (tempC >= TEMP_WARN_C) return "WARN";
  return "PASS";
}

void setup() {
  Serial.begin(115200);
  delay(1000);

  dht.begin();
  pinMode(PIR_PIN, INPUT);

  Serial.println("time_ms,temp_c,humidity_pct,light_adc,motion,status");
}

void loop() {
  float tempC = dht.readTemperature();
  float humidity = dht.readHumidity();
  int lightAdc = analogRead(LDR_PIN);
  int motion = digitalRead(PIR_PIN);

  if (firstReading) {
    firstReading = false;
    delay(2000);
    return;
  }

  String status = classifyStatus(tempC, humidity, lightAdc);

  Serial.print(millis());
  Serial.print(",");
  Serial.print(tempC);
  Serial.print(",");
  Serial.print(humidity);
  Serial.print(",");
  Serial.print(lightAdc);
  Serial.print(",");
  Serial.print(motion);
  Serial.print(",");
  Serial.println(status);

  delay(2000);
}
