import tkinter as tk
from tkinter import ttk

class BMICalculatorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Smart BMI Calculator")
        self.root.geometry("380x420")
        self.root.resizable(False, False)

        # Variables
        self.unit_mode = tk.StringVar(value="Metric")
        self.weight_var = tk.DoubleVar(value=70.0)
        self.height_var = tk.DoubleVar(value=170.0)

        self._build_ui()
        self.calculate_bmi()

    def _build_ui(self):
        # Unit Toggle
        unit_frame = ttk.Frame(self.root)
        unit_frame.pack(pady=10)
        
        ttk.Radiobutton(unit_frame, text="Metric (kg / cm)", variable=self.unit_mode, 
                        value="Metric", command=self._on_unit_change).pack(side=tk.LEFT, padx=10)
        ttk.Radiobutton(unit_frame, text="Imperial (lbs / in)", variable=self.unit_mode, 
                        value="Imperial", command=self._on_unit_change).pack(side=tk.LEFT, padx=10)

        # Weight Control
        self.lbl_weight = ttk.Label(self.root, text="Weight: 70 kg", font=("Helvetica", 10, "bold"))
        self.lbl_weight.pack(pady=(10, 0))
        
        self.slider_weight = ttk.Scale(self.root, from_=30, to=180, variable=self.weight_var, 
                                       command=lambda _: self.calculate_bmi())
        self.slider_weight.pack(fill=tk.X, padx=30, pady=5)

        # Height Control
        self.lbl_height = ttk.Label(self.root, text="Height: 170 cm", font=("Helvetica", 10, "bold"))
        self.lbl_height.pack(pady=(10, 0))
        
        self.slider_height = ttk.Scale(self.root, from_=100, to=220, variable=self.height_var, 
                                       command=lambda _: self.calculate_bmi())
        self.slider_height.pack(fill=tk.X, padx=30, pady=5)

        # Result Display Area
        self.lbl_bmi_value = tk.Label(self.root, text="--", font=("Helvetica", 32, "bold"))
        self.lbl_bmi_value.pack(pady=(20, 0))

        self.lbl_category = tk.Label(self.root, text="--", font=("Helvetica", 12))
        self.lbl_category.pack(pady=5)

    def _on_unit_change(self):
        if self.unit_mode.get() == "Metric":
            self.weight_var.set(70.0)
            self.height_var.set(170.0)
            self.slider_weight.config(from_=30, to=180)
            self.slider_height.config(from_=100, to=220)
        else:
            self.weight_var.set(150.0)
            self.height_var.set(67.0)
            self.slider_weight.config(from_=70, to=400)
            self.slider_height.config(from_=40, to=85)
        self.calculate_bmi()

    def calculate_bmi(self):
        w = self.weight_var.get()
        h = self.height_var.get()
        unit = self.unit_mode.get()

        if unit == "Metric":
            self.lbl_weight.config(text=f"Weight: {w:.1f} kg")
            self.lbl_height.config(text=f"Height: {h:.1f} cm")
            bmi = w / ((h / 100) ** 2)
        else:
            self.lbl_weight.config(text=f"Weight: {w:.1f} lbs")
            self.lbl_height.config(text=f"Height: {h:.1f} in")
            bmi = (w / (h ** 2)) * 703

        self.lbl_bmi_value.config(text=f"{bmi:.1f}")

        # Update category and display color
        if bmi < 18.5:
            cat, color = "Underweight", "#3498db"
        elif 18.5 <= bmi < 25.0:
            cat, color = "Normal Weight", "#2ecc71"
        elif 25.0 <= bmi < 30.0:
            cat, color = "Overweight", "#f39c12"
        else:
            cat, color = "Obese", "#e74c3c"

        self.lbl_bmi_value.config(fg=color)
        self.lbl_category.config(text=cat, fg=color)

if __name__ == "__main__":
    root = tk.Tk()
    app = BMICalculatorApp(root)
    root.mainloop()