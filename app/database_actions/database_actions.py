import sqlite3
import random
import datetime
import os

from database_actions.data_objects import NodePressures
from database_actions.mapper import map_node_change, map_node_state, map_node_pressure


def initialize_connection():
    curr_dir = os.path.dirname(os.path.abspath(__file__))
    app_dir = os.path.join(curr_dir, os.pardir)
    db_path = os.path.join(app_dir, "turncare.db")

    con = sqlite3.connect(db_path)
    cur = con.cursor()

    return con, cur


def add_node_change(node, change):
    con, cur = initialize_connection()

    primary_key = random.randint(0, 10000000)
    timestamp = datetime.datetime.now()

    node_col = "node_" + str(node)
    if change == 'decrease':
        node_val = 0
    else:
        node_val = 1

    cur.execute(f"UPDATE node_state SET {node_col} = ?", (node_val,))

    cur.execute("INSERT INTO change_history VALUES(?, ?, ?, ?)", (primary_key, node, change, timestamp))
    con.commit()


def get_controls_history():
    con, cur = initialize_connection()

    res = cur.execute("SELECT * FROM change_history ORDER BY timestamp LIMIT 100")
    return map_node_change(res.fetchall())


def get_node_state():
    con, cur = initialize_connection()

    res = cur.execute("SELECT * FROM node_state ORDER BY timestamp")

    return map_node_state(res.fetchone())


def get_cumulative_pressure():
    con, cur = initialize_connection()

    res = cur.execute("SELECT * FROM node_cumulative ORDER BY timestamp LIMIT 1")

    return map_node_pressure(res.fetchone())


def update_cumulative_pressure(pressures: NodePressures):

    con, cur = initialize_connection()

    set_clause = ', '.join(f"{key} = ?" for key in pressures.__dict__.keys())

    set_clause += ', timestamp = ?'

    query = f"UPDATE node_cumulative SET {set_clause}"

    values = list(pressures.__dict__.values())

    values.append(datetime.datetime.now())

    cur.execute(query, values)
    con.commit()


def get_curr_pressure():
    con, cur = initialize_connection()

    res = cur.execute("SELECT * FROM node_pressure ORDER BY timestamp LIMIT 1")

    return map_node_pressure(res.fetchone())


def update_curr_pressure(pressures: NodePressures):
    con, cur = initialize_connection()

    set_clause = ', '.join(f"{key} = ?" for key in pressures.__dict__.keys())

    set_clause += ', timestamp = ?'

    query = f"UPDATE node_pressure SET {set_clause}"

    values = list(pressures.__dict__.values())
    values.append(datetime.datetime.now())

    cur.execute(query, values)
    con.commit()
