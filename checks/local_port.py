import socket

from utils.result import fail_result, pass_result


def check_local_port():
    name = "检查 127.0.0.1:57321"
    host = "127.0.0.1"
    port = 57321

    try:
        with socket.create_connection((host, port), timeout=1):
            return pass_result(
                name,
                "127.0.0.1:57321 正在监听。",
                detail=f"{host}:{port}",
            )
    except OSError:
        return fail_result(
            name,
            "127.0.0.1:57321 当前没有监听。",
            "请确认相关本地服务或 Codex 组件已经启动，然后重新运行诊断。",
            detail=f"{host}:{port}",
        )

