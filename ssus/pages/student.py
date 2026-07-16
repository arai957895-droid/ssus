import streamlit as st
import pandas as pd

from ..database.mongodb import students_collection

st.title("student list")

search = st.text_input(
    "serach student"
)
query = {}

if search:
     
     query = {
          "$or":[
               {
                    "first_name":{
                         "$regrx":search,
                         "$options":"i"
                    }
               },

               {
                    "email":{
                         "$regrx":search,
                         "$options":"i"
                         
                    }
               }
          ]
     }

students = list(
     students_collection.find(query)
)
if students:
        for student in students:
            student["_id"] = str(student["_id"])
        df = pd.DataFrame(student)
        st.dataframe(
            df,
        use_container_width=True)
else:
    st.warninig(
        "no student found"
    )
