import tkinter as tk
from tkinter import messagebox

# Course Data
COURSES = {
    "Engineering": {
        "CSE": (4, 65000, "Computer Science Engineering"),
        "CSE_CS": (4, 75000, "CSE (Cyber Security)"),
        "AI": (4, 80000, "Artificial Intelligence"),
        "MECH": (4, 45000, "Mechanical Engineering"),
    },
    "Arts": {
        "BBA": (3, 16000, "BBA (Gen)"),
        "BSC": (3, 20000, "B.Sc (Applied Science)"),
        "BCA": (3, 15000, "BCA (Computer App)"),
        "BCOM": (3, 18000, "B.Com (Accounts)"),
    }
}

class JJCollegePortal:
    def __init__(self, root):
        self.root = root
        self.root.title("J.J. College of Institutions - Admission Portal")
        self.root.geometry("700x950")
        self.root.configure(bg="#f0f4f7")
        
        self.eligible_data = []
        self.setup_ui()

    def setup_ui(self):
        # Header with College Name
        header = tk.Frame(self.root, bg="#003366", height=100)
        header.pack(fill="x")
        tk.Label(header, text="J.J. COLLEGE OF INSTITUTIONS", font=("Helvetica", 22, "bold"), fg="white", bg="#003366").pack(pady=10)
        tk.Label(header, text="Empowering Excellence | Admission 2026", font=("Arial", 10, "italic"), fg="#ecf0f1", bg="#003366").pack()

        # 1. Student Info
        p_frame = tk.LabelFrame(self.root, text=" Student Profile ", bg="white", padx=15, pady=10, font=("Arial", 10, "bold"))
        p_frame.pack(pady=15, padx=20, fill="x")

        form_labels = [("Name", "name"), ("DOB", "dob"), ("Aadhar", "aadhar"), ("Email", "email")]
        self.inputs = {}

        for i, (txt, key) in enumerate(form_labels):
            tk.Label(p_frame, text=txt, bg="white").grid(row=i, column=0, sticky="w", pady=5)
            ent = tk.Entry(p_frame, width=35, bd=1, relief="solid")
            ent.grid(row=i, column=1, padx=10)
            self.inputs[key] = ent

        # 2. Academic Records
        a_frame = tk.LabelFrame(self.root, text=" Academic Details ", bg="white", padx=15, pady=10, font=("Arial", 10, "bold"))
        a_frame.pack(pady=10, padx=20, fill="x")

        tk.Label(a_frame, text="10th Mark (%):", bg="white").grid(row=0, column=0, sticky="w")
        self.m10 = tk.Entry(a_frame, width=10); self.m10.grid(row=0, column=1, pady=5)

        tk.Label(a_frame, text="11th Mark (%):", bg="white").grid(row=1, column=0, sticky="w")
        self.m11 = tk.Entry(a_frame, width=10); self.m11.grid(row=1, column=1, pady=5)

        tk.Label(a_frame, text="12th Mark (%):", bg="white").grid(row=2, column=0, sticky="w")
        self.m12 = tk.Entry(a_frame, width=10); self.m12.grid(row=2, column=1, pady=5)

        # 3. Engineering Cut-off (Specific)
        tk.Label(a_frame, text="Engineering Cut-off (out of 200):", font=("Arial", 9, "bold"), fg="#c0392b", bg="white").grid(row=3, column=0, pady=10)
        self.cutoff_ent = tk.Entry(a_frame, width=10, bg="#fff9f9", bd=2); self.cutoff_ent.grid(row=3, column=1)

        tk.Button(self.root, text="Verify Eligibility", command=self.process_admission, bg="#27ae60", fg="white", font=("Arial", 12, "bold"), padx=20).pack(pady=15)

        # 4. Eligible Courses
        self.list_frame = tk.LabelFrame(self.root, text=" Eligible Courses at J.J. College ", bg="#f0f4f7")
        self.list_frame.pack(pady=10, padx=20, fill="both", expand=True)

        self.course_listbox = tk.Listbox(self.list_frame, font=("Arial", 11), selectbackground="#3498db")
        self.course_listbox.pack(fill="both", expand=True, padx=10, pady=10)
        self.course_listbox.bind('<<ListboxSelect>>', self.show_final_selection)

    def process_admission(self):
        try:
            name = self.inputs['name'].get()
            m12 = float(self.m12.get())
            cutoff_val = self.cutoff_ent.get()
            
            if not name:
                messagebox.showwarning("Warning", "Please enter Student Name")
                return

            avg_total = (float(self.m10.get()) + float(self.m11.get()) + m12) / 3
            
            self.course_listbox.delete(0, tk.END)
            self.eligible_data = []

            # Logic for Engineering
            if m12 >= 50 and cutoff_val != "":
                if float(cutoff_val) >= 120: # Example cutoff threshold
                    self.add_to_ui("Engineering")
            
            # Logic for Arts
            if m12 >= 35:
                self.add_to_ui("Arts")

            messagebox.showinfo("J.J. College Info", f"Calculation Complete!\nAvg Marks: {avg_total:.2f}%")

        except ValueError:
            messagebox.showerror("Input Error", "Please ensure all marks are filled correctly.")

    def add_to_ui(self, category):
        for k, v in COURSES[category].items():
            self.course_listbox.insert(tk.END, f"[{category}] {v[2]}")
            self.eligible_data.append(v)

    def show_final_selection(self, event):
        idx = self.course_listbox.curselection()
        if idx:
            data = self.eligible_data[idx[0]]
            msg = f"J.J. COLLEGE ADMISSION SUMMARY\n\nCourse: {data[2]}\nDuration: {data[0]} Years\nFees: ₹{data[1]}/year\n\nProceed to document verification?"
            messagebox.askyesno("Final Selection", msg)

if __name__ == "__main__":
    root = tk.Tk()
    app = JJCollegePortal(root)
    root.mainloop()