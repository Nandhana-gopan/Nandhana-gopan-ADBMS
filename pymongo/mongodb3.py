import pymongo
conn=pymongo.MongoClient("mongodb://localhost:27017/")
db=conn["college"]
col=db["studentslist"]
# data=[
#     {
#     "_id":20,

#     "name":{
#         "fname":"Rahul",
#         "lname":"Kumar"
#     },

#     "address":{
#         "housename":"Green Villa",
#         "city":"Kollam"
#     },

#     "gender":"Male",

#     "course":"MCA",

#     "mark":85,

#     "grade":"A",

#     "phone":"9876543210"
# },

# {
#     "_id":21,

#     "name":{
#         "fname":"Anu",
#         "lname":"S"
#     },

#     "address":{
#         "housename":"Lakshmi Bhavan",
#         "city":"Trivandrum"
#     },

#     "gender":"Female",

#     "course":"BCA",

#     "mark":78,

#     "grade":"B",

#     "phone":"9123456780"
# },

# {
#     "_id":22,

#     "name":{
#         "fname":"Vivek",
#         "lname":"Raj"
#     },

#     "address":{
#         "housename":"Rose Cottage",
#         "city":"Kochi"
#     },

#     "gender":"Male",

#     "course":"MCA",

#     "mark":92,

#     "grade":"A+",

#     "phone":"9988776655"
# },

# {
#     "_id":23,

#     "name":{
#         "fname":"Diya",
#         "lname":"Menon"
#     },

#     "address":{
#         "housename":"Anandam",
#         "city":"Kollam"
#     },

#     "gender":"Female",

#     "course":"MBA",

#     "mark":67,

#     "grade":"C",

#     "phone":"9011223344"
# },

# {
#     "_id":24,

#     "name":{
#         "fname":"Arun",
#         "lname":"P"
#     },

#     "address":{
#         "housename":"Sreelakam",
#         "city":"Kozhikode"
#     },

#     "gender":"Male",

#     "course":"BCA",

#     "mark":88,

#     "grade":"A",

#     "phone":"9090909090"
# }
# ]
# col.insert_many(data)
# for doc in col.find({"gender":"Female","course":"MCA"},{"name":1,"mark":1}):
#     print(doc["name"]["fname"],doc["name"]["lname"],doc["mark"])
# for doc in col.find({"course":"MCA"}).sort("mark",-1).limit(1):
#     print(doc)
# for doc in col.find({"gender":"Male","grade":"A+"},{"name":1,"grade":1}):
#     print(doc["name"]["fname"],doc["name"]["lname"],doc["grade"])
# for doc in col.find({"course":"mechanical"},{"name":1,"_id":0}).sort("mark",-1).limit(3):
#     print(doc["name"]["fname"],doc["name"]["lname"])
# for doc in col.find({"gender":"Female","mark":{"$gt":90}}):
#     print(doc["name"]["fname"],doc["name"]["lname"])
# for doc in col.find({"mark":{"$gt":80,"$lt":90}}):
#     print(doc)
# for doc in col.find({"name.fname":{"$regex":"^V"}}):
# #     print(doc["name"]["fname"],doc["name"]["lname"]
# for doc in col.find({"address.city":"Kochi"}):
#     print(doc)
for doc in col.find({"address.city":{"$nin":["Kollam","Kochi"]}}):
    print(doc)