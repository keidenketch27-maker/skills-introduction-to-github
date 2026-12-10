"""Mochi, a little desktop pet that reacts to what you're doing.

Run it with:  python pet.py
Change what it says in personality.py.

Controls:
  - Left-click Mochi: it reacts
  - Drag Mochi: move it anywhere
  - Right-click Mochi: menu (quiet mode, quit)
"""

import ctypes
import math
import random
import sys
import time

from PySide6.QtCore import QPoint, QPointF, QRect, QRectF, Qt, QTimer
from PySide6.QtGui import QAction, QColor, QCursor, QFont, QPainter, QPainterPath, QPen
from PySide6.QtWidgets import QApplication, QMenu, QWidget

import personality as P


def get_active_window_title():
    """Return the title of the window you're using (Windows only).

    This only reads the title text, like "Minecraft" or
    "funny cats - YouTube". It never takes a screenshot.
    """
    if sys.platform != "win32":
        return ""
    try:
        user32 = ctypes.windll.user32
        hwnd = user32.GetForegroundWindow()
        length = user32.GetWindowTextLengthW(hwnd)
        buffer = ctypes.create_unicode_buffer(length + 1)
        user32.GetWindowTextW(hwnd, buffer, length + 1)
        return buffer.value
    except Exception:
        return ""


def find_reaction(title):
    """Find the first reaction whose keyword is in the window title."""
    lower = title.lower()
    for reaction in P.REACTIONS:
        if any(keyword in lower for keyword in reaction["keywords"]):
            return reaction
    return None


