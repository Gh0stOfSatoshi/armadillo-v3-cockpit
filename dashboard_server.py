#!/usr/bin/env python3
"""
dashboard_server.py
Lead Systems Developer: Unified http.server API and Dashboard Controller

A standard, zero-dependency Python web server hosting the interactive
3D concentric retraction simulator and bridging our backend SQL ledgers, 
sourcing scrapers, and geometric spec validators. Designed for Replit.
"""

import http.server
import socketserver
import json
import os
import urllib.parse
from datetime import datetime
import uuid

# Core logic imports
import axio_scraper
import pre_order_ledger
import parametric_geometry

PORT = 8000

class DashboardHandler(http.server.SimpleHTTPRequestHandler):
    
    def log_message(self, format, *args):
        # Override to suppress standard console noise during session runtime
        pass

    def do_GET(self):
        parsed_url = urllib.parse.urlparse(self.path)
        
        # 1. API - Ingest Sourcing Arbitrage Ledger
        if parsed_url.path == '/api/sourcing':
            self.send_response(200)
            self.send_header('Content-Type', 'application/json')
            self.end_headers()
            
            # If arbitrage ledger is not generated, run it on-demand
            if not os.path.exists('arbitrage_opportunities.json'):
                axio_scraper.run_sourcing_audit()
                
            try:
                with open('arbitrage_opportunities.json', 'r') as f:
                    data = json.load(f)
            except Exception:
                data = []
            self.wfile.write(json.dumps(data).encode('utf-8'))
            
        # 2. API - Ingest Pre-Order Operational Gate Status
        elif parsed_url.path == '/api/ledger':
            self.send_response(200)
            self.send_header('Content-Type', 'application/json')
            self.end_headers()
            
            pre_order_ledger.initialize_ledger()
            stats = pre_order_ledger.audit_procurement_gate()
            self.wfile.write(json.dumps(stats).encode('utf-8'))
            
        # 3. API - CAD Parametric Audit Metrics
        elif parsed_url.path == '/api/geometry':
            self.send_response(200)
            self.send_header('Content-Type', 'application/json')
            self.end_headers()
            
            metrics = parametric_geometry.run_parametric_audit()
            self.wfile.write(json.dumps(metrics).encode('utf-8'))
            
        # 4. Standard Dashboard Homepage Ingestion
        elif parsed_url.path in ('/', '/index.html'):
            self.send_response(200)
            self.send_header('Content-Type', 'text/html')
            self.end_headers()
            
            try:
                with open('index.html', 'rb') as f:
                    self.wfile.write(f.read())
            except IOError:
                self.wfile.write(b"Error: index.html not found.")
                
        else:
            # Fallback to default routing directory
            super().do_GET()

    def do_POST(self):
        parsed_url = urllib.parse.urlparse(self.path)
        
        # 1. API - Register New Pre-Order Node
        if parsed_url.path == '/api/register-preorder':
            content_length = int(self.headers.get('Content-Length', 0))
            post_data = self.rfile.read(content_length)
            
            try:
                payload = json.loads(post_data.decode('utf-8'))
                name = payload.get('name', 'Unknown')
                email = payload.get('email', 'unknown@armadillomembers.com')
                deposit = float(payload.get('deposit', 0.0))
                preauth = bool(payload.get('preauth', True))
                corp = bool(payload.get('corp', False))
                
                pre_order_ledger.initialize_ledger()
                order_id = f"ORD-LIVE-{uuid.uuid4().hex[:6].upper()}"
                
                success, status = pre_order_ledger.add_pre_order(
                    order_id=order_id,
                    name=name,
                    email=email,
                    deposit=deposit,
                    pre_auth=preauth,
                    is_corp=corp
                )
                
                response = {
                    "success": success,
                    "message": status,
                    "order_id": order_id
                }
                
                self.send_response(200)
                self.send_header('Content-Type', 'application/json')
                self.end_headers()
                self.wfile.write(json.dumps(response).encode('utf-8'))
                
            except Exception as e:
                self.send_response(400)
                self.end_headers()
                self.wfile.write(json.dumps({"success": False, "message": str(e)}).encode('utf-8'))
                
        # 2. API - Run Ingestion Audit Trigger
        elif parsed_url.path == '/api/scrape':
            self.send_response(200)
            self.send_header('Content-Type', 'application/json')
            self.end_headers()
            
            opportunities = axio_scraper.run_sourcing_audit()
            self.wfile.write(json.dumps({"success": True, "count": len(opportunities)}).encode('utf-8'))
            
        else:
            self.send_response(404)
            self.end_headers()

def run_server():
    # Attempt to initialize clean database models on start
    pre_order_ledger.initialize_ledger()
    if not os.path.exists('arbitrage_opportunities.json'):
        axio_scraper.run_sourcing_audit()
        
    socketserver.TCPServer.allow_reuse_address = True
    with socketserver.TCPServer(("", PORT), DashboardHandler) as httpd:
        print("======================================================================")
        print("      PROJECT ARMADILLO V3: COCKPIT SIMULATOR SERVER ACTIVE")
        print("======================================================================")
        print(f"🚀 Server operational at http://localhost:{PORT}")
        print(f"📁 Servicing local files from {os.getcwd()}")
        print("💡 Portability Mode: 100% Zero-dependency http.server active.")
        print("     Ctrl+C to suspend session runtime execution.")
        print("======================================================================\n")
        
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\nShutting down cockpit simulator server. Session saved.")

if __name__ == '__main__':
    run_server()
