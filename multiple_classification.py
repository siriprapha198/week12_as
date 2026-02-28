import numpy as np
import pickle
import streamlit as st
from streamlit_option_menu import option_menu

loan_model = pickle.load(open('loan_model.sav','rb'))
ridingmower_model = pickle.load(open('RidingMowers_model.sav','rb'))
bmi_model = pickle.load(open('bmi_model.sav','rb')) 

with st.sidebar:
    selected = option_menu(
        'Classification',
        ['Loan', 'Riding', 'BMI']
    )

if selected == 'Loan':
    st.title('Loan Predict')
    
    person_age = st.text_input('person_age')
    person_gender = st.text_input('person_gender')
    person_education = st.text_input('person_education')
    person_income = st.text_input('person_income')
    person_emp_exp = st.text_input('person_emp_exp')
    person_home_ownership = st.text_input('person_home_ownership')
    loan_amnt = st.text_input('loan_amnt')
    loan_intent = st.text_input('loan_intent')
    loan_int_rate = st.text_input('loan_int_rate')
    loan_percent_income = st.text_input('loan_percent_income')
    cb_person_cred_hist_length = st.text_input('cb_person_cred_hist_length')
    credit_score = st.text_input('credit_score')
    previous_loan_defaults_on_file = st.text_input('previous_loan_defaults_on_file')
    
    if st.button('Predict'):
        try:
            prediction = loan_model.predict([[
                float(person_age), float(person_gender), float(person_education),
                float(person_income), float(person_emp_exp), float(person_home_ownership),
                float(loan_amnt), float(loan_intent), float(loan_int_rate),
                float(loan_percent_income), float(cb_person_cred_hist_length),
                float(credit_score), float(previous_loan_defaults_on_file)
            ]])
            result = 'Accept' if prediction[0] == 1 else 'Not Accept'
            st.success(f'Predicted Loan Status: {result}')
        except:
            st.error("กรุณากรอกข้อมูลให้ครบถ้วนเป็นตัวเลข")

if selected == 'Riding':
    st.title('Riding Mower Predict')
    
    income = st.text_input('Income')
    lotsize = st.text_input('LotSize')
    
    if st.button('Predict'):
        try:
            prediction = ridingmower_model.predict([[float(income), float(lotsize)]])
            result = 'Owner' if prediction[0] == 1 else 'Non Owner'
            st.success(f'Predicted Category: {result}')
        except:
            st.error("กรุณากรอกข้อมูลเป็นตัวเลข")

if selected == 'BMI':
    st.title('BMI Classification')
    
    gender = st.selectbox('Gender', ['Male', 'Female'])
    height = st.text_input('Height (cm)', value="160")
    weight = st.text_input('Weight (kg)', value="100")
    
    if st.button('Predict'):
        try:
            h_m = float(height) / 100
            w_kg = float(weight)
            bmi = w_kg / (h_m ** 2)

            if bmi < 18.5: category = "Underweight"
            elif bmi < 25: category = "Normal"
            elif bmi < 30: category = "Overweight"
            else: category = "Obesity"
            
            st.success(f'Predicted BMI Category: {category}')
        except:
            st.error("กรุณากรอกข้อมูลส่วนสูงและน้ำหนัก")