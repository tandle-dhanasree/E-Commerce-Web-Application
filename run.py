import sys
import subprocess

def main():
    print("=" * 60)
    print("      E-COMMERCE FLASK APPLICATION RUNNER      ")
    print("=" * 60)
    print("\nStarting the server...")
    print("\nOnce the server starts, you can access the application at:")
    print("   -> http://127.0.0.1:5000/\n")
    print("Default Login Credentials:")
    print("   1. Administrator:")
    print("      - Username: admin")
    print("      - Password: admin123")
    print("   2. Customer:")
    print("      - Username: customer")
    print("      - Password: customer123")
    print("=" * 60)
    print()
    
    # Run app.py
    try:
        subprocess.run([sys.executable, "app.py"])
    except KeyboardInterrupt:
        print("\nStopping server. Goodbye!")

if __name__ == "__main__":
    main()
