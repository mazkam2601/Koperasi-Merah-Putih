# Gontor Multimedia Assignment System (GMAS)

## 📌 Deskripsi

**Gontor Multimedia Assignment System (GMAS)** adalah aplikasi sederhana untuk membantu mengelola penugasan tim multimedia.

Aplikasi ini dibuat menggunakan **Python, Flask, HTML, CSS**, dan menerapkan konsep **Object-Oriented Programming (OOP)**.

GMAS digunakan untuk mengelola pengguna, divisi multimedia, dan tugas yang diberikan oleh Koordinator kepada anggota.

---

## 🎯 Tujuan

Aplikasi GMAS dibuat untuk:

* Mengelola pengguna berdasarkan role.
* Mengelola anggota berdasarkan divisi.
* Membuat dan memberikan tugas multimedia.
* Menentukan anggota yang mengerjakan tugas.
* Menentukan deadline tugas.
* Melihat status dan progres tugas.
* Menerapkan konsep 4 pilar OOP.

---

## 🛠️ Teknologi yang Digunakan

* **Python 3**
* **Flask**
* **HTML**
* **CSS**
* **Object-Oriented Programming (OOP)**

---

## 📂 Struktur Project

```text
GMAS/
│
├── app.py
├── model.py
├── requirements.txt
├── README.md
│
└── templates/
    └── index.html
```

### Penjelasan File

| File               | Fungsi                                                    |
| ------------------ | --------------------------------------------------------- |
| `app.py`           | Menjalankan Flask dan menghubungkan Python dengan website |
| `model.py`         | Berisi class dan penerapan OOP                            |
| `index.html`       | Tampilan website GMAS                                     |
| `requirements.txt` | Daftar library Python yang diperlukan                     |
| `README.md`        | Dokumentasi project                                       |

---

# 👥 Role Pengguna

GMAS memiliki beberapa role pengguna:

### 1. Administrator

Administrator dapat:

* Login
* Melihat pengguna
* Menambah pengguna
* Menghapus pengguna
* Melihat anggota berdasarkan divisi

### 2. Koordinator Multimedia

Koordinator dapat:

* Login
* Membuat tugas baru
* Menentukan divisi
* Menentukan anggota
* Menentukan deadline
* Melihat daftar tugas

### 3. Anggota Multimedia

Anggota dapat melihat tugas yang diberikan sesuai dengan divisinya.

---

# 🎨 Divisi Multimedia

GMAS memiliki 7 divisi:

1. Desain Grafis
2. Website
3. Fotografi
4. Videografi
5. Streaming
6. LED Videotron
7. Drone

---

# 🔐 Akun Login

## Administrator

```text
Nama     : Administrator
Username : admin
Password : admin
```

## Koordinator

```text
Nama     : Koordinator Multimedia
Username : koordinator
Password : 123
```

## Anggota Desain Grafis

```text
Nama     : Anggota Desain
Username : desain
Password : 123
Divisi   : Desain Grafis
```

## Anggota Website

```text
Nama     : Anggota Website
Username : website
Password : 123
Divisi   : Website
```

## Anggota Fotografi

```text
Nama     : Anggota Fotografi
Username : fotografi
Password : 123
Divisi   : Fotografi
```

## Anggota Videografi

```text
Nama     : Anggota Videografi
Username : videografi
Password : 123
Divisi   : Videografi
```

## Anggota Streaming

```text
Nama     : Anggota Streaming
Username : streaming
Password : 123
Divisi   : Streaming
```

## Anggota LED Videotron

```text
Nama     : Anggota LED
Username : led
Password : 123
Divisi   : LED Videotron
```

## Anggota Drone

```text
Nama     : Anggota Drone
Username : drone
Password : 123
Divisi   : Drone
```

---

# ⚙️ Cara Instalasi

## 1. Pastikan Python sudah terinstall

Periksa versi Python:

```bash
python --version
```

Contoh:

```text
Python 3.x.x
```

---

## 2. Masuk ke folder project

Contoh:

```bash
cd C:\Users\ASUS\OneDrive\Dokumen\GMAS
```

---

## 3. Membuat Virtual Environment

Jalankan:

```bash
python -m venv venv
```

Perintah tersebut akan membuat folder:

```text
venv/
```

---

## 4. Mengaktifkan Virtual Environment

Pada Windows:

```bash
venv\Scripts\activate
```

Jika berhasil, biasanya akan muncul:

```text
(venv)
```

di awal baris terminal.

---

## 5. Install Flask

Jika tersedia `requirements.txt`, jalankan:

```bash
pip install -r requirements.txt
```

Jika belum tersedia, Flask dapat diinstall dengan:

```bash
pip install Flask
```

---

# ▶️ Cara Menjalankan Aplikasi

Pastikan virtual environment sudah aktif.

Kemudian jalankan:

```bash
python app.py
```

Jika berhasil, akan muncul:

```text
* Running on http://127.0.0.1:5000
```

