import tkinter
from tkinter import *
from tkinter import ttk, messagebox
import mysql.connector
import re
import hashlib
from time import strftime
from PIL import Image, ImageTk


class Register:
    def __init__(self, root):
        self.root = root
        self.root.title("Register Form")
        self.root.geometry("1200x600+0+0")

        # Variables
        self.var_fname = StringVar()
        self.var_lname = StringVar()
        self.var_contact = StringVar()
        self.var_email = StringVar()
        self.var_securityQ = StringVar()
        self.var_securityA = StringVar()
        self.var_pass = StringVar()
        self.var_confpass = StringVar()
        self.var_check = IntVar()

        # Background Image
        img = Image.open(r"C:\Users\lenovo\Desktop\data 123\PycharmProjects\LoginWindow\Image\th.jpg").resize((1200, 600), Image.LANCZOS)
        self.bg = ImageTk.PhotoImage(img)
        bg_label = Label(self.root, image=self.bg)
        bg_label.place(x=0, y=0, width=1200, height=600)

        # Left Image
        imgleft = Image.open(r"C:\Users\lenovo\Desktop\data 123\PycharmProjects\LoginWindow\Image\employimg.jpg").resize((400, 520), Image.LANCZOS)
        self.photoimage4 = ImageTk.PhotoImage(imgleft)
        lblimleft = Label(bg_label, image=self.photoimage4, bg="black", borderwidth=0)
        lblimleft.place(x=40, y=40, width=400, height=520)

        # Main Frame
        frame = Frame(bg_label, bg="white")
        frame.place(x=440, y=40, width=700, height=520)

        # Date & Time
        def time():
            string = strftime("[%H:%M:%S]  -  [%d-%m-%Y]")
            label.config(text=string)
            label.after(1000, time)

        label = Label(frame, font=("times new roman", 15, "bold"), fg="red", bg="white")
        label.place(x=0, y=0, width=250, height=41)
        time()

        # Register Label
        register_lbl = Label(frame, text="REGISTER HERE", font=("times new roman", 20, "bold"), fg="green", bg="white")
        register_lbl.place(x=20, y=70)

        # Row 1 - First Name & Last Name
        Label(frame, text="First Name", font=("times new roman", 13, "bold"), bg="white").place(x=30, y=120)
        self.fname_entry = ttk.Entry(frame, textvariable=self.var_fname, font=("times new roman", 13, "bold"))
        self.fname_entry.place(x=30, y=140, width=270, height=20)

        Label(frame, text="Last Name", font=("times new roman", 13, "bold"), bg="white").place(x=400, y=120)
        self.txt_lname = ttk.Entry(frame, textvariable=self.var_lname, font=("times new roman", 13, "bold"))
        self.txt_lname.place(x=400, y=140, width=270, height=20)

        # Row 2 - Contact & Email
        Label(frame, text="Contact No.", font=("times new roman", 13, "bold"), bg="white").place(x=30, y=180)
        self.txt_contect = ttk.Entry(frame, textvariable=self.var_contact, font=("times new roman", 13, "bold"))
        self.txt_contect.place(x=30, y=200, width=270, height=20)

        Label(frame, text="Email ID", font=("times new roman", 13, "bold"), bg="white").place(x=400, y=180)
        self.txt_email = ttk.Entry(frame, textvariable=self.var_email, font=("times new roman", 13, "bold"))
        self.txt_email.place(x=400, y=200, width=270, height=20)

        # Row 3 - Security Question & Answer
        Label(frame, text="Select Security Question", font=("times new roman", 13, "bold"), bg="white").place(x=30, y=240)
        self.combo_security_Q = ttk.Combobox(frame, textvariable=self.var_securityQ, font=("times new roman", 11, "bold"), state="readonly")
        self.combo_security_Q["values"] = ("select", "Your Birth Place", "Your First School", "Your Pet Name")
        self.combo_security_Q.place(x=30, y=260, width=270, height=20)
        self.combo_security_Q.current(0)

        Label(frame, text="Security Answer", font=("times new roman", 13, "bold"), bg="white").place(x=400, y=240)
        self.txt_security = ttk.Entry(frame, textvariable=self.var_securityA, font=("times new roman", 13, "bold"))
        self.txt_security.place(x=400, y=260, width=270, height=20)

        # Row 4 - Password & Confirm Password
        Label(frame, text="Password", font=("times new roman", 13, "bold"), bg="white").place(x=30, y=300)
        self.txt_pswd = ttk.Entry(frame, textvariable=self.var_pass, font=("times new roman", 13, "bold"), show="*")
        self.txt_pswd.place(x=30, y=320, width=270, height=20)

        Label(frame, text="Confirm Password", font=("times new roman", 13, "bold"), bg="white").place(x=400, y=300)
        self.txt_confirm_pswd = ttk.Entry(frame, textvariable=self.var_confpass, font=("times new roman", 13, "bold"), show="*")
        self.txt_confirm_pswd.place(x=400, y=320, width=270, height=20)

        # Terms & Conditions Checkbox
        Checkbutton(frame, variable=self.var_check, text="I Agree to the Terms & Conditions", font=("times new roman", 13, "bold")).place(x=30, y=380)

        # Register Button
        Button(frame, text="Register", command=self.register_data, font=("times new roman", 13, "bold"), bg="green", fg="white").place(x=70, y=430, width=150)

        # Login Button
        Button(frame, text="Login", command=self.return_login, font=("times new roman", 13, "bold"), bg="blue", fg="white").place(x=420, y=430, width=150)

    def register_data(self):
        if self.var_fname.get() == "" or self.var_email.get() == "" or self.var_securityQ.get() == "select":
            messagebox.showerror("Error", "All fields are required")
            return

        if self.var_pass.get() != self.var_confpass.get():
            messagebox.showerror("Error", "Passwords must match")
            return

        if self.var_check.get() == 0:
            messagebox.showerror("Error", "Please agree to the Terms & Conditions")
            return

        # ✅ Hash the password before storing it
        hashed_password = hashlib.sha256(self.var_pass.get().encode()).hexdigest()

        try:
            with mysql.connector.connect(host="localhost", user="root", password="Anuj@123", database="loginwindow") as conn:
                my_cur = conn.cursor()
                my_cur.execute(
                    "INSERT INTO users (fname, lname, contact, email, securityQ, securityA, password) VALUES (%s, %s, %s, %s, %s, %s, %s)",
                    (self.var_fname.get(), self.var_lname.get(), self.var_contact.get(), self.var_email.get(), self.var_securityQ.get(), self.var_securityA.get(), hashed_password)
                )
                conn.commit()
                messagebox.showinfo("Success", "Registered Successfully")
                self.clear_fields()
        except mysql.connector.Error as err:
            messagebox.showerror("Database Error", f"Error: {err}")

    def clear_fields(self):
        self.var_fname.set("")
        self.var_lname.set("")
        self.var_contact.set("")
        self.var_email.set("")
        self.var_securityQ.set("select")
        self.var_securityA.set("")
        self.var_pass.set("")
        self.var_confpass.set("")
        self.var_check.set(0)
            

    def return_login(self):
        self.root.destroy()


if __name__ == "__main__":
    root = Tk()
    app = Register(root)
    root.mainloop()
