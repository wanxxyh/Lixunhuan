"""问候模块（测试用）。"""


def hello(name: str) -> str:
    """返回一句问候语。"""
    if not name:
        raise ValueError("name 不能为空")
    return f"你好，{name}！"