from jsonschema import Draft202012Validator

schema = {
    "type": "object",
    "required": ["order_id", "quantity", "status"],
    "additionalProperties": False,
    "properties": {
        "order_id": {
            "type": "string",
            "pattern": "^ord-[0-9]{4,}$",
        },
        "quantity": {
            "type": "integer",
            "minimum": 1,
            "maximum": 100,
        },
        "status": {
            "enum": ["placed", "shipped", "cancelled"],
        },
    },
}

validator = Draft202012Validator(schema)

order = {
    "order_id": "ord-1007",
    "quantity": -5,
    "status": "refunded",
}

errors = list(validator.iter_errors(order))

if not errors:
    print("Valid order")
else:
    for error in errors:
        print(error.message)


