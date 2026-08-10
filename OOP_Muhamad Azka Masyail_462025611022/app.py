from flask import Flask, render_template, request, redirect, session

from models import (
    Admin,
    Coordinator,
    Member,
    DesignTask,
    WebsiteTask,
    PhotographyTask,
    VideographyTask,
    StreamingTask,
    LedTask,
    DroneTask
)


# ==========================================================
# FLASK
# ==========================================================

app = Flask(__name__)

# Digunakan untuk session login
app.secret_key = "gmas-secret-key"


# ==========================================================
# DATA USER BAWAAN
# ==========================================================

users = [

    Admin(
        "Administrator",
        "admin",
        "admin",
        "Semua"
    ),

    Coordinator(
        "Koordinator Multimedia",
        "koordinator",
        "123",
        "Semua"
    ),

    Member(
        "Anggota Desain Grafis",
        "desain",
        "123",
        "Desain Grafis"
    ),

    Member(
        "Anggota Website",
        "website",
        "123",
        "Website"
    ),

    Member(
        "Anggota Fotografi",
        "fotografi",
        "123",
        "Fotografi"
    ),

    Member(
        "Anggota Videografi",
        "videografi",
        "123",
        "Videografi"
    ),

    Member(
        "Anggota Streaming",
        "streaming",
        "123",
        "Streaming"
    ),

    Member(
        "Anggota LED Videotron",
        "led",
        "123",
        "LED Videotron"
    ),

    Member(
        "Anggota Drone",
        "drone",
        "123",
        "Drone"
    )
]


# ==========================================================
# DATA KEGIATAN
# ==========================================================

tasks = []


# ==========================================================
# DAFTAR DIVISI
# ==========================================================

DIVISIONS = [
    "Desain Grafis",
    "Website",
    "Fotografi",
    "Videografi",
    "Streaming",
    "LED Videotron",
    "Drone"
]


# ==========================================================
# MEMBUAT OBJECT TASK
# ==========================================================

def create_task(nama, divisi, anggota, deadline):
    """
    Membuat object Task berdasarkan divisi.

    Di sini terjadi polymorphism karena setiap
    divisi menggunakan class Task yang berbeda.
    """

    if divisi == "Desain Grafis":
        return DesignTask(
            nama,
            divisi,
            anggota,
            deadline
        )

    elif divisi == "Website":
        return WebsiteTask(
            nama,
            divisi,
            anggota,
            deadline
        )

    elif divisi == "Fotografi":
        return PhotographyTask(
            nama,
            divisi,
            anggota,
            deadline
        )

    elif divisi == "Videografi":
        return VideographyTask(
            nama,
            divisi,
            anggota,
            deadline
        )

    elif divisi == "Streaming":
        return StreamingTask(
            nama,
            divisi,
            anggota,
            deadline
        )

    elif divisi == "LED Videotron":
        return LedTask(
            nama,
            divisi,
            anggota,
            deadline
        )

    elif divisi == "Drone":
        return DroneTask(
            nama,
            divisi,
            anggota,
            deadline
        )

    return None


# ==========================================================
# MENCARI USER
# ==========================================================

def find_user(username):
    """Mencari user berdasarkan username."""

    for user in users:

        if user.get_username() == username:
            return user

    return None


# ==========================================================
# MENGAMBIL DATA USER KE HTML
# ==========================================================

def user_data(user):
    """Mengubah object User menjadi dictionary untuk HTML."""

    return {
        "nama": user.get_nama(),
        "username": user.get_username(),
        "password": user.get_password(),
        "role": user.__class__.__name__,
        "divisi": user.get_divisi()
    }


# ==========================================================
# HALAMAN UTAMA
# ==========================================================

@app.route("/")
def index():

    username = session.get("username")

    if not username:
        return render_template(
            "index.html",
            page="login"
        )

    user = find_user(username)

    if user is None:
        session.clear()

        return redirect("/")

    role = user.__class__.__name__

    # Statistik
    total = len(tasks)

    menunggu = sum(
        1 for task in tasks
        if task.get_status() == "Menunggu"
    )

    dikerjakan = sum(
        1 for task in tasks
        if task.get_status() == "Dikerjakan"
    )

    revisi = sum(
        1 for task in tasks
        if task.get_status() == "Revisi"
    )

    selesai = sum(
        1 for task in tasks
        if task.get_status() == "Selesai"
    )

    # ------------------------------------------------------
    # Filter kegiatan untuk anggota
    # ------------------------------------------------------

    if role == "Member":

        my_tasks = [
            task for task in tasks
            if task.get_anggota() == user.get_nama()
        ]

    else:

        my_tasks = tasks

    # ------------------------------------------------------
    # Data anggota untuk pilihan koordinator
    # ------------------------------------------------------

    members = [
        user_data(user)
        for user in users
        if isinstance(user, Member)
    ]

    # ------------------------------------------------------
    # Semua user untuk admin
    # ------------------------------------------------------

    all_users = [
        user_data(user)
        for user in users
    ]

    return render_template(
        "index.html",

        page="dashboard",

        user=user_data(user),

        tasks=my_tasks,

        all_tasks=tasks,

        users=all_users,

        members=members,

        divisions=DIVISIONS,

        total=total,

        menunggu=menunggu,

        dikerjakan=dikerjakan,

        revisi=revisi,

        selesai=selesai
    )


