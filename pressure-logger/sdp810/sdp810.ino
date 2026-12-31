// Sensirion SDP810-500Pa on an Uno R3. Prints differential pressure in Pa, 10 times a second.
// Wiring: sensor pin 1 SCL -> A5, 2 VDD -> 5V, 3 GND -> GND, 4 SDA -> A4.
// Output lines: "P,<pascal>,<deg C>" or "E,<reason>".
#include <Wire.h>

const uint8_t ADDR = 0x25;
bool running = false;

uint8_t crc8(const uint8_t *d) {
  uint8_t crc = 0xFF;
  for (uint8_t i = 0; i < 2; i++) {
    crc ^= d[i];
    for (uint8_t b = 0; b < 8; b++) crc = (crc & 0x80) ? (crc << 1) ^ 0x31 : crc << 1;
  }
  return crc;
}

bool command(uint16_t c) {
  Wire.beginTransmission(ADDR);
  Wire.write(c >> 8);
  Wire.write(c & 0xFF);
  return Wire.endTransmission() == 0;
}

bool startSensor() {
  command(0x3FF9);            // stop, in case it was already measuring
  delay(2);
  bool ok = command(0x3615);  // continuous, differential pressure, average until read
  delay(25);
  return ok;
}

bool readSensor(float &pa, float &degC) {
  uint8_t b[9];
  if (Wire.requestFrom(ADDR, (uint8_t)9) != 9) return false;
  for (uint8_t i = 0; i < 9; i++) b[i] = Wire.read();
  for (uint8_t i = 0; i < 9; i += 3) if (crc8(b + i) != b[i + 2]) return false;
  int16_t scale = (int16_t)((b[6] << 8) | b[7]);
  if (scale == 0) return false;
  pa = (float)(int16_t)((b[0] << 8) | b[1]) / scale;
  degC = (int16_t)((b[3] << 8) | b[4]) / 200.0;
  return true;
}

void setup() {
  Serial.begin(115200);
  Wire.begin();
  Wire.setClock(100000);
  Wire.setWireTimeout(25000, true);
  delay(50);
}

void loop() {
  if (!running) {
    running = startSensor();
    if (!running) {
      Serial.println(F("E,no sensor"));
      delay(1000);
      return;
    }
  }
  float sum = 0, pa, degC = 0;
  uint8_t good = 0;
  uint32_t t0 = millis();
  while (millis() - t0 < 100) {
    if (readSensor(pa, degC)) { sum += pa; good++; }
    delay(8);
  }
  if (good < 3) {
    running = false;
    Serial.println(F("E,bad reading"));
    return;
  }
  Serial.print(F("P,"));
  Serial.print(sum / good, 3);
  Serial.print(',');
  Serial.println(degC, 1);
}
