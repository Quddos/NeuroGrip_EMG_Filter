
/*
  NeuroGrip VR
  Stage 3: Digital EMG Filtering

  Hardware:
  - Arduino UNO R4 Minima
  - Upside Down Labs BioAmp EXG Pill
  - Muscle BioAmp Band

  Sampling frequency: 500 Hz
  Band-pass: 74.5 - 149.5 Hz
*/

#define SAMPLE_RATE 500
#define BAUD_RATE 115200
#define INPUT_PIN A0


// EMG envelope extraction settings

const int ENVELOPE_WINDOW = 25;

float envelopeBuffer[ENVELOPE_WINDOW] = {0};

float envelopeSum = 0;

int envelopeIndex = 0;

int outputCounter = 0;

void setup() {
  Serial.begin(BAUD_RATE);

  // Arduino UNO R4 Minima ADC
  analogReadResolution(14);

  pinMode(INPUT_PIN, INPUT);
}
// SRMAP/IEC/2025-26/25

void loop() {

  static unsigned long past = 0;
  static long timer = 0;

  unsigned long present = micros();

  unsigned long interval = present - past;
  past = present;

  timer -= interval;

  if (timer < 0) {

    timer += 1000000 / SAMPLE_RATE;

    // 1. Acquire raw EMG
    float rawSignal = analogRead(INPUT_PIN);

    // 2. Apply Butterworth band-pass filter
    float filteredSignal = EMGFilter(rawSignal);

    // 3. Full-wave rectification
    float rectifiedSignal = fabs(filteredSignal);

    // 4. Remove oldest sample from moving average
    envelopeSum -= envelopeBuffer[envelopeIndex];

    // 5. Store new rectified sample
    envelopeBuffer[envelopeIndex] = rectifiedSignal;

    envelopeSum += rectifiedSignal;

    // 6. Move to next buffer position
    envelopeIndex++;

    if (envelopeIndex >= ENVELOPE_WINDOW) {
      envelopeIndex = 0;
    }

    // 7. Calculate EMG envelope
    float envelope = envelopeSum / ENVELOPE_WINDOW;

    // 8. Send data at 100 Hz for visualization
    outputCounter++;

    if (outputCounter >= 5) {

      outputCounter = 0;

      Serial.print(filteredSignal);
      Serial.print(",");

      Serial.println(envelope);
    }
  }
}



// Four-section Butterworth IIR filter
// 500 Hz sampling rate
// Passband: 74.5 - 149.5 Hz

float EMGFilter(float input) {

  float output = input;

  {
    static float z1, z2;

    float x = output
      - 0.05159732 * z1
      - 0.36347401 * z2;

    output = 0.01856301 * x
      + 0.03712602 * z1
      + 0.01856301 * z2;

    z2 = z1;
    z1 = x;
  }

  {
    static float z1, z2;

    float x = output
      - (-0.53945795) * z1
      - 0.39764934 * z2;

    output = x
      - 2.00000000 * z1
      + z2;

    z2 = z1;
    z1 = x;
  }

  {
    static float z1, z2;

    float x = output
      - 0.47319594 * z1
      - 0.70744137 * z2;

    output = x
      + 2.00000000 * z1
      + z2;

    z2 = z1;
    z1 = x;
  }

  {
    static float z1, z2;

    float x = output
      - (-1.00211112) * z1
      - 0.74520226 * z2;

    output = x
      - 2.00000000 * z1
      + z2;

    z2 = z1;
    z1 = x;
  }

  return output;
}