# ==========================================================
# LOGIN
# ==========================================================

@app.route("/login", methods=["POST"])
def login():

    username = request.form.get("username", "").strip()
    password = request.form.get("password", "").strip()

    if not username or not password:

        return render_template(
            "index.html",
            page="login",
            error="Username dan password wajib diisi."
        )

    user = find_user(username)

    if user and user.get_password() == password:

        session["username"] = username

        return redirect("/")

    return render_template(
        "index.html",
        page="login",
        error="Username atau password salah."
    )


# ==========================================================
# LOGOUT
# ==========================================================

@app.route("/logout")
def logout():

    session.clear()

    return redirect("/")


# ==========================================================
# TAMBAH USER
# ==========================================================

@app.route("/tambah-user", methods=["POST"])
def tambah_user():

    if session.get("username") != "admin":
        return redirect("/")

    nama = request.form.get("nama", "").strip()
    username = request.form.get("username", "").strip()
    password = request.form.get("password", "").strip()
    role = request.form.get("role", "")
    divisi = request.form.get("divisi", "Semua")

    # Validasi
    if not nama or not username or not password:
        return redirect("/")

    # Cek username
    if find_user(username):
        return redirect("/")

    # Membuat object sesuai role
    if role == "Admin":

        new_user = Admin(
            nama,
            username,
            password,
            "Semua"
        )

    elif role == "Koordinator":

        new_user = Coordinator(
            nama,
            username,
            password,
            "Semua"
        )

    else:

        new_user = Member(
            nama,
            username,
            password,
            divisi
        )

    users.append(new_user)

    return redirect("/")


# HAPUS USER

@app.route("/hapus-user/<username>")
def hapus_user(username):

    if session.get("username") != "admin":
        return redirect("/")

    # Jangan hapus admin utama
    if username == "admin":
        return redirect("/")

    user = find_user(username)

    if user:
        users.remove(user)

    return redirect("/")


# TAMBAH KEGIATAN

@app.route("/tambah-kegiatan", methods=["POST"])
def tambah_kegiatan():

    username = session.get("username")

    if username != "koordinator":
        return redirect("/")

    nama = request.form.get("nama", "").strip()
    divisi = request.form.get("divisi", "")
    anggota = request.form.get("anggota", "")
    deadline = request.form.get("deadline", "")

    # Validasi
    if not nama or not divisi or not anggota or not deadline:
        return redirect("/")

    # Cari anggota
    selected_member = None

    for user in users:

        if (
            isinstance(user, Member)
            and user.get_nama() == anggota
            and user.get_divisi() == divisi
        ):
            selected_member = user
            break

    if selected_member is None:
        return redirect("/")

    # Buat object Task
    task = create_task(
        nama,
        divisi,
        anggota,
        deadline
    )

    if task:
        tasks.append(task)

    return redirect("/")


# UPDATE PROGRES ANGGOTA

@app.route("/update-progres/<int:index>", methods=["POST"])
def update_progres(index):

    username = session.get("username")

    if not username:
        return redirect("/")

    user = find_user(username)

    if not isinstance(user, Member):
        return redirect("/")

    if index < 0 or index >= len(tasks):
        return redirect("/")

    task = tasks[index]

    # Pastikan task milik anggota
    if task.get_anggota() != user.get_nama():
        return redirect("/")

    try:

        progres = int(
            request.form.get("progres", 0)
        )

        if 0 <= progres <= 100:
            task.set_progres(progres)

    except ValueError:
        pass

    return redirect("/")


# UPDATE STATUS KOORDINATOR


@app.route("/update-status/<int:index>", methods=["POST"])
def update_status(index):

    username = session.get("username")

    if username != "koordinator":
        return redirect("/")

    if index < 0 or index >= len(tasks):
        return redirect("/")

    status = request.form.get("status")

    allowed_status = [
        "Menunggu",
        "Dikerjakan",
        "Revisi",
        "Selesai"
    ]

    if status in allowed_status:

        tasks[index].set_status(status)

        if status == "Selesai":
            tasks[index].set_progres(100)

    return redirect("/")


# ==========================================================
# JALANKAN FLASK
# ==========================================================

if __name__ == "__main__":
    app.run(debug=True)