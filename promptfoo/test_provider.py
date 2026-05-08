#!/usr/bin/env python3
"""Simple test provider to verify Promptfoo can call Python providers."""

import json


def call_api(prompt, options, context):
    """Simple test implementation."""
    return {"output": json.dumps({"test": "success", "prompt": prompt[:50]})}
