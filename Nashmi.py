import argparse
import subprocess

def help():
    print('Nashmi Im: Unified Offensive Security Framework')

def ARP_Spoofer():
    # لاحظ استخدمنا _ وليس مسافة
    subprocess.run(["python3", "ARP_Spoofer.py"])

def Exploiter():
    subprocess.run(["python3", "Exploiter.py"])

def Brute_Force_Attacker():
    subprocess.run(["python3", "Brute_Force_Attacker.py"])

parser = argparse.ArgumentParser(description="Nashmi Im Framework")
# امسح المسافات من الخيارات هنا
parser.add_argument("command", choices=['help', 'ARP_Spoofer', 'Exploiter', 'Brute_Force'])
args = parser.parse_args()

if args.command == 'help':
    help()
elif args.command == 'ARP_Spoofer':
    ARP_Spoofer()
elif args.command == 'Exploiter':
    Exploiter()
elif args.command == 'Brute_Force':
    Brute_Force_Attacker()