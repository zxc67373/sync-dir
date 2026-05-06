import subprocess
import sys
import argparse
import time

def rsync_sync(src, dst, host, user, password, remote_dir):
    """
    使用 rsync + sshpass 同步文件，支持密码认证
    """
    cmd = [
        "sshpass", "-p", password,
        "rsync", "-avz", "--delete",
        "-e", "ssh -o StrictHostKeyChecking=no",
        f"{src}",
        f"{user}@{host}:{remote_dir}"
    ]
    try:
        subprocess.run(cmd, check=True, capture_output=True, text=True)
        print(f"✅ 同步成功: {src} -> {host}:{remote_dir}")
    except Exception as e:
        print(f"❌ 同步失败: {e}")

def main():
    parser = argparse.ArgumentParser(description="双向同步服务器文件夹")
    parser.add_argument("--local-dir", required=True, help="本地目录，例如 /root/.claude")
    parser.add_argument("--remote-ip", required=True, help="远程服务器IP")
    parser.add_argument("--remote-user", default="root", help="远程用户，默认root")
    parser.add_argument("--remote-pass", required=True, help="远程密码")
    parser.add_argument("--remote-dir", required=True, help="远程目录，例如 /root/.claude")
    parser.add_argument("--interval", type=int, default=0, help="同步间隔时间(秒)，默认0表示只执行一次")
    
    args = parser.parse_args()

    local_dir = args.local_dir
    remote_ip = args.remote_ip
    remote_user = args.remote_user
    remote_pass = args.remote_pass
    remote_dir = args.remote_dir
    interval = args.interval

    # 确保目录结尾带 /
    if not local_dir.endswith("/"):
        local_dir += "/"
    if not remote_dir.endswith("/"):
        remote_dir += "/"

    print("=" * 50)
    print("开始双向同步...")
    print("=" * 50)

    while True:
        # 1. 本地 → 远程
        rsync_sync(local_dir, remote_dir, remote_ip, remote_user, remote_pass, remote_dir)

        # 2. 远程 → 本地
        rsync_sync(f"{remote_user}@{remote_ip}:{remote_dir}", local_dir, remote_ip, remote_user, remote_pass, local_dir)

        if interval <= 0:
            break

        print(f"等待 {interval} 秒后进行下一次同步...")
        time.sleep(interval)

    print("=" * 50)
    print("✅ 双向同步完成！")
    print("=" * 50)

if __name__ == "__main__":
    main()
