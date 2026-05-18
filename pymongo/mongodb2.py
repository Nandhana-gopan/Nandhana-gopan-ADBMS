import pymongo
conn=pymongo.MongoClient("mongodb://localhost:27017/")
db=conn["collegedb"]
col=db["studlist"]
# col.insert_one(
#     {
#         "_id":1,
#         "name":"Anu",
#         "mark":85,
#         "course":"MCA"
#     }
# )
# data=[
#      {
#         "_id":2,
#         "name":"Rahul",
#         "mark":90,
#         "course":"MCA"
#     },
#      {
#         "_id":3,
#         "name":"Vivek",
#         "mark":70,
#         "course":"BCA"
#     }
# ]
# col.insert_many(data)
# for doc in col.find():
#     print(doc)
# for doc in col.find({"mark":{"$gt":80}}):
#     print(doc)
# for doc in col.find({"mark":{"$gt":70,"$lt":90}}):
#     print(doc)
# for doc in col.find({},{"name":1,"mark":1,"_id":0}):
#     print(doc)
# for doc in col.find({},{"name":1,"mark":1}).sort("mark",-1):
#     print(doc)
# for doc in col.find({},{"name":1,"mark":1}).sort("mark",-1).limit(2):
#     print(doc)
# col.find_one_and_update({"name":"Rahul"},
#                         {
#                           "$set":{"mark":100}  
#                         })
# col.find_one_and_update({"name":"Vivek"},
#                         {"$inc":{"mark":5}})
# col.find_one_and_delete({"name":"Anu"})
# for doc in col.find({"name":{"$regex":"^V"}}):
#     print(doc)
# for doc in col.find({"course":{"$in":["MCA","BCA"]}},{"name":1}):
#     print(doc)
# col.find_one_and_update({"name":"Rahul"},
#                         {
#                             "$set":{"course":"MSC"}
#                         })
col.find_one_and_replace({"name":"Vivek"},
                         {"_id":3,
                          "name":"Arun",
                          "mark":95,
                          "course":"MBA"})