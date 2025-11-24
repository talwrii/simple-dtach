#!/usr/bin/env python3

import os
import sys
import subprocess
import argparse
from pathlib import Path

def get_session_dir():
    """Get the session directory, preferring XDG_RUNTIME_DIR"""
    runtime_dir = os.environ.get('XDG_RUNTIME_DIR', '/tmp')
    return Path(runtime_dir) / 'simple-dtach-sessions'

def list_sessions():
    """List all active sessions"""
    session_dir = get_session_dir()
    if not session_dir.exists():
        print("No active sessions")
        return
    
    sessions = [f.name for f in session_dir.iterdir() if f.is_socket()]
    if sessions:
        print("Active sessions:")
        for session in sorted(sessions):
            print(f"  {session}")
    else:
        print("No active sessions")

def attach_or_create_session(session_name, command=None):
    """Attach to existing session or create new one"""
    session_dir = get_session_dir()
    session_dir.mkdir(parents=True, exist_ok=True)
    socket_path = session_dir / session_name
    
    if command:
        # Create/attach with specific command
        print(f"Starting '{session_name}' with command: {' '.join(command)}")
        subprocess.run(['dtach', '-A', str(socket_path)] + command)
    else:
        # Just attach or create with bash
        if socket_path.exists():
            print(f"Attaching to '{session_name}'... (Ctrl+\\ to detach)")
            subprocess.run(['dtach', '-a', str(socket_path)])
        else:
            print(f"Session '{session_name}' doesn't exist. Creating with bash...")
            subprocess.run(['dtach', '-A', str(socket_path), 'bash'])

def main():
    parser = argparse.ArgumentParser(
        description='Simple dtach wrapper for persistent sessions',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  sdetach                           - attach to 'default' session (creates if needed)
  sdetach lyrics                    - attach to 'lyrics' session (creates if needed)
  sdetach lyrics python server.py  - create 'lyrics' session running server
  sdetach --list                    - show active sessions  
        """
    )
    
    parser.add_argument('--list', '-l', action='store_true', help='List active sessions')
    parser.add_argument('session', nargs='?', help='Session name (default: "default")')
    parser.add_argument('command', nargs='*', help='Command to run in session')
    
    if len(sys.argv) == 1:
        # No arguments - use default session
        attach_or_create_session('default')
        return
    
    args = parser.parse_args()
    
    if args.list:
        list_sessions()
    else:
        session_name = args.session or 'default'
        command = args.command if args.command else None
        attach_or_create_session(session_name, command)

if __name__ == '__main__':
    main()