class ExpressionSolver:
    def __init__(self, expression):
        self.expression = expression

    def solve(self):
        try:
            result = eval(self.expression)
            print(f"The result of '{self.expression}' is: {result}")
        except Exception as e:
            print("Error while evaluating expression:", e)

if __name__=="__main__":
    expr=input("Enter a mathematical expression: ")
    solver=ExpressionSolver(expr)
    solver.solve()



