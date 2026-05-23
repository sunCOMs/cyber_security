import random

def generate_random_ip():
    return f"192.168.109.{random.randint(0, 20)}"

def check_firewall_rules(ip_address, firewall_rules):
    for rule_ip, action in firewall_rules.items():
        if ip_address == rule_ip:
            return action

    return "allow"
def main():
    firewall_rules = {
        "192.168.109.1": "block",
        "192.168.109.4": "block",
        "192.168.109.5": "block",
        "192.168.109.18": "block",
        "192.168.109.12": "block",
        "192.168.109.6": "block"
        }
    
    for _ in range(12):
        ip_address = generate_random_ip()
        action = check_firewall_rules(ip_address, firewall_rules)
        random_number = random.randint(0, 9999)
        print(f"{ip_address}, Action: {action.capitalize()}ed, Random: {random_number}")

if __name__ == "__main__":
    main()