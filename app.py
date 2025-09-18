import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import datetime
import json
import matplotlib.pyplot as plt

# ----------------------------
# Patient Data Store
# ----------------------------
patients = []

# ----------------------------
# Add Patient Function
# ----------------------------
def add_patient():
    name = entry_name.get()
    age = entry_age.get()
    disease = entry_disease.get()
    contact = entry_contact.get()
    medicine = entry_medicine.get()
    time = entry_time.get()
    
    if name and age and disease and contact:
        patient = {
            "Name": name,
            "Age": age,
            "Disease": disease,
            "Contact": contact,
            "Medicine": medicine,
            "Time": time,
            "History": [disease]  # store disease history
        }
        patients.append(patient)
        update_table()
        clear_fields()
        messagebox.showinfo("Success", "Patient added successfully!")
    else:
        messagebox.showwarning("Warning", "Please fill all fields")

# ----------------------------
# Symptom Checker (Simple Rules)
# ----------------------------
def check_symptoms():
    symptoms = entry_symptom.get().lower()
    if not symptoms:
        messagebox.showwarning("Warning", "Enter symptoms first!")
        return

    if "fever" in symptoms and "cough" in symptoms:
        result = "Possible Flu or COVID. Please consult a doctor."
    elif "chest pain" in symptoms:
        result = "Possible Heart issue. Immediate consultation needed!"
    elif "headache" in symptoms and "blurred vision" in symptoms:
        result = "Possible Migraine or BP issue."
    else:
        result = "Symptoms not recognized. Please see a doctor."

    messagebox.showinfo("Symptom Checker Result", result)

# ----------------------------
# Medicine Reminder
# ----------------------------
def check_reminders():
    now = datetime.datetime.now().strftime("%H:%M")
    for patient in patients:
        if patient["Time"] == now and patient["Medicine"]:
            messagebox.showinfo("Medicine Reminder",
                                f"{patient['Name']} should take {patient['Medicine']} now!")
    root.after(60000, check_reminders)  # check every 60 seconds

# ----------------------------
# Save Data to JSON
# ----------------------------
def save_data():
    file_path = filedialog.asksaveasfilename(defaultextension=".json",
                                             filetypes=[("JSON Files", "*.json")])
    if file_path:
        with open(file_path, "w") as f:
            json.dump(patients, f, indent=4)
        messagebox.showinfo("Saved", "Patient data saved successfully!")

# ----------------------------
# Load Data from JSON
# ----------------------------
def load_data():
    file_path = filedialog.askopenfilename(filetypes=[("JSON Files", "*.json")])
    if file_path:
        with open(file_path, "r") as f:
            loaded_patients = json.load(f)
            patients.clear()
            patients.extend(loaded_patients)
            update_table()
        messagebox.showinfo("Loaded", "Patient data loaded successfully!")

# ----------------------------
# Health Progress Graph
# ----------------------------
def show_graph():
    if not patients:
        messagebox.showwarning("Warning", "No patient data available for graph")
        return
    
    names = [p["Name"] for p in patients]
    ages = [int(p["Age"]) for p in patients]
    
    plt.figure(figsize=(6, 4))
    plt.bar(names, ages, color="skyblue")
    plt.xlabel("Patients")
    plt.ylabel("Age")
    plt.title("Patient Age Distribution")
    plt.show()

# ----------------------------
# Clear Fields
# ----------------------------
def clear_fields():
    entry_name.delete(0, tk.END)
    entry_age.delete(0, tk.END)
    entry_disease.delete(0, tk.END)
    entry_contact.delete(0, tk.END)
    entry_medicine.delete(0, tk.END)
    entry_time.delete(0, tk.END)
    entry_symptom.delete(0, tk.END)

# ----------------------------
# Update Table
# ----------------------------
def update_table():
    for row in tree.get_children():
        tree.delete(row)
    for i, patient in enumerate(patients, start=1):
        tree.insert("", "end", values=(i, patient["Name"], patient["Age"], patient["Disease"],
                                       patient["Contact"], patient["Medicine"], patient["Time"]))

# ----------------------------
# GUI Setup
# ----------------------------
root = tk.Tk()
root.title("🩺 Patient Tracking Bot")
root.geometry("950x650")
root.configure(bg="#f0f8ff")

# Title
title_label = tk.Label(root, text="🩺 Patient Tracking Bot", font=("Arial", 22, "bold"), bg="#f0f8ff", fg="darkblue")
title_label.pack(pady=10)

# Input Frame
frame = tk.Frame(root, bg="#f0f8ff")
frame.pack(pady=10)

labels = ["Name", "Age", "Disease", "Contact", "Medicine", "Time (HH:MM)"]
entries = []

for i, text in enumerate(labels):
    tk.Label(frame, text=f"{text}:", bg="#f0f8ff", font=("Arial", 10, "bold")).grid(row=i, column=0, padx=5, pady=5, sticky="e")
    entry = tk.Entry(frame)
    entry.grid(row=i, column=1, padx=5, pady=5)
    entries.append(entry)

entry_name, entry_age, entry_disease, entry_contact, entry_medicine, entry_time = entries

# Buttons
btn_frame = tk.Frame(root, bg="#f0f8ff")
btn_frame.pack(pady=10)

btn_add = tk.Button(btn_frame, text="Add Patient", command=add_patient, bg="green", fg="white", width=15)
btn_add.grid(row=0, column=0, padx=10)

btn_symptom = tk.Button(btn_frame, text="Check Symptoms", command=check_symptoms, bg="purple", fg="white", width=15)
btn_symptom.grid(row=0, column=1, padx=10)

btn_save = tk.Button(btn_frame, text="Save Data", command=save_data, bg="blue", fg="white", width=15)
btn_save.grid(row=0, column=2, padx=10)

btn_load = tk.Button(btn_frame, text="Load Data", command=load_data, bg="orange", fg="white", width=15)
btn_load.grid(row=0, column=3, padx=10)

btn_graph = tk.Button(btn_frame, text="Show Graph", command=show_graph, bg="darkred", fg="white", width=15)
btn_graph.grid(row=0, column=4, padx=10)

# Symptom Input
tk.Label(root, text="Enter Symptoms:", bg="#f0f8ff", font=("Arial", 10, "bold")).pack()
entry_symptom = tk.Entry(root, width=50)
entry_symptom.pack(pady=5)

# Table
columns = ("ID", "Name", "Age", "Disease", "Contact", "Medicine", "Time")
tree = ttk.Treeview(root, columns=columns, show="headings", height=12)
for col in columns:
    tree.heading(col, text=col)
    tree.column(col, width=120, anchor="center")

tree.pack(pady=20)

# Start reminder loop
root.after(60000, check_reminders)

root.mainloop()
