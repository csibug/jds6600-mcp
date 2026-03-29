"""
JDS6600 MCP Server for Sony TC-FX44 Project
Inspired by the work of Kristoff Bonne (2018) - MIT License
"""
from fastmcp import FastMCP
try:
    # Works if running as a package
    from .driver import JDS6600Driver
except (ImportError, ValueError):
    # Works if running directly from the file
    from driver import JDS6600Driver

# Initialize FastMCP
mcp = FastMCP("JDS6600-Signal-Lab")

# Global driver instance
try:
    gen = JDS6600Driver()
    print("INFO: JDS6600 Signal Generator connected successfully.")
except Exception as e:
    print(f"ERROR: Could not initialize JDS6600: {e}")
    gen = None

@mcp.tool()
def configure_signal(
    channel: int, 
    freq_hz: float, 
    amplitude_v: float, 
    waveform: int = 0, 
    offset_v: float = 0.0, 
    duty_percent: float = 50.0
) -> str:
    """
    Sets up a complete signal on a specific channel.
    waveform: 0=Sine, 1=Square, 3=Triangle
    offset_v: DC offset in Volts (-10 to 10)
    duty_percent: Duty cycle for Square/Pulse waves (0.1 to 99.9)
    """
    if not gen:
        return "Error: Hardware not connected."
    
    try:
        gen.set_waveform(channel, waveform)
        gen.set_frequency(channel, freq_hz)
        gen.set_amplitude(channel, amplitude_v)
        gen.set_offset(channel, offset_v)
        gen.set_duty_cycle(channel, duty_percent)
        gen.set_output(True, True) # Always enable both for stereo/sync tests
        
        return (f"Signal LIVE on CH{channel}: {freq_hz}Hz, {amplitude_v}V, "
                f"Wave:{waveform}, Offset:{offset_v}V, Duty:{duty_percent}%")
    except Exception as e:
        return f"Failed to set signal: {e}"

@mcp.tool()
def set_phase_shift(degrees: float) -> str:
    """
    Sets the phase difference between CH1 and CH2 (0.0 to 359.9).
    Crucial for azimuth and stereo alignment tests on tape decks.
    """
    if not gen:
        return "Error: Hardware not connected."
    try:
        gen.set_phase(degrees)
        return f"Phase shift set to {degrees} degrees."
    except Exception as e:
        return f"Failed to set phase: {e}"

@mcp.tool()
def turn_off_outputs() -> str:
    """Safely disables all signal outputs on the JDS6600."""
    if not gen:
        return "Error: Hardware not connected."
    try:
        gen.set_output(False, False)
        return "Outputs disabled. Safe state active."
    except Exception as e:
        return f"Failed to disable outputs: {e}"

if __name__ == "__main__":
    mcp.run()