import json 
import time 
import importlib 
from apscheduler.schedulers.background import BackgroundScheduler


import sys, os 

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# 把项目根目录加入 sys.path
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)
from logger import setup_logger  # 你放 setup_logger 的地方
logger = setup_logger("scheduler")

# 手动实现 import_string
def import_string(dotted_path):
    module_path, attr_name = dotted_path.split(":")
    module = importlib.import_module(module_path)
    return getattr(module, attr_name)

import pathlib

TASK_FILE = "schedular/tasks.json"

def load_tasks():
    try:
        with open(TASK_FILE, encoding="utf-8") as f:
            tasks = json.load(f)
        logger.info(f"✓ 成功加载 {len(tasks)} 个任务配置")
        return tasks
    except Exception as e:
        logger.error(f"✗ 加载 tasks.json 失败: {e}")
        return []

def add_tasks(scheduler, tasks):
    for task in tasks:
        try:
            func = import_string(task["func"])
            kwargs = {k: v for k, v in task.items() if k not in ["func"]}
            scheduler.add_job(func=func, **kwargs)
            logger.info(f"✓ 成功添加任务: {task['id']}")
        except Exception as e:
            logger.error(f"✗ 添加任务 {task.get('id', '?')} 失败: {e}")

def main():
    scheduler = BackgroundScheduler()
    tasks = load_tasks()
    add_tasks(scheduler, tasks)

    scheduler.start()
    logger.info("✓ 调度器启动成功（后台运行中）")

    try:
        while True:
            time.sleep(10)
    except (KeyboardInterrupt, SystemExit):
        scheduler.shutdown()
        logger.info("✓ 调度器安全关闭")

if __name__ == "__main__":
    main()