Buka browser dan masukkan:

```text
http://127.0.0.1:5000
```

Website GMAS akan tampil.

---

# 🖥️ Cara Menggunakan Aplikasi

## 1. Login

Masukkan username dan password yang telah tersedia.

Contoh:

```text
Username : admin
Password : admin
```

Kemudian klik **Login**.

---

## 2. Melihat Anggota Berdasarkan Divisi

Pada halaman utama terdapat pilihan divisi:

```text
Desain Grafis
Website
Fotografi
Videografi
Streaming
LED Videotron
Drone
```

Klik salah satu divisi.

Contoh:

```text
Desain Grafis
```

Maka sistem hanya menampilkan anggota dari:

```text
Divisi: Desain Grafis
```

Anggota dari divisi lain tidak ditampilkan.

---

## 3. Membuat Tugas

Koordinator dapat membuat tugas melalui form:

```text
Nama Tugas
Divisi
Anggota
Deadline
```

Contoh:

```text
Nama Tugas : Membuat Poster UAS
Divisi     : Desain Grafis
Anggota    : Anggota Desain
Deadline   : 20-08-2026
```

Setelah tombol **Tambah Tugas** ditekan, tugas akan masuk ke daftar tugas.

---

# 🧩 Penerapan OOP

Project GMAS menerapkan empat pilar utama OOP.

## 1. Encapsulation

Encapsulation digunakan untuk melindungi data di dalam class.

Contoh:

```python
self.__nama
self.__username
self.__password
self.__divisi
```

Data tersebut diakses melalui method seperti:

```python
get_nama()
get_username()
get_password()
get_divisi()
```

---

## 2. Inheritance

Inheritance digunakan untuk membuat class turunan dari class induk.

Contoh:

```python
class User(ABC):
    ...
    
class Admin(User):
    ...
    
class Coordinator(User):
    ...
    
class Member(User):
    ...
```

`Admin`, `Coordinator`, dan `Member` mewarisi sifat dari `User`.

Pada Task:

```python
class Task(ABC):
    ...

class DesignTask(Task):
    ...

class WebsiteTask(Task):
    ...

class PhotographyTask(Task):
    ...

class VideographyTask(Task):
    ...

class StreamingTask(Task):
    ...

class LedTask(Task):
    ...

class DroneTask(Task):
    ...
```

---

## 3. Abstraction

Abstraction digunakan untuk membuat class sebagai kerangka dasar.

Contoh:

```python
class User(ABC):

    @abstractmethod
    def dashboard(self):
        pass
```

Dan:

```python
class Task(ABC):

    @abstractmethod
    def process_task(self):
        pass
```

Artinya setiap class turunan wajib memiliki method tersebut.

---

## 4. Polymorphism

Polymorphism digunakan ketika satu method mempunyai implementasi yang berbeda pada class turunan.

Contoh:

```python
class DesignTask(Task):

    def process_task(self):
        return "Membuat desain grafis"
```

Sedangkan:

```python
class WebsiteTask(Task):

    def process_task(self):
        return "Mengembangkan website"
```

Method yang digunakan sama:

```python
process_task()
```

tetapi hasilnya berbeda sesuai jenis task.

---

# 🔄 Alur Sistem

```text
User
 │
 ├── Admin
 │
 ├── Coordinator
 │
 └── Member
```

Untuk tugas:

```text
Task
 │
 ├── DesignTask
 ├── WebsiteTask
 ├── PhotographyTask
 ├── VideographyTask
 ├── StreamingTask
 ├── LedTask
 └── DroneTask
```

Alur website:

```text
index.html
     ↓
    Flask
   app.py
     ↓
  model.py
     ↓
   Object OOP
     ↓
  Data ditampilkan
     ↓
 index.html
```

---

# 📋 Contoh Alur Input Tugas

Koordinator memasukkan:

```text
Nama Tugas : Membuat Poster Acara
Divisi     : Desain Grafis
Anggota    : Anggota Desain
Deadline   : 20-08-2026
```

Kemudian Flask menerima data tersebut.

```text
index.html
     ↓
   app.py
     ↓
DesignTask()
     ↓
Task
     ↓
Daftar Tugas
```

---

# 📦 Requirements

Library yang digunakan:

```text
Flask
```

Install dengan:

```bash
pip install -r requirements.txt
```

---

# ⚠️ Catatan

Project ini merupakan aplikasi pembelajaran yang dibuat untuk menerapkan konsep:

* Python
* Flask
* OOP
* Encapsulation
* Inheritance
* Polymorphism
* Abstraction

Data aplikasi saat ini disimpan dalam object Python sehingga data dapat kembali kosong ketika program dihentikan.

---

# 👨‍💻 Identitas

**Nama:** Muhamad Azka Masyail
**NIM:** 462025611022

**Project:** Gontor Multimedia Assignment System (GMAS)

**Mata Kuliah:** Object-Oriented Programming / OOP
