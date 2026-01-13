{
    "name": "Bank Loan Approval Prediction",
    "version": "1.0.0",
    "summary": "Predict bank loan approval using Machine Learning (SVM)",
    "description": """
Bank Loan Approval Prediction System
====================================

This module integrates a Machine Learning model into Odoo 16 Community
to predict whether a bank loan application should be Approved or Rejected.

Key Features:
-------------
• Collects loan applicant details through an Odoo form
• Uses a trained Support Vector Machine (SVM) model
• Applies the same preprocessing and feature scaling used during training
• Predicts loan approval status in real time
• Demonstrates ML integration with enterprise applications

Technical Details:
------------------
• Dataset: Loan Prediction Problem Dataset (Kaggle)
• Algorithm: Support Vector Machine (SVM)
• Evaluation Metrics: Confusion Matrix, Precision, Recall, F1-score
• ML Libraries: Scikit-learn, Pandas, NumPy

Note:
-----
This module is developed for academic and demonstration purposes
and does not replace real-world banking decision systems.
    """,
    "author": "Harikrishnan R",
    "category": "Tools",
    "license": "LGPL-3",
    "depends": ["base"],
    'external_dependencies': {
            'python': ['joblib', 'numpy', 'sklearn']
        },
    "data": [
        "security/ir.model.access.csv",
        "views/loan_application_view.xml",
    ],
    "installable": True,
    "application": False,
    "auto_install": False,
}
