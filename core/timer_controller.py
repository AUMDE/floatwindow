import winsound
from PyQt5.QtCore import *
import random



class TimerController():
    def __init__(self, time_label):
    # ======================
    # 计时器功能（核心代码）
    # ======================
        self.time_label = time_label
        self.is_timing = True
        self.timer = QTimer()          # 创建计时器
        self.remaining = 0              # 剩余秒数
        self.timer.timeout.connect(self.update_time) 
    # ----------------------
    # 随机 3~5 分钟 = 180~300 秒
    # ----------------------


    # ----------------------
    # 每秒更新剩余时间
    # ----------------------
    def update_time(self):
        self.remaining -= 1
        # 转成分:秒
        minutes = self.remaining // 60
        seconds = self.remaining % 60
        self.time_label.setText(f"{minutes:02d}:{seconds:02d}")

        # 时间到！
        if self.remaining <= 0:
            self.timer.stop()
            self.is_timing = False
            self.time_label.setText("✅ 时间到！")
            
            # ======================
            # 播放“叮”一声（关键）
            # ======================
            winsound.Beep(800, 300)
        

    def start_random_timer(self):
        self.is_timing = True
        seconds = random.randint(300, 420)  # 3-5分钟
        self.remaining = seconds
        #这个地方要优化一下，直接显示剩余时间，不用等1秒后才显示
        self.update_time()  # 立即更新显示剩余时间
        self.timer.start(1000)  # 1000ms = 1秒
    