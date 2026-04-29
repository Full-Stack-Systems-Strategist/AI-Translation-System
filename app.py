import sys
# 🔥 FIX: PyInstaller windowed mode stdout crash
if sys.stdout is None:
    import os
    sys.stdout = open(os.devnull, "w")

if sys.stderr is None:
    import os
    sys.stderr = open(os.devnull, "w")
import json
from PySide6.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QPushButton,
    QTextEdit, QFileDialog, QLabel, QLineEdit, QTabWidget
)
from controller import translate_text, translate_file

CONFIG_FILE = "config.json"


class App(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("AI Translation System")
        self.resize(900, 600)

        self.tabs = QTabWidget()
        self.main_tab = QWidget()
        self.settings_tab = QWidget()

        self.tabs.addTab(self.main_tab, "Translate")
        self.tabs.addTab(self.settings_tab, "Settings")

        self.init_main()
        self.init_settings()

        layout = QVBoxLayout()
        layout.addWidget(self.tabs)
        self.setLayout(layout)

    def init_main(self):
        layout = QVBoxLayout()

        self.input_text = QTextEdit()
        self.output_text = QTextEdit()

        from PySide6.QtWidgets import QComboBox

        self.lang_pair = QComboBox()
        self.lang_pair.addItems([
            "en-ar",
            "ar-en",
            "en-fr",
            "fr-en",
            "en-de",
            "de-en",
            "en-es",
            "es-en",
            "auto-ar",
            "auto-en"
        ])

        btn_translate = QPushButton("Translate Text")
        btn_file = QPushButton("Translate File")

        btn_translate.clicked.connect(self.handle_translate)
        btn_file.clicked.connect(self.handle_file)

        layout.addWidget(QLabel("Lang Pair (en-ar):"))
        layout.addWidget(self.lang_pair)
        layout.addWidget(QLabel("Input:"))
        layout.addWidget(self.input_text)
        layout.addWidget(btn_translate)
        layout.addWidget(btn_file)
        layout.addWidget(QLabel("Output:"))
        layout.addWidget(self.output_text)

        self.main_tab.setLayout(layout)

    def init_settings(self):
        layout = QVBoxLayout()

        self.hf = QLineEdit()
        self.gemini = QLineEdit()
        self.groq = QLineEdit()
        self.openrouter = QLineEdit()

        btn_save = QPushButton("Save API Keys")
        btn_save.clicked.connect(self.save_config)

        layout.addWidget(QLabel("HF_KEYS (comma separated):"))
        layout.addWidget(self.hf)
        layout.addWidget(QLabel("GEMINI_KEYS:"))
        layout.addWidget(self.gemini)
        layout.addWidget(QLabel("GROQ_KEYS:"))
        layout.addWidget(self.groq)
        layout.addWidget(QLabel("OPENROUTER_KEYS:"))
        layout.addWidget(self.openrouter)
        layout.addWidget(btn_save)

        self.settings_tab.setLayout(layout)

    def save_config(self):
        config = {
            "HF_KEYS": self.hf.text().split(","),
            "GEMINI_KEYS": self.gemini.text().split(","),
            "GROQ_API_KEYS": self.groq.text().split(","),
            "OPENROUTER_KEYS": self.openrouter.text().split(",")
        }

        with open(CONFIG_FILE, "w") as f:
            json.dump(config, f, indent=2)

    def handle_translate(self):
        try:
            text = self.input_text.toPlainText().strip()
            lp = self.lang_pair.currentText().strip()

            if not text:
                self.output_text.setText("No input text")
                return

            # 🔥 SHOW LOADING
            self.output_text.setText("Translating...")
            QApplication.processEvents()

            result = translate_text(text, lp)

            # 🔥 FORCE STRING OUTPUT
            if result is None:
                self.output_text.setText("No result returned from engine")
            else:
                self.output_text.setText(str(result))

        except Exception as e:
            self.output_text.setText(f"Error:\n{str(e)}")

    def handle_file(self):
        try:
            file_path, _ = QFileDialog.getOpenFileName(self)

            if not file_path:
                return

            lp = self.lang_pair.currentText().strip()

            self.output_text.setText("Translating file...")
            QApplication.processEvents()

            result = translate_file(file_path, lp)

            if result is None:
                self.output_text.setText("No result returned from file translation")
            else:
                self.output_text.setText(str(result))

        except Exception as e:
            self.output_text.setText(f"Error:\n{str(e)}")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = App()
    window.show()
    sys.exit(app.exec())