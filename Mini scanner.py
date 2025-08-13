import requests
import ssl
import socket 
from urllib.parse import urlparse 

def verificar_headers(url):
    print(f"\n[+] Verificando headers de segurança em {url}")
    headers_segurança = [
        "X-Frame-Options",
        "X-Content-Type-Options",
        "Content-Security-Policy"
        
    ]
    try:
        r = requests.get(url, timeout=5)
        for h in headers_segurança:
            if h in r.headers:
                print(f"[OK] {h} encontrado")
            else:
                print(f"[FALTA] {h} ausente")
    except:
        print("[ERRO] Não foi possível conectar.")
        
def verificar_metodos_http(url):
    print(f"\n[+] Verificando métodos HTTP permitidos em {url}")
    try:
        r = requests.options(url, timeout=5)
        if "Allow" in r.headers:
            metodos = r.headers["Allow"]
            print(f"[INFO] Métodos permitidos: {metodos}")
            inseguros = {"TRACE", "PUT", "DELETE"}
            for m in inseguros:
                if m in metodos:
                    print(f"[ALERTA] Método inseguro habilitado: {m}")
                    
        else:
            print("[INFO] Nenhuma informação de métodos no header Allow.")
    except:
        print("[ERRO] Não foi possível testar métodos HTTP.")
        
def verificar_certificado(url):
    print(f"\n[+] Verificando certificado SSL/TLS de {url}")
    try:
        hostname = urlparse(url).hostname
        contexto = ssl.create_default_context()
        with socket.create_connection((hostname, 443)) as sock:
            with contexto.wrap_socket(sock, server_hostname=hostname) as ssock:
                cert = ssock.getpeercert()
                print("[OK] Certificado válido até:", cert['notAfter'])
    except:
        print("[ALERTA] Não foi possível validar o certificado SSL.")
        
        if __name__=="__main__":
           site = input("Digite a URL (ex:https://example.com):").strip()
           verificar_headers(site)
           verificar_metodos_http(site)
           verificar_certificado(site)
           
           
    
    