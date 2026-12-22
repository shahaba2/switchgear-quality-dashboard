const int passButton = 2;
const int failButton = 3;

const int greenLED = 8;
const int redLED = 9;

int lastReading = -1;
int stableReading = -1;

unsigned long lastChange = 0;
const unsigned long debounceTime = 40;

bool armed = false;

void setup() {
  Serial.begin(9600);

  pinMode(passButton, INPUT_PULLUP);
  pinMode(failButton, INPUT_PULLUP);

  pinMode(greenLED, OUTPUT);
  pinMode(redLED, OUTPUT);
}

void loop() {

  // Read both buttons
  int reading = 0;

  if (digitalRead(passButton) == LOW)
    reading += 1;

  if (digitalRead(failButton) == LOW)
    reading += 2;

  // Debounce button inputs
  if (reading != lastReading) {
    lastReading = reading;
    lastChange = millis();
  }

  if (millis() - lastChange < debounceTime)
    return;

  if (reading == stableReading)
    return;

  stableReading = reading;

  // Require both buttons to be released
  if (stableReading == 0) {
    armed = true;
    return;
  }

  if (!armed)
    return;

  armed = false;

  // Process a valid inspection selection
  if (stableReading == 1) {
    digitalWrite(greenLED, HIGH);
    digitalWrite(redLED, LOW);

    Serial.println("PASS");
  }

  else if (stableReading == 2) {
    digitalWrite(redLED, HIGH);
    digitalWrite(greenLED, LOW);

    Serial.println("FAIL");
  }
}