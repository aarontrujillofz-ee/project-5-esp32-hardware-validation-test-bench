#include <DHT.h>

#define DHTPIN 4
#define DHTTYPE DHT11
#define LDR_PIN 34

DHT dht(DHTPIN, DHTTYPE);

bool firstReading = true;

void setup() {
  Serial.begin(115200);
  delay(1000);

  Serial.println();
  Serial.println("DHT11 + LDR COMBINED TEST");
  Serial.println("DHT11: DATA = GPIO4 / P4");
  Serial.println("LDR: ADC node = GPIO34 / P34");
  Serial.println("Reading every 2 seconds...");
  Serial.println();

  dht.begin();
}

void loop() {
  float tempC = dht.readTemperature();
  float humidity = dht.readHumidity();

  int lightAdc = analogRead(LDR_PIN);
  float lightVoltage = lightAdc * (3.3 / 4095.0);

  if (firstReading) {
    Serial.println("Ignoring first startup reading...");
    firstReading = false;
    delay(2000);
    return;
  }

  Serial.print("Temp C: ");
  Serial.print(tempC);
  Serial.print(" | Humidity %: ");
  Serial.print(humidity);
  Serial.print(" | Light ADC: ");
  Serial.print(lightAdc);
  Serial.print(" | Light Voltage: ");
  Serial.print(lightVoltage, 3);
  Serial.println(" V");

  if (isnan(tempC) || isnan(humidity)) {
    Serial.println("FAIL: DHT11 returned NaN.");
  } else if (humidity < 0 || humidity > 100) {
    Serial.println("FAIL: Humidity outside physical range.");
  } else if (lightAdc < 50 || lightAdc > 4090) {
    Serial.println("WARN: LDR reading near rail. Check divider if this does not change.");
  } else {
    Serial.println("PASS: DHT11 and LDR readings received.");
  }

  Serial.println();

  delay(2000);
}
