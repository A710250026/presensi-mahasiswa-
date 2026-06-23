from PyQt6 import QtCore, QtGui, QtWidgets
import sqlite3

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        MainWindow.setObjectName("MainWindow")
        MainWindow.resize(802, 600)
        MainWindow.setWindowTitle("My Presensi UMS")

        self.centralwidget = QtWidgets.QWidget(parent=MainWindow)
        self.centralwidget.setObjectName("centralwidget")


        self.background_utama = QtWidgets.QLabel(parent=self.centralwidget)
        self.background_utama.setGeometry(QtCore.QRect(0, 0, 802, 600))
        self.background_utama.setPixmap(QtGui.QPixmap("bcg.jpeg"))
        self.background_utama.setScaledContents(True)
        self.background_utama.setObjectName("background_utama")

    
        self.frame = QtWidgets.QFrame(parent=self.centralwidget)
        self.frame.setGeometry(QtCore.QRect(210, 70, 380, 450))
        self.frame.setStyleSheet("""
        QFrame{
            background-color: rgba(255,255,255,180);
            border-radius:25px;
        }
        """)
        self.frame.setFrameShape(QtWidgets.QFrame.Shape.StyledPanel)
        self.frame.setFrameShadow(QtWidgets.QFrame.Shadow.Raised)
        self.frame.setObjectName("frame")

    
        self.labeljudul = QtWidgets.QLabel(parent=self.frame)
        self.labeljudul.setGeometry(QtCore.QRect(40, 30, 300, 35))
        self.labeljudul.setStyleSheet("""
            font: bold 18pt "Times New Roman";
            color: black;
            background: transparent;
        """)
        self.labeljudul.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)

        self.labeljudul_2 = QtWidgets.QLabel(parent=self.frame)
        self.labeljudul_2.setGeometry(QtCore.QRect(40, 70, 300, 35))
        self.labeljudul_2.setStyleSheet("""
            font: bold 18pt "Times New Roman";
            color: black;
            background: transparent;
        """)
        self.labeljudul_2.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)

      
        self.labeljudul_3 = QtWidgets.QLabel(parent=self.frame)
        self.labeljudul_3.setGeometry(QtCore.QRect(40, 130, 250, 25))
        self.labeljudul_3.setStyleSheet("""
            font: bold 11pt Arial;
            color: black;
            background: transparent;
        """)

       
      
        self.lineEdit = QtWidgets.QLineEdit(parent=self.frame)
        self.lineEdit.setGeometry(QtCore.QRect(40, 170, 300, 35))
        self.lineEdit.setPlaceholderText("Masukkan Nama")

    
        self.lineEdit_2 = QtWidgets.QLineEdit(parent=self.frame)
        self.lineEdit_2.setGeometry(QtCore.QRect(40, 220, 300, 35))
        self.lineEdit_2.setPlaceholderText("Masukkan NIM")

    
        self.lineEdit_3 = QtWidgets.QLineEdit(parent=self.frame)
        self.lineEdit_3.setGeometry(QtCore.QRect(40, 270, 300, 35))
        self.lineEdit_3.setPlaceholderText("Masukkan Kode Absensi")
        style_input = """
        QLineEdit {
            background-color: rgba(255, 255, 255, 230);
            color: black;
            border: 2px solid #4A90E2;
            border-radius: 8px;
            padding-left: 8px;
            font-size: 11pt;
        }

        QLineEdit:focus {
            border: 2px solid #1E88E5;
            background-color: white;
        }
        """

        self.lineEdit.setStyleSheet(style_input)
        self.lineEdit_2.setStyleSheet(style_input)
        self.lineEdit_3.setStyleSheet(style_input)


  
        self.pushButton = QtWidgets.QPushButton(parent=self.frame)
        self.pushButton.setGeometry(QtCore.QRect(130, 340, 120, 45))
        self.pushButton.setStyleSheet("""
        QPushButton{
            background-color:#5CA9F5;
            color:white;
            border:none;
            border-radius:15px;
            font:bold 14pt Arial;
        }

        QPushButton:hover{
            background-color:#4A90E2;
        }
        """)
        self.pushButton.setObjectName("pushButton")
        self.pushButton.clicked.connect(self.simpan_data)
        MainWindow.setCentralWidget(self.centralwidget)

     
        self.menubar = QtWidgets.QMenuBar(parent=MainWindow)
        self.menubar.setGeometry(QtCore.QRect(0, 0, 802, 26))
        MainWindow.setMenuBar(self.menubar)

        self.statusbar = QtWidgets.QStatusBar(parent=MainWindow)
        MainWindow.setStatusBar(self.statusbar)

        self.background_utama.lower()   
        self.frame.raise_()            
        self.pushButton.raise_()      

        self.retranslateUi(MainWindow)
        QtCore.QMetaObject.connectSlotsByName(MainWindow)

        self.retranslateUi(MainWindow)
        QtCore.QMetaObject.connectSlotsByName(MainWindow)

    def retranslateUi(self, MainWindow):
        _translate = QtCore.QCoreApplication.translate
        self.labeljudul.setText(
            _translate("MainWindow", "Selamat Datang di")
        )
        self.labeljudul_2.setText(
            _translate("MainWindow", "My Presensi UMS")
        )
        self.labeljudul_3.setText(
            _translate("MainWindow", "ABSENSI MAHASISWA")
        )
        self.pushButton.setText(
            _translate("MainWindow", "HADIR")
        )
  
    def simpan_data(self):
        import sqlite3

        # 1. Atur kode absen yang sah (Gunakan spasi sesuai keinginanmu)
        KODE_VALID = ["PTI 25"]

        # 2. Ambil data dari input field
        nama = self.lineEdit.text()
        nim = self.lineEdit_2.text()
        
        # .strip() berfungsi menghapus spasi tidak sengaja di awal/akhir inputan
        kode = self.lineEdit_3.text().strip()

        # Validasi 1: Pastikan semua kolom sudah diisi
        if not nama or not nim or not kode:
            QtWidgets.QMessageBox.warning(
                None, "Peringatan", "Semua kolom input harus diisi!"
            )
            return

        # Validasi 2: Cek apakah kode cocok dengan "PTI 25"
        # .upper() membuat inputan tidak sensitif huruf besar/kecil (pti 25 atau PTI 25 tetap sah)
        if kode.upper() not in [k.upper() for k in KODE_VALID]:
            QtWidgets.QMessageBox.warning(
                None, 
                "Absensi Gagal", 
                f"Kode Absen '{kode}' SALAH!\nSilakan masukkan kode yang benar untuk kelas ini."
            )
            return  # Gagalkan proses absen dan jangan simpan ke database

        # 3. Jika kode BENAR ("PTI 25"), simpan ke database
        try:
            conn = sqlite3.connect("data_presensi.db")
            cursor = conn.cursor()

            cursor.execute("""
                CREATE TABLE IF NOT EXISTS tabel_presensi (
                    nama TEXT, 
                    nim TEXT, 
                    kode TEXT
                )
            """)

            cursor.execute(
                "INSERT INTO tabel_presensi (nama, nim, kode) VALUES (?, ?, ?)",
                (nama, nim, kode),
            )

            conn.commit()
            conn.close()

            # Notifikasi Sukses
            QtWidgets.QMessageBox.information(
                None,
                "Presensi Berhasil",
                f"Data Berhasil Disimpan!\n\nNama: {nama}\nNIM: {nim}\nKode: {kode}",
            )

            # Bersihkan kembali inputan
            self.lineEdit.clear()
            self.lineEdit_2.clear()
            self.lineEdit_3.clear()

        except Exception as e:
            QtWidgets.QMessageBox.critical(
                None, "Error Database", f"Gagal menyimpan data.\nDetail Error: {e}"
            )
if __name__ == "__main__":
    import sys
    app = QtWidgets.QApplication(sys.argv)
    MainWindow = QtWidgets.QMainWindow()
    ui = Ui_MainWindow()
    ui.setupUi(MainWindow)
    MainWindow.show()
    sys.exit(app.exec())