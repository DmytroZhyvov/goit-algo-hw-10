import pulp


def optimize_production():
    """Optimizes the production quantities of lemonade and fruit juice to maximize total output"""

    model = pulp.LpProblem("Production_Optimization", pulp.LpMaximize)

    lemonade = pulp.LpVariable("Lemonade", lowBound=0, cat="Integer")
    juice = pulp.LpVariable("Fruit_Juice", lowBound=0, cat="Integer")

    model += lemonade + juice, "Total_Drink_Produced"

    model += 2 * lemonade + 1 * juice <= 100, "Water"
    model += 1 * lemonade <= 50, "Sugar"
    model += 1 * lemonade <= 30, "Lemon_Juice"
    model += 2 * juice <= 40, "Fruit_Puree"

    model.solve(pulp.PULP_CBC_CMD(msg=False))

    print("Status:", pulp.LpStatus[model.status])
    print("Lemonade:", int(pulp.value(lemonade)))
    print("Fruit Juice:", int(pulp.value(juice)))
    print("Total Max:", int(pulp.value(lemonade + juice)))


if __name__ == "__main__":
    optimize_production()
