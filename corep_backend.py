import os, json, datetime

def retrieve_rules(query):
    return [
        "CRR Article 52: AT1 eligibility criteria",
        "PRA Rulebook 3.2.1: Hybrid instruments treatment",
        "COREP C01.00 field C0020 used for AT1 capital"
    ]

def fake_llm_output(question, scenario):
    return {
        "template": "C01.00",
        "field_code": "C0020",
        "field_name": "Additional Tier 1 Capital",
        "value_gbp": 25000000,
        "justification": "Hybrid instrument qualifies as AT1 under CRR Art 52.",
        "rule_references": ["CRR Art 52", "PRA 3.2.1"]
    }

def validate_output(data):
    errors = []
    if "value_gbp" not in data:
        errors.append("Missing value_gbp")
    if not data.get("rule_references"):
        errors.append("No rule references provided")
    return errors

def save_audit_log(question, scenario, rules, llm_output, validation):
    os.makedirs("audit", exist_ok=True)

    log = {
        "timestamp": str(datetime.datetime.now()),
        "question": question,
        "scenario": scenario,
        "retrieved_rules": rules,
        "llm_output": llm_output,
        "validation": validation
    }

    filename = f"audit/audit_{int(datetime.datetime.now().timestamp())}.json"
    with open(filename, "w") as f:
        json.dump(log, f, indent=4)

    return filename
