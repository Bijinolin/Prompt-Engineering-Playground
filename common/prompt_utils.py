"""Utilities for rendering prompt templates."""
from __future__ import annotations

import string
from dataclasses import dataclass


@dataclass(frozen=True)
class RenderResult:
    prompt: str
    missing_fields: list[str]


def get_template_fields(template: str) -> list[str]:
    fields: list[str] = []
    for _, field_name, _, _ in string.Formatter().parse(template):
        if not field_name:
            continue
        base = field_name.split(".", 1)[0].split("[", 1)[0]
        if base not in fields:
            fields.append(base)
    return fields


def render_template(template: str, variables: dict[str, str]) -> RenderResult:
    required = get_template_fields(template)
    missing = [f for f in required if not (variables.get(f) or "").strip()]
    if missing:
        return RenderResult(prompt="", missing_fields=missing)
    try:
        return RenderResult(prompt=template.format(**variables), missing_fields=[])
    except KeyError as e:
        return RenderResult(prompt="", missing_fields=[str(e).strip("'")])
