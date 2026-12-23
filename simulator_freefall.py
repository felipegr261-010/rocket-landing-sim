import numpy as np
from physics import net_acceleration

dt = 0.01


def update_state(state, T, dt):
    """Update the state [h,v,m] of the rocket given the thrust T"""
    a_new = net_acceleration(T, state[2])
    v_new = state[1] + a_new * dt
    h_new = state[0] + v_new * dt
    return np.array([h_new, v_new, state[2]])


starting_state = np.array([200, -50, 1000])  # [h,v,m] in meters, m/s, kg
history = [starting_state]
while history[-1][0] > 0:  # Continue until the rocket hits the ground
    T = 0
    # history[-1] is the last state in the history list => we always update the last state
    new_state = update_state(history[-1], T, dt)
    history.append(new_state)  # adds the new state to the history list

time = (len(history) - 1) * dt
print(f"Rocket hit the ground after {time:.2f} seconds")
print(
    f"The final state is {history[-1][0]:.2f} meters, {history[-1][1]:.2f} m/s,")
