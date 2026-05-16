import pymongo
conn=pymongo.MongoClient("mongodb://localhost:27017/")#establishing connection
db=conn["college"] #creating database
col=db["studlist"]  #creating collection
print("database and collection ready")
# data={
#     "name":"rahul","age":23,"course":"mca"
# }
# col.insert_one(data) #insesrting one document
# print("inserted succesfully") 
# data_list=[
#     {"name":"adithya","age":21,"course":"bca"},
#     {"name":"divya","age":24,"course":"mca"}
# ]
# col.insert_many(data_list) #inserting multiple documents
# print("insertion succesfull")
# for doc in col.find():
#     print(doc)   #select *
# for doc in col.find({"course":"mca"}):
#     print(doc)    #select where course is mca
# for doc in col.find({"age":{"$gt":21}}):
#     print(doc)       #select where age greater than 21
# col.update_one(
#     {"name":"rahul"},{"$set":{"age":25}}  #update rahuls age tp 25
#     )
# col.delete_one({"name":"anugraha"})   #to delete one student
# for doc in col.find({},{"name":1,"course":1,"_id":0}):
#     print(doc)   #for projecting particular fields
# for doc in col.find({},{"age":1,"_id":0}):
#     print(doc)