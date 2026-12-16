from fastapi import FastAPI
app=FastAPI(title='backend')
@app.get('/api/health')
def h(): return {'status':'ok','node':'backend'}
