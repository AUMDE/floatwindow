import sys
from PyQt5.QtWidgets import *
from PyQt5.QtCore import *
from PyQt5.QtGui import *
import random
import winsound

class FloatWindow(QWidget):
    def __init__(self):
        super().__init__()
        # 窗口基础设置
        self.setWindowTitle("悬浮窗")
        self.setFixedSize(300, 200)  # 宽、高

        # 置顶 + 无边框 + 不在任务栏显示
        self.setWindowFlags(
            Qt.WindowStaysOnTopHint |  # 永远置顶
            Qt.FramelessWindowHint |   # 无边框
            Qt.Tool                    # 不显示在任务栏
        )
        self.setAttribute(Qt.WA_TranslucentBackground)  # 透明背景

        # 样式（可自己改颜色、字体）
        self.setStyleSheet("""
            QWidget {
                background-color: rgba(30, 30, 30, 180);
                border-radius: 10px;
            }
            QLabel {
                color: white;
                font-size: 80px;
            }
            QPushButton {
                color: white;
                background-color: rgba(255,60,60,180);
                border-radius: 5px;
                padding: 3px;
            }
        """)

        # 布局
        layout = QVBoxLayout()

        # 显示剩余时间
        self.time_label = QLabel("准备开始计时...")
        self.time_label.setAlignment(Qt.AlignCenter)
        
        self.close_btn = QPushButton("关闭")
        self.close_btn.clicked.connect(self.close)
        
        layout.addWidget(self.time_label)
        layout.addWidget(self.close_btn)
        self.setLayout(layout)

        # 拖动功能
        self.moving = False
        self.offset = None

        # ======================
        # 计时器功能（核心代码）
        # ======================
        self.is_timing = True
        self.timer = QTimer()          # 创建计时器
        self.timer.timeout.connect(self.update_time)  # 每秒触发一次
        self.remaining = 0              # 剩余秒数

        self.start_random_timer()       # 启动随机计时

    # ----------------------
    # 随机 3~5 分钟 = 180~300 秒
    # ----------------------
    def start_random_timer(self):
        self.is_timing = True
        seconds = random.randint(180, 300)  # 3-5分钟
        self.remaining = seconds
        #这个地方要优化一下，直接显示剩余时间，不用等1秒后才显示
        self.update_time()  # 立即更新显示剩余时间
        self.timer.start(1000)  # 1000ms = 1秒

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
    # 鼠标按下(当事件发生时，自动被调用，下面的也是一样)
    def mousePressEvent(self, event):
        if event.button() == Qt.LeftButton:
            if self.is_timing == False:
                self.start_random_timer()
            else:
                self.moving = True
                self.offset = event.globalPos() - self.pos()

    # 鼠标拖动
    def mouseMoveEvent(self, event):
        if self.moving and self.offset:
            self.move(event.globalPos() - self.offset)

    # 鼠标松开
    def mouseReleaseEvent(self, event):
        self.moving = False
        

    # 关闭事件
    def closeEvent(self, event):
        QApplication.quit()  # 关闭应用程序
        event.accept()

if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = FloatWindow()
    window.show()
    sys.exit(app.exec_())