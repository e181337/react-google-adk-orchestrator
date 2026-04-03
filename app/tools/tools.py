import ast 
import operator

from google.adk.tools.google_search_tool import GoogleSearchTool


google_searc_tool = GoogleSearchTool(bypass_multi_tools_limit=True)

_ALLOWED_OPERATORS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Pow: operator.pow,
    ast.USub: operator.neg,
}

def _safe_eval(node: ast.AST) -> float:

    if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
        return float(node.value)
    
    if isinstance(node, ast.BinOp):
        left = _safe_eval(node.left)
        rigth = _safe_eval(node.right)

        process = _ALLOWED_OPERATORS.get(type(node.op))

        if process is None:
            raise ValueError(f"Unsupported operator: {type(node.op).__name__}")
        
        return float(operator(left, rigth))

    if isinstance(node, ast.UnaryOp):
        operand = _safe_eval(node.operand)

        process = _ALLOWED_OPERATORS.get(type(node.op))

        if process is None:
            raise ValueError(f"Unsupported unary operator: {type(node.op).__name__}")
        
        return float(process(operand))
    
    raise ValueError("Invalid expression")

def calculation_tool(expression:str) -> float:

    parsed_expression = ast.parse(expression, mode="eval")
    return _safe_eval(parsed_expression.body)
        
