import subprocess
def main():
    # 使用 uv 运行 uvicorn 启动 FastAPI 应用
    cmd = [
        "uv", "run", "uvicorn", "app.main:app",
        "--host", "0.0.0.0",
        "--port", "9300",
        "--reload"
    ]
    subprocess.run(cmd)


if __name__ == "__main__":
    main()
