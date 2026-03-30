import tkinter as tk
from tkinter import messagebox

# ======================
# KNOWLEDGE BASE
# ======================
questions = [
    "Apakah teman dekat Anda sering mengonsumsi alkohol atau zat terlarang?",
    "Apakah Anda pernah mendapat ajakan untuk mencoba zat berbahaya?",
    "Apakah pengawasan keluarga terhadap aktivitas Anda rendah?",
    "Apakah lingkungan tempat tinggal rawan pergaulan negatif?",
    "Apakah Anda jarang terlibat dalam kegiatan positif?",
    "Apakah tekanan sosial dari lingkungan cukup kuat?",
    "Apakah Anda merasa lingkungan sekitar kurang mendukung perilaku sehat?"
]

# ======================
# INFERENCE ENGINE
# ======================
def evaluate_environment(answers):
    score = sum(answers)

    if score >= 5:
        return "Lingkungan Berisiko Tinggi", [
            "Kurangi interaksi dengan lingkungan berisiko",
            "Cari komunitas yang lebih positif",
            "Perkuat komunikasi dengan keluarga",
            "Ikuti kegiatan yang membangun diri"
        ]
    elif score >= 3:
        return "Lingkungan Cukup Berisiko", [
            "Waspadai pengaruh lingkungan",
            "Pilih pergaulan secara selektif",
            "Perbanyak aktivitas positif"
        ]
    else:
        return "Lingkungan Aman", [
            "Pertahankan lingkungan positif",
            "Lanjutkan kebiasaan baik",
            "Tetap aktif dalam kegiatan produktif"
        ]

# ======================
# GUI APPLICATION
# ======================
class ExpertSystemApp:
    def _init_(self, root):
        self.root = root
        self.root.title("Sistem Pakar Edukasi Narkoba")
        self.root.geometry("700x500")

        self.answers = []
        self.current_question = 0

        self.main_frame = tk.Frame(root)
        self.main_frame.pack(fill="both", expand=True, padx=20, pady=20)

        self.show_intro()

    # ======================
    # INTRO SCREEN
    # ======================
    def show_intro(self):
        self.clear_frame()

        title = tk.Label(
            self.main_frame,
            text="Sistem Pakar Edukasi Risiko Lingkungan Narkoba",
            font=("Helvetica", 16, "bold")
        )
        title.pack(pady=10)

        desc = tk.Label(
            self.main_frame,
            text=(
                "Aplikasi ini menilai kondisi lingkungan sosial pengguna\n"
                "berdasarkan sistem pakar berbasis rule-based reasoning.\n\n"
                "Jawaban bersifat YA atau TIDAK."
            ),
            justify="center"
        )
        desc.pack(pady=20)

        start_btn = tk.Button(
            self.main_frame,
            text="Mulai Kuisioner",
            width=20,
            command=self.start_questionnaire
        )
        start_btn.pack(pady=10)

    # ======================
    # QUESTIONNAIRE
    # ======================
    def start_questionnaire(self):
        self.answers = []
        self.current_question = 0
        self.show_question()

    def show_question(self):
        self.clear_frame()

        q_label = tk.Label(
            self.main_frame,
            text=f"Pertanyaan {self.current_question + 1} dari {len(questions)}",
            font=("Helvetica", 12, "bold")
        )
        q_label.pack(pady=10)

        question_text = tk.Label(
            self.main_frame,
            text=questions[self.current_question],
            wraplength=600,
            justify="center"
        )
        question_text.pack(pady=20)

        btn_frame = tk.Frame(self.main_frame)
        btn_frame.pack(pady=20)

        yes_btn = tk.Button(
            btn_frame,
            text="YA",
            width=10,
            command=lambda: self.save_answer(1)
        )
        yes_btn.grid(row=0, column=0, padx=10)

        no_btn = tk.Button(
            btn_frame,
            text="TIDAK",
            width=10,
            command=lambda: self.save_answer(0)
        )
        no_btn.grid(row=0, column=1, padx=10)

    def save_answer(self, value):
        self.answers.append(value)
        self.current_question += 1

        if self.current_question < len(questions):
            self.show_question()
        else:
            self.show_result()

    # ======================
    # RESULT SCREEN
    # ======================
    def show_result(self):
        self.clear_frame()

        result, recommendations = evaluate_environment(self.answers)

        result_label = tk.Label(
            self.main_frame,
            text="Hasil Evaluasi",
            font=("Helvetica", 14, "bold")
        )
        result_label.pack(pady=10)

        result_text = tk.Label(
            self.main_frame,
            text=result,
            font=("Helvetica", 12),
            fg="blue"
        )
        result_text.pack(pady=10)

        rec_label = tk.Label(
            self.main_frame,
            text="Saran:",
            font=("Helvetica", 12, "bold")
        )
        rec_label.pack(pady=10)

        for rec in recommendations:
            tk.Label(
                self.main_frame,
                text=f"- {rec}",
                anchor="w",
                justify="left"
            ).pack(fill="x", padx=40)

        reset_btn = tk.Button(
            self.main_frame,
            text="Ulangi Kuisioner",
            command=self.show_intro
        )
        reset_btn.pack(pady=20)

    # ======================
    # UTILITY
    # ======================
    def clear_frame(self):
        for widget in self.main_frame.winfo_children():
            widget.destroy()


# ======================
# RUN APPLICATION
# ======================
if __name__ == "__main__":
    root = tk.Tk()
    app = ExpertSystemApp(root)
    root.mainloop()