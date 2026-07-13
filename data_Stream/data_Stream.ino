#include "Arduino_BMI270_BMM150.h"

const int   SAMPLE_RATE_HZ  = 100;
const long  SAMPLE_PERIOD_US = 1000000L / SAMPLE_RATE_HZ;

unsigned long lastSample = 0;

void setup() {
  Serial.begin(115200);
  while (!Serial);

  if (!IMU.begin()) {
    Serial.println("Failed to initialize IMU!");
    while (1);
  }
}

void loop() {
  if (micros() - lastSample >= SAMPLE_PERIOD_US) {
    lastSample += SAMPLE_PERIOD_US;

    float x, y, z;
    if (IMU.accelerationAvailable()) {
      IMU.readAcceleration(x, y, z);
      Serial.print(x, 4);
      Serial.print(',');
      Serial.print(y, 4);
      Serial.print(',');
      Serial.println(z, 4);
    }
  }
}