import pymongo
conn=pymongo.MongoClient("mongodb://localhost:27017/")
db=conn["collegedb"]
col=db["students"]
#print("successfull")
# col.insert_one(
#     {
#         "_id":1,
#         "name":"diya",
#         "mark":45
#     }
# )
# data=[{"_id":4,
#        "name":"devapriya",
#        "mark":50},
#        {
#         "_id":5,
#         "name":"aron",
#         "mark":38
#        }]
# col.insert_many(data)
# for doc in col.find():
#     print(doc)
# for doc in col.find({"mark":50}):
#      print(doc)
import pymongo
conn=pymongo.MongoClient("mongodb://localhost:27017/")
db=conn["collegedb"]
col=db["students"]
#print("successfull")
# col.insert_one(
#     {
#         "_id":1,
#         "name":"diya",
#         "mark":45
#     }
# )
# data=[{"_id":4,
#        "name":"devapriya",
#        "mark":50},
#        {
#         "_id":5,
#         "name":"aron",
#         "mark":38
#        }]
# col.insert_many(data)
# for doc in col.find():
#     print(doc)
# for doc in col.find({"mark":{"$gt":40}}):
#       print(doc)
# for doc in col.find({"mark":{"$gte":45}}):
#     print(doc)
# for doc in col.find({"mark":{"$gt":40,"$lt":50}}):
#     print(doc)
# for doc in col.find({"name":"diya"}):
#     print(doc)
# for doc in col.find({"mark":{"$ne":50}}):
#     print(doc)
# for doc in col.find({"mark":{"$nin":[38,50]}}):
#     print(doc)
# for doc in col.find({"name":{"$regex":"^d"}}):
#     print(doc)
# for doc in col.find({"name":{"$regex":"a$"}}):
#     print(doc)
print(col.find_one({"name":"diya"}))
