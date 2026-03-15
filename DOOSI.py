import time
import sys
import random
from datetime import datetime

# الألوان لتجميل الواجهة
RED   = "\033[1;31m"
GREEN = "\033[1;32m"
BLUE  = "\033[1;34m"
CYAN  = "\033[1;36m"
RESET = "\033[0;0m"

def print_banner():
    banner = f"""
    {RED}================================================
    [!] SYSTEM SIMULATOR: DDOS ATTACK VISUALIZER [!]
    ================================================{RESET}
    """
    print(banner)

def simulate_attack():
    target = input(f"{CYAN}[?] أدخل رابط الهدف أو IP للمحاكاة: {RESET}")
    port = input(f"{CYAN}[?] أدخل المنفذ (Port): {RESET}")
    
    print(f"\n{BLUE}[*] جاري تجهيز الحزم الوهمية للهدف: {target}...{RESET}")
    time.sleep(2)
    
    proxies = ["192.168.1.1", "45.77.12.4", "104.24.10.1", "172.67.1.5"]
    
    try:
        while True:
            # توليد بيانات عشوائية للمحاكاة
            current_time = datetime.now().strftime("%H:%M:%S")
            ip = random.choice(proxies)
            packet_size = random.randint(64, 1024)
            
            # عرض السطر البرمجي المتحرك
            output = f"{GREEN}[{current_time}]{RESET} {RED}ATTACK{RESET} -> {target}:{port} | IP: {ip} | Size: {packet_size}KB"
            
            print(output, end='\r')
            sys.stdout.flush()
            
            # سرعة التحديث (يمكنك تقليل الرقم لزيادة السرعة)
            time.sleep(0.05)
            
            # إضافة بعض التنوع في العرض (سجل العمليات)
            if random.random() > 0.98:
                print(f"\n{CYAN}[INFO] الحزمة تم إرسالها بنجاح عبر عقدة الترحيل {random.randint(1,5)}{RESET}")

    except KeyboardInterrupt:
        print(f"\n\n{BLUE}[!] تم إيقاف المحاكاة بواسطة المستخدم.{RESET}")

if __name__ == "__main__":
    print_banner()
    simulate_attack()
    