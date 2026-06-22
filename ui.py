import tkinter as tk
from tkinter import messagebox, PhotoImage
import os


def create_ui():

    root = tk.Tk()

    root.title("NayePankh Foundation")

    root.geometry("1400x850")

    root.configure(
        bg="#eef2ff"
    )

    logo = None
    volunteer = None

    try:

        logo = PhotoImage(
            file="assets/logo.png"
        )

        logo = logo.subsample(3, 3)

    except:
        pass


    try:

        volunteer = PhotoImage(
            file="assets/volunteer.png"
        )

        volunteer = volunteer.subsample(2, 2)

    except:
        pass


    # ---------- FUNCTIONS ----------

    def register():

        name = name_entry.get()

        email = email_entry.get()

        if name == "" or email == "":

            messagebox.showwarning(
                "Error",
                "Fill all fields"
            )

            return


        os.makedirs(
            "data",
            exist_ok=True
        )


        with open(

            "data/volunteers.txt",

            "a",

            encoding="utf-8"

        ) as file:

            file.write(
                f"{name} | {email}\n"
            )


        messagebox.showinfo(

            "Success",

            "Volunteer Registered"

        )

        clear()


    def view():

        output.delete(
            "1.0",
            tk.END
        )

        try:

            with open(

                "data/volunteers.txt",

                "r",

                encoding="utf-8"

            ) as file:

                output.insert(
                    tk.END,
                    file.read()
                )

        except:

            output.insert(
                tk.END,
                "No Data Found"
            )


    def search():

        key = name_entry.get()

        output.delete(
            "1.0",
            tk.END
        )

        try:

            found = False

            with open(

                "data/volunteers.txt",

                "r",

                encoding="utf-8"

            ) as file:

                for row in file:

                    if key.lower() in row.lower():

                        output.insert(
                            tk.END,
                            row
                        )

                        found = True

                if not found:

                    output.insert(
                        tk.END,
                        "Volunteer Not Found"
                    )

        except:

            pass


    def report():

        try:

            with open(

                "data/volunteers.txt",

                "r",

                encoding="utf-8"

            ) as file:

                data = file.read()


            with open(

                "data/reports.txt",

                "w",

                encoding="utf-8"

            ) as file:

                file.write(
                    "Volunteer Report\n\n"
                )

                file.write(
                    data
                )


            messagebox.showinfo(
                "Done",
                "Report Generated"
            )

        except:

            pass


    def clear():

        name_entry.delete(
            0,
            tk.END
        )

        email_entry.delete(
            0,
            tk.END
        )

        output.delete(
            "1.0",
            tk.END
        )


    # ---------- HEADER ----------

    top = tk.Frame(

        root,

        bg="#1e3a8a",

        height=140

    )

    top.pack(
        fill="x"
    )


    if logo:

        logo_label = tk.Label(

            top,

            image=logo,

            bg="#1e3a8a"

        )

        logo_label.image = logo

        logo_label.pack(
            pady=5
        )


    tk.Label(

        top,

        text="NayePankh Foundation",

        bg="#1e3a8a",

        fg="white",

        font=("Segoe UI", 30, "bold")

    ).pack()


    tk.Label(

        top,

        text="Volunteer Management Dashboard",

        bg="#1e3a8a",

        fg="#dbeafe",

        font=("Segoe UI", 14)

    ).pack()



    # ---------- MAIN ----------

    main = tk.Frame(

        root,

        bg="#eef2ff"

    )

    main.pack(
        pady=25
    )



    # LEFT

    left = tk.Frame(

        main,

        bg="white",

        width=700,

        height=620

    )

    left.grid(
        row=0,
        column=0,
        padx=25
    )

    left.pack_propagate(False)



    # RIGHT

    right = tk.Frame(

        main,

        bg="white",

        width=430,

        height=620

    )

    right.grid(
        row=0,
        column=1
    )

    right.pack_propagate(False)



    tk.Label(

        left,

        text="Volunteer Registration",

        font=("Segoe UI", 24, "bold"),

        bg="white"

    ).pack(
        pady=15
    )


    if volunteer:

        image = tk.Label(

            left,

            image=volunteer,

            bg="white"

        )

        image.image = volunteer

        image.pack(
            pady=10
        )



    tk.Label(

        left,

        text="Full Name",

        bg="white",

        font=("Segoe UI", 13)

    ).pack()


    name_entry = tk.Entry(

        left,

        width=42,

        font=("Segoe UI", 18),

        bg="#f8fafc",

        bd=0

    )

    name_entry.pack(
        pady=15,
        ipady=12
    )



    tk.Label(

        left,

        text="Email",

        bg="white",

        font=("Segoe UI", 13)

    ).pack()


    email_entry = tk.Entry(

        left,

        width=42,

        font=("Segoe UI", 18),

        bg="#f8fafc",

        bd=0

    )

    email_entry.pack(
        pady=15,
        ipady=12
    )



    btn_frame = tk.Frame(
        left,
        bg="white"
    )

    btn_frame.pack(
        pady=20
    )


    buttons = [

        ("Register", "#2563eb", register),

        ("View", "#10b981", view),

        ("Search", "#9333ea", search),

        ("Report", "#f59e0b", report),

        ("Clear", "#ef4444", clear)

    ]


    for i, b in enumerate(buttons):

        tk.Button(

            btn_frame,

            text=b[0],

            bg=b[1],

            fg="white",

            width=12,

            height=2,

            bd=0,

            font=("Segoe UI", 11, "bold"),

            command=b[2]

        ).grid(
            row=0,
            column=i,
            padx=6
        )



    tk.Label(

        right,

        text="Volunteer Records",

        font=("Segoe UI", 22, "bold"),

        bg="white"

    ).pack(
        pady=20
    )


    output = tk.Text(

        right,

        width=45,

        height=22,

        bg="#f8fafc",

        font=("Consolas", 11),

        bd=0

    )

    output.pack(
        pady=10
    )


    footer = tk.Label(

        root,

        text="Made with ❤️ | NayePankh Foundation Internship",

        bg="#eef2ff",

        fg="#64748b"

    )

    footer.pack(
        pady=15
    )


    root.mainloop()