from pathlib import Path


def _property_type_name(prop_type) -> str:
    return getattr(prop_type, "name", str(prop_type).split(".")[-1])


def _normalize_string_property(scene_dir: Path, key: str, value: str) -> str:
    if key not in {"filename", "path"}:
        return value

    candidate = Path(value)
    if candidate.is_absolute():
        return str(candidate)

    resolved = (scene_dir / candidate).resolve()
    return str(resolved) if resolved.exists() else value


def _convert_value(mi, state, scene_dir: Path, key: str, value, prop_type, stack: set[int]):
    prop_type_name = _property_type_name(prop_type)

    if prop_type_name in {"Bool", "Float", "Integer"}:
        return value

    if prop_type_name == "String":
        return _normalize_string_property(scene_dir, key, value)

    if prop_type_name == "Color":
        return {"type": "rgb", "value": [float(channel) for channel in value]}

    if prop_type_name == "Vector":
        return [float(component) for component in value]

    if prop_type_name == "Transform":
        return value

    if prop_type_name == "Reference":
        return {"type": "ref", "id": value.id()}

    if prop_type_name == "ResolvedReference":
        return _node_to_dict(mi, state, scene_dir, value.index(), stack)

    raise NotImplementedError(f"Unsupported Mitsuba property type: {prop_type_name}")


def _node_to_dict(mi, state, scene_dir: Path, node_index: int, stack: set[int]) -> dict:
    if node_index in stack:
        raise ValueError(f"Detected a cyclic parser reference at node index {node_index}")

    props = state.nodes[node_index].props
    node_dict = {"type": props.plugin_name()}

    node_id = props.id()
    if node_id:
        node_dict["id"] = node_id

    stack.add(node_index)
    try:
        for key in props.keys():
            node_dict[key] = _convert_value(mi, state, scene_dir, key, props[key], props.type(key), stack)
    finally:
        stack.remove(node_index)

    return node_dict


def mitsuba3_xml_to_dict(scene_path: str | Path) -> dict:
    import mitsuba as mi

    scene_path = Path(scene_path).resolve()
    variant = mi.variant()
    if variant is None:
        raise RuntimeError("Set a Mitsuba variant before calling mitsuba3_xml_to_dict().")

    config = mi.parser.ParserConfig(variant)
    state = mi.parser.parse_file(config, str(scene_path))
    return _node_to_dict(mi, state, scene_path.parent, 0, set())
