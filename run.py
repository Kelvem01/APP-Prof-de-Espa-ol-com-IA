#!/usr/bin/env python3
"""
Profesora Luna — Ponto de entrada único

Uso:
    python run.py              # Inicia o servidor Flask (porta 8000)
    python run.py --port 5000  # Porta customizada
    python run.py --host 0.0.0.0 --port 8000 --debug
"""

import sys
sys.path.insert(0, 'backend')

from app import create_app

app = create_app()

if __name__ == '__main__':
    import argparse
    parser = argparse.ArgumentParser(description='Profesora Luna — Backend Flask')
    parser.add_argument('--host', default='0.0.0.0', help='Host (default: 0.0.0.0)')
    parser.add_argument('--port', type=int, default=8000, help='Porta (default: 8000)')
    parser.add_argument('--debug', action='store_true', default=True, help='Modo debug')
    args = parser.parse_args()
    app.run(debug=args.debug, host=args.host, port=args.port)
