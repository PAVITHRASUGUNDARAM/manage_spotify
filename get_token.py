#!/usr/bin/env python3
"""
Simple Spotify Token Generator
Works with redirect URI: http://127.0.0.1:8080/callback
"""

import webbrowser
import http.server
import socketserver
import urllib.parse
import requests
import base64
from urllib.parse import urlparse, parse_qs

# === CONFIGURATION ===
# Replace these with your Spotify Developer Dashboard credentials
CLIENT_ID = "af55a452420143948b7bb8b91be2e4f9"
CLIENT_SECRET = "f48acd022aeb4143a41132e52693df19"
REDIRECT_URI = "http://127.0.0.1:8080/callback"
PORT = 8080
# ====================

auth_code = None

class CallbackHandler(http.server.SimpleHTTPRequestHandler):
    """Handles the OAuth callback from Spotify"""
    def do_GET(self):
        global auth_code
        parsed = urlparse(self.path)
        params = parse_qs(parsed.query)
        
        if 'code' in params:
            auth_code = params['code'][0]
            self.send_response(200)
            self.send_header('Content-type', 'text/html')
            self.end_headers()
            html = """
            <html>
            <head><title>Success!</title></head>
            <body style="font-family: Arial; text-align: center; padding: 50px; background: #1DB954;">
                <h1 style="color: white;">✅ Authorization Successful!</h1>
                <p style="color: white; font-size: 18px;">You can close this window and return to your terminal.</p>
            </body>
            </html>
            """
            self.wfile.write(html.encode())
        else:
            self.send_response(400)
            self.end_headers()
    
    def log_message(self, format, *args):
        pass  # Suppress server logs

def get_token():
    global auth_code
    
    print("=" * 70)
    print("🎵 Spotify Token Generator for Terraform")
    print("=" * 70)
    
    # Validate configuration
    if CLIENT_ID == "your_client_id_here" or CLIENT_SECRET == "your_client_secret_here":
        print("\n❌ ERROR: Please update CLIENT_ID and CLIENT_SECRET in the script!")
        print("Get them from: https://developer.spotify.com/dashboard")
        return
    
    # Start local server
    print(f"\n[1/4] Starting local server on port {PORT}...")
    server = socketserver.TCPServer(("127.0.0.1", PORT), CallbackHandler)
    
    import threading
    server_thread = threading.Thread(target=server.serve_forever)
    server_thread.daemon = True
    server_thread.start()
    print(f"✅ Server running at {REDIRECT_URI}")
    
    # Build authorization URL
    scopes = "playlist-modify-public playlist-modify-private playlist-read-private"
    auth_params = {
        'client_id': CLIENT_ID,
        'response_type': 'code',
        'redirect_uri': REDIRECT_URI,
        'scope': scopes,
        'show_dialog': 'true'  # Force authorization screen
    }
    auth_url = f"https://accounts.spotify.com/authorize?{urllib.parse.urlencode(auth_params)}"
    
    print("\n[2/4] Opening Spotify authorization page...")
    print(f"If browser doesn't open, visit:\n{auth_url}\n")
    webbrowser.open(auth_url)
    
    print("⏳ Waiting for you to authorize the app...")
    
    # Wait for callback
    import time
    timeout = 120
    elapsed = 0
    while auth_code is None and elapsed < timeout:
        time.sleep(0.5)
        elapsed += 0.5
    
    server.shutdown()
    
    if auth_code is None:
        print("\n❌ Timeout! Authorization not completed.")
        return
    
    print("✅ Authorization code received!")
    
    # Exchange code for token
    print("\n[3/4] Exchanging code for access token...")
    
    credentials = f"{CLIENT_ID}:{CLIENT_SECRET}"
    encoded = base64.b64encode(credentials.encode()).decode()
    
    token_url = "https://accounts.spotify.com/api/token"
    headers = {
        "Authorization": f"Basic {encoded}",
        "Content-Type": "application/x-www-form-urlencoded"
    }
    data = {
        "grant_type": "authorization_code",
        "code": auth_code,
        "redirect_uri": REDIRECT_URI
    }
    
    try:
        response = requests.post(token_url, headers=headers, data=data)
        response.raise_for_status()
        token_data = response.json()
        
        access_token = token_data['access_token']
        expires_in = token_data.get('expires_in', 3600)
        
        print("\n[4/4] SUCCESS! 🎉")
        print("\n" + "=" * 70)
        print("YOUR SPOTIFY API TOKEN:")
        print("=" * 70)
        print(access_token)
        print("=" * 70)
        
        print(f"\nℹ️  Token valid for: {expires_in // 60} minutes")
        print("\n📝 Copy this into your terraform.tfvars file:")
        print(f'\nspotify_api_key = "{access_token}"\n')
        print("=" * 70)
        
    except Exception as e:
        print(f"\n❌ Error: {e}")
        if hasattr(e, 'response'):
            print(f"Details: {e.response.text}")

if __name__ == "__main__":
    try:
        import requests
    except ImportError:
        print("❌ Error: 'requests' library required")
        print("Install with: pip install requests")
        exit(1)
    
    get_token()