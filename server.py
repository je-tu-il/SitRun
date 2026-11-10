#!/usr/bin/env python3
"""
SitRun - Serveur de développement local
Lance l'application web SitRun sur http://localhost:8080 et ouvre automatiquement le navigateur.
"""

import http.server
import socketserver
import webbrowser
import os
import sys

PORT = 8090
DIRECTORY = os.path.dirname(os.path.abspath(__file__))

class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=DIRECTORY, **kwargs)

    def end_headers(self):
        # En-têtes pour éviter le cache en dev et autoriser CORS si nécessaire
        self.send_header('Cache-Control', 'no-cache, no-store, must-revalidate')
        self.send_header('Access-Control-Allow-Origin', '*')
        super().end_headers()

def run():
    os.chdir(DIRECTORY)
    server_address = ('', PORT)
    
    # Autoriser la réutilisation immédiate du port
    socketserver.TCPServer.allow_reuse_address = True
    
    try:
        with socketserver.ThreadingTCPServer(server_address, Handler) as httpd:
            url = f"http://localhost:{PORT}"
            print("=" * 60)
            print(f"  SitRun - Simulateur de Course & Generateur GPX Strava")
            print(f"  Serveur actif sur : {url}")
            print(f"  Dossier racine    : {DIRECTORY}")
            print("  Appuyez sur Ctrl+C pour arreter le serveur.")
            print("=" * 60)
            
            # Ouvre le navigateur par défaut
            webbrowser.open(url)
            
            httpd.serve_forever()
    except OSError as e:
        if e.errno == 98 or e.errno == 10048:
            print(f"Le port {PORT} est deja utilise. Tentative sur le port 8081...")
            # fallback port
            with socketserver.ThreadingTCPServer(('', 8081), Handler) as httpd:
                webbrowser.open(f"http://localhost:8081")
                httpd.serve_forever()
        else:
            raise e
    except KeyboardInterrupt:
        print("\nArret du serveur. A bientot sur SitRun !")
        sys.exit(0)

if __name__ == '__main__':
    run()
