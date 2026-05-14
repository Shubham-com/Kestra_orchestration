def remediate(logs: str):

    if "timeout" in logs.lower():
        return {
            "action": "Restart backend service",
            "status": "suggested"
        }

    return {
        "action": "No remediation required",
        "status": "stable"
    }
