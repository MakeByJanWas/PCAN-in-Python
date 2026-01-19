import can

def save_frame_to_file(frame):
    with open("can_frames.txt", "a") as f:
        f.write(f"{frame}\n")

def all_frame_to_file(frame):
    with open("all_can_frames.txt", "a") as f:
        f.write(f"{frame}\n")

bus = can.interface.Bus(
    channel='PCAN_USBBUS1',
    bustype='pcan',
    bitrate=250000 
)

try:
    for msg in bus:
        print(f"ID: {msg.arbitration_id:03X}  DLC: {msg.dlc}  Data: {msg.data.hex(' ').upper()}")
        all_frame_to_file(msg)
        if msg.arbitration_id != 0X1BA and msg.arbitration_id != 0X73A and msg.arbitration_id != 0X1E7 and msg.arbitration_id != 0x767 and msg.arbitration_id != 0X23A and msg.arbitration_id != 0X239:
             save_frame_to_file(msg)
except KeyboardInterrupt:
    print("\nZakończono.")
