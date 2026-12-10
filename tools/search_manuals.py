"""从工具目录启动问答，调用 app/main.py 的入口。"""

import sys
from pathlib import Path


if __name__ == "__main__":
    project_dir = Path(__file__).resolve().parents[1]
    sys.path.insert(0, str(project_dir))

    from app.main import main

    main()
