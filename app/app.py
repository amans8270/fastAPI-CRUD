from fastapi import FastAPI

app=FastAPI()

text_posts={1:{
    "title":"new post",
    "discription":"sample post"

}
}

@app.get("/helloWorld")
def helloWorld():
    return{"API IS WORKING FINE":"fuck off"}

@app.post("/post")
def get_all_post():
    return text_posts

@app.post("/post/{id}")
def get_post(id:int):
    return text_posts.get(id)

