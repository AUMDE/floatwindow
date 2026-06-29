import sys
from PyQt5.QtWidgets import *
from PyQt5.QtCore import *
from PyQt5.QtGui import *
import random
import winsound
from core.timer_controller import TimerController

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

        self.timer = TimerController(self.time_label)



        self.close_btn = QPushButton("关闭")
        self.close_btn.clicked.connect(self.close)
        
        layout.addWidget(self.time_label)
        layout.addWidget(self.close_btn)
        self.setLayout(layout)

        # 拖动功能
        self.moving = False
        self.offset = None


        self.timer.start_random_timer()


    # 鼠标按下(当事件发生时，自动被调用，下面的也是一样)
    def mousePressEvent(self, event):
        if event.button() == Qt.LeftButton:
                self.offset = event.globalPos() - self.pos()

    # 鼠标拖动
    def mouseMoveEvent(self, event):

        if self.offset:
            self.moving = True
            self.move(event.globalPos() - self.offset)

    # 鼠标松开
    def mouseReleaseEvent(self, event):
        if event.button() == Qt.LeftButton:
            if self.timer.is_timing == False and self.moving == False:
                self.timer.start_random_timer()
            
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



