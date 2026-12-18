import ast
import operator
_ALLOWED_OPERATORS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Pow: operator.pow,
    ast.Mod: operator.mod,
    ast.USub: operator.neg,
}
def calculate(expression: str) -> float:
    tree = ast.parse(expression, mode="eval")
    return _evaluate(tree.body)
def _evaluate(node):
    if isinstance(node, ast.Constant):
        if isinstance(node.value, (int, float)):
            return node.value
        raise ValueError("Only numeric values are allowed.")
    if isinstance(node, ast.BinOp):
        operation = _ALLOWED_OPERATORS.get(type(node.op))
        if operation is None:
            raise ValueError("This operator is not allowed.")
        left = _evaluate(node.left)
        right = _evaluate(node.right)
        return operation(left, right)
    if isinstance(node, ast.UnaryOp):
        operation = _ALLOWED_OPERATORS.get(type(node.op))
        if operation is None:
            raise ValueError("This unary operator is not allowed.")
        return operation(_evaluate(node.operand))
    raise ValueError("Invalid mathematical expression.")
