import streamlit as st
import pandas as pd
from database.mongodb import student_collection
st.title("student list")
search = st.text_input(
    "serach student"
)
query = {}
if search:
    query = {
        "$or": [
    {
     "first_name":{
         "$regex":search,
         "$option":"i"
     }
    }, 
{
                "email":{
           "$regex":search,
           "$option":"i"
       }
   }
]

}

student = list(
   student_collection.find(query)
)
if student:
        for student in student:
            student["_id"]
        str(student["_id"])
        df = pd.DataFrame(student)
        st.dataframe(
            df,
        use_container_width=True)
else:
    st.warninig(
        "no student found"
    )
