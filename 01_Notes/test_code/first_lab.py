# UNQ_C1
# GRADED FUNCTION: compute_cost


def compute_cost(x, y, w, b):
    """
    Computes the cost function for linear regression.

    Args:
        x (ndarray): Shape (m,) Input to the model (Population of cities)
        y (ndarray): Shape (m,) Label (Actual profits for the cities)
        w, b (scalar): Parameters of the model

    Returns
        total_cost (float): The cost of using w,b as the parameters for linear regression
               to fit the data points in x and y
    """
    # number of training examples
    m = x.shape[0]

    # You need to return this variable correctly
    total_cost = 0

    ### START CODE HERE ###
    for i in range(0, m):
        f_wb_i = w * x[i] + b
        cost = (f_wb_i - y[i]) ** 2
        cost_sum = cost_sum + cost

    total_cost = (1 / (2 * m)) * cost_sum

    ### END CODE HERE ###

    return total_cost

    ### START CODE HERE ###
    for i in range(0, m):
        f_wb_i = w * x[i] + b

        dj_dw_i = (f_wb_i - y[i]) * x[i]
        dj_dw_sum = dj_dw_sum + dj_dw_i

        dj_db_i = f_wb_i - y[i]
        dj_db_sum = dj_db_sum + dj_db_i

    dj_dw = (1 / m) * dj_dw_sum
    dj_db = (1 / m) * dj_db_sum

    ### END CODE HERE ###
