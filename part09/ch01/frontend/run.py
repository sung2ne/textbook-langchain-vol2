import subprocess
import sys
from pathlib import Path


def run_frontend():
    """프론트엔드 실행"""
    # 어느 폴더에서 실행해도 이 파일 옆의 streamlit_app.py를 찾는다
    app_path = Path(__file__).parent / "streamlit_app.py"

    subprocess.run([
        sys.executable, "-m", "streamlit", "run",
        str(app_path),
        "--server.port", "8501",
        "--server.address", "localhost"
    ])


if __name__ == "__main__":
    run_frontend()
