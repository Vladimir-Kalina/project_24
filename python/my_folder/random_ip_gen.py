import random

def generate_ip():
    
    iskl = {
        "255.255.255.255",  # Широковещательный
        "0.0.0.0",          # Неназначенный адрес
        "127.0.0.1",        # Localhost
        "169.254.0.0",      # Link-local
        "192.0.0.0",        # IETF Protocol Assignments
        "192.0.2.0",        # TEST-NET-1
    }
    
    while True:
        x = '.'.join(str(random.randint(0, 255)) for _ in range(4))
        if x not in iskl:
            return x
        
print(generate_ip())