import sys
import os
from PySide6.QtWidgets import QApplication
from views.main_window import MainWindow


def ensure_data_folder():
    if not os.path.exists("data"):
        os.makedirs("data")


def load_stylesheet(app, path="style/style.qss"):
    if os.path.exists(path):
        try:
            with open(path, "r", encoding="utf-8") as f:
                stylesheet = f.read()
                app.setStyleSheet(stylesheet)
                print(f"✅ Stylesheet loaded from {path}")
                print(f"📝 Stylesheet length: {len(stylesheet)} characters")
        except Exception as e:
            print(f"❌ Error loading stylesheet: {e}")
    else:
        print(f"⚠️ Stylesheet file not found: {path}")
        print(f"📂 Current working directory: {os.getcwd()}")
        print(f"📁 Files in current directory: {os.listdir('.')}")


if __name__ == "__main__":
    ensure_data_folder()

    app = QApplication(sys.argv)
    load_stylesheet(app)  # applique le “CSS” Qt

    window = MainWindow()
    window.show()

    sys.exit(app.exec())
