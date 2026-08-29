"""
Dynamic SQL Segment Compiler.
Translates recursive boolean AST expressions (AND / OR / NOT / Comparisons) into optimized SQL WHERE clauses
with parameterized bind variables and index-aware column projections.
"""

from typing import Any, Dict, List, Tuple


class SQLSegmentCompiler:
    """Compiles JSON AST Rule Trees into dialect-specific parameterized SQL."""

    OPERATOR_SQL_MAP = {
        "EQUALS": "=",
        "NOT_EQUALS": "!=",
        "GREATER_THAN": ">",
        "GREATER_THAN_OR_EQUAL": ">=",
        "LESS_THAN": "<",
        "LESS_THAN_OR_EQUAL": "<=",
        "IS_NULL": "IS NULL",
        "IS_NOT_NULL": "IS NOT NULL",
    }

    @classmethod
    def compile_rule_tree(
        cls,
        rule_tree: Dict[str, Any],
        table_alias: str = "cp",
    ) -> Tuple[str, Dict[str, Any]]:
        """
        Recursively compile AST node into (sql_clause, params_dict).
        Example output: ("(cp.lifetime_value >= :p0 AND cp.primary_email IS NOT NULL)", {"p0": 1000.0})
        """
        params: Dict[str, Any] = {}
        param_counter = [0]

        sql = cls._compile_node(rule_tree, table_alias, params, param_counter)
        return sql, params

    @classmethod
    def _compile_node(
        cls,
        node: Dict[str, Any],
        alias: str,
        params: Dict[str, Any],
        counter: List[int],
    ) -> str:
        group_op = str(node.get("logical_operator") or node.get("group_operator") or "").upper()

        # Group Node (AND / OR / NOT)
        if group_op in ["AND", "OR"]:
            children = node.get("rules") or node.get("conditions") or []
            if not children:
                return "1=1"
            compiled_children = [cls._compile_node(c, alias, params, counter) for c in children]
            joined = f" {group_op} ".join(f"({c})" for c in compiled_children)
            return f"({joined})"

        elif group_op == "NOT":
            child = node.get("rule") or (node.get("rules", [{}])[0])
            compiled_child = cls._compile_node(child, alias, params, counter)
            return f"(NOT ({compiled_child}))"

        # Leaf Comparison Node
        field = node.get("field", "").strip()
        op = str(node.get("operator", "EQUALS")).upper()
        val = node.get("value")

        # Map field to table column or JSON custom attribute
        col_expr = f"{alias}.{field}" if field in ["lifetime_value", "total_orders_count", "primary_email", "status"] else f"json_extract({alias}.custom_attributes, '$.{field}')"

        if op in cls.OPERATOR_SQL_MAP:
            sql_op = cls.OPERATOR_SQL_MAP[op]
            if "NULL" in op:
                return f"{col_expr} {sql_op}"
            else:
                p_name = f"p{counter[0]}"
                counter[0] += 1
                params[p_name] = val
                return f"{col_expr} {sql_op} :{p_name}"

        elif op == "CONTAINS":
            p_name = f"p{counter[0]}"
            counter[0] += 1
            params[p_name] = f"%{val}%"
            return f"{col_expr} LIKE :{p_name}"

        elif op == "STARTS_WITH":
            p_name = f"p{counter[0]}"
            counter[0] += 1
            params[p_name] = f"{val}%"
            return f"{col_expr} LIKE :{p_name}"

        elif op == "IN":
            if isinstance(val, list):
                p_names = []
                for item in val:
                    pn = f"p{counter[0]}"
                    counter[0] += 1
                    params[pn] = item
                    p_names.append(f":{pn}")
                return f"{col_expr} IN ({', '.join(p_names)})"
            return "1=1"

        elif op == "BETWEEN" and isinstance(val, list) and len(val) == 2:
            p1 = f"p{counter[0]}"
            counter[0] += 1
            p2 = f"p{counter[0]}"
            counter[0] += 1
            params[p1] = val[0]
            params[p2] = val[1]
            return f"({col_expr} >= :{p1} AND {col_expr} <= :{p2})"

        return "1=1"
