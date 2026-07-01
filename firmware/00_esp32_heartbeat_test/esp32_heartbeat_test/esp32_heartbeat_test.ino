void setup() {
  Serial.begin(115200);
  delay(1000);

  Serial.println();
  Serial.println("ESP32 HEARTBEAT TEST");
  Serial.println("Bare ESP32 only. No sensors connected.");
}

void loop() {
  Serial.print("ESP32 running. Time ms = ");
  Serial.println(millis());
  delay(1000);
}
