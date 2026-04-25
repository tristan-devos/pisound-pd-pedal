from pythonosc import udp_client

PI_IP = "192.168.1.31"
PI_PORT = 8000

def send(path, value):
    udp_client.SimpleUDPClient(PI_IP, PI_PORT).send_message(path, float(value))

def clean_menu():
    send("/bypass", 0.0)
    send("/delaymix", 0.0)
    print("\n>> Clean mode active.")
    input("   Press Enter to go back...")

def fuzz_menu():
    send("/bypass", 1.0)
    send("/delaymix", 0.0)
    gain = 10.0
    tone = 3000.0
    while True:
        print(f"\n=== FUZZ ===")
        print(f"  g. Gain  [{gain}]")
        print(f"  t. Tone  [{tone} Hz]")
        print(f"  b. Back")
        choice = input("> ").strip()
        if choice == 'g':
            gain = float(input("  Gain (1-100): "))
            send("/gain", gain)
        elif choice == 't':
            tone = float(input("  Tone in Hz (500-10000): "))
            send("/tone", tone)
        elif choice == 'b':
            break

def delay_menu():
    send("/bypass", 0.0)
    delay_time = 300.0
    feedback = 0.4
    mix = 0.5
    send("/delaytime", delay_time)
    send("/delayfb", feedback)
    send("/delaymix", mix)
    while True:
        print(f"\n=== DELAY ===")
        print(f"  t. Time      [{delay_time} ms]")
        print(f"  f. Feedback  [{feedback}]")
        print(f"  m. Mix       [{mix}]")
        print(f"  b. Back")
        choice = input("> ").strip()
        if choice == 't':
            delay_time = float(input("  Time in ms (10-2000): "))
            send("/delaytime", delay_time)
        elif choice == 'f':
            feedback = float(input("  Feedback (0.0-0.9): "))
            send("/delayfb", feedback)
        elif choice == 'm':
            mix = float(input("  Mix (0.0-1.0): "))
            send("/delaymix", mix)
        elif choice == 'b':
            send("/delaymix", 0.0)
            break

def main():
    while True:
        print("\n=== PISOUND PEDAL ===")
        print("  1. Clean")
        print("  2. Fuzz")
        print("  3. Delay")
        print("  q. Quit")
        choice = input("> ").strip()
        if choice == '1':
            clean_menu()
        elif choice == '2':
            fuzz_menu()
        elif choice == '3':
            delay_menu()
        elif choice == 'q':
            break

if __name__ == "__main__":
    main()
