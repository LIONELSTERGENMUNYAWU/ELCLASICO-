import time
import sys
import winsound #for the warning

def microwave_timer():
    print("=== MICROWAVE COUNTDOWN TIMER ===")
    
    try:
       
        temperature = int(input("Enter desired temperature (°C, e.g. 100–300): "))
        minutes = int(input("Enter base cooking time (minutes): "))
        seconds = int(input("Enter extra seconds (if any): "))
        
    except ValueError:
        print("⚠️ Please enter valid numeric values.")
        sys.exit()

    # Base total time 
    base_time = minutes * 60 + seconds

 # here my temperature is gonna influence the time taken to cook the food 
    reference_temp = 200
    if temperature <= 0:
        print("⚠️ Temperature must be greater than 0°C.")
        sys.exit()

    # Adjusted time calculation
    adjustment_factor = reference_temp / temperature
    total_time = int(base_time * adjustment_factor)

    print(f"\nCooking at {temperature}°C (adjusted time: {total_time // 60} min {total_time % 60} sec).")
    print("Cooking started...\n")

    # Countdown
    while total_time:
        mins, secs = divmod(total_time, 60)
        timer_display = f"{mins:02d}:{secs:02d}"
        print(f"⏳ Time remaining: {timer_display}", end="\r")
        time.sleep(1)
        total_time -= 1

    # Alert user when done
    print("\n\n!your can now take the food Your meal is ready!")
    try:
        for _ in range(3):
            winsound.Beep(1000, 700)
            time.sleep(0.25)
    except:
        print("(Beep sound not supported on this system.)")

if __name__ == "__main__":
    microwave_timer()
