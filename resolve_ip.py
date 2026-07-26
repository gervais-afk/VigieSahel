import socket
host = "db.qtubzedwukkgdazpogow.supabase.co"
try:
    ip = socket.gethostbyname(host)
    print(f"IPv4: {ip}", flush=True)
except Exception as e:
    print(f"Error: {e}", flush=True)
