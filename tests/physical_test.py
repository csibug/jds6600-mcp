import time

from jds6600_mcp.driver import JDS6600Driver

def run_extended_physical_test():
    """
    Performs an advanced hardware test on the JDS6600, 
    verifying Offset, Duty Cycle and Phase.
    """
    print("--- JDS6600 ADVANCED Physical Hardware Test ---")
    
    try:
        gen = JDS6600Driver()
        
        # 1. Test: Frequency & Waveform (The basics)
        print("[1/5] Setting CH1 to 1000Hz Sine...", end=" ")
        gen.set_frequency(1, 1000.0)
        gen.set_waveform(1, 0)
        print("OK")
        
        time.sleep(1)

        # 2. Test: Amplitude & Offset
        # A Sony deck bemeneténél fontos lehet a DC szint eltolása.
        print("[2/5] Setting Amplitude to 2V with 1V Offset...", end=" ")
        gen.set_amplitude(1, 2.0)
        gen.set_offset(1, 1.0)
        print("OK")
        
        time.sleep(1)

        # 3. Test: Duty Cycle (Square wave)
        # 20%-os kitöltési tényező beállítása (pl. magnó sebességjel szimuláláshoz)
        print("[3/5] Setting 20% Duty Cycle (Square)...", end=" ")
        gen.set_waveform(1, 1) # Must be Square for Duty Cycle to be visible
        gen.set_duty_cycle(1, 20.0)
        print("OK")
        
        time.sleep(1)

        # 4. Test: Phase (CH1 vs CH2)
        # 90 fokos eltolás (kvadratúra) beállítása
        print("[4/5] Setting 90.0 degree Phase shift...", end=" ")
        gen.set_phase(90.0)
        print("OK")
        
        time.sleep(1)

        # 5. Test: Output Toggle
        print("[5/5] Enabling Outputs for inspection...", end=" ")
        gen.set_output(True, True)
        print("OK")

        print("\n--- Test Finished! Observe the display for 10 seconds. ---")
        time.sleep(10)
        
        # Cleanup: Return to safe defaults
        print("Resetting to safe defaults (0.1V, Sine, 0V Offset, OFF)...")
        gen.set_offset(1, 0.0)
        gen.set_amplitude(1, 0.1)
        gen.set_duty_cycle(1, 50.0)
        gen.set_waveform(1, 0)
        gen.set_output(False, False)
        
        gen.close()
        print("Test sequence complete.")

    except Exception as e:
        print(f"\nFAILED: {e}")

if __name__ == "__main__":
    run_extended_physical_test()