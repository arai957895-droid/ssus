from pymongo import MongoClient
try:
    Mongo_URI= "mongodb+srv://arai957895_db_user:Anil825105@cluster0.wlwctlt.mongodb.net/?appName=Cluster0"
    client = MongoClient(Mongo_URI)
    client.admin.command("ping")
    db = client ["ssus"]
    student_collection = db ["student"]
    marks_collection = db["marks"]
    attendance_collection = db["attendance"]
    bmi_collection = db["bmi_report"]
    print("mongodb connected successfuly")
except Exception as e:
    print("mongodb error" , e)
    