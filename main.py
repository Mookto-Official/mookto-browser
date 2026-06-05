import sys
from datetime import datetime
from PyQt5.QtWidgets import (QApplication, QMainWindow, QTabWidget, QToolBar, 
                             QLineEdit, QPushButton, QStatusBar, QStyle, QAction, QMenu, QLabel)
from PyQt5.QtCore import QUrl, Qt, QTimer
from PyQt5.QtWebEngineWidgets import QWebEngineView
from PyQt5.QtGui import QIcon


class ChromeBrowser(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Mookto Browser")
        self.setGeometry(100, 100, 1200, 800)
        
        # Create main widget and layout
        from PyQt5.QtWidgets import QWidget, QVBoxLayout
        self.main_widget = QWidget()
        self.setCentralWidget(self.main_widget)
        self.main_layout = QVBoxLayout(self.main_widget)
        self.main_layout.setContentsMargins(0, 0, 0, 0)
        self.main_layout.setSpacing(0)
        
        # Create tab widget
        self.tabs = QTabWidget()
        self.tabs.setTabsClosable(True)
        self.tabs.tabCloseRequested.connect(self.close_tab)
        self.tabs.setDocumentMode(True)
        self.tabs.setMovable(True)
        self.tabs.setElideMode(Qt.ElideRight)
        
        # Add corner widget for new tab button
        self.new_tab_corner = QPushButton("+")
        self.new_tab_corner.setFixedSize(28, 28)
        self.new_tab_corner.clicked.connect(lambda: self.create_new_tab("https://www.google.com"))
        self.tabs.setCornerWidget(self.new_tab_corner, Qt.TopRightCorner)
        
        self.main_layout.addWidget(self.tabs)
        
        # Create toolbar
        self.toolbar = QToolBar("Navigation")
        self.toolbar.setMovable(False)
        self.toolbar.setFloatable(False)
        from PyQt5.QtCore import QSize
        self.toolbar.setIconSize(QSize(16, 16))
        self.addToolBar(self.toolbar)
        
        # Navigation buttons container
        from PyQt5.QtWidgets import QHBoxLayout, QWidget
        nav_container = QWidget()
        nav_layout = QHBoxLayout(nav_container)
        nav_layout.setContentsMargins(0, 0, 0, 0)
        nav_layout.setSpacing(2)
        
        self.back_button = QPushButton()
        self.back_button.setIcon(self.style().standardIcon(QStyle.SP_ArrowBack))
        self.back_button.clicked.connect(self.go_back)
        self.back_button.setFixedSize(32, 32)
        nav_layout.addWidget(self.back_button)
        
        self.forward_button = QPushButton()
        self.forward_button.setIcon(self.style().standardIcon(QStyle.SP_ArrowForward))
        self.forward_button.clicked.connect(self.go_forward)
        self.forward_button.setFixedSize(32, 32)
        nav_layout.addWidget(self.forward_button)
        
        self.refresh_button = QPushButton()
        self.refresh_button.setIcon(self.style().standardIcon(QStyle.SP_BrowserReload))
        self.refresh_button.clicked.connect(self.reload_page)
        self.refresh_button.setFixedSize(32, 32)
        nav_layout.addWidget(self.refresh_button)
        
        self.toolbar.addWidget(nav_container)
        
        self.address_bar = QLineEdit()
        self.address_bar.setPlaceholderText("Search Google or type a URL")
        self.address_bar.returnPressed.connect(self.navigate_to_url)
        self.toolbar.addWidget(self.address_bar)
        
        # Add spacer to push buttons to the right
        from PyQt5.QtWidgets import QWidget
        spacer = QWidget()
        spacer.setFixedWidth(8)
        self.toolbar.addWidget(spacer)
        
        # Extensions button (placeholder)
        self.extensions_button = QPushButton()
        self.extensions_button.setIcon(self.style().standardIcon(QStyle.SP_FileIcon))
        self.extensions_button.setFixedSize(32, 32)
        self.extensions_button.setToolTip("Extensions")
        self.toolbar.addWidget(self.extensions_button)
        
        # Profile button (placeholder)
        self.profile_button = QPushButton()
        self.profile_button.setIcon(self.style().standardIcon(QStyle.SP_DialogOpenButton))
        self.profile_button.setFixedSize(32, 32)
        self.profile_button.setToolTip("Profile")
        self.toolbar.addWidget(self.profile_button)
        
        # Menu button (three dots)
        self.menu_button = QPushButton()
        self.menu_button.setIcon(self.style().standardIcon(QStyle.SP_TitleBarMenuButton))
        self.menu_button.setFixedSize(32, 32)
        self.menu_button.setToolTip("Menu")
        self.toolbar.addWidget(self.menu_button)
        
        # Time display
        self.time_label = QLabel()
        self.time_label.setStyleSheet("""
            QLabel {
                color: #5f6368;
                font-size: 12px;
                padding: 0 8px;
            }
        """)
        self.toolbar.addWidget(self.time_label)
        
        # Timer to update time
        self.timer = QTimer()
        self.timer.timeout.connect(self.update_time)
        self.timer.start(1000)  # Update every second
        self.update_time()  # Initial update
        
        # Create menu
        self.create_menu()
        
        # Create first tab
        self.create_new_tab("https://www.google.com")
        
        # Apply styling
        self.apply_styling()
        
    def create_menu(self):
        menu = QMenu()
        
        new_tab_action = QAction("New Tab", self)
        new_tab_action.triggered.connect(lambda: self.create_new_tab("https://www.google.com"))
        menu.addAction(new_tab_action)
        
        close_tab_action = QAction("Close Tab", self)
        close_tab_action.triggered.connect(self.close_current_tab)
        menu.addAction(close_tab_action)
        
        menu.addSeparator()
        
        back_action = QAction("Back", self)
        back_action.triggered.connect(self.go_back)
        menu.addAction(back_action)
        
        forward_action = QAction("Forward", self)
        forward_action.triggered.connect(self.go_forward)
        menu.addAction(forward_action)
        
        refresh_action = QAction("Reload", self)
        refresh_action.triggered.connect(self.reload_page)
        menu.addAction(refresh_action)
        
        menu.addSeparator()
        
        exit_action = QAction("Exit", self)
        exit_action.triggered.connect(self.close)
        menu.addAction(exit_action)
        
        self.menu_button.setMenu(menu)
        
    def close_current_tab(self):
        current_index = self.tabs.currentIndex()
        self.close_tab(current_index)
        
    def update_time(self):
        current_time = datetime.now().strftime("%I:%M %p")
        self.time_label.setText(current_time)
        
    def create_new_tab(self, url):
        web_view = QWebEngineView()
        web_view.setUrl(QUrl(url))
        
        # Connect signals
        web_view.urlChanged.connect(lambda qurl: self.update_url(qurl))
        web_view.titleChanged.connect(lambda title: self.update_tab_title(web_view, title))
        
        self.tabs.addTab(web_view, "New Tab")
        self.tabs.setCurrentIndex(self.tabs.count() - 1)
        
    def close_tab(self, index):
        if self.tabs.count() > 1:
            self.tabs.removeTab(index)
        else:
            self.close()
            
    def update_url(self, url):
        self.address_bar.setText(url.toString())
        self.address_bar.setCursorPosition(0)
                
    def update_tab_title(self, web_view, title):
        index = self.tabs.indexOf(web_view)
        if index >= 0:
            self.tabs.setTabText(index, title[:20] + "..." if len(title) > 20 else title)
            
    def navigate_to_url(self):
        url = self.address_bar.text().strip()
        if not url:
            return
        if not url.startswith(("http://", "https://")):
            if "." in url:
                url = "https://" + url
            else:
                url = "https://www.google.com/search?q=" + url
        current_tab = self.tabs.currentWidget()
        if current_tab:
            current_tab.setUrl(QUrl(url))
            
    def go_back(self):
        current_tab = self.tabs.currentWidget()
        if current_tab:
            current_tab.back()
            
    def go_forward(self):
        current_tab = self.tabs.currentWidget()
        if current_tab:
            current_tab.forward()
            
    def reload_page(self):
        current_tab = self.tabs.currentWidget()
        if current_tab:
            current_tab.reload()
            
    def stop_page(self):
        current_tab = self.tabs.currentWidget()
        if current_tab:
            current_tab.stop()
            
    def apply_styling(self):
        self.setStyleSheet("""
            QMainWindow {
                background: #ffffff;
            }
            QTabWidget::pane {
                border: none;
                background: white;
            }
            QTabBar::tab {
                background: #dee1e6;
                color: #202124;
                padding: 8px 16px;
                margin-right: -1px;
                border-top-left-radius: 8px;
                border-top-right-radius: 8px;
                border: 1px solid #dee1e6;
                border-bottom: none;
                min-width: 180px;
                max-width: 240px;
                font-size: 13px;
            }
            QTabBar::tab:selected {
                background: white;
                color: #1a73e8;
                border-bottom: 2px solid white;
            }
            QTabBar::tab:hover:!selected {
                background: #e8eaed;
            }
            QTabBar::close-button {
                image: none;
                subcontrol-position: right;
                padding: 4px;
            }
            QTabBar::close-button:hover {
                background: #d93025;
                border-radius: 4px;
            }
            QToolBar {
                background: #dee1e6;
                border: none;
                spacing: 0px;
                padding: 6px 8px;
            }
            QLineEdit {
                padding: 10px 16px;
                border: 1px solid #dee1e6;
                border-radius: 24px;
                background: white;
                font-size: 14px;
                color: #202124;
                min-height: 36px;
            }
            QLineEdit:focus {
                border: 2px solid #1a73e8;
                background: white;
            }
            QPushButton {
                background: transparent;
                border: none;
                border-radius: 50%;
                padding: 6px;
                min-width: 32px;
                min-height: 32px;
                max-width: 32px;
                max-height: 32px;
            }
            QPushButton:hover {
                background: #e8eaed;
            }
            QPushButton:pressed {
                background: #dadce0;
            }
        """)


def main():
    app = QApplication(sys.argv)
    browser = ChromeBrowser()
    browser.show()
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
