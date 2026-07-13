const int TB_PWMA = 5;
const int TB_AIN1 = 6;
const int TB_AIN2 = 7;
const int TB_STBY = 8;

int runSpeed = 80;

void setup() {
  Serial.begin(115200);
  pinMode(TB_PWMA, OUTPUT);
  pinMode(TB_AIN1, OUTPUT);
  pinMode(TB_AIN2, OUTPUT);
  pinMode(TB_STBY, OUTPUT);

  digitalWrite(TB_STBY, HIGH);
  digitalWrite(TB_AIN1, HIGH);
  digitalWrite(TB_AIN2, LOW);

  analogWrite(TB_PWMA, runSpeed);

  Serial.println("Motor running. Type speed (0-255) or 's' to stop.");
  Serial.print("Current speed: ");
  Serial.println(runSpeed);
}

void loop() {
  if (Serial.available()) {
    String input = Serial.readStringUntil('\n');
    input.trim();

    if (input == "s" || input == "S") {
      analogWrite(TB_PWMA, 0);
      Serial.println("Motor stopped.");
    } else {
      int newSpeed = input.toInt();
      if (newSpeed > 0 && newSpeed <= 255) {
        runSpeed = newSpeed;
        analogWrite(TB_PWMA, runSpeed);
        Serial.print("Speed set to: ");
        Serial.println(runSpeed);
      }
    }
  }
}