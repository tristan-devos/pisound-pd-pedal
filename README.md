# Pisound Pure Data Pedal Project

This project turns a Raspberry Pi with a Blokas Pisound hat into a headless, wireless-controllable guitar multi-effects pedal using Pure Data (Pd) and Open Sound Control (OSC).

## Features
- **Headless Operation:** Boots automatically into the Pure Data effect (No monitor or keyboard required on the Pi).
- **Wi-Fi Control (OSC):** Use the included Python script on your main computer to send OSC commands to the pedal to switch effects and tweak parameters in real-time.
- **Fuzz/Distortion:** Hard-clipping distortion circuit with adjustable gain and a low-pass filter (Tone control).
- **Built-in Drum Machine:** A simple noise-based percussion loop that plays directly in the pedal for practicing.
- **Zero-Latency Feel:** Bypasses MODEP to run native Pure Data directly on the ALSA/JACK audio engine for maximum performance.

## Hardware Requirements
- Raspberry Pi (Running Patchbox OS)
- Blokas Pisound audio interface
- A computer (Linux/macOS/Windows) to run the Python controller

## Project Structure
- `main.pd`: The core audio engine and DSP logic. This file runs on the Raspberry Pi.
- `blokas.yml`: Configuration file for the Pisound App (if used via Bluetooth).
- `pedal_control.py`: A Python CLI script to control the pedal via Wi-Fi.

## Installation (Raspberry Pi Setup)
1. **Connect via SSH** to your Patchbox OS:
   ```bash
   ssh patch@192.168.1.31 # Replace with your Pi's IP
   ```
2. **Switch Patchbox Module to Pure Data:**
   Run `patchbox`, go to `Modules` -> `puredata` -> `Apply`.
3. **Create the Patch Directory:**
   ```bash
   sudo mkdir -p /usr/local/puredata-patches/my_pedal
   sudo chown patch:patch /usr/local/puredata-patches/my_pedal
   ```
4. **Copy the PD File:**
   Transfer the `main.pd` file from this repository into `/usr/local/puredata-patches/my_pedal/main.pd`.
5. **Set as Active Patch:**
   Run `patchbox` again, go to `Modules` -> `puredata`, and select `my_pedal`. The pedal will now boot automatically on startup.

## Running the Controller (Fedora/Linux Setup)
1. Install the OSC Python library:
   ```bash
   pip install python-osc
   ```
2. Edit `pedal_control.py` to match your Raspberry Pi's IP address (`PI_IP = "192.168.1.31"`).
3. Run the controller:
   ```bash
   python3 pedal_control.py
   ```

## OSC API Documentation
If you want to build your own GUI (TouchOSC, MaxMSP, or a web app), the Pi listens on **Port 8000** for the following UDP messages:

| OSC Path  | Argument Type | Action / Effect |
| :--- | :--- | :--- |
| `/bypass` | Float | `0.0` = Clean Sound, `1.0` = Fuzz Engaged |
| `/gain`   | Float | Fuzz Intensity (e.g., `5.0` = Crunch, `100.0` = Insane) |
| `/tone`   | Float | Low-pass filter frequency in Hz (e.g., `800.0` = Dark, `8000.0` = Bright) |
| `/track`  | Float | Drum machine (`1.0` = Play, `0.0` = Stop) |
| `/test`   | Float | Sends a 1-second 1000Hz beep (useful for debugging audio output) |

## Pure Data Architecture (`main.pd`)
- **[adc~ 1] / [dac~ 1 2]**: ALSA/JACK audio input and output.
- **[netreceive -u -b 8000]**: UDP Server listening for remote control.
- **[oscparse] -> [route]**: Decodes standard OSC packets and maps them to parameters.
- **[clip~ -0.5 0.5]**: The core of the distortion effect, creating square waves by flattening the peaks of the guitar signal.
- **[metro] -> [noise~] -> [env~]**: Synthesizes a primitive hi-hat/snare backing loop.
