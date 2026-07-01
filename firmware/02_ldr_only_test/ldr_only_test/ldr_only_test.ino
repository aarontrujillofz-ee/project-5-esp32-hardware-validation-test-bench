#define LDR_PIN 34

void setup() {
  Serial.begin(115200);
  delay(1000);

  Serial.println();
  Serial.println("LDR / PHOTORESISTOR ONLY TEST");
  Serial.println("Wiring: 3V3 -> LDR -> ADC node -> 10k -> GND");
  Serial.println("ADC node connected to P34 / GPIO34");
  Serial.println("Cover and uncover the LDR. ADC value should change.");
}

void loop() {
  int lightAdc = analogRead(LDR_PIN);
  float voltage = lightAdc * (3.3 / 4095.0);

  Serial.print("Light ADC: ");
  Serial.print(lightAdc);
  Serial.print(" | Voltage: ");
  Serial.print(voltage, 3);
  Serial.println(" V");

  delay(500);
}
