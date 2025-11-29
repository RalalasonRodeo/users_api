from fastapi import FastAPI


app = FastAPI()

users = [
    {
        "id": 1,
        "name": "John Doe"
    },
    {
        "id": 2,
        "name": "rakoto"
    },
    {
        "id": 3,
        "name": "John Doe"
    }
]
@app.get("users")
def get_all_users():
    return {"data": users, "msg":"displayed successfully", "code":200}





