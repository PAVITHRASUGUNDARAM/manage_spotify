#!/usr/bin/env python3
"""
Spotify Auth Proxy for Terraform Provider
Runs on port 8080 to work with existing Spotify redirect URI
"""

import http.server
import socketserver
import urllib.parse
import webbrowser
import base64
import requests
import json
import threading
from urllib.parse import urlparse, parse_qs

# ============================================
# CONFIGURATION - ADD YOUR CREDENTIALS HERE
# ============================================
CLIENT_ID = "af55a452420143948b7bb8b91be2e4f9"
CLIENT_SECRET = "f48acd022aeb4143a41132e52693df19"
# ============================================

PORT = 8080
REDIRECT_URI = f"http://127.0.0.1:{PORT}/callback"

# Store the token globally so Terraform can access it
stored_token = None

class SpotifyAuthHandler(http.server.BaseHTTPRequestHandler):
    """Handles Spotify OAuth flow for Terraform"""
    
    def do_GET(self):
        global stored_token
        parsed_path = urlparse(self.path)
        path = parsed_path.path
        
        print(f"[REQUEST] GET {path}")
        print(f"[HEADERS] {dict(self.headers)}")
        
        # Root endpoint - show instructions
        if path == '/' or path == '/authorize':
            self.handle_authorize()
        
        # Callback from Spotify
        elif path == '/callback':
            self.handle_callback(parsed_path)
        
        # Set token endpoint
        elif path == '/set_token':
            self.handle_set_token()
        
        # API Key endpoint - catch all paths
        else:
            if stored_token:
                print(f"[RESPONSE] Sending token to Terraform (GET)")
                self.send_response(200)
                self.send_header('Content-type', 'application/json')
                self.send_header('Access-Control-Allow-Origin', '*')
                self.end_headers()
                token_response = json.dumps({"access_token": stored_token})
                self.wfile.write(token_response.encode())
            else:
                print(f"[ERROR] No token available")
                self.send_response(400)
                self.send_header('Content-type', 'text/html')
                self.end_headers()
                html = b"""
                <html><body>
                <h1>No Token Available</h1>
                <p>Please authorize first at <a href="/authorize">http://127.0.0.1:8080/authorize</a></p>
                </body></html>
                """
                self.wfile.write(html)
    
    def do_POST(self):
        """Handle POST requests from Terraform provider"""
        global stored_token
        parsed_path = urlparse(self.path)
        path = parsed_path.path
        
        # Read the request body
        content_length = int(self.headers.get('Content-Length', 0))
        body = self.rfile.read(content_length) if content_length > 0 else b''
        
        print(f"[REQUEST] POST {path}")
        if body:
            print(f"[BODY] {body.decode('utf-8', errors='ignore')[:200]}")
        
        # Terraform provider may POST to various endpoints
        # Handle all common paths
        if stored_token:
            print(f"[RESPONSE] Sending token to Terraform")
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.send_header('Access-Control-Allow-Origin', '*')
            self.end_headers()
            token_response = json.dumps({"access_token": stored_token})
            self.wfile.write(token_response.encode())
        else:
            print(f"[ERROR] No token available for Terraform")
            self.send_response(400)
            self.send_header('Content-type', 'application/json')
            self.end_headers()
            error_msg = json.dumps({
                "error": "No token available",
                "message": "Please authorize first at http://127.0.0.1:8080/authorize"
            })
            self.wfile.write(error_msg.encode())
    
    def handle_authorize(self):
        """Redirect to Spotify authorization"""
        scopes = "playlist-modify-public playlist-modify-private playlist-read-private user-read-email user-library-read"
        auth_params = {
            'client_id': CLIENT_ID,
            'response_type': 'code',
            'redirect_uri': REDIRECT_URI,
            'scope': scopes,
            'show_dialog': 'false'
        }
        auth_url = f"https://accounts.spotify.com/authorize?{urllib.parse.urlencode(auth_params)}"
        
        print(f"[REDIRECT] Sending to Spotify authorization...")
        
        # Redirect to Spotify
        self.send_response(302)
        self.send_header('Location', auth_url)
        self.end_headers()
    
    def handle_callback(self, parsed_path):
        """Handle callback from Spotify"""
        global stored_token
        params = parse_qs(parsed_path.query)
        
        if 'error' in params:
            print(f"[ERROR] Authorization failed: {params['error'][0]}")
            self.send_error_page(f"Authorization failed: {params['error'][0]}")
            return
        
        if 'code' not in params:
            print("[ERROR] No authorization code received")
            self.send_error_page("No authorization code received")
            return
        
        auth_code = params['code'][0]
        print(f"[SUCCESS] Authorization code received")
        
        # Exchange code for token
        try:
            token = self.exchange_code_for_token(auth_code)
            stored_token = token
            print(f"[SUCCESS] Token obtained and stored")
            self.send_success_page(token)
        except Exception as e:
            print(f"[ERROR] Token exchange failed: {str(e)}")
            self.send_error_page(f"Token exchange failed: {str(e)}")
    
    def handle_set_token(self):
        """Handle setting token via POST request"""
        global stored_token
        
        # Read the request body
        content_length = int(self.headers.get('Content-Length', 0))
        body = self.rfile.read(content_length) if content_length > 0 else b''
        
        if body:
            # Try to parse as form data
            try:
                from urllib.parse import parse_qs
                params = parse_qs(body.decode('utf-8'))
                if 'token' in params:
                    stored_token = params['token'][0]
                    print(f"[SUCCESS] Token set via /set_token endpoint")
                    self.send_response(200)
                    self.send_header('Content-type', 'application/json')
                    self.end_headers()
                    response = json.dumps({"status": "success", "message": "Token set successfully"})
                    self.wfile.write(response.encode())
                    return
            except Exception as e:
                print(f"[ERROR] Failed to parse token: {e}")
        
        # If we get here, there was an error
        self.send_response(400)
        self.send_header('Content-type', 'application/json')
        self.end_headers()
        error_response = json.dumps({"error": "Invalid token data"})
        self.wfile.write(error_response.encode())
    
    def exchange_code_for_token(self, auth_code):
        """Exchange authorization code for access token"""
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
        
        print(f"[REQUEST] Exchanging code for token...")
        response = requests.post(token_url, headers=headers, data=data)
        response.raise_for_status()
        return response.json()['access_token']
    
    def send_success_page(self, token):
        """Display success page with token"""
        self.send_response(200)
        self.send_header('Content-type', 'text/html')
        self.end_headers()
        
        html = f"""
        <html>
        <head>
            <title>Authorization Successful</title>
            <style>
                body {{
                    font-family: 'Segoe UI', Arial, sans-serif;
                    max-width: 900px;
                    margin: 50px auto;
                    padding: 30px;
                    background: linear-gradient(135deg, #1DB954 0%, #1ed760 100%);
                    color: white;
                }}
                .container {{
                    background: rgba(0,0,0,0.3);
                    padding: 40px;
                    border-radius: 15px;
                    box-shadow: 0 8px 32px rgba(0,0,0,0.3);
                }}
                h1 {{
                    margin-top: 0;
                    font-size: 2.5em;
                }}
                .token-container {{
                    background: white;
                    color: black;
                    padding: 20px;
                    border-radius: 8px;
                    margin: 25px 0;
                    word-break: break-all;
                    font-family: 'Courier New', monospace;
                    font-size: 14px;
                    max-height: 150px;
                    overflow-y: auto;
                }}
                .instructions {{
                    background: rgba(0,0,0,0.4);
                    padding: 20px;
                    border-radius: 8px;
                    margin-top: 25px;
                    line-height: 1.8;
                }}
                button {{
                    background: white;
                    color: #1DB954;
                    border: none;
                    padding: 12px 30px;
                    font-size: 16px;
                    font-weight: bold;
                    border-radius: 25px;
                    cursor: pointer;
                    margin: 10px 5px;
                    transition: all 0.3s;
                }}
                button:hover {{
                    background: #f0f0f0;
                    transform: scale(1.05);
                }}
                code {{
                    background: rgba(0,0,0,0.3);
                    padding: 2px 8px;
                    border-radius: 4px;
                    font-family: 'Courier New', monospace;
                }}
                .status {{
                    background: rgba(255,255,255,0.2);
                    padding: 15px;
                    border-radius: 8px;
                    margin-top: 20px;
                    font-weight: bold;
                }}
            </style>
        </head>
        <body>
            <div class="container">
                <h1>Authorization Successful!</h1>
                <p style="font-size: 1.2em;">Your Spotify API token has been generated and stored.</p>
                
                <h2>Your API Token:</h2>
                <div class="token-container" id="token">{token}</div>
                <button onclick="copyToken()">Copy Token</button>
                <button onclick="openTfvars()">Instructions</button>
                
                <div class="instructions">
                    <h3>Next Steps to Use with Terraform:</h3>
                    <ol style="text-align: left; line-height: 2;">
                        <li><strong>Copy the token</strong> above (click the Copy button)</li>
                        <li>Open <code>terraform.tfvars</code> in your editor</li>
                        <li>Update this line: <code>spotify_api_key = "paste_token_here"</code></li>
                        <li>Save the file</li>
                        <li><strong>Keep this server running!</strong> (Don't close the terminal)</li>
                        <li>Run <code>terraform apply</code> in your other terminal</li>
                    </ol>
                </div>
                
                <div class="status">
                    Server Status: Running on port {PORT}<br>
                    Token stored and ready for Terraform
                </div>
                
                <p style="margin-top: 30px; font-size: 0.9em; opacity: 0.8;">
                    Important: Keep this browser tab and the terminal window open while using Terraform.
                </p>
            </div>
            
            <script>
                function copyToken() {{
                    const token = document.getElementById('token').textContent;
                    navigator.clipboard.writeText(token).then(() => {{
                        alert('Token copied to clipboard!\\n\\nNow paste it into your terraform.tfvars file.');
                    }}, () => {{
                        alert('Failed to copy. Please select and copy manually.');
                    }});
                }}
                
                function openTfvars() {{
                    alert('Open terraform.tfvars and update:\\n\\nspotify_api_key = "' + document.getElementById('token').textContent + '"');
                }}
            </script>
        </body>
        </html>
        """
        self.wfile.write(html.encode())
    
    def send_error_page(self, error_message):
        """Display error page"""
        self.send_response(400)
        self.send_header('Content-type', 'text/html')
        self.end_headers()
        
        html = f"""
        <html>
        <head><title>Error</title></head>
        <body style="font-family: Arial; text-align: center; padding: 50px; background: #ff4444; color: white;">
            <h1>Error</h1>
            <p style="font-size: 18px;">{error_message}</p>
            <p><a href="/authorize" style="color: white; text-decoration: underline;">Try again</a></p>
        </body>
        </html>
        """
        self.wfile.write(html.encode())
    
    def log_message(self, format, *args):
        """Custom logging"""
        # Only log important messages
        pass

