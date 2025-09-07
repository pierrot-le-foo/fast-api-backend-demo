#!/usr/bin/env python3
"""Startup script for the FastAPI demo application."""

import subprocess
import sys
import os
from pathlib import Path

def main():
    """Main startup function."""
    print("🚀 Starting FastAPI Backend Demo...")
    
    # Get the demo directory
    demo_dir = Path(__file__).parent
    
    # Set environment variables for demo
    os.environ.setdefault("SECRET_KEY", "demo-secret-key-change-in-production")
    os.environ.setdefault("DEBUG", "true")
    
    print("📦 Installing dependencies with uv...")
    try:
        subprocess.run(
            ["uv", "pip", "install", "-e", "."],
            cwd=demo_dir,
            check=True
        )
        print("✅ Dependencies installed successfully")
    except subprocess.CalledProcessError:
        print("❌ Failed to install dependencies")
        print("💡 Make sure 'uv' is installed: pip install uv")
        return 1
    except FileNotFoundError:
        print("❌ 'uv' command not found")
        print("💡 Install uv first: pip install uv")
        return 1
    
    # Create sample data
    print("📊 Creating sample data...")
    try:
        subprocess.run(
            ["python", "scripts/create_sample_data.py"],
            cwd=demo_dir,
            check=True
        )
    except subprocess.CalledProcessError:
        print("⚠️ Failed to create sample data, continuing anyway...")
    
    print("🌐 Starting the server...")
    print("📝 API Documentation will be available at: http://localhost:8000/docs")
    print("🔄 Alternative docs at: http://localhost:8000/redoc")
    print("❤️ Health check at: http://localhost:8000/health")
    print("\n🔑 Demo credentials:")
    print("   Username: demo_user")
    print("   Password: demopassword123")
    print("\n🛑 Press Ctrl+C to stop the server\n")
    
    try:
        subprocess.run(
            ["uvicorn", "app.main:app", "--reload", "--host", "0.0.0.0", "--port", "8000"],
            cwd=demo_dir,
            check=True
        )
    except KeyboardInterrupt:
        print("\n\n👋 Server stopped. Thank you for trying the FastAPI demo!")
        return 0
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to start server: {e}")
        return 1

if __name__ == "__main__":
    sys.exit(main())
