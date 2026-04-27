import tkinter as tk
from tkinter import messagebox
def calculate_total():
  prices = {

   'Pizza': 200,

   'Burger': 100,

   'Pasta': 150,

    'Sandwich': 80,

    'Juice': 50

    }
  total=0
  for item,entry in entries.items():
    try:
      qty=int(entry.get())
      if qty > 0:
        total +=prices[item] * qty
    except ValueError:
      messagebox.showerror("invalid input","Please enter valid quantities")
  total_label.config(text=f"total:{total}dirhams")
  
def reset_fields():
  for entry in entry.values():
    entry.delete(0,tk.END)
  total_label.config(text="total:0")
root = tk.Tk()
root.title("restarurant managment system")
root.geometry("400x350")
tk.Label(root, text="Item", font=("Arial",12,"bold")).grid(row=0, column=0, padx=10,pady=5)
tk.Label(root, text="price", font=("Arial",12,"bold")).grid(row=0, column=1, padx=10,pady=5)
tk.Label(root, text="quantity", font=("Arial",12,"bold")).grid(row=0, column=2, padx=10,pady=5)
items = ['Pizza', 'Burger', 'Pasta', 'Sandwich', 'Juice']

prices = [200, 100, 150, 80, 50]

entries = {}
for i, (item,prices) in enumerate(zip(items, prices),start=1):
  tk.Label(root, text=item, font=("arial",12)).grid(row=i,column=0,padx=5) 
  tk.Label(root, text=f"{prices}", font=("arial",12)).grid(row=i,column=1,padx=10, pady=5) 
  entry= tk.Entry(root,width=5)
  entry.grid(row=i, column=2, padx=10,pady=5)
  entries[item] = entry
total_label = tk.Label(root, text="Total: ₹0", font=("Arial", 14, "bold"), fg="green")
total_label.grid(row=len(item) + 1, column=0, columnspan=3,pady=10)
calculate_btn = tk.Button(root,text="calculate total",command=calculate_total,bg="blue",fg="white")
calculate_btn.grid(row=len(items) + 2, column=0, pady=10)
reset_btn = tk.Button(root, text="Reset", command=reset_fields, bg="red", fg="white")
reset_btn.grid(row=len(items) + 2, column=2, pady=10)
root.mainloop()