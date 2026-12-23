"""Simple rules any model has to beat."""


def same_as_last_week(test):
    return test.lag_6


def recent_average(test):
    return test.mean_6


def canteen_habit(test):
    return test.prepared_qty
