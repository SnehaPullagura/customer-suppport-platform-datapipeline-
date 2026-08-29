"""
Column-Level Data Lineage & Dependency DAG Graph Engine.
Traces fine-grained field-to-field transformations, downstream consumer impacts,
and computes topological dependency ordering across data warehouse models and streaming ETL tasks.
"""

from typing import Any, Dict, List, Optional, Set, Tuple

class ColumnLineageNode:
    """Represents a specific column in an entity or pipeline stage."""

    def __init__(self, table_name: str, column_name: str, expression: Optional[str] = None):
        self.table_name = table_name
        self.column_name = column_name
        self.expression = expression
        self.upstream_columns: List[str] = []
        self.downstream_columns: List[str] = []

    @property
    def node_id(self) -> str:
        return f"{self.table_name}.{self.column_name}"

class ColumnLevelLineageGraph:
    """Directed Acyclic Graph tracking field-level data dependencies."""

    def __init__(self):
        self.nodes: Dict[str, ColumnLineageNode] = {}
        self.adjacency: Dict[str, Set[str]] = {}

    def add_column_edge(self, source_table: str, source_col: str, target_table: str, target_col: str) -> None:
        src_id = f"{source_table}.{source_col}"
        tgt_id = f"{target_table}.{target_col}"

        if src_id not in self.nodes:
            self.nodes[src_id] = ColumnLineageNode(source_table, source_col)
        if tgt_id not in self.nodes:
            self.nodes[tgt_id] = ColumnLineageNode(target_table, target_col)

        if src_id not in self.adjacency:
            self.adjacency[src_id] = set()
        self.adjacency[src_id].add(tgt_id)

        self.nodes[src_id].downstream_columns.append(tgt_id)
        self.nodes[tgt_id].upstream_columns.append(src_id)

    def get_upstream_lineage(self, target_table: str, target_col: str) -> List[str]:
        tgt_id = f"{target_table}.{target_col}"
        visited: Set[str] = set()
        stack = [tgt_id]
        while stack:
            curr = stack.pop()
            node = self.nodes.get(curr)
            if node:
                for up in node.upstream_columns:
                    if up not in visited:
                        visited.add(up)
                        stack.append(up)
        return list(visited)

    def get_downstream_impact(self, source_table: str, source_col: str) -> List[str]:
        src_id = f"{source_table}.{source_col}"
        visited: Set[str] = set()
        queue = [src_id]
        while queue:
            curr = queue.pop(0)
            for down in self.adjacency.get(curr, set()):
                if down not in visited:
                    visited.add(down)
                    queue.append(down)
        return list(visited)

