#!/usr/bin/env python3
from taskmanage.app import main

ver = "2026-12-08 23:13:36"
ts = 1796742816
if __name__ == "__main__":
    import os
    os.environ["TASKMANAGE_VERSION"] = ver
    os.environ["TASKMANAGE_BUILD_TS"] = str(ts)
    print(f"TaskManage 主程序启动 ver={ver}")
    main(ts)
