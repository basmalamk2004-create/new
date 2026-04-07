import streamlit as st
import joblib
st.title("ecommerce_customer_churned")
st.header("Data Analysis")
Age=st.number_input("Enter your Age:")
Gender=st.selectbox("Select Gender:",['Male','Female','Other'])
Country=st.selectbox("Select Country:",['France', 'USA', 'Japan', 'Germany','UK','Canada','India',
       'Australia'])
Membership_Years=st.number_input("Enter your Membership_Years:")
Login_Frequency=st.number_input("Enter your Login_Frequency:")
Session_Duration_Avg=st.number_input("Enter your Session_Duration_Avg:")
Pages_Per_Session=st.number_input("Enter your Pages_Per_Session:")
Cart_Abandonment_Rate=st.number_input("Enter your Cart_Abandonment_Rate:")
Wishlist_Items=st.number_input("Enter your Wishlist_Items:")
Total_Purchases=st.number_input("Enter your Total_Purchases:")
Average_Order_Value=st.number_input("Enter your Average_Order_Value:")
Days_Since_Last_Purchase=st.number_input("Enter your Days_Since_Last_Purchase:")
Discount_Usage_Rate=st.number_input("Enter your Discount_Usage_Rate:")
Returns_Rate=st.number_input("Enter your Returns_Rate:")
Email_Open_Rate=st.number_input("Enter your Email_Open_Rate:")
Customer_Service_Calls=st.number_input("Enter your Customer_Service_Calls:")
Product_Reviews_Written=st.number_input("Enter your Product_Reviews_Written:")
Social_Media_Engagement_Score=st.number_input("Enter your Social_Media_Engagement_Score:")
Mobile_App_Usage=st.number_input("Enter your Mobile_App_Usage:")
Payment_Method_Diversity=st.number_input("Enter your Payment_Method_Diversity:")
Lifetime_Value=st.number_input("Enter your Lifetime_Value:")
Credit_Balance=st.number_input("Enter your Credit_Balance:")

classi=joblib.load(r'C:\Users\user\machine learning\ecommerce_customer_churn_dataset.pkl')
label1=joblib.load(r'C:\Users\user\machine learning\le1.pkl')
label2=joblib.load(r'C:\Users\user\machine learning\le2.pkl')
stand=joblib.load(r'C:\Users\user\machine learning\sd.pkl')

Gender=label1.transform([Gender])[0]
Country=label2.transform([Country])[0]

if st.button("Predict"):
     result=classi.predict(stand.transform([[Age,Gender,Country,Membership_Years,Login_Frequency,Session_Duration_Avg,Pages_Per_Session,Cart_Abandonment_Rate,                                                Wishlist_Items,Total_Purchases,Average_Order_Value,Days_Since_Last_Purchase,Discount_Usage_Rate,
                                             Returns_Rate,Email_Open_Rate,Customer_Service_Calls,Product_Reviews_Written,
                                            Social_Media_Engagement_Score,Mobile_App_Usage,Payment_Method_Diversity,Lifetime_Value,Credit_Balance]]))[0]
     if result==0:
        st.success('Customer will not leave'.format(result))
     else:
        st.success('Customer will leave'.format(result))