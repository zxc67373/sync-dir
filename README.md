# sync_both.py

服务器间双向文件夹同步工具，使用 rsync + sshpass 实现服务器之间的文件夹同步。

## 安装依赖

```bash
apt update
apt install -y sshpass rsync python3
```

## 使用方法

```bash
python3 sync_both.py \
  --local-dir /root/.claude \
  --remote-ip <远程IP> \
  --remote-user root \
  --remote-pass <密码> \
  --remote-dir /root/.claude
```

## 示例

同步到 B 服务器 (101.96.214.160):
```bash
python3 sync_both.py \
  --local-dir /root/.claude \
  --remote-ip 101.96.214.160 \
  --remote-user root \
  --remote-pass "你的B服务器密码" \
  --remote-dir /root/.claude
```

同步到 A 服务器 (39.104.23.13):
```bash
python3 sync_both.py \
  --local-dir /root/.claude \
  --remote-ip 39.104.23.13 \
  --remote-user root \
  --remote-pass "你的A服务器密码" \
  --remote-dir /root/.claude
```

## 参数说明

| 参数 | 说明 | 必填 |
|------|------|------|
| `--local-dir` | 本地目录路径 | 是 |
| `--remote-ip` | 远程服务器 IP | 是 |
| `--remote-user` | 远程用户名，默认 root | 否 |
| `--remote-pass` | 远程服务器密码 | 是 |
| `--remote-dir` | 远程目录路径 | 是 |
| `--interval` | 同步间隔(秒)，默认0表示只执行一次 | 否 |

## 注意事项

- ⚠️ 密码会出现在命令历史中，建议使用 SSH 密钥认证替代
- 同步会双向进行：本地→远程 和 远程→本地
- 使用 `--delete` 参数，会删除目标端不存在于源端的文件

## 定时同步

使用 `--interval` 参数设置同步间隔（秒）：

```bash
# 每60秒同步一次
python3 sync_both.py \
  --local-dir /root/.claude \
  --remote-ip 101.96.214.160 \
  --remote-user root \
  --remote-pass "你的密码" \
  --remote-dir /root/.claude \
  --interval 60
```# sync-dir
