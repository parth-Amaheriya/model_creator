import json

def create_model(name, data, models=None):
    if models is None:
        models = []

    lines = [f"class {name}(BaseModel):"]

    if isinstance(data, dict):
        for k, v in data.items():
            if isinstance(v, dict):
                sub_name = k.capitalize()
                lines.append(f"    {k}: {sub_name}")
                create_model(sub_name, v, models)

            elif isinstance(v, list):
                if v:
                    first = v[0]
                    if isinstance(first, dict):
                        sub_name = k.capitalize()
                        lines.append(f"    {k}: list[{sub_name}]")
                        create_model(sub_name, first, models)
                    else:
                        lines.append(f"    {k}: list[{type(first).__name__}]")
                else:
                    lines.append(f"    {k}: list")

            else:
                lines.append(f"    {k}: {type(v).__name__}")

    models.append("\n".join(lines))
    return models


def create_model_from_json(json_file, class_name):
    with open(json_file, 'r') as f:
        data = json.load(f)

    models = create_model(class_name, data)

    with open(f"{class_name}.py", "w") as f:
        f.write("from pydantic import BaseModel\n\n\n")
        f.write("\n\n".join(models))


create_model_from_json("uber_output2.json", "Product")