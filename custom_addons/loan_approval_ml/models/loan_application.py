import os
import joblib
import numpy as np
import pandas as pd

from odoo import models, fields, api
from odoo.exceptions import ValidationError


class LoanApplication(models.Model):
    _name = "loan.application"
    _description = "Loan Application"

    name = fields.Char(
        string="Application Number",
        readonly=True,
        copy=False,
        default="New"
    )
    salutation = fields.Selection([
        ('mr', 'Mr'),
        ('ms', 'Ms'),
        ('mrs', 'Mrs')
    ], string="Salutation", required=True)

    applicant_name = fields.Char(
        string="Applicant Name",
        required=True
    )

    # ML input fields
    gender = fields.Selection([
        ('male', 'Male'),
        ('female', 'Female')
    ], required=True)

    married = fields.Selection([
        ('yes', 'Yes'),
        ('no', 'No')
    ], required=True)

    dependents = fields.Integer(required=True)

    education = fields.Selection([
        ('graduate', 'Graduate'),
        ('not_graduate', 'Not Graduate')
    ], required=True)

    self_employed = fields.Selection([
        ('yes', 'Yes'),
        ('no', 'No')
    ], required=True)

    applicant_income = fields.Float(required=True)
    coapplicant_income = fields.Float(required=True)
    loan_amount = fields.Float(required=True)
    loan_term_years = fields.Selection(
        [(str(i), f"{i} Year(s)") for i in range(1, 21)],
        string="Loan Term (Years)",
        required=True
    )

    credit_history = fields.Selection([
        ('1', 'Good'),
        ('0', 'Bad')
    ], required=True)

    property_area = fields.Selection([
        ('rural', 'Rural'),
        ('semiurban', 'Semiurban'),
        ('urban', 'Urban')
    ], required=True)

    # Prediction output
    prediction = fields.Selection([
        ('approved', 'Approved'),
        ('rejected', 'Rejected')
    ], readonly=True)

    @api.constrains('applicant_income', 'coapplicant_income', 'loan_amount')
    def _check_input_ranges(self):
        for record in self:
            if not (1000 <= record.applicant_income <= 50000):
                raise ValidationError("Applicant income must be between 1,000 and 50,000.")

            if not (0 <= record.coapplicant_income <= 30000):
                raise ValidationError("Co-applicant income must be between 0 and 30,000.")

            if not (10000 <= record.loan_amount <= 500000):
                raise ValidationError("Loan amount must be between 10000 and 500000.")


    def action_predict_loan(self):
        for record in self:
            # Locate ML files
            base_path = os.path.dirname(os.path.dirname(__file__))
            model_path = os.path.join(base_path, 'ml_models', 'svm_model.pkl')
            scaler_path = os.path.join(base_path, 'ml_models', 'scaler.pkl')

            # Load model & scaler
            model = joblib.load(model_path)
            scaler = joblib.load(scaler_path)

            # Encode categorical fields (SAME as training)
            gender = 1 if record.gender == 'male' else 0
            married = 1 if record.married == 'yes' else 0
            education = 1 if record.education == 'graduate' else 0
            self_employed = 1 if record.self_employed == 'yes' else 0

            property_map = {
                'rural': 0,
                'semiurban': 1,
                'urban': 2
            }
            property_area = property_map.get(record.property_area)

            # Prepare feature array (ORDER MUST MATCH TRAINING)

            loan_term_months = int(record.loan_term_years) * 12

            features_df = pd.DataFrame([{
                'Gender': gender,
                'Married': married,
                'Dependents': record.dependents,
                'Education': education,
                'Self_Employed': self_employed,
                'ApplicantIncome': record.applicant_income,
                'CoapplicantIncome': record.coapplicant_income,
                'LoanAmount': record.loan_amount,
                'Loan_Amount_Term': loan_term_months,
                'Credit_History': int(record.credit_history),
                'Property_Area': property_area
            }])

            features_scaled = scaler.transform(features_df)

            # Predict
            prediction = model.predict(features_scaled)[0]

            # Store result
            record.prediction = 'approved' if prediction == 1 else 'rejected'

    @api.model
    def create(self, vals):
        if vals.get('name', 'New') == 'New':
            vals['name'] = self.env['ir.sequence'].next_by_code('loan.application')
        return super().create(vals)
