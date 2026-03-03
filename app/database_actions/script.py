import sqlite3
import random
import datetime
import os


curr_dir = os.path.dirname(os.path.abspath(__file__))
app_dir = os.path.join(curr_dir, os.pardir)
db_path = os.path.join(app_dir, "turncare.db")

con = sqlite3.connect(db_path)
cur = con.cursor()

timestamp = datetime.datetime.now()

cur.execute("INSERT INTO node_pressure(timestamp) VALUES(?)", (timestamp,))
con.commit()

