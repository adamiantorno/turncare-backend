from database_actions.data_objects import NodeChange, NodeStates, NodePressures


def map_node_change(changes):
    change_list = []
    for change in changes:
        change_obj = NodeChange(change[1], change[2], change[3])
        change_list.append(change_obj)

    return change_list


def map_node_state(state):

    state_obj = NodeStates(state[1], state[2], state[3], state[4], state[5], state[6], state[7], state[8], state[9],
                           state[10], state[11], state[12], state[13], state[14], state[15], state[16])

    return state_obj


def map_node_pressure(pressure):

    pressure_obj = NodePressures(pressure[0], pressure[1], pressure[2], pressure[3], pressure[4], pressure[5],
                                 pressure[6], pressure[7], pressure[8], pressure[9], pressure[10], pressure[11],
                                 pressure[12], pressure[13], pressure[14], pressure[15])

    return pressure_obj
