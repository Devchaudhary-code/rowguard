from .safety import formula


def check_header(names, result):
    result.columns = len(names)
    seen = set()
    if not names:
        result.add("no_header")
    for pos, name in enumerate(names, 1):
        if not name or name.strip() != name or not name.isprintable() or len(name) > 256:
            result.add("header", 0, pos)
        if name in seen:
            result.add("duplicate_header", 0, pos)
        if formula(name):
            result.add("formula", 0, pos)
        seen.add(name)


def compare(names, spec, result):
    fields = spec["columns"]
    for pos, name in enumerate(names, 1):
        if name not in fields:
            result.add("unexpected", 0, pos)
    present = set(names)
    for pos, name in enumerate(fields, 1):
        if name not in present:
            result.add("missing", contract_column=pos)
    if spec.get("ordered") and list(fields) != names:
        result.add("order")
