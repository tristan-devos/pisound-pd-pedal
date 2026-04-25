from pythonosc import udp_client

PI_IP = "192.168.1.31"
PI_PORT = 8000

BASS_ROOTS = {
    'E2': 82.4,
    'G2': 98.0,
    'A2': 110.0,
    'C3': 130.8,
    'D3': 146.8,
}

def send(path, value):
    udp_client.SimpleUDPClient(PI_IP, PI_PORT).send_message(path, float(value))

def clean_menu():
    send("/bypass", 0.0)
    send("/delaymix", 0.0)
    print("\n>> Clean mode active.")
    input("   Press Enter to go back...")

def dist_menu():
    send("/bypass", 1.0)
    send("/delaymix", 0.0)
    drive = 30.0
    tone = 3500.0
    turbo = 1
    send("/gain", drive)
    send("/tone", tone)
    send("/turbo", 0.0)
    while True:
        mode = "Turbo II" if turbo == 2 else "Turbo I"
        print(f"\n=== DS-2 DISTORTION ===")
        print(f"  d. Drive  [{drive}]")
        print(f"  t. Tone   [{tone} Hz]")
        print(f"  m. Mode   [{mode}]")
        print(f"  b. Back")
        choice = input("> ").strip()
        if choice == 'd':
            drive = float(input("  Drive (1-150): "))
            send("/gain", drive)
        elif choice == 't':
            tone = float(input("  Tone Hz (400-8000): "))
            send("/tone", tone)
        elif choice == 'm':
            turbo = 2 if turbo == 1 else 1
            send("/turbo", float(turbo - 1))
            print(f"  >> {'Turbo II — heavier double clip' if turbo == 2 else 'Turbo I — classic'}")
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

def drums_menu():
    bpm = 120.0
    send("/drums", 1.0)
    send("/bpm", bpm)
    while True:
        print(f"\n=== DRUMS ===")
        print(f"  b. BPM    [{bpm}]")
        print(f"  s. Stop")
        print(f"  r. Resume")
        print(f"  q. Back")
        choice = input("> ").strip()
        if choice == 'b':
            bpm = float(input("  BPM (60-200): "))
            send("/bpm", bpm)
        elif choice == 's':
            send("/drums", 0.0)
        elif choice == 'r':
            send("/drums", 1.0)
        elif choice == 'q':
            break

def bass_menu():
    root_note = 'A2'
    root_freq = BASS_ROOTS[root_note]
    send("/bass", 1.0)
    send("/bassroot", root_freq)
    while True:
        keys = ' / '.join(BASS_ROOTS.keys())
        print(f"\n=== BASS ===")
        print(f"  Key: {root_note}  ({keys})")
        print(f"  k. Change key")
        print(f"  s. Stop")
        print(f"  r. Resume")
        print(f"  q. Back")
        choice = input("> ").strip()
        if choice == 'k':
            note = input(f"  Key ({keys}): ").strip().upper()
            if note in BASS_ROOTS:
                root_note = note
                root_freq = BASS_ROOTS[root_note]
                send("/bassroot", root_freq)
            else:
                print("  Unknown key.")
        elif choice == 's':
            send("/bass", 0.0)
        elif choice == 'r':
            send("/bass", 1.0)
        elif choice == 'q':
            break

def main():
    while True:
        print("\n=== PISOUND PEDAL ===")
        print("  1. Clean")
        print("  2. DS-2 Distortion")
        print("  3. Delay")
        print("  4. Drums")
        print("  5. Bass")
        print("  q. Quit")
        choice = input("> ").strip()
        if choice == '1':
            clean_menu()
        elif choice == '2':
            dist_menu()
        elif choice == '3':
            delay_menu()
        elif choice == '4':
            drums_menu()
        elif choice == '5':
            bass_menu()
        elif choice == 'q':
            break

if __name__ == "__main__":
    main()
