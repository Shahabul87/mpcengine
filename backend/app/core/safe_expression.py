"""
Safe expression evaluation utilities to replace dangerous eval() usage.
"""
import re
import ast
import operator
import math
import numpy as np
from typing import Any, Dict, Callable, Union
from sympy import symbols, sympify, lambdify, SympifyError


class SafeExpressionError(Exception):
    """Raised when expression is invalid or unsafe."""
    pass


class SafeExpressionEvaluator:
    """Safe expression evaluator that replaces eval() usage."""
    
    # Allowed operations for AST evaluation
    ALLOWED_OPERATORS = {
        ast.Add: operator.add,
        ast.Sub: operator.sub,
        ast.Mult: operator.mul,
        ast.Div: operator.truediv,
        ast.Pow: operator.pow,
        ast.USub: operator.neg,
        ast.UAdd: operator.pos,
    }
    
    # Allowed math functions
    ALLOWED_FUNCTIONS = {
        'sin': np.sin,
        'cos': np.cos,
        'tan': np.tan,
        'exp': np.exp,
        'log': np.log,
        'sqrt': np.sqrt,
        'abs': np.abs,
        'pi': np.pi,
        'e': np.e,
    }
    
    def __init__(self):
        self.x = symbols('x')
    
    def validate_expression(self, expr_str: str) -> bool:
        """
        Validate that expression only contains safe operations.
        
        Args:
            expr_str: String expression to validate
            
        Returns:
            True if expression is safe, False otherwise
        """
        # Remove whitespace
        expr_str = expr_str.strip()
        
        # Check for dangerous patterns
        dangerous_patterns = [
            r'__\w+__',  # Dunder methods
            r'import\s+',  # Import statements
            r'exec\s*\(',  # exec function
            r'eval\s*\(',  # eval function
            r'open\s*\(',  # file operations
            r'subprocess',  # subprocess module
            r'os\.',  # os module
            r'sys\.',  # sys module
        ]
        
        for pattern in dangerous_patterns:
            if re.search(pattern, expr_str, re.IGNORECASE):
                return False
        
        return True
    
    def create_safe_function(self, expr_str: str, var_name: str = 'x') -> Callable[[float], float]:
        """
        Create a safe function from a string expression using sympy.
        
        Args:
            expr_str: String expression (e.g., "x**2 + 2*x + 1")
            var_name: Variable name (default: 'x')
            
        Returns:
            Callable function that evaluates the expression safely
            
        Raises:
            SafeExpressionError: If expression is invalid or unsafe
        """
        if not self.validate_expression(expr_str):
            raise SafeExpressionError(f"Expression contains unsafe operations: {expr_str}")
        
        try:
            # Use sympy to parse and validate the expression
            var = symbols(var_name)
            expr = sympify(expr_str, locals={var_name: var})
            
            # Convert to numpy function for performance
            func = lambdify(var, expr, modules=['numpy'])
            
            def safe_wrapper(x_val: Union[float, np.ndarray]) -> Union[float, np.ndarray]:
                """Wrapper that handles potential errors."""
                try:
                    result = func(x_val)
                    # Handle potential NaN or infinity
                    if isinstance(result, (int, float)):
                        if not np.isfinite(result):
                            return 0.0
                    elif isinstance(result, np.ndarray):
                        result = np.nan_to_num(result)
                    return result
                except (ZeroDivisionError, OverflowError, ValueError):
                    if isinstance(x_val, np.ndarray):
                        return np.zeros_like(x_val)
                    return 0.0
            
            return safe_wrapper
            
        except (SympifyError, TypeError, ValueError) as e:
            raise SafeExpressionError(f"Invalid expression '{expr_str}': {e}")
    
    def evaluate_at_point(self, expr_str: str, x_val: float, var_name: str = 'x') -> float:
        """
        Safely evaluate expression at a single point.
        
        Args:
            expr_str: String expression
            x_val: Value to evaluate at
            var_name: Variable name (default: 'x')
            
        Returns:
            Evaluated result
            
        Raises:
            SafeExpressionError: If expression is invalid or unsafe
        """
        func = self.create_safe_function(expr_str, var_name)
        return func(x_val)


class LegacyEvalReplacer:
    """
    Replacement for legacy eval() usage in existing code.
    This provides a drop-in replacement while being much safer.
    """
    
    def __init__(self):
        self.evaluator = SafeExpressionEvaluator()
    
    def safe_eval_replacement(self, expr_str: str, x_val: float) -> float:
        """
        Drop-in replacement for eval(expr_str.replace('x', str(x_val))).
        
        Args:
            expr_str: Expression string containing 'x'
            x_val: Value to substitute for x
            
        Returns:
            Evaluated result
        """
        try:
            return self.evaluator.evaluate_at_point(expr_str, x_val)
        except SafeExpressionError:
            # Fallback to very basic AST evaluation for simple expressions
            return self._ast_eval_fallback(expr_str, x_val)
    
    def _ast_eval_fallback(self, expr_str: str, x_val: float) -> float:
        """
        Fallback AST-based evaluation for very simple expressions.
        
        Args:
            expr_str: Expression string
            x_val: Value for x
            
        Returns:
            Evaluated result
        """
        # Replace x with the actual value
        safe_expr = expr_str.replace('x', str(x_val))
        
        try:
            # Parse the expression
            node = ast.parse(safe_expr, mode='eval')
            return self._ast_eval_node(node.body)
        except Exception:
            # If all else fails, return 0 (safe default)
            return 0.0
    
    def _ast_eval_node(self, node: ast.AST) -> float:
        """Evaluate an AST node safely."""
        if isinstance(node, ast.Constant):
            return float(node.value)
        elif isinstance(node, ast.Name):
            # Only allow math constants
            if node.id == 'pi':
                return math.pi
            elif node.id == 'e':
                return math.e
            else:
                raise ValueError(f"Unknown variable: {node.id}")
        elif isinstance(node, ast.BinOp):
            left = self._ast_eval_node(node.left)
            right = self._ast_eval_node(node.right)
            op = self.evaluator.ALLOWED_OPERATORS.get(type(node.op))
            if op is None:
                raise ValueError(f"Unsupported operation: {type(node.op)}")
            return op(left, right)
        elif isinstance(node, ast.UnaryOp):
            operand = self._ast_eval_node(node.operand)
            op = self.evaluator.ALLOWED_OPERATORS.get(type(node.op))
            if op is None:
                raise ValueError(f"Unsupported unary operation: {type(node.op)}")
            return op(operand)
        elif isinstance(node, ast.Call):
            func_name = node.func.id if isinstance(node.func, ast.Name) else None
            if func_name not in self.evaluator.ALLOWED_FUNCTIONS:
                raise ValueError(f"Unsupported function: {func_name}")
            
            args = [self._ast_eval_node(arg) for arg in node.args]
            return self.evaluator.ALLOWED_FUNCTIONS[func_name](*args)
        else:
            raise ValueError(f"Unsupported AST node: {type(node)}")


# Global instances for easy import
safe_evaluator = SafeExpressionEvaluator()
eval_replacer = LegacyEvalReplacer()


def create_safe_lambda(expr_str: str, var_name: str = 'x') -> Callable[[float], float]:
    """
    Convenience function to create a safe lambda from expression string.
    
    Args:
        expr_str: Expression string (e.g., "x**2 + 2*x + 1")
        var_name: Variable name (default: 'x')
        
    Returns:
        Safe lambda function
    """
    return safe_evaluator.create_safe_function(expr_str, var_name)