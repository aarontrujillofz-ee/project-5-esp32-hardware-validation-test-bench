#include <DHT.h>

#define DHTPIN 4
#define DHTTYPE DHT11

DHT dht(DHTPIN, DHTTYPE);

bool firstReading = true;

void setup() {
  Serial.begin(115200);
  delay(1000);

  Serial.println();
  Serial.println("DHT11 ONLY TEST - CLEAN VERSION");
  Serial.println("Wiring: VCC=3V3, DATA=GPIO4/P4, GND=GND");
  Serial.println("10k pull-up between VCC and DATA");
  Serial.println("First reading will be ignored.");
  dht.begin();
}

void loop() {
  float tempC = dht.readTemperature();
  float humidity = dht.readHumidity();

  if (firstReading) {
    Serial.println("Ignoring first startup reading...");
    firstReading = false;
    delay(2000);
    return;
  }

  Serial.print("Temp C: ");
  Serial.print(tempC);
  Serial.print(" | Humidity %: ");
  Serial.println(humidity);

  if (isnan(tempC) || isnan(humidity)) {
    Serial.println("FAIL: DHT11 returned NaN.");
  } else if (humidity < 0 || humidity > 100) {
    Serial.println("FAIL: Humidity outside physical range.");
  } else if (tempC < -10 || tempC > 60) {
    Serial.println("WARN: Temperature outside expected room-test range.");
  } else {
    Serial.println("PASS: DHT11 reading received.");
  }

  delay(2000);
}
