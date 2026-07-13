# Motor Vibration Classifier using TinyML

This project implements a three-class motor vibration classifier on the Arduino Nano 33 BLE Sense Rev2. The model classifies **idle**, **normal**, and **abnormal** motor states from the board's three-axis accelerometer at 100 Hz. Training was performed in Edge Impulse using spectral features and a compact fully connected neural network, and the final model was exported as an unoptimized Float32 Arduino library for on-device inference.

## Repository Contents

- `gear.py` — Edge Impulse Keras training script used for the final classifier
- `models/float32/` — exported Float32 Edge Impulse Arduino library
- `models/int8/` — exported int8 Edge Impulse Arduino library
- `nano_ble33_sense_rev2_accelerometer/` — final Nano 33 BLE Sense Rev2 inference sketch
- `Motor_driver/` — Arduino Mega and TB6612FNG motor-driver sketch
- `data_Stream/` — data-forwarder sketch used during data collection
- `midpoint/` — earlier baseline model, CSV files, and midpoint artifacts
- `feature_importance_1.md` — feature-analysis notes
- `figure1.png` — report figure
- `final_report.docx` — final written report

## Notes

- The inference sketch reads the IMU in raw g units to match the training data. The default g-to-m/s2 conversion has been removed, and it should not be re-added, or live predictions will be incorrect.
- The K-means anomaly experiments discussed in the report's deeper study were run as separate Edge Impulse impulse versions. See the report for their configuration and results.

## Reproduction

To reproduce the project, import the collected accelerometer recordings into Edge Impulse, configure an impulse with a 2000 ms window, 1000 ms stride, and a Spectral Analysis block using a 40 Hz low-pass filter, 256-point FFT, and log-spectrum features, then train the network in `gear.py` for 200 training cycles with batch size 32 and learning rate 0.0005. In Edge Impulse, export the trained model as **Arduino library, Unoptimized (Float32)**, install the exported ZIP in the Arduino IDE, install the `Arduino_BMI270_BMM150` library, open `nano_ble33_sense_rev2_accelerometer/nano_ble33_sense_rev2_accelerometer.ino`, select **Arduino Nano 33 BLE Sense Rev2**, upload the sketch, and open the Serial Monitor at 115200 baud to observe live idle, normal, and abnormal predictions from the onboard IMU.