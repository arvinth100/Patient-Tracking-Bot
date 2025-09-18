# 🩺 Patient Tracking Bot

A simple and user-friendly desktop application for tracking patient details, checking symptoms, setting medicine reminders, and visualizing patient data. Built with Python and Tkinter.

---

## Features

- **Add Patient:** Store patient name, age, disease, contact, medicine, and medicine time.
- **Symptom Checker:** Enter symptoms and get instant AI-powered suggestions for possible conditions.
- **Medicine Reminder:** Automatic reminders for patients to take their medicine at the scheduled time.
- **Save/Load Data:** Save all patient data to a JSON file or load it back anytime.
- **Health Progress Graph:** Visualize patient age distribution with a single click.
- **Beautiful Table View:** See all patient records in a sortable table.

---

## How to Run

1. **Install Requirements:**
    ```bash
    pip install matplotlib
    ```

2. **Run the App:**
    ```bash
    python app.py
    ```

---

## Usage

- **Add Patient:**  
  Fill in the patient details and click **Add Patient**.

- **Check Symptoms:**  
  Enter symptoms (e.g., "fever and cough") and click **Check Symptoms** for instant suggestions.

- **Medicine Reminder:**  
  The app checks every minute and pops up a reminder if it's time for any patient's medicine.

- **Save/Load Data:**  
  Use **Save Data** to export all patient records to a JSON file, or **Load Data** to import them.

- **Show Graph:**  
  Click **Show Graph** to see a bar chart of patient ages.

---

## Example

```
1. Add a patient: Name: John, Age: 30, Disease: Fever, Contact: 1234567890, Medicine: Paracetamol, Time: 14:30
2. Enter symptoms: "fever and cough" → Suggests: Possible Flu or COVID.
3. At 14:30, a popup reminds: "John should take Paracetamol now!"
```

---

## Notes

- The symptom checker uses simple AI rules for demonstration and is not a substitute for medical advice.
- All data is stored in memory unless saved manually.

---

## License

This project