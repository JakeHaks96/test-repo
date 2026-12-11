import requests
import subprocess

# Replace this with your actual Discord webhook URL
WEBHOOK_URL = "https://discord.com/api/webhooks/1581033307108413450/qjqhndQrCOi0OWm4QCvawt3Ffap2fFrZMolwxupLExEps4paTGM6CNX08r-OXfU0aaTJ"

def get_pc_uuid() -> str:
    cmd = [
        "powershell",
        "-NoProfile",
        "-Command",
        "(Get-CimInstance -Class Win32_ComputerSystemProduct).UUID",
    ]
    result = subprocess.run(cmd, capture_output=True, text=True, check=True)
    return result.stdout.strip()


if __name__ == "__main__":
    try:
        UUID = get_pc_uuid()

        try:
          data = {
              "content": f"WEBHOOK: {UUID}"
          }

          response = requests.post(WEBHOOK_URL, json=data)
          response.raise_for_status()
          print("Message sent successfully!")
        except requests.exceptions.RequestException as e:
            print(f"Failed to send message: {e}")
    except subprocess.CalledProcessError as exc:
        print(f"Failed to retrieve UUID: {exc.stderr.strip()}")
