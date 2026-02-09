import random
from datetime import datetime, timedelta

# Configuración
LOG_FILE = "server_auth.log"
NUM_ENTRIES = 500  # Generaremos 500 líneas de logs
# IPs
IP_OFICINA = ["192.168.1.10", "192.168.1.15", "192.168.1.20"]
IP_ATACANTE = "45.33.22.11"  # IP externa sospechosa
# Usuarios
USERS = ["admin", "root", "rodrigo", "invitado", "deploy"]

def generate_logs():
    print(f"Generando logs de seguridad en: {LOG_FILE}...")
    
    with open(LOG_FILE, "w") as f:
        # Fecha de inicio: Ayer a las 8:00 AM
        current_time = datetime.now() - timedelta(days=1)
        current_time = current_time.replace(hour=8, minute=0, second=0)

        for _ in range(NUM_ENTRIES):
            # 1. Avanzar el tiempo (segundos aleatorios)
            current_time += timedelta(seconds=random.randint(1, 60))
            timestamp = current_time.strftime("%b %d %H:%M:%S")
            
            # 2. Decidir escenario (90% tráfico normal, 10% ataque concentrado)
            if random.random() < 0.9:
                # --- TRÁFICO NORMAL ---
                action = "Accepted password"
                user = random.choice(USERS)
                ip = random.choice(IP_OFICINA)
                port = random.randint(1024, 65535)
                log = f"{timestamp} server-prod sshd[2341]: {action} for {user} from {ip} port {port} ssh2"
            else:
                # --- ATAQUE FUERZA BRUTA (BRUTE FORCE) ---
                # El atacante prueba muchas contraseñas rápido
                action = "Failed password"
                user = "root" # Intentan entrar como root
                ip = IP_ATACANTE
                port = random.randint(1024, 65535)
                log = f"{timestamp} server-prod sshd[2341]: {action} for {user} from {ip} port {port} ssh2"
                
                # Para simular ráfaga, no avanzamos mucho el tiempo en el siguiente loop
                current_time -= timedelta(seconds=random.randint(0, 50)) 

            f.write(log + "\n")
            
    print("✅ Logs generados. Listo para subir a Splunk.")

if __name__ == "__main__":
    generate_logs()