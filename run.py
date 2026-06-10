import sys
import time
import subprocess
from pathlib import Path

def main():
    root_dir = Path(__file__).resolve().parent
    backend_dir = root_dir / "backend"
    frontend_dir = root_dir / "frontend"

    print("=" * 60)
    print("      VORTEXPLAY PLATFORM LAUNCHER (ONEPLAY CLONE)")
    print("=" * 60)
    print(f"Project Directory: {root_dir}")
    print("Starting Django Backend Server on http://127.0.0.1:8000/api/")
    print("Starting Flask Frontend Server on http://127.0.0.1:5001/")
    print("-" * 60)

    # Spawn Django
    django_cmd = [sys.executable, "manage.py", "runserver", "127.0.0.1:8000"]
    django_proc = subprocess.Popen(
        django_cmd,
        cwd=str(backend_dir),
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
        bufsize=1
    )

    # Give Django a second to start
    time.sleep(2)

    # Spawn Flask
    flask_cmd = [sys.executable, "app.py"]
    flask_proc = subprocess.Popen(
        flask_cmd,
        cwd=str(frontend_dir),
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
        bufsize=1
    )

    print("Both servers are now running in the background.")
    print("-> Press Ctrl+C to terminate both servers.")
    print("-" * 60)

    try:
        # Loop and output logs from both processes
        while True:
            # Check if processes are alive
            django_exit = django_proc.poll()
            flask_exit = flask_proc.poll()

            if django_exit is not None:
                print(f"[Django Backend Terminated with exit code {django_exit}]")
                break
            if flask_exit is not None:
                print(f"[Flask Frontend Terminated with exit code {flask_exit}]")
                break

            # Read available output from Django
            # Using non-blocking check
            django_line = django_proc.stdout.readline() if django_proc.stdout else ""
            if django_line:
                print(f"[Backend] {django_line.strip()}")

            flask_line = flask_proc.stdout.readline() if flask_proc.stdout else ""
            if flask_line:
                print(f"[Frontend] {flask_line.strip()}")

            time.sleep(0.01)

    except KeyboardInterrupt:
        print("\nTerminating servers gracefully...")
    finally:
        django_proc.terminate()
        flask_proc.terminate()
        django_proc.wait()
        flask_proc.wait()
        print("Servers stopped successfully.")

if __name__ == "__main__":
    main()
