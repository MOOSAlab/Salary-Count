import streamlit as st
st.set_page_config(page_title='Salary Predicter', page_icon='💳')
st.title("A Salary Predicter - Every Bosses best friend")
st.divider()
st.subheader("We will ask some questions and then we will let you know your employee's salary")
st.divider()
def ghi():
    cry=st.text_input("Enter the currency")
    exp=st.number_input("Enter experience (0.0=Years•months)")
    wrk=st.slider("How the work is", 0, 100, 35)
    atd=st.number_input("What is the attendence", 0, 30, 25)
    beh=st.slider('Behaviour ratings (Percentage)', 0, 100, 75)
    bmi=st.number_input("What is the minimum you are deciding")
    mrt=st.text_input("Married : Yes or No")
    mtr=0
    if mrt == 'yes' or 'Yes' or 'YES':
        mtr=25
    else:
        mtr=0
    if cry and exp and wrk and atd and beh and mrt and bmi:
        o=st.button("Check")
        if o:
            y=((((exp*5)+(wrk)+(atd*33)+(beh*2)+(bmi/2))*mtr)+10000)
            v=(y//1)
            u=(int(v))
            st.success(f"Salary of employee : {u}")
            st.success(f"Currency : {cry}")
ghi()            
