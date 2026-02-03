from fastapi import FastAPI ,HTTPException

from app.schema import postCreate
app=FastAPI()

text_posts={1: {
  "title": "new post",
  "discription": "sample post"
},
2: {
  "title": "learning fastapi",
  "discription": "basic fastapi dummy content"
},
3: {
  "title": "react project",
  "discription": "sample react application post"
},
4: {
  "title": "next js guide",
  "discription": "dummy post for next js practice"
},
5: {
  "title": "backend api",
  "discription": "sample backend api post"
},
6: {
  "title": "mongodb setup",
  "discription": "dummy content for mongodb connection"
},
7: {
  "title": "authentication flow",
  "discription": "sample post about login and signup"
},
8: {
  "title": "book management app",
  "discription": "dummy post for book inventory system"
},
9: {
  "title": "deployment steps",
  "discription": "sample post for vercel deployment"
},
10: {
  "title": "error handling",
  "discription": "dummy post explaining error handling"
}
}


@app.get("/posts")
def get_all_post(limit:int=None):
    if limit:
        return list(text_posts.values())[:limit]
    return text_posts

@app.get("/posts/{id}")
def get_post(id:int):
    if id not in text_posts:
        raise HTTPException(status_code=404,detail="post not found")
    return text_posts.get(id)
@app.post("/posts")
def create_post(post:postCreate)->postCreate:
    res={"title":post.title,"description":post.description}
    text_posts[max(text_posts.keys())+1]=res
    return res