def main():
    global CLIENT_ID, CLIENT_SECRET
    
    print("=" * 70)
    print("Spotify Auth Proxy for Terraform")
    print("=" * 70)
    
    # Validate configuration
    if CLIENT_ID == "your_client_id_here" or CLIENT_SECRET == "your_client_secret_here":
        print("\nERROR: Please update CLIENT_ID and CLIENT_SECRET in the script!")
        print("\nHow to get them:")
        print("1. Go to: https://developer.spotify.com/dashboard")
        print("2. Click on your app")
        print("3. Copy the Client ID")
        print("4. Click 'Settings' > 'View client secret' and copy it")
        print("5. Edit auth_proxy.py and paste them at lines 21-22")
        return
    
    print(f"\nConfiguration loaded")
    print(f"Client ID: {CLIENT_ID[:20]}...")
    print(f"Redirect URI: {REDIRECT_URI}")
    
    # Check if redirect URI is configured in Spotify
    print("\nIMPORTANT: Verify this redirect URI is in your Spotify app:")
    print(f"   {REDIRECT_URI}")
    print("   Dashboard: https://developer.spotify.com/dashboard > Your App > Settings")
    
    try:
        # Use ThreadingTCPServer for better handling
        class ThreadedTCPServer(socketserver.ThreadingMixIn, socketserver.TCPServer):
            allow_reuse_address = True
        
        with ThreadedTCPServer(("0.0.0.0", PORT), SpotifyAuthHandler) as httpd:
            print(f"\nServer is running at http://127.0.0.1:{PORT}")
            print("\n" + "=" * 70)
            print("USAGE INSTRUCTIONS:")
            print("=" * 70)
            print(f"1. Visit: http://127.0.0.1:{PORT}/authorize")
            print("2. Authorize the Spotify app")
            print("3. Copy the API key from the success page")
            print("4. Add it to terraform.tfvars")
            print("5. Keep this terminal open and run 'terraform apply'")
            print("=" * 70)
            
            # Auto-open browser
            def open_browser():
                import time
                time.sleep(1)
                print("\nOpening browser...")
                webbrowser.open(f"http://127.0.0.1:{PORT}/authorize")
            
            browser_thread = threading.Thread(target=open_browser)
            browser_thread.daemon = True
            browser_thread.start()
            
            print("\nServer is running. Press Ctrl+C to stop.\n")
            httpd.serve_forever()
            
    except OSError as e:
        if "address already in use" in str(e).lower():
            print(f"\nError: Port {PORT} is already in use!")
            print("\nSolutions:")
            print("1. Close the other program using port 8080")
            print("2. Or change PORT to 8081 in this script")
        else:
            print(f"\nError: {e}")
    except KeyboardInterrupt:
        print("\n\nServer stopped gracefully.")
        print("You can restart it anytime with: python auth_proxy.py")

if __name__ == "__main__":
    try:
        import requests
    except ImportError:
        print("Error: 'requests' library required")
        print("Install with: pip install requests")
        exit(1)
    
    main()