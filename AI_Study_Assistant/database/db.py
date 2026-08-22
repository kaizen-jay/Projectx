import sqlite3,bcrypt
def init_db():
    conn=sqlite3.connect("study.db")
    c=conn.cursor()
    c.execute("create table if not exists users(username text unique,password blob)")
    c.execute("create table if not exists quiz(username text,score real)")
    conn.commit();conn.close()

def register(u,p):
    conn=sqlite3.connect("study.db")
    c=conn.cursor()
    h=bcrypt.hashpw(p.encode(),bcrypt.gensalt())
    try:c.execute("insert into users values(?,?)",(u,h))
    except:pass
    conn.commit();conn.close()

def login(u,p):
    conn=sqlite3.connect("study.db")
    c=conn.cursor()
    c.execute("select password from users where username=?",(u,))
    r=c.fetchone()
    conn.close()
    return r and bcrypt.checkpw(p.encode(),r[0])

def save_quiz(u,t,c,i,p):
    conn=sqlite3.connect("study.db")
    conn.execute("insert into quiz values(?,?)",(u,p))
    conn.commit();conn.close()

def get_history(u):
    conn=sqlite3.connect("study.db")
    r=conn.execute("select score from quiz where username=?",(u,)).fetchall()
    conn.close()
    return r