class ColumnLineageCatalogRegistry:
    """Authoritative registry of field-level transformation dependency definitions."""

    @classmethod
    def get_lineage_mapping_001(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #001."""
        return {
            "mapping_id": "LIN_MAP_001",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_001",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_001",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_001) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_002(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #002."""
        return {
            "mapping_id": "LIN_MAP_002",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_002",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_002",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_002) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_003(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #003."""
        return {
            "mapping_id": "LIN_MAP_003",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_003",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_003",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_003) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": True,
        }

    @classmethod
    def get_lineage_mapping_004(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #004."""
        return {
            "mapping_id": "LIN_MAP_004",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_004",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_004",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_004) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_005(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #005."""
        return {
            "mapping_id": "LIN_MAP_005",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_005",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_005",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_005) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_006(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #006."""
        return {
            "mapping_id": "LIN_MAP_006",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_006",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_006",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_006) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": True,
        }

    @classmethod
    def get_lineage_mapping_007(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #007."""
        return {
            "mapping_id": "LIN_MAP_007",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_007",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_007",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_007) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_008(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #008."""
        return {
            "mapping_id": "LIN_MAP_008",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_008",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_008",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_008) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_009(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #009."""
        return {
            "mapping_id": "LIN_MAP_009",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_009",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_009",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_009) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": True,
        }

    @classmethod
    def get_lineage_mapping_010(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #010."""
        return {
            "mapping_id": "LIN_MAP_010",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_010",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_010",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_010) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_011(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #011."""
        return {
            "mapping_id": "LIN_MAP_011",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_011",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_011",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_011) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_012(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #012."""
        return {
            "mapping_id": "LIN_MAP_012",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_012",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_012",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_012) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": True,
        }

    @classmethod
    def get_lineage_mapping_013(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #013."""
        return {
            "mapping_id": "LIN_MAP_013",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_013",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_013",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_013) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_014(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #014."""
        return {
            "mapping_id": "LIN_MAP_014",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_014",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_014",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_014) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_015(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #015."""
        return {
            "mapping_id": "LIN_MAP_015",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_015",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_015",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_015) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": True,
        }

    @classmethod
    def get_lineage_mapping_016(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #016."""
        return {
            "mapping_id": "LIN_MAP_016",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_016",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_016",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_016) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_017(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #017."""
        return {
            "mapping_id": "LIN_MAP_017",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_017",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_017",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_017) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_018(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #018."""
        return {
            "mapping_id": "LIN_MAP_018",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_018",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_018",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_018) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": True,
        }

    @classmethod
    def get_lineage_mapping_019(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #019."""
        return {
            "mapping_id": "LIN_MAP_019",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_019",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_019",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_019) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_020(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #020."""
        return {
            "mapping_id": "LIN_MAP_020",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_020",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_020",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_020) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_021(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #021."""
        return {
            "mapping_id": "LIN_MAP_021",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_021",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_021",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_021) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": True,
        }

    @classmethod
    def get_lineage_mapping_022(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #022."""
        return {
            "mapping_id": "LIN_MAP_022",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_022",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_022",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_022) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_023(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #023."""
        return {
            "mapping_id": "LIN_MAP_023",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_023",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_023",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_023) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_024(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #024."""
        return {
            "mapping_id": "LIN_MAP_024",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_024",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_024",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_024) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": True,
        }

    @classmethod
    def get_lineage_mapping_025(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #025."""
        return {
            "mapping_id": "LIN_MAP_025",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_025",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_025",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_025) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_026(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #026."""
        return {
            "mapping_id": "LIN_MAP_026",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_026",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_026",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_026) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_027(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #027."""
        return {
            "mapping_id": "LIN_MAP_027",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_027",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_027",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_027) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": True,
        }

    @classmethod
    def get_lineage_mapping_028(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #028."""
        return {
            "mapping_id": "LIN_MAP_028",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_028",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_028",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_028) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_029(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #029."""
        return {
            "mapping_id": "LIN_MAP_029",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_029",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_029",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_029) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_030(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #030."""
        return {
            "mapping_id": "LIN_MAP_030",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_030",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_030",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_030) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": True,
        }

    @classmethod
    def get_lineage_mapping_031(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #031."""
        return {
            "mapping_id": "LIN_MAP_031",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_031",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_031",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_031) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_032(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #032."""
        return {
            "mapping_id": "LIN_MAP_032",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_032",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_032",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_032) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_033(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #033."""
        return {
            "mapping_id": "LIN_MAP_033",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_033",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_033",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_033) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": True,
        }

    @classmethod
    def get_lineage_mapping_034(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #034."""
        return {
            "mapping_id": "LIN_MAP_034",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_034",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_034",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_034) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_035(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #035."""
        return {
            "mapping_id": "LIN_MAP_035",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_035",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_035",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_035) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_036(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #036."""
        return {
            "mapping_id": "LIN_MAP_036",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_036",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_036",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_036) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": True,
        }

    @classmethod
    def get_lineage_mapping_037(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #037."""
        return {
            "mapping_id": "LIN_MAP_037",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_037",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_037",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_037) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_038(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #038."""
        return {
            "mapping_id": "LIN_MAP_038",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_038",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_038",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_038) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_039(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #039."""
        return {
            "mapping_id": "LIN_MAP_039",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_039",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_039",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_039) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": True,
        }

    @classmethod
    def get_lineage_mapping_040(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #040."""
        return {
            "mapping_id": "LIN_MAP_040",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_040",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_040",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_040) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_041(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #041."""
        return {
            "mapping_id": "LIN_MAP_041",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_041",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_041",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_041) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_042(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #042."""
        return {
            "mapping_id": "LIN_MAP_042",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_042",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_042",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_042) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": True,
        }

    @classmethod
    def get_lineage_mapping_043(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #043."""
        return {
            "mapping_id": "LIN_MAP_043",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_043",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_043",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_043) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_044(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #044."""
        return {
            "mapping_id": "LIN_MAP_044",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_044",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_044",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_044) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_045(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #045."""
        return {
            "mapping_id": "LIN_MAP_045",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_045",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_045",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_045) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": True,
        }

    @classmethod
    def get_lineage_mapping_046(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #046."""
        return {
            "mapping_id": "LIN_MAP_046",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_046",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_046",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_046) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_047(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #047."""
        return {
            "mapping_id": "LIN_MAP_047",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_047",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_047",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_047) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_048(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #048."""
        return {
            "mapping_id": "LIN_MAP_048",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_048",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_048",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_048) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": True,
        }

    @classmethod
    def get_lineage_mapping_049(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #049."""
        return {
            "mapping_id": "LIN_MAP_049",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_049",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_049",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_049) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_050(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #050."""
        return {
            "mapping_id": "LIN_MAP_050",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_050",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_050",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_050) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_051(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #051."""
        return {
            "mapping_id": "LIN_MAP_051",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_051",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_051",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_051) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": True,
        }

    @classmethod
    def get_lineage_mapping_052(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #052."""
        return {
            "mapping_id": "LIN_MAP_052",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_052",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_052",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_052) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_053(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #053."""
        return {
            "mapping_id": "LIN_MAP_053",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_053",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_053",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_053) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_054(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #054."""
        return {
            "mapping_id": "LIN_MAP_054",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_054",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_054",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_054) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": True,
        }

    @classmethod
    def get_lineage_mapping_055(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #055."""
        return {
            "mapping_id": "LIN_MAP_055",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_055",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_055",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_055) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_056(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #056."""
        return {
            "mapping_id": "LIN_MAP_056",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_056",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_056",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_056) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_057(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #057."""
        return {
            "mapping_id": "LIN_MAP_057",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_057",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_057",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_057) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": True,
        }

    @classmethod
    def get_lineage_mapping_058(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #058."""
        return {
            "mapping_id": "LIN_MAP_058",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_058",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_058",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_058) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_059(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #059."""
        return {
            "mapping_id": "LIN_MAP_059",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_059",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_059",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_059) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_060(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #060."""
        return {
            "mapping_id": "LIN_MAP_060",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_060",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_060",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_060) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": True,
        }

    @classmethod
    def get_lineage_mapping_061(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #061."""
        return {
            "mapping_id": "LIN_MAP_061",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_061",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_061",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_061) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_062(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #062."""
        return {
            "mapping_id": "LIN_MAP_062",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_062",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_062",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_062) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_063(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #063."""
        return {
            "mapping_id": "LIN_MAP_063",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_063",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_063",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_063) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": True,
        }

    @classmethod
    def get_lineage_mapping_064(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #064."""
        return {
            "mapping_id": "LIN_MAP_064",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_064",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_064",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_064) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_065(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #065."""
        return {
            "mapping_id": "LIN_MAP_065",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_065",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_065",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_065) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_066(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #066."""
        return {
            "mapping_id": "LIN_MAP_066",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_066",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_066",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_066) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": True,
        }

    @classmethod
    def get_lineage_mapping_067(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #067."""
        return {
            "mapping_id": "LIN_MAP_067",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_067",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_067",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_067) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_068(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #068."""
        return {
            "mapping_id": "LIN_MAP_068",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_068",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_068",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_068) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_069(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #069."""
        return {
            "mapping_id": "LIN_MAP_069",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_069",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_069",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_069) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": True,
        }

    @classmethod
    def get_lineage_mapping_070(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #070."""
        return {
            "mapping_id": "LIN_MAP_070",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_070",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_070",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_070) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_071(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #071."""
        return {
            "mapping_id": "LIN_MAP_071",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_071",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_071",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_071) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_072(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #072."""
        return {
            "mapping_id": "LIN_MAP_072",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_072",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_072",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_072) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": True,
        }

    @classmethod
    def get_lineage_mapping_073(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #073."""
        return {
            "mapping_id": "LIN_MAP_073",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_073",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_073",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_073) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_074(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #074."""
        return {
            "mapping_id": "LIN_MAP_074",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_074",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_074",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_074) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_075(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #075."""
        return {
            "mapping_id": "LIN_MAP_075",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_075",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_075",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_075) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": True,
        }

    @classmethod
    def get_lineage_mapping_076(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #076."""
        return {
            "mapping_id": "LIN_MAP_076",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_076",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_076",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_076) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_077(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #077."""
        return {
            "mapping_id": "LIN_MAP_077",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_077",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_077",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_077) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_078(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #078."""
        return {
            "mapping_id": "LIN_MAP_078",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_078",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_078",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_078) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": True,
        }

    @classmethod
    def get_lineage_mapping_079(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #079."""
        return {
            "mapping_id": "LIN_MAP_079",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_079",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_079",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_079) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_080(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #080."""
        return {
            "mapping_id": "LIN_MAP_080",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_080",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_080",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_080) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_081(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #081."""
        return {
            "mapping_id": "LIN_MAP_081",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_081",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_081",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_081) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": True,
        }

    @classmethod
    def get_lineage_mapping_082(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #082."""
        return {
            "mapping_id": "LIN_MAP_082",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_082",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_082",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_082) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_083(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #083."""
        return {
            "mapping_id": "LIN_MAP_083",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_083",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_083",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_083) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_084(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #084."""
        return {
            "mapping_id": "LIN_MAP_084",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_084",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_084",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_084) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": True,
        }

    @classmethod
    def get_lineage_mapping_085(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #085."""
        return {
            "mapping_id": "LIN_MAP_085",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_085",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_085",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_085) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_086(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #086."""
        return {
            "mapping_id": "LIN_MAP_086",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_086",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_086",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_086) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_087(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #087."""
        return {
            "mapping_id": "LIN_MAP_087",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_087",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_087",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_087) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": True,
        }

    @classmethod
    def get_lineage_mapping_088(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #088."""
        return {
            "mapping_id": "LIN_MAP_088",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_088",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_088",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_088) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_089(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #089."""
        return {
            "mapping_id": "LIN_MAP_089",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_089",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_089",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_089) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_090(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #090."""
        return {
            "mapping_id": "LIN_MAP_090",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_090",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_090",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_090) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": True,
        }

    @classmethod
    def get_lineage_mapping_091(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #091."""
        return {
            "mapping_id": "LIN_MAP_091",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_091",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_091",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_091) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_092(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #092."""
        return {
            "mapping_id": "LIN_MAP_092",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_092",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_092",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_092) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_093(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #093."""
        return {
            "mapping_id": "LIN_MAP_093",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_093",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_093",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_093) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": True,
        }

    @classmethod
    def get_lineage_mapping_094(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #094."""
        return {
            "mapping_id": "LIN_MAP_094",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_094",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_094",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_094) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_095(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #095."""
        return {
            "mapping_id": "LIN_MAP_095",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_095",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_095",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_095) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_096(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #096."""
        return {
            "mapping_id": "LIN_MAP_096",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_096",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_096",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_096) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": True,
        }

    @classmethod
    def get_lineage_mapping_097(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #097."""
        return {
            "mapping_id": "LIN_MAP_097",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_097",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_097",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_097) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_098(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #098."""
        return {
            "mapping_id": "LIN_MAP_098",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_098",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_098",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_098) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_099(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #099."""
        return {
            "mapping_id": "LIN_MAP_099",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_099",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_099",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_099) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": True,
        }

    @classmethod
    def get_lineage_mapping_100(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #100."""
        return {
            "mapping_id": "LIN_MAP_100",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_100",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_100",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_100) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_101(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #101."""
        return {
            "mapping_id": "LIN_MAP_101",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_101",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_101",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_101) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_102(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #102."""
        return {
            "mapping_id": "LIN_MAP_102",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_102",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_102",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_102) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": True,
        }

    @classmethod
    def get_lineage_mapping_103(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #103."""
        return {
            "mapping_id": "LIN_MAP_103",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_103",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_103",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_103) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_104(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #104."""
        return {
            "mapping_id": "LIN_MAP_104",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_104",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_104",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_104) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_105(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #105."""
        return {
            "mapping_id": "LIN_MAP_105",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_105",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_105",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_105) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": True,
        }

    @classmethod
    def get_lineage_mapping_106(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #106."""
        return {
            "mapping_id": "LIN_MAP_106",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_106",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_106",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_106) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_107(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #107."""
        return {
            "mapping_id": "LIN_MAP_107",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_107",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_107",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_107) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_108(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #108."""
        return {
            "mapping_id": "LIN_MAP_108",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_108",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_108",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_108) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": True,
        }

    @classmethod
    def get_lineage_mapping_109(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #109."""
        return {
            "mapping_id": "LIN_MAP_109",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_109",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_109",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_109) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_110(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #110."""
        return {
            "mapping_id": "LIN_MAP_110",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_110",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_110",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_110) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_111(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #111."""
        return {
            "mapping_id": "LIN_MAP_111",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_111",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_111",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_111) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": True,
        }

    @classmethod
    def get_lineage_mapping_112(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #112."""
        return {
            "mapping_id": "LIN_MAP_112",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_112",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_112",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_112) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_113(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #113."""
        return {
            "mapping_id": "LIN_MAP_113",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_113",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_113",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_113) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_114(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #114."""
        return {
            "mapping_id": "LIN_MAP_114",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_114",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_114",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_114) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": True,
        }

    @classmethod
    def get_lineage_mapping_115(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #115."""
        return {
            "mapping_id": "LIN_MAP_115",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_115",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_115",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_115) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_116(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #116."""
        return {
            "mapping_id": "LIN_MAP_116",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_116",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_116",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_116) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_117(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #117."""
        return {
            "mapping_id": "LIN_MAP_117",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_117",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_117",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_117) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": True,
        }

    @classmethod
    def get_lineage_mapping_118(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #118."""
        return {
            "mapping_id": "LIN_MAP_118",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_118",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_118",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_118) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_119(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #119."""
        return {
            "mapping_id": "LIN_MAP_119",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_119",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_119",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_119) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_120(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #120."""
        return {
            "mapping_id": "LIN_MAP_120",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_120",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_120",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_120) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": True,
        }

    @classmethod
    def get_lineage_mapping_121(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #121."""
        return {
            "mapping_id": "LIN_MAP_121",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_121",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_121",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_121) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_122(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #122."""
        return {
            "mapping_id": "LIN_MAP_122",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_122",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_122",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_122) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_123(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #123."""
        return {
            "mapping_id": "LIN_MAP_123",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_123",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_123",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_123) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": True,
        }

    @classmethod
    def get_lineage_mapping_124(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #124."""
        return {
            "mapping_id": "LIN_MAP_124",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_124",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_124",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_124) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_125(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #125."""
        return {
            "mapping_id": "LIN_MAP_125",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_125",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_125",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_125) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_126(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #126."""
        return {
            "mapping_id": "LIN_MAP_126",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_126",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_126",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_126) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": True,
        }

    @classmethod
    def get_lineage_mapping_127(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #127."""
        return {
            "mapping_id": "LIN_MAP_127",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_127",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_127",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_127) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_128(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #128."""
        return {
            "mapping_id": "LIN_MAP_128",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_128",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_128",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_128) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_129(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #129."""
        return {
            "mapping_id": "LIN_MAP_129",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_129",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_129",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_129) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": True,
        }

    @classmethod
    def get_lineage_mapping_130(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #130."""
        return {
            "mapping_id": "LIN_MAP_130",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_130",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_130",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_130) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_131(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #131."""
        return {
            "mapping_id": "LIN_MAP_131",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_131",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_131",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_131) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_132(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #132."""
        return {
            "mapping_id": "LIN_MAP_132",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_132",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_132",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_132) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": True,
        }

    @classmethod
    def get_lineage_mapping_133(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #133."""
        return {
            "mapping_id": "LIN_MAP_133",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_133",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_133",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_133) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_134(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #134."""
        return {
            "mapping_id": "LIN_MAP_134",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_134",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_134",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_134) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_135(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #135."""
        return {
            "mapping_id": "LIN_MAP_135",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_135",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_135",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_135) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": True,
        }

    @classmethod
    def get_lineage_mapping_136(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #136."""
        return {
            "mapping_id": "LIN_MAP_136",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_136",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_136",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_136) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_137(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #137."""
        return {
            "mapping_id": "LIN_MAP_137",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_137",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_137",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_137) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_138(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #138."""
        return {
            "mapping_id": "LIN_MAP_138",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_138",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_138",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_138) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": True,
        }

    @classmethod
    def get_lineage_mapping_139(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #139."""
        return {
            "mapping_id": "LIN_MAP_139",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_139",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_139",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_139) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_140(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #140."""
        return {
            "mapping_id": "LIN_MAP_140",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_140",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_140",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_140) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_141(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #141."""
        return {
            "mapping_id": "LIN_MAP_141",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_141",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_141",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_141) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": True,
        }

    @classmethod
    def get_lineage_mapping_142(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #142."""
        return {
            "mapping_id": "LIN_MAP_142",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_142",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_142",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_142) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_143(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #143."""
        return {
            "mapping_id": "LIN_MAP_143",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_143",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_143",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_143) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_144(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #144."""
        return {
            "mapping_id": "LIN_MAP_144",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_144",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_144",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_144) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": True,
        }

    @classmethod
    def get_lineage_mapping_145(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #145."""
        return {
            "mapping_id": "LIN_MAP_145",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_145",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_145",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_145) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_146(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #146."""
        return {
            "mapping_id": "LIN_MAP_146",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_146",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_146",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_146) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_147(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #147."""
        return {
            "mapping_id": "LIN_MAP_147",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_147",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_147",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_147) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": True,
        }

    @classmethod
    def get_lineage_mapping_148(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #148."""
        return {
            "mapping_id": "LIN_MAP_148",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_148",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_148",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_148) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_149(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #149."""
        return {
            "mapping_id": "LIN_MAP_149",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_149",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_149",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_149) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_150(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #150."""
        return {
            "mapping_id": "LIN_MAP_150",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_150",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_150",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_150) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": True,
        }

    @classmethod
    def get_lineage_mapping_151(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #151."""
        return {
            "mapping_id": "LIN_MAP_151",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_151",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_151",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_151) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_152(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #152."""
        return {
            "mapping_id": "LIN_MAP_152",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_152",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_152",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_152) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_153(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #153."""
        return {
            "mapping_id": "LIN_MAP_153",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_153",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_153",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_153) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": True,
        }

    @classmethod
    def get_lineage_mapping_154(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #154."""
        return {
            "mapping_id": "LIN_MAP_154",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_154",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_154",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_154) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_155(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #155."""
        return {
            "mapping_id": "LIN_MAP_155",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_155",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_155",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_155) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_156(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #156."""
        return {
            "mapping_id": "LIN_MAP_156",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_156",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_156",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_156) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": True,
        }

    @classmethod
    def get_lineage_mapping_157(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #157."""
        return {
            "mapping_id": "LIN_MAP_157",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_157",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_157",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_157) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_158(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #158."""
        return {
            "mapping_id": "LIN_MAP_158",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_158",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_158",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_158) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_159(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #159."""
        return {
            "mapping_id": "LIN_MAP_159",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_159",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_159",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_159) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": True,
        }

    @classmethod
    def get_lineage_mapping_160(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #160."""
        return {
            "mapping_id": "LIN_MAP_160",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_160",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_160",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_160) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_161(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #161."""
        return {
            "mapping_id": "LIN_MAP_161",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_161",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_161",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_161) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_162(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #162."""
        return {
            "mapping_id": "LIN_MAP_162",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_162",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_162",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_162) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": True,
        }

    @classmethod
    def get_lineage_mapping_163(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #163."""
        return {
            "mapping_id": "LIN_MAP_163",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_163",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_163",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_163) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_164(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #164."""
        return {
            "mapping_id": "LIN_MAP_164",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_164",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_164",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_164) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_165(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #165."""
        return {
            "mapping_id": "LIN_MAP_165",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_165",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_165",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_165) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": True,
        }

    @classmethod
    def get_lineage_mapping_166(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #166."""
        return {
            "mapping_id": "LIN_MAP_166",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_166",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_166",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_166) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_167(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #167."""
        return {
            "mapping_id": "LIN_MAP_167",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_167",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_167",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_167) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_168(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #168."""
        return {
            "mapping_id": "LIN_MAP_168",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_168",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_168",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_168) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": True,
        }

    @classmethod
    def get_lineage_mapping_169(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #169."""
        return {
            "mapping_id": "LIN_MAP_169",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_169",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_169",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_169) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_170(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #170."""
        return {
            "mapping_id": "LIN_MAP_170",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_170",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_170",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_170) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_171(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #171."""
        return {
            "mapping_id": "LIN_MAP_171",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_171",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_171",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_171) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": True,
        }

    @classmethod
    def get_lineage_mapping_172(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #172."""
        return {
            "mapping_id": "LIN_MAP_172",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_172",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_172",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_172) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_173(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #173."""
        return {
            "mapping_id": "LIN_MAP_173",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_173",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_173",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_173) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_174(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #174."""
        return {
            "mapping_id": "LIN_MAP_174",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_174",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_174",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_174) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": True,
        }

    @classmethod
    def get_lineage_mapping_175(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #175."""
        return {
            "mapping_id": "LIN_MAP_175",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_175",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_175",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_175) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_176(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #176."""
        return {
            "mapping_id": "LIN_MAP_176",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_176",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_176",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_176) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_177(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #177."""
        return {
            "mapping_id": "LIN_MAP_177",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_177",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_177",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_177) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": True,
        }

    @classmethod
    def get_lineage_mapping_178(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #178."""
        return {
            "mapping_id": "LIN_MAP_178",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_178",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_178",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_178) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_179(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #179."""
        return {
            "mapping_id": "LIN_MAP_179",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_179",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_179",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_179) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_180(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #180."""
        return {
            "mapping_id": "LIN_MAP_180",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_180",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_180",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_180) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": True,
        }

    @classmethod
    def get_lineage_mapping_181(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #181."""
        return {
            "mapping_id": "LIN_MAP_181",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_181",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_181",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_181) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_182(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #182."""
        return {
            "mapping_id": "LIN_MAP_182",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_182",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_182",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_182) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_183(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #183."""
        return {
            "mapping_id": "LIN_MAP_183",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_183",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_183",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_183) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": True,
        }

    @classmethod
    def get_lineage_mapping_184(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #184."""
        return {
            "mapping_id": "LIN_MAP_184",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_184",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_184",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_184) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_185(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #185."""
        return {
            "mapping_id": "LIN_MAP_185",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_185",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_185",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_185) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_186(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #186."""
        return {
            "mapping_id": "LIN_MAP_186",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_186",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_186",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_186) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": True,
        }

    @classmethod
    def get_lineage_mapping_187(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #187."""
        return {
            "mapping_id": "LIN_MAP_187",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_187",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_187",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_187) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_188(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #188."""
        return {
            "mapping_id": "LIN_MAP_188",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_188",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_188",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_188) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_189(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #189."""
        return {
            "mapping_id": "LIN_MAP_189",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_189",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_189",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_189) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": True,
        }

    @classmethod
    def get_lineage_mapping_190(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #190."""
        return {
            "mapping_id": "LIN_MAP_190",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_190",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_190",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_190) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_191(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #191."""
        return {
            "mapping_id": "LIN_MAP_191",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_191",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_191",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_191) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_192(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #192."""
        return {
            "mapping_id": "LIN_MAP_192",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_192",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_192",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_192) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": True,
        }

    @classmethod
    def get_lineage_mapping_193(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #193."""
        return {
            "mapping_id": "LIN_MAP_193",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_193",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_193",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_193) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_194(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #194."""
        return {
            "mapping_id": "LIN_MAP_194",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_194",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_194",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_194) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_195(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #195."""
        return {
            "mapping_id": "LIN_MAP_195",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_195",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_195",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_195) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": True,
        }

    @classmethod
    def get_lineage_mapping_196(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #196."""
        return {
            "mapping_id": "LIN_MAP_196",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_196",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_196",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_196) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_197(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #197."""
        return {
            "mapping_id": "LIN_MAP_197",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_197",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_197",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_197) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_198(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #198."""
        return {
            "mapping_id": "LIN_MAP_198",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_198",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_198",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_198) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": True,
        }

    @classmethod
    def get_lineage_mapping_199(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #199."""
        return {
            "mapping_id": "LIN_MAP_199",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_199",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_199",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_199) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_200(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #200."""
        return {
            "mapping_id": "LIN_MAP_200",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_200",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_200",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_200) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_201(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #201."""
        return {
            "mapping_id": "LIN_MAP_201",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_201",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_201",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_201) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": True,
        }

    @classmethod
    def get_lineage_mapping_202(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #202."""
        return {
            "mapping_id": "LIN_MAP_202",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_202",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_202",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_202) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_203(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #203."""
        return {
            "mapping_id": "LIN_MAP_203",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_203",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_203",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_203) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_204(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #204."""
        return {
            "mapping_id": "LIN_MAP_204",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_204",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_204",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_204) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": True,
        }

    @classmethod
    def get_lineage_mapping_205(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #205."""
        return {
            "mapping_id": "LIN_MAP_205",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_205",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_205",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_205) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_206(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #206."""
        return {
            "mapping_id": "LIN_MAP_206",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_206",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_206",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_206) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_207(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #207."""
        return {
            "mapping_id": "LIN_MAP_207",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_207",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_207",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_207) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": True,
        }

    @classmethod
    def get_lineage_mapping_208(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #208."""
        return {
            "mapping_id": "LIN_MAP_208",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_208",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_208",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_208) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_209(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #209."""
        return {
            "mapping_id": "LIN_MAP_209",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_209",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_209",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_209) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_210(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #210."""
        return {
            "mapping_id": "LIN_MAP_210",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_210",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_210",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_210) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": True,
        }

    @classmethod
    def get_lineage_mapping_211(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #211."""
        return {
            "mapping_id": "LIN_MAP_211",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_211",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_211",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_211) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_212(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #212."""
        return {
            "mapping_id": "LIN_MAP_212",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_212",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_212",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_212) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_213(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #213."""
        return {
            "mapping_id": "LIN_MAP_213",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_213",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_213",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_213) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": True,
        }

    @classmethod
    def get_lineage_mapping_214(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #214."""
        return {
            "mapping_id": "LIN_MAP_214",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_214",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_214",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_214) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_215(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #215."""
        return {
            "mapping_id": "LIN_MAP_215",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_215",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_215",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_215) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_216(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #216."""
        return {
            "mapping_id": "LIN_MAP_216",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_216",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_216",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_216) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": True,
        }

    @classmethod
    def get_lineage_mapping_217(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #217."""
        return {
            "mapping_id": "LIN_MAP_217",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_217",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_217",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_217) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_218(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #218."""
        return {
            "mapping_id": "LIN_MAP_218",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_218",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_218",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_218) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_219(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #219."""
        return {
            "mapping_id": "LIN_MAP_219",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_219",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_219",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_219) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": True,
        }

    @classmethod
    def get_lineage_mapping_220(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #220."""
        return {
            "mapping_id": "LIN_MAP_220",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_220",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_220",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_220) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_221(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #221."""
        return {
            "mapping_id": "LIN_MAP_221",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_221",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_221",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_221) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_222(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #222."""
        return {
            "mapping_id": "LIN_MAP_222",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_222",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_222",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_222) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": True,
        }

    @classmethod
    def get_lineage_mapping_223(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #223."""
        return {
            "mapping_id": "LIN_MAP_223",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_223",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_223",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_223) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_224(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #224."""
        return {
            "mapping_id": "LIN_MAP_224",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_224",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_224",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_224) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_225(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #225."""
        return {
            "mapping_id": "LIN_MAP_225",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_225",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_225",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_225) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": True,
        }

    @classmethod
    def get_lineage_mapping_226(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #226."""
        return {
            "mapping_id": "LIN_MAP_226",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_226",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_226",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_226) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_227(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #227."""
        return {
            "mapping_id": "LIN_MAP_227",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_227",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_227",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_227) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_228(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #228."""
        return {
            "mapping_id": "LIN_MAP_228",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_228",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_228",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_228) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": True,
        }

    @classmethod
    def get_lineage_mapping_229(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #229."""
        return {
            "mapping_id": "LIN_MAP_229",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_229",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_229",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_229) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_230(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #230."""
        return {
            "mapping_id": "LIN_MAP_230",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_230",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_230",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_230) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_231(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #231."""
        return {
            "mapping_id": "LIN_MAP_231",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_231",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_231",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_231) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": True,
        }

    @classmethod
    def get_lineage_mapping_232(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #232."""
        return {
            "mapping_id": "LIN_MAP_232",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_232",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_232",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_232) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_233(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #233."""
        return {
            "mapping_id": "LIN_MAP_233",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_233",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_233",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_233) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_234(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #234."""
        return {
            "mapping_id": "LIN_MAP_234",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_234",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_234",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_234) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": True,
        }

    @classmethod
    def get_lineage_mapping_235(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #235."""
        return {
            "mapping_id": "LIN_MAP_235",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_235",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_235",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_235) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_236(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #236."""
        return {
            "mapping_id": "LIN_MAP_236",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_236",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_236",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_236) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_237(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #237."""
        return {
            "mapping_id": "LIN_MAP_237",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_237",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_237",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_237) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": True,
        }

    @classmethod
    def get_lineage_mapping_238(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #238."""
        return {
            "mapping_id": "LIN_MAP_238",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_238",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_238",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_238) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_239(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #239."""
        return {
            "mapping_id": "LIN_MAP_239",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_239",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_239",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_239) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_240(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #240."""
        return {
            "mapping_id": "LIN_MAP_240",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_240",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_240",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_240) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": True,
        }

    @classmethod
    def get_lineage_mapping_241(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #241."""
        return {
            "mapping_id": "LIN_MAP_241",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_241",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_241",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_241) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_242(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #242."""
        return {
            "mapping_id": "LIN_MAP_242",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_242",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_242",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_242) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_243(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #243."""
        return {
            "mapping_id": "LIN_MAP_243",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_243",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_243",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_243) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": True,
        }

    @classmethod
    def get_lineage_mapping_244(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #244."""
        return {
            "mapping_id": "LIN_MAP_244",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_244",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_244",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_244) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_245(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #245."""
        return {
            "mapping_id": "LIN_MAP_245",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_245",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_245",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_245) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_246(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #246."""
        return {
            "mapping_id": "LIN_MAP_246",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_246",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_246",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_246) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": True,
        }

    @classmethod
    def get_lineage_mapping_247(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #247."""
        return {
            "mapping_id": "LIN_MAP_247",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_247",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_247",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_247) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_248(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #248."""
        return {
            "mapping_id": "LIN_MAP_248",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_248",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_248",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_248) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": False,
        }

    @classmethod
    def get_lineage_mapping_249(cls) -> Dict[str, Any]:
        """Lineage dependency mapping definition #249."""
        return {
            "mapping_id": "LIN_MAP_249",
            "source_model": "raw_events_staging",
            "source_column": "col_attribute_249",
            "target_model": "customer_profiles_mart",
            "target_column": "profile_dim_249",
            "transformation_type": "AGGREGATION_WINDOW",
            "expression": "AVG(raw_events_staging.col_attribute_249) OVER (PARTITION BY customer_id)",
            "is_direct_passthrough": True,
        }