class Pet(QWidget):
    WIDTH = 300
    HEIGHT = 300
    BODY_W = 120
    BODY_H = 100

    def __init__(self):
        super().__init__()
        # A window with no border, a see-through background,
        # that stays on top and doesn't show in the taskbar.
        self.setWindowFlags(
            Qt.FramelessWindowHint | Qt.WindowStaysOnTopHint | Qt.Tool
        )
        self.setAttribute(Qt.WA_TranslucentBackground)
        self.resize(self.WIDTH, self.HEIGHT)
        self.setWindowTitle(P.NAME)

        # Start in the bottom-right corner of the screen.
        screen = QApplication.primaryScreen().availableGeometry()
        self.move(screen.right() - self.WIDTH - 20, screen.bottom() - self.HEIGHT)

        now = time.time()
        self.start_time = now
        self.next_blink = now + 2
        self.blink_until = 0
        self.happy_until = 0
        self.bubble_text = ""
        self.bubble_until = 0
        self.muted = False
        self.last_reaction_name = None
        self.last_comment_time = now
        self.last_break_time = now
        self.last_line = None
        self.drag_offset = None
        self.drag_moved = False

        # Redraw about 30 times a second for smooth animation.
        self.anim_timer = QTimer(self)
        self.anim_timer.timeout.connect(self.tick)
        self.anim_timer.start(33)

        # Check what you're doing every few seconds.
        self.check_timer = QTimer(self)
        self.check_timer.timeout.connect(self.check_activity)
        self.check_timer.start(int(P.CHECK_EVERY_SECONDS * 1000))

        self.say(self.pick(P.GREETING))

    # ---------- talking ----------

    def pick(self, lines):
        """Pick a random line, trying not to repeat the last one."""
        choices = [line for line in lines if line != self.last_line] or lines
        line = random.choice(choices)
        self.last_line = line
        return line

    def say(self, text):
        self.bubble_text = text
        # Longer messages stay up longer.
        self.bubble_until = time.time() + max(4, len(text) / 12)
        self.last_comment_time = time.time()

    def check_activity(self):
        if self.muted:
            return
        now = time.time()

        # Break reminder.
        if now - self.last_break_time >= P.BREAK_EVERY_MINUTES * 60:
            self.last_break_time = now
            self.say(self.pick(P.BREAK_LINES))
            return

        # React when you switch to a different kind of app.
        title = get_active_window_title()
        if title and title != P.NAME:
            reaction = find_reaction(title)
            name = reaction["name"] if reaction else None
            if name != self.last_reaction_name:
                self.last_reaction_name = name
                cooled_down = now - self.last_comment_time >= P.COMMENT_COOLDOWN_SECONDS
                if reaction and cooled_down:
                    self.say(self.pick(reaction["lines"]))
                    return

        # Say something random if it's been quiet for a while.
        if now - self.last_comment_time >= P.IDLE_CHATTER_MINUTES * 60:
            self.say(self.pick(P.IDLE_LINES))

    # ---------- animation ----------

    def tick(self):
        now = time.time()
        if now >= self.next_blink:
            self.blink_until = now + 0.15
            self.next_blink = now + random.uniform(2, 6)
        if self.bubble_text and now >= self.bubble_until:
            self.bubble_text = ""
        self.update()

    def body_rect(self):
        t = time.time() - self.start_time
        bob = math.sin(t * 2) * 4
        squish = 1 + math.sin(t * 4) * 0.03
        w = self.BODY_W * (2 - squish)
        h = self.BODY_H * squish
        cx = self.WIDTH / 2
        bottom = self.HEIGHT - 16
        return QRectF(cx - w / 2, bottom - h + bob, w, h - bob)

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)
        now = time.time()
        body = self.body_rect()
        cx, top, bottom = body.center().x(), body.top(), body.bottom()
        w, h = body.width(), body.height()
        color = QColor(*P.BODY_COLOR)

        # Shadow
        painter.setPen(Qt.NoPen)
        painter.setBrush(QColor(0, 0, 0, 50))
        painter.drawEllipse(QPointF(cx, self.HEIGHT - 12), w * 0.45, 6)

        # Slime body
        x0, x1 = body.left(), body.right()
        path = QPainterPath()
        path.moveTo(x0, bottom - 12)
        path.cubicTo(x0 - 4, top + h * 0.15, x0 + w * 0.2, top, cx, top)
        path.cubicTo(x1 - w * 0.2, top, x1 + 4, top + h * 0.15, x1, bottom - 12)
        path.quadTo(x1, bottom, x1 - 12, bottom)
        path.lineTo(x0 + 12, bottom)
        path.quadTo(x0, bottom, x0, bottom - 12)
        painter.setPen(QPen(color.darker(140), 3))
        painter.setBrush(color)
        painter.drawPath(path)

        # Shine
        painter.setPen(Qt.NoPen)
        painter.setBrush(QColor(255, 255, 255, 120))
        painter.drawEllipse(QPointF(x0 + w * 0.28, top + h * 0.22), w * 0.09, h * 0.07)

        # Eyes
        eye_y = top + h * 0.45
        happy = now < self.happy_until
        blinking = now < self.blink_until
        ink = QColor(40, 40, 50)
        for side in (-1, 1):
            ex = cx + side * 22
            if happy:
                painter.setPen(QPen(ink, 3))
                painter.setBrush(Qt.NoBrush)
                painter.drawArc(QRectF(ex - 8, eye_y - 4, 16, 12), 0, 180 * 16)
            elif blinking:
                painter.setPen(QPen(ink, 3))
                painter.drawLine(QPointF(ex - 7, eye_y), QPointF(ex + 7, eye_y))
            else:
                painter.setPen(Qt.NoPen)
                painter.setBrush(Qt.white)
                painter.drawEllipse(QPointF(ex, eye_y), 9, 11)
                # Pupils look toward your mouse
                mouse = self.mapFromGlobal(QCursor.pos())
                dx, dy = mouse.x() - ex, mouse.y() - eye_y
                dist = math.hypot(dx, dy) or 1
                reach = min(4, dist / 20)
                painter.setBrush(ink)
                painter.drawEllipse(QPointF(ex + dx / dist * reach, eye_y + dy / dist * reach), 5, 6)

        # Blush
        painter.setPen(Qt.NoPen)
        painter.setBrush(QColor(255, 120, 150, 90))
        for side in (-1, 1):
            painter.drawEllipse(QPointF(cx + side * 38, eye_y + 14), 9, 5)

        # Mouth
        painter.setPen(QPen(ink, 3))
        painter.setBrush(QColor(200, 70, 90) if happy else Qt.NoBrush)
        if happy:
            painter.drawChord(QRectF(cx - 10, eye_y + 6, 20, 16), 180 * 16, 180 * 16)
        else:
            painter.drawArc(QRectF(cx - 6, eye_y + 8, 12, 8), 200 * 16, 140 * 16)

        if self.bubble_text:
            self.draw_bubble(painter, cx, top)

    def draw_bubble(self, painter, cx, pet_top):
        font = QFont("Segoe UI", 10)
        painter.setFont(font)
        max_text_w = self.WIDTH - 40
        text_rect = painter.fontMetrics().boundingRect(
            QRect(0, 0, max_text_w, 1000), Qt.TextWordWrap, self.bubble_text
        )
        pad = 10
        bw, bh = text_rect.width() + pad * 2, text_rect.height() + pad * 2
        bx = max(4, min(self.WIDTH - bw - 4, cx - bw / 2))
        by = max(4, pet_top - 18 - bh)
        bubble = QRectF(bx, by, bw, bh)

        painter.setPen(QPen(QColor(60, 60, 70), 2))
        painter.setBrush(Qt.white)
        tail = QPainterPath()
        tail.moveTo(cx - 8, by + bh - 1)
        tail.lineTo(cx, by + bh + 12)
        tail.lineTo(cx + 8, by + bh - 1)
        shape = QPainterPath()
        shape.addRoundedRect(bubble, 12, 12)
        shape = shape.united(tail)
        painter.drawPath(shape)

        painter.setPen(QColor(30, 30, 40))
        painter.drawText(bubble.adjusted(pad, pad, -pad, -pad), Qt.TextWordWrap, self.bubble_text)

    # ---------- mouse ----------

    def mousePressEvent(self, event):
        if event.button() == Qt.LeftButton:
            self.drag_offset = event.globalPosition().toPoint() - self.frameGeometry().topLeft()
            self.drag_start = event.globalPosition().toPoint()
            self.drag_moved = False

    def mouseMoveEvent(self, event):
        if self.drag_offset is not None:
            pos = event.globalPosition().toPoint()
            if (pos - self.drag_start).manhattanLength() > 5:
                self.drag_moved = True
            self.move(pos - self.drag_offset)

    def mouseReleaseEvent(self, event):
        if event.button() == Qt.LeftButton and self.drag_offset is not None:
            if not self.drag_moved:
                self.happy_until = time.time() + 1.5
                self.say(self.pick(P.CLICK_LINES))
            self.drag_offset = None

    def contextMenuEvent(self, event):
        menu = QMenu(self)
        talk = QAction("Say something", menu)
        talk.triggered.connect(lambda: self.say(self.pick(P.IDLE_LINES)))
        quiet = QAction("Quiet mode", menu, checkable=True, checked=self.muted)
        quiet.triggered.connect(self.toggle_quiet)
        leave = QAction(f"Say bye to {P.NAME} (quit)", menu)
        leave.triggered.connect(QApplication.quit)
        menu.addActions([talk, quiet, leave])
        menu.exec(event.globalPos())

    def toggle_quiet(self, checked):
        self.muted = checked
        self.say("Okay, I'll be quiet... *zips mouth*" if checked else "I'm baaack!")


def main():
    app = QApplication(sys.argv)
    pet = Pet()
    pet.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
