#!/usr/bin/env python3
"""Check if KlingAI API keys are properly configured."""

import sys
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent / "src"))

try:
    from ai_content.config import get_settings
    
    settings = get_settings()
    kling_settings = settings.kling
    
    print("=" * 60)
    print("KlingAI Configuration Check")
    print("=" * 60)
    
    api_key = kling_settings.api_key
    secret_key = kling_settings.secret_key
    
    print(f"\nKLINGAI_API_KEY: {'SET' if api_key else 'NOT SET'}")
    if api_key:
        print(f"  Value: {api_key[:8]}...{api_key[-4:] if len(api_key) > 12 else '***'}")
        print(f"  Length: {len(api_key)} characters")
    else:
        print("  ERROR: API key is empty!")
    
    print(f"\nKLINGAI_SECRET_KEY: {'SET' if secret_key else 'NOT SET'}")
    if secret_key:
        print(f"  Value: {secret_key[:8]}...{secret_key[-4:] if len(secret_key) > 12 else '***'}")
        print(f"  Length: {len(secret_key)} characters")
    else:
        print("  ERROR: Secret key is empty!")
    
    print(f"\nBase URL: {kling_settings.base_url}")
    print(f"Model: {kling_settings.model}")
    
    if api_key and secret_key:
        print("\n" + "=" * 60)
        print("SUCCESS: Both keys are set!")
        print("=" * 60)
        print("\nIf you're still getting auth errors, check:")
        print("  1. Keys are correct (no extra spaces)")
        print("  2. Keys are from the correct KlingAI account")
        print("  3. Keys have not expired")
        print("  4. .env file is in the project root")
        print("  5. Restart your terminal after adding keys")
    else:
        print("\n" + "=" * 60)
        print("ERROR: Missing required keys!")
        print("=" * 60)
        print("\nTo fix:")
        print("  1. Create/edit .env file in project root")
        print("  2. Add these lines:")
        print("     KLINGAI_API_KEY=your_api_key_here")
        print("     KLINGAI_SECRET_KEY=your_secret_key_here")
        print("  3. Restart your terminal")
    
    print()
    
except Exception as e:
    print(f"ERROR: {e}")
    import traceback
    traceback.print_exc()
