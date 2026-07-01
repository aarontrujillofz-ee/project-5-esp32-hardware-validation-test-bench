#include <DHT.h>

#define DHTPIN 4
#define DHTTYPE DHT11
#define LDR_PIN 34
#define PIR_PIN 27

DHT dht(DHTPIN, DHTTYPE);

bool firstReading = true;

void setup() {
  Serial.begin(115200);
  delay(1000);

  pinMode(PIR_PIN, INPUT);

  Serial.println();
  Serial.println("DHT11 + LDR + PIR COMBINED TEST");
  Serial.println("DHT11 DATA = GPIO4 / P4");
  Serial.println("LDR ADC node = GPIO34 / P34");
  Serial.println("PIR OUT = GPIO27 / P27");
  Serial.println("Reading every 2 seconds...");
  Serial.println();

  dht.begin();
}

void loop() {
  float tempC = dht.readTemperature();
  float humidity = dht.readHumidity();

  int lightAdc = analogRead(LDR_PIN);
  float lightVoltage = lightAdc * (3.3 / 4095.0);

  int motion = digitalRead(PIR_PIN);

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
  Serial.print(" V | Motion: ");
  Serial.println(motion);

  if (isnan(tempC) || isnan(humidity)) {
    Serial.println("FAIL: DHT11 returned NaN.");
  } else if (humidity < 0 || humidity > 100) {
    Serial.println("FAIL: Humidity outside physical range.");
  } else if (lightAdc < 50 || lightAdc > 4090) {
    Serial.println("WARN: LDR reading near rail. Cover/uncover sensor to verify movement.");
  } else {
    Serial.println("PASS: DHT11, LDR, and PIR readings received.");
  }

  Serial.println();

  delay(2000);
}
