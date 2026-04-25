from pythonosc import udp_client

def send_osc(ip, port, path, value):
    client = udp_client.SimpleUDPClient(ip, port)
    client.send_message(path, float(value))
    print(f"Sent {value} to {path}")

if __name__ == "__main__":
    PI_IP = "192.168.1.31"
    PI_PORT = 8000
    
    print(f"--- Pisound Pedal + Backing Track ---")
    print("Pedal Commands:")
    print("1. CLEAN Mode")
    print("2. FUZZ Mode")
    print("3. TONE: Harsh")
    print("4. TONE: Warm")
    print("\nBacking Track Commands:")
    print("p. PLAY Backing Track")
    print("s. STOP Backing Track")
    print("v. Set Track Volume (0.0 to 1.0)")
    print("\nq. Quit")
    
    while True:
        choice = input("\nSelect an option: ")
        if choice == '1':
            send_osc(PI_IP, PI_PORT, "/bypass", 0.0)
        elif choice == '2':
            send_osc(PI_IP, PI_PORT, "/bypass", 1.0)
        elif choice == '3':
            send_osc(PI_IP, PI_PORT, "/tone", 8000.0)
        elif choice == '4':
            send_osc(PI_IP, PI_PORT, "/tone", 800.0)
        elif choice == 'p':
            send_osc(PI_IP, PI_PORT, "/track", 1.0)
            print(">> Playing /home/patch/backing.wav")
        elif choice == 's':
            send_osc(PI_IP, PI_PORT, "/track", 0.0)
            print(">> Stopping Backing Track")
        elif choice == 'v':
            vol = input("Enter volume (0.0 to 1.0): ")
            send_osc(PI_IP, PI_PORT, "/test", float(vol)) # Using /test as a proxy for vol in this simple routing
        elif choice == 'q':
            break
        else:
            print("Unknown command")
