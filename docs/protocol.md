# JDS6600 Serial Protocol Documentation

## Communication Settings
- **Baud rate:** 115200
- **Data bits:** 8
- **Stop bits:** 1
- **Parity:** None
- **Terminator:** `\r\n` (CRLF)

## Command Format
All commands start with `:` and end with `.`.
Example: `:W23f=100000.`

## Key Registers (W = Write, R = Read)

| Function | Register | Unit / Notes |
| :--- | :--- | :--- |
| Waveform CH1 | 21 | 0:Sine, 1:Square, 2:Pulse, 3:Triangle... |
| Frequency CH1 | 23 | Value * 100 (e.g., 10.5 Hz = 1050) |
| Amplitude CH1 | 25 | In mV (e.g., 5.0V = 5000) |
| Output State | 20 | `:W20s=1,0.` (CH1 ON, CH2 OFF) |