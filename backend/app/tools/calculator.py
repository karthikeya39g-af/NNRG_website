import ast
import operator
from .base import BaseTool

class CalculatorTool(BaseTool):
    name = "calculator"
    description = "Evaluates basic mathematical expressions. Pass 'expression' as a string (e.g., '452 * 89')."

    def execute(self, expression: str = "", **kwargs) -> str:
        try:
            # Safe evaluation of math expressions using AST
            allowed_operators = {
                ast.Add: operator.add, ast.Sub: operator.sub,
                ast.Mult: operator.mul, ast.Div: operator.truediv,
                ast.Pow: operator.pow, ast.BitXor: operator.xor,
                ast.USub: operator.neg
            }

            def eval_expr(node):
                if isinstance(node, ast.Num):
                    return node.n
                elif isinstance(node, ast.BinOp):
                    return allowed_operators[type(node.op)](eval_expr(node.left), eval_expr(node.right))
                elif isinstance(node, ast.UnaryOp):
                    return allowed_operators[type(node.op)](eval_expr(node.operand))
                else:
                    raise TypeError(node)

            result = eval_expr(ast.parse(expression, mode='eval').body)
            return f"The result of {expression} is {result}."
            
        except Exception as e:
            return f"Failed to evaluate expression '{expression}': {str(e)}"
            
    @classmethod
    def schema(cls) -> dict:
        return {
            "name": cls.name,
            "description": cls.description,
            "parameters": {
                "type": "object",
                "properties": {
                    "expression": {
                        "type": "string",
                        "description": "The mathematical expression to evaluate."
                    }
                },
                "required": ["expression"]
            }
        }
