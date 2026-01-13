
---

## 📌 Important Notes

- The **Bank Loan Approval module** is located inside the  
  **`custom_addons/`** directory.
- The **Odoo framework source code** is located inside  
  **`odoo-16.0/`** directory.
- The trained machine learning models (`.pkl` files) are stored inside  
  `custom_addons/bank_loan_approval/ml_models/`.

---

## ⚙️ Technologies Used

- **Odoo 16**
- **Python 3**
- **Machine Learning**
  - Scikit-learn (SVM)
  - Pandas, NumPy
- **Joblib** (Model serialization)

---

## 🧠 Machine Learning Workflow

1. Loan dataset preprocessing and cleaning
2. Feature encoding and scaling
3. Training SVM models (Linear & RBF)
4. Model evaluation and selection
5. Saving trained model and scaler
6. Integrating the model with Odoo backend
7. Real-time prediction via Odoo form

---

## 🚀 How to Run the Project

1. Ensure Odoo 16 dependencies are installed
2. Place the custom module inside `custom_addons/`
3. Update the `addons_path` in `odoo.conf`:
