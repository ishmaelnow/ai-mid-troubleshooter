# Single source of truth for issue data.
ISSUES = {
    "overheating": {
        "keywords": {"overheat", "overheating", "hot", "heat", "temperature", "fan", "thermal"},
        "doc": (
            "overheat overheating device hot high temperature fan loud thermal throttling "
            "shutting down hot air vents dust cooling heat sink"
        ),
        "solution": "Check your cooling system, clean the fans, and ensure proper ventilation.",
        "followups": [
            "Is the device hot to the touch or shutting down unexpectedly?",
            "Do you hear the fan running loudly or constantly?"
        ],
    },
    "slow performance": {
        "keywords": {"slow", "lag", "laggy", "sluggish", "freeze", "freezing", "unresponsive"},
        "doc": (
            "slow lag sluggish freezing unresponsive stutter delay high cpu memory disk usage "
            "startup boot loading apps take long freeze"
        ),
        "solution": "Close unnecessary applications, restart your system, and check for malware.",
        "followups": [
            "Does the slowness happen after startup or only when many apps are open?",
            "Have you recently installed any new software or updates?"
        ],
    },
}
