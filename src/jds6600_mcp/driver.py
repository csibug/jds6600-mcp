import serial
import serial.tools.list_ports
import time

class JDS6600Driver:
    def __init__(self, port=None, baudrate=115200):
        target_port = port if port else self._find_jds_port()
        if not target_port:
            raise Exception("JDS6600 device not found! Please check connection.")
            
        # 8N1, timeout=1s as per protocol spec
        self.ser = serial.Serial(
            port=target_port, 
            baudrate=baudrate, 
            timeout=1
        )
        time.sleep(1) # Wait for serial stabilization

    def _find_jds_port(self):
        """Auto-detect JDS6600 based on CH340 USB-Serial HWID."""
        for p in serial.tools.list_ports.comports():
            if "1A86:7523" in p.hwid.upper():
                return p.device
        return None

    def _send_command(self, cmd_type, reg, val):
        """
        Formats and sends command to device.
        Format: : + w/r + reg + = + val + . + \n
        """
        reg_txt = f"{reg:02d}"
        full_cmd = f":{cmd_type}{reg_txt}={val}.\n"
        
        # Debug logging (can be suppressed in production)
        # print(f"DEBUG: Sending -> {full_cmd.strip()}")
        self.ser.write(full_cmd.encode())
        
        time.sleep(0.05) # Small delay to prevent buffer overflow
        response = self.ser.readline().decode().strip()
        return ":ok" in response

    def set_frequency(self, channel: int, hz: float):
        """Sets frequency in Hz. Internal unit: Hz * 100."""
        reg = 23 if channel == 1 else 24
        val = f"{int(hz * 100)},0" 
        return self._send_command("w", reg, val)

    def set_amplitude(self, channel: int, voltage: float):
        """Sets amplitude in Volts (converts to mV internally)."""
        reg = 25 if channel == 1 else 26
        val = f"{int(voltage * 1000)},0"
        return self._send_command("w", reg, val)

    def set_waveform(self, channel: int, wave_type: int):
        """0: Sine, 1: Square, 3: Triangle."""
        reg = 21 if channel == 1 else 22
        return self._send_command("w", reg, str(wave_type))    

    def set_output(self, ch1: bool, ch2: bool):
        """Enables/Disables output for both channels."""
        val = f"{int(ch1)},{int(ch2)}"
        return self._send_command("w", 20, val)
    
    def set_offset(self, channel: int, offset_v: float):
        """Sets DC offset (-10V to +10V). Protocol: 10mV + 1000 offset."""
        reg = 27 if channel == 1 else 28
        val = int(round(offset_v * 100)) + 1000
        return self._send_command("w", reg, str(val))

    def set_duty_cycle(self, channel: int, duty_percent: float):
        """Sets duty cycle (0.1% to 99.9%)."""
        reg = 29 if channel == 1 else 30
        val = int(round(duty_percent * 10))
        return self._send_command("w", reg, str(val))
    
    def set_phase(self, degrees: float):
        """Sets phase difference between CH1 and CH2 (0.0 to 359.9)."""
        # Unit is 0.1 degrees, register 31 as per Kristoff's spec
        val = int(round(degrees * 10))
        return self._send_command("w", 31, str(val))

    def close(self):
        """Close serial connection."""
        self.ser.close()