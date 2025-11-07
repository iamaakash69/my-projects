from tkinter import *
import tkinter as tk
from tkinter import ttk
import pymysql
from tkinter import messagebox

class employee():
    def __init__(self, root):
        self.root = root
        self.root.title("Employee Management")
        self.root.geometry("1400x650+0+0")
        self.mainTitle = tk.Label(self.root, text="Employee Management System", bg="darkviolet", fg="azure",font=("Bahnschrift",22,"bold"))
        self.mainTitle.pack(side=tk.TOP,fill="both")

        #--variables--
        self.empId = tk.IntVar()
        self.empName = tk.StringVar()
        self.empDesig = tk.StringVar()
        self.empSal = tk.IntVar()
        self.empGender = tk.StringVar()
        self.empAddr = tk.StringVar()
        self.searchType = tk.StringVar()
        self.searchInp = tk.StringVar()

        #--FRAME_1--
        self.frame1 = tk.Frame(self.root, bg="royalblue",bd=5, relief="ridge")
        self.frame1.place(x=10,y=50, width=400, height=590)

        self.IdLabel = tk.Label(self.frame1,text="Employee ID  :", bg="royalblue", fg="white", font=("Arial",14,"bold"))
        self.IdLabel.grid(row=0,column=0, padx=10, pady=10)
        self.IdInp = tk.Entry(self.frame1, font=("Arial",14), width=18, textvariable=self.empId)
        self.IdInp.grid(row=0, column=1, padx=1, pady=10)

        self.nameLabel = tk.Label(self.frame1,text="Employee Name :", bg="royalblue", fg="white", font=("Arial",14,"bold"))
        self.nameLabel.grid(row=1,column=0, padx=1, pady=10)
        self.nameInp = tk.Entry(self.frame1, font=("Arial",14), width=18, textvariable=self.empName)
        self.nameInp.grid(row=1, column=1, padx=1, pady=10)

        self.desLabel = tk.Label(self.frame1,text="Designation :", bg="royalblue", fg="white", font=("Arial",14,"bold"))
        self.desLabel.grid(row=2,column=0, padx=1, pady=10)
        self.desInp = tk.Entry(self.frame1, font=("Arial",14), width=18, textvariable=self.empDesig)
        self.desInp.grid(row=2, column=1, padx=1, pady=10)

        self.salLabel = tk.Label(self.frame1,text="Salary :", bg="royalblue", fg="white", font=("Arial",14,"bold"))
        self.salLabel.grid(row=3,column=0, padx=0 , pady=10)
        self.salInp = tk.Entry(self.frame1, font=("Arial",14), width=18, textvariable=self.empSal)
        self.salInp.grid(row=3, column=1, padx=1, pady=10)

        self.genLabel = tk.Label(self.frame1,text="Gender :", bg="royalblue", fg="white", font=("Arial",14,"bold"))
        self.genLabel.grid(row=4,column=0, padx=1, pady=10)
        self.genInp = ttk.Combobox(self.frame1, font=("Arial",14),width=16, state='readonly', textvariable=self.empAddr)
        self.genInp['values'] = ("Male", "Female")
        self.genInp.grid(row=4, column=1, padx=1, pady=10)

        self.addrLabel = tk.Label(self.frame1,text="Address :", bg="royalblue", fg="white", font=("Arial",14,"bold"))
        self.addrLabel.grid(row=5,column=0, padx=0 , pady=10)
        self.addrInp = tk.Text(self.frame1, font=("Arial",14), width=18, height=3)
        self.addrInp.grid(row=5, column=1, padx=1, pady=10)

        # --Button Frame--
        self.btnFrame = tk.Frame(self.frame1, bg="royalblue",bd=3,relief="ridge")
        self.btnFrame.place(x=20, y=380, width=350, height=150)

        self.addbtn = tk.Button(self.btnFrame, width=10,text="ADD", font=("Arial",14,"bold"), command=self.add)
        self.addbtn.grid(row=0, column=0,padx=20, pady=20)

        self.updatebtn = tk.Button(self.btnFrame, width=10,text="UPDATE", font=("Arial",14,"bold"), command=self.update)
        self.updatebtn.grid(row=0, column=1,padx=20, pady=20)

        self.delbtn = tk.Button(self.btnFrame, width=10,text="DELETE", font=("Arial",14,"bold"), command=self.remove)
        self.delbtn.grid(row=1, column=0,padx=20, pady=10)

        self.clrbtn = tk.Button(self.btnFrame, width=10,text="CLEAR", font=("Arial",14,"bold"), command=self.clear)
        self.clrbtn.grid(row=1, column=1,padx=20, pady=10)

        #--FRAME_2--
        self.frame2 = tk.Frame(self.root, bg="royalblue", bd=5, relief="ridge")
        self.frame2.place(x=420, y=50, width=970, height=590)

        self.searchLabel = tk.Label(self.frame2, padx=5, text="Search", bg="lightblue",fg="white", font=("Arial",14,"bold"))
        self.searchLabel.grid(row=0, column=0, padx=10, pady=10)

        self.searchType = ttk.Combobox(self.frame2, textvariable=self.searchType, font=("Arial",14),width=14, state='readonly')
        self.searchType['values'] = ("ID", "Name")
        self.searchType.grid(row=0, column=1, padx=5, pady=10)

        self.searchInp = tk.Entry(self.frame2, font=("Arial",14), width=18, textvariable=self.searchInp)
        self.searchInp.grid(row=0, column=2, padx=1, pady=10)

        self.searchbtn = tk.Button(self.frame2, width=10,text="Search", font=("Arial",14,"bold"),command=self.search)
        self.searchbtn.grid(row=0, column=3,padx=20, pady=10)

        self.showbtn = tk.Button(self.frame2, width=10,text="Display All", font=("Arial",14,"bold"), command=self.show_all)
        self.showbtn.grid(row=0, column=4,padx=10, pady=10)

        # --- Table Frame ---

        self.tabFrame = tk.Frame(self.frame2, bg="bisque", bd=4, relief="ridge")
        self.tabFrame.place(x=10, y=80, width=930, height=470)

        self.x_scrl = tk.Scrollbar(self.tabFrame, orient='horizontal')
        self.x_scrl.pack(side=tk.BOTTOM,fill='x')

        self.y_scrl = tk.Scrollbar(self.tabFrame, orient='vertical')
        self.y_scrl.pack(side=tk.RIGHT, fill='y')

        self.table = ttk.Treeview(self.tabFrame, columns=('id','name','desig','sal','gen','addr'), xscrollcommand=self.x_scrl, yscrollcommand=self.y_scrl)
        self.x_scrl.config(command=self.table.xview)
        self.y_scrl.config(command=self.table.yview)


        self.table.heading('id', text="Emp_ID")
        self.table.heading('name', text="Emp_Name")
        self.table.heading('desig', text="Emp_Designation")
        self.table.heading('sal', text="Emp_Salary")
        self.table.heading('gen', text="Emp_Gender")
        self.table.heading('addr', text="Emp_Address")
        self.table['show']="headings"

        self.table.column("id",width=100)
        self.table.column("name",width=100)
        self.table.column("desig",width=100)
        self.table.column("sal",width=100)
        self.table.column("gen",width=100)
        self.table.column("addr",width=100)

        self.table.pack(fill='both', expand=1)

        #buttton functions
        
    def add(self):
        conn = pymysql.connect(host="localhost", user="root",passwd="root", database="emp_db")
        cur = conn.cursor()
        cur.execute("insert into emp values (%s,%s,%s,%s,%s,%s)",(self.empId.get(), self.empName.get(), self.empDesig.get(), self.empSal.get(), self.empGender.get(), self.addrInp.get('1.0',tk.END)))
        conn.commit()
        tk.messagebox.showinfo("Success","Data Inserted Successfully!")
        self.get_data()
        conn.close()

    def get_data(self):
        conn = pymysql.connect(host="localhost", user="root",passwd="root", database="emp_db")
        cur = conn.cursor()
        cur.execute("select * from emp")
        data = cur.fetchall()
        if len(data)>0:
            self.table.delete(*self.table.get_children())
            for i in data:
                self.table.insert('',tk.END, values=i)
            conn.commit()
        conn.close()

    def clear(self):
        self.empId.set(0)
        self.empName.set('')
        self.empDesig.set('')
        self.empSal.set(0)
        self.empGender.set('')
        self.addrInp.delete('1.0',tk.END)

    def update(self):
        conn = pymysql.connect(host="localhost", user="root",passwd="root", database="emp_db")
        cur = conn.cursor()
        cur.execute("update emp set name=%s, desig=%s, sal=%s, gender=%s, address=%s where id=%s", (self.empName.get(),
                    self.empDesig.get(),self.empSal.get(),self.empGender.get(),self.addrInp.get('1.0',tk.END),self.empId.get()))
        conn.commit()
        tk.messagebox.showinfo("Success","Data Updated Successfully!")
        self.get_data()
        conn.close()

    def remove(self):
        conn = pymysql.connect(host="localhost", user="root",passwd="root", database="emp_db")
        cur = conn.cursor()
        cur.execute("delete from employee where id=%s", self.empId.get())
        conn.commit()
        tk.messagebox.showinfo("Success","Data Updated Successfully!")
        self.get_data()
        conn.close()

    def search(self):
        conn = pymysql.connect(host="localhost", user="root",passwd="root", database="emp_db")
        cur = conn.cursor()
        cur.execute("select * from emp where " +self.searchType.get()+ " =%s", self.searchInp.get())
        rows = cur.fetchall()
        if len(rows)>0:
            self.table.delete(*self.table.get_children())
            for j in rows:
                self.table.insert('',tk.END, values=j)
            conn.commit()
        else:
            tk.messagebox.showerror("Error", "Data Not Found!")
        conn.close()
        
    def show_all(self):
        conn = pymysql.connect(host="localhost", user="root",passwd="root", database="emp_db")
        cur = conn.cursor()
        cur.execute("select * from emp")
        data = cur.fetchall()
        if len(data)>0:
            self.table.delete(*self.table.get_children())
            for i in data:
                self.table.insert('',tk.END, values=i)
            conn.commit()
        else:
            tk.messagebox.showerror("Error", "Data Not Found!")
        conn.close()

root = tk.Tk()
obj = employee(root)
root.mainloop()