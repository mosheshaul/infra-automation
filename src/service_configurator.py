import subprocess
from src.logger import logger

def configure_nginx():
    try:
        subprocess.run(
            ["bash", "scripts/configure_nginx.sh"],
            check=True
        )
        logger.info("NGINX setup completed.")

    except subprocess.CalledProcessError as e:
        logger.error(f"NGINX setup failed: {e}")
        print(f"NGINX setup failed: {e}\n")

if __name__ == "__main__":
    configure_nginx()
