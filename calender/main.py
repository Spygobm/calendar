import tkinter as tk
import calendar 

def show_calender():
    #creating a window on the top of the main window
    calender_window = tk.Toplevel(window)
    calender_window.title("Calender")
    calender_window.geometry("600x400")

    year = year_entrey.get()
    if year.isdigit():
        year = int(year)
        calender_data = calendar.calendar(year)
        #in order to display formated data we will use the text widget
        calendar_text = tk.Text(calender_window,wrap = "none",font = ("Courier",10,"bold"))
        calendar_text.insert(tk.END,calender_data)
        calendar_text.pack()
        
    

    else:
        error_label = tk.Label(calender_window,text = "invalid data",bg = "red")
        error_label.pack()

window = tk.Tk()
window.title("CALENDER")
window.geometry("400x400")

calender_label = tk.Label(window,text = "Calender",bg = "grey",width = 12,font = ("Helvetica",35,"bold"))
calender_label.pack(pady = 10)

year_label = tk.Label(window,text = "Enter Year",bg = "green",font = ("Arial",20))
year_label.pack()

year_entrey = tk.Entry(window,bg = "black")
year_entrey.pack(pady = 2)

show_button = tk.Button(window,text = "Show Calender", bg = "red",fg = "black",font = ("Helvetica",10),command = show_calender)
show_button.pack(pady = 3)
exit_button = tk.Button(window,text = "Exit",bg = "red",fg = "black",font = ("Helvetica",10),command = window.destroy)
exit_button.pack()



window.mainloop()