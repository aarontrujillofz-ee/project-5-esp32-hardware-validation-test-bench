#define PIR_PIN 27

void setup() {
  Serial.begin(115200);
  delay(1000);

  pinMode(PIR_PIN, INPUT);

  Serial.println();
  Serial.println("PIR MOTION SENSOR ONLY TEST");
  Serial.println("PIR OUT connected to GPIO27 / P27");
  Serial.println("Wait 30-60 seconds for PIR warm-up.");
}

void loop() {
  int motion = digitalRead(PIR_PIN);

  Serial.print("Motion: ");
  Serial.println(motion);

  delay(500);
}
