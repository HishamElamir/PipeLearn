"""
Pipeline Generator - Converts visual pipeline to sklearn code
"""

from typing import List, Dict, Any
from components import COMPONENT_CATALOG


class PipelineGenerator:
    def __init__(self, nodes: List[Dict], edges: List[Dict]):
        self.nodes = nodes
        self.edges = edges
        self.pipeline_order = []
        self.imports = set()

    def validate(self) -> Dict[str, Any]:
        """Validate the pipeline structure"""
        errors = []
        warnings = []

        # Check if there are any nodes
        if not self.nodes:
            errors.append("Pipeline is empty. Please add at least one component.")
            return {"valid": False, "errors": errors, "warnings": warnings}

        # Check for disconnected nodes (except for single-node pipelines)
        if len(self.nodes) > 1:
            connected_nodes = set()
            for edge in self.edges:
                connected_nodes.add(edge["source"])
                connected_nodes.add(edge["target"])

            for node in self.nodes:
                if node["id"] not in connected_nodes:
                    warnings.append(f"Component '{node['data'].get('label', node['id'])}' is not connected")

        # Check for cycles
        if self._has_cycle():
            errors.append("Pipeline contains a cycle. Please ensure the flow is linear.")

        # Check if there's exactly one estimator and it's at the end
        try:
            order = self._get_topological_order()
            estimators = [n for n in order if self._is_estimator(n)]

            if len(estimators) > 1:
                errors.append("Pipeline can only have one estimator, and it must be at the end.")
            elif len(estimators) == 1 and estimators[0] != order[-1]:
                errors.append("Estimator must be the last component in the pipeline.")
        except Exception as e:
            errors.append(f"Error validating pipeline structure: {str(e)}")

        return {
            "valid": len(errors) == 0,
            "errors": errors,
            "warnings": warnings
        }

    def _is_estimator(self, node: Dict) -> bool:
        """Check if a node is an estimator"""
        component_type = node["data"].get("componentType", "")
        for category, components in COMPONENT_CATALOG.items():
            if component_type in components:
                return components[component_type].get("output") == "prediction"
        return False

    def _has_cycle(self) -> bool:
        """Check if the graph has a cycle"""
        if not self.edges:
            return False

        # Build adjacency list
        graph = {node["id"]: [] for node in self.nodes}
        for edge in self.edges:
            graph[edge["source"]].append(edge["target"])

        visited = set()
        rec_stack = set()

        def has_cycle_util(node_id):
            visited.add(node_id)
            rec_stack.add(node_id)

            for neighbor in graph.get(node_id, []):
                if neighbor not in visited:
                    if has_cycle_util(neighbor):
                        return True
                elif neighbor in rec_stack:
                    return True

            rec_stack.remove(node_id)
            return False

        for node in self.nodes:
            if node["id"] not in visited:
                if has_cycle_util(node["id"]):
                    return True

        return False

    def _get_topological_order(self) -> List[Dict]:
        """Get nodes in topological order"""
        if not self.nodes:
            return []

        # If only one node, return it
        if len(self.nodes) == 1:
            return self.nodes

        # Build adjacency list and in-degree count
        graph = {node["id"]: [] for node in self.nodes}
        in_degree = {node["id"]: 0 for node in self.nodes}
        node_map = {node["id"]: node for node in self.nodes}

        for edge in self.edges:
            graph[edge["source"]].append(edge["target"])
            in_degree[edge["target"]] += 1

        # Find all nodes with no incoming edges
        queue = [node_id for node_id, degree in in_degree.items() if degree == 0]
        result = []

        while queue:
            node_id = queue.pop(0)
            result.append(node_map[node_id])

            for neighbor in graph[node_id]:
                in_degree[neighbor] -= 1
                if in_degree[neighbor] == 0:
                    queue.append(neighbor)

        if len(result) != len(self.nodes):
            raise ValueError("Pipeline contains a cycle or disconnected components")

        return result

    def get_pipeline_structure(self) -> List[Dict]:
        """Get the ordered structure of the pipeline"""
        try:
            order = self._get_topological_order()
            return [
                {
                    "id": node["id"],
                    "type": node["data"].get("componentType", "unknown"),
                    "label": node["data"].get("label", ""),
                    "parameters": node["data"].get("parameters", {})
                }
                for node in order
            ]
        except Exception:
            return []

    def _format_parameter_value(self, value: Any, param_type: str) -> str:
        """Format parameter value for Python code"""
        if value is None or value == "" or value == "None":
            return "None"
        elif param_type == "boolean":
            return "True" if value else "False"
        elif param_type == "number":
            return str(value)
        elif param_type == "string" or param_type == "select":
            return f"'{value}'"
        elif param_type == "tuple":
            if isinstance(value, list):
                return f"({value[0]}, {value[1]})"
            return str(value)
        else:
            return str(value)

    def _get_component_info(self, component_type: str) -> Dict:
        """Get component information from catalog"""
        for category, components in COMPONENT_CATALOG.items():
            if component_type in components:
                return components[component_type]
        return None

    def generate(self) -> str:
        """Generate sklearn pipeline code"""
        # Validate first
        validation = self.validate()
        if not validation["valid"]:
            raise ValueError(f"Invalid pipeline: {', '.join(validation['errors'])}")

        # Get topological order
        ordered_nodes = self._get_topological_order()

        # Generate code
        code_lines = []
        code_lines.append("# Generated by PipeLearn")
        code_lines.append("# sklearn Pipeline Builder")
        code_lines.append("")

        # Collect imports
        imports = set()
        imports.add("from sklearn.pipeline import make_pipeline")

        component_instances = []

        for node in ordered_nodes:
            component_type = node["data"].get("componentType", "")
            parameters = node["data"].get("parameters", {})

            component_info = self._get_component_info(component_type)
            if not component_info:
                continue

            # Add import for this component
            class_path = component_info["class"]
            module_path = ".".join(class_path.split(".")[:-1])
            class_name = class_path.split(".")[-1]
            imports.add(f"from {module_path} import {class_name}")

            # Build parameter string
            param_strs = []
            for param_name, param_value in parameters.items():
                if param_value is not None and param_value != "":
                    param_config = component_info["parameters"].get(param_name, {})
                    param_type = param_config.get("type", "string")
                    formatted_value = self._format_parameter_value(param_value, param_type)
                    param_strs.append(f"{param_name}={formatted_value}")

            # Create component instance
            if param_strs:
                instance = f"{class_name}({', '.join(param_strs)})"
            else:
                instance = f"{class_name}()"

            component_instances.append(instance)

        # Add imports to code
        for imp in sorted(imports):
            code_lines.append(imp)

        code_lines.append("")
        code_lines.append("# Create the pipeline")

        # Generate pipeline creation
        if len(component_instances) == 1:
            code_lines.append(f"pipeline = {component_instances[0]}")
        else:
            code_lines.append("pipeline = make_pipeline(")
            for i, instance in enumerate(component_instances):
                if i < len(component_instances) - 1:
                    code_lines.append(f"    {instance},")
                else:
                    code_lines.append(f"    {instance}")
            code_lines.append(")")

        code_lines.append("")
        code_lines.append("# Usage example:")
        code_lines.append("# pipeline.fit(X_train, y_train)")
        code_lines.append("# predictions = pipeline.predict(X_test)")

        return "\n".join(code_lines)
