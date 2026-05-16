import pymongo
conn=pymongo.MongoClient("mongodb://localhost:27017/")
db=conn["college"]
col=db["studlist"]
print("successfull")
# data_list = [
#     {
#         "name": {"fname": "Anu", "lname": "Nair"},
#         "gender": "female",
#         "course": "MCA",
#         "mark": 92,
#         "grade": "A+",
#         "address": {"city": "Kollam"},
#         "phone": {"no": 9876543210}
#     },
#     {
#         "name": {"fname": "Rahul", "lname": "Menon"},
#         "gender": "male",
#         "course": "MCA",
#         "mark": 85,
#         "grade": "A",
#         "address": {"city": "Thiruvananthapuram"},
#         "phone": {"no": 9876500000}
#     },
#     {
#         "name": {"fname": "Vivek", "lname": "Kumar"},
#         "gender": "male",
#         "course": "Mechanical",
#         "mark": 88,
#         "grade": "A",
#         "address": {"city": "Kollam"},
#         "phone": {"no": 9123456789}
#     },
#     {
#         "name": {"fname": "Divya", "lname": "Pillai"},
#         "gender": "female",
#         "course": "Mechanical",
#         "mark": 95,
#         "grade": "A+",
#         "address": {"city": "Ernakulam"},
#         "phone": {"no": 9988776655}
#     },
#     {
#         "name": {"fname": "Vishnu", "lname": "Das"},
#         "gender": "male",
#         "course": "MCA",
#         "mark": 78,
#         "grade": "B",
#         "address": {"city": "Kollam"},
#         "phone": {"no": 9000000001}
#     },
#     {
#         "name": {"fname": "Meera", "lname": "Nair"},
#         "gender": "female",
#         "course": "MCA",
#         "mark": 89,
#         "grade": "A",
#         "address": {"city": "Thiruvananthapuram"},
#         "phone": {"no": 9000000002}
#     }
# ]

# col.insert_many(data_list)

# print("Data inserted")
# for doc in col.find({"gender":"female","course":"MCA"}):
#     print(doc["name"]["fname"],doc["name"]["lname"],doc["mark])
# for doc in col.find({"gender":"female"}):
#     print(doc) #female students
#mark greater than 90
# for doc in col.find({"mark":{"$gt":90}}):
#     print(doc)
#mark btween 80 and 90
# for doc in col.find({"mark":{"$gt":80,"$lt":90}}):
#     print(doc)
#name start with v
# for doc in col.find({"name.fname":{"$regex":"u"}}):
#     print(doc)
#from the city kollam
# for doc in col.find({"address.city":"Kollam"}):
#     print(doc)
# for doc in col.find({"address.city":{"$nin":["Kollam","Thiruvananthapuram"]}}):
#     print(doc)
# for doc in col.find({"gender":"female","address.city":{"$in":["Kollam","Thiruvananthapuram"]}}):
#     print(doc)
# for doc in col.find({"mark":{"$gt":90}},{"name.fname":1,"name.lname":1,"_id":0}):
#     print(doc)
# for doc in col.find({},{"name.fname":1,"name.lname":1,"_id":0}).sort("mark",-1).limit(1):
#     print(doc["name"]["fname"],doc["name"]["lname"])
# for doc in col.find({"course":"MCA"}).sort("mark",-1).limit(1):
#     print(doc["name"]["fname"],doc["name"]["lname"],doc["mark"])
# for doc in col.find({"gender":"female","course":"MCA"},{"name.fname":1,"name.lname":1,"mark":1,"_id":0}):
#     print(doc["name"]["fname"],doc["name"]["lname"],doc["mark"])
# for doc in col.find({"course":"MCA"}).sort("mark",-1).limit(1):
#     print(doc)
# for doc in col.find({"gender":"male","grade":"A+"},{"name.fname":1,"name.lname":1,"_id":0}):
#     print(doc["name"]["fname"],doc["name"]["lname"])
# for doc in col.find({"course":"Mechanical"},{"name.fname":1,"name.lname":1,"_id":0}).sort("mark",-1).limit(3):
#     print(doc["name"]["fname"],doc["name"]["lname"])
# for doc in col.find({"gender":"female","mark":{"$gt":90}},{"name.fname":1,"name.lname":1,"grade":1,"mark":1,"phone":1,"_id":0}):
#     print(doc["name"]["fname"],doc["name"]["lname"],doc["grade"],doc["mark"],doc["phone"])
# for doc in col.find({"mark":{"$gt":80,"$lt":90}},{"name.fname":1,"name.lname":1,"mark":1,"_id":0}):
#     print(doc["name"]["fname"],doc["name"]["lname"],doc["mark"])
# for doc in col.find({"name.fname":{"$regex":"^V"}},{"name.fname":1,"name.lname":1,"_id":0}):
#     print(doc["name"]["fname"],doc["name"]["lname"])
# for doc in col.find({"address.city":"Kollam"},{"name.fname":1,"name.lname":1,"_id":0}):
#     print(doc["name"]["fname"],doc["name"]["lname"])
# for doc in col.find({"address.city":{"$nin":["Kollam","Thiruvananthapuram"]}},{"name.fname":1,"name.lname":1,"_id":0}):
#     print(doc["name"]["fname"],doc["name"]["lname"])
# for doc in col.find({"gender":"female","address.city":{"$in":["Kollam","Thiruvanthapuram"]}},{"name.fname":1,"name.lname":1,"_id":0}):
#     print(doc)