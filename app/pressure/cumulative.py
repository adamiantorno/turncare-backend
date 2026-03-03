from dataclasses import fields

from app.alerts.alerts import send_alert
from app.database_actions.data_objects import NodePressures
from app.database_actions.database_actions import get_cumulative_pressure, update_cumulative_pressure, get_curr_pressure


def check_cumulative():

    cum_pressures = get_cumulative_pressure()
    nodes_above_threshold = []

    for node in fields(cum_pressures):
        p_value = getattr(cum_pressures, node.name)
        if p_value > 0:
            nodes_above_threshold.append(node.name)

    if nodes_above_threshold:
        reset_cumulative(nodes_above_threshold, cum_pressures)
        send_alert(nodes_above_threshold)

    return nodes_above_threshold


def reset_cumulative(nodes_above_threshold, cum_pressures):

    nodes = set(nodes_above_threshold)
    new_cumulatives = []
    for node in fields(cum_pressures):
        if node.name in nodes:
            new_cumulatives.append(0)
        else:
            p_value = getattr(cum_pressures, node.name)
            new_cumulatives.append(p_value)

    new_pressures = NodePressures(*new_cumulatives)
    update_cumulative_pressure(new_pressures)


def add_curr_to_cumulative():

    cum_pressures = get_cumulative_pressure()
    curr_pressures = get_curr_pressure()

    new_cumulatives = []
    for node in fields(curr_pressures):
        cum_value = getattr(cum_pressures, node.name)
        curr_value = getattr(curr_pressures, node.name)

        new_cumulatives.append(cum_value + curr_value)

    new_pressures = NodePressures(*new_cumulatives)
    update_cumulative_pressure(new_pressures)
