"""Extract data from FHIR CarePlan resources."""

from __future__ import annotations

from typing import Any

from fhir_agent_tools._parse import _error, _parse_resource
from fhir_agent_tools._utils import format_codeable_concept, format_reference


def get_care_plan_summary(
    care_plan: str | dict | Any,
    *,
    raise_on_error: bool = False,
) -> dict[str, Any]:
    """Extract key CarePlan fields for LLM consumption."""
    try:
        if care_plan is None or (isinstance(care_plan, str) and care_plan.strip() == ""):
            err = _error("empty_input", "No input provided")
            if raise_on_error:
                from fhir_agent_tools._parse import FhirExtractError
                raise FhirExtractError(err["error"])
            return err

        resource = _parse_resource(care_plan, "CarePlan")
        if isinstance(resource, dict):
            if raise_on_error:
                from fhir_agent_tools._parse import FhirExtractError
                raise FhirExtractError(resource["error"])
            return resource

        activities = []
        for a in getattr(resource, "activity", None) or []:
            detail = getattr(a, "detail", None)
            if detail:
                kind = format_codeable_concept(getattr(detail, "kind", None))
                code = format_codeable_concept(getattr(detail, "code", None))
                status = str(getattr(detail, "status", None)) if getattr(detail, "status", None) else None
                activities.append({"kind": kind, "code": code, "status": status})

        data = {
            "id": getattr(resource, "id", None),
            "status": str(getattr(resource, "status", None)) if getattr(resource, "status", None) else None,
            "intent": str(getattr(resource, "intent", None)) if getattr(resource, "intent", None) else None,
            "subject": format_reference(getattr(resource, "subject", None)),
            "activity": activities,
        }

        result = {"success": True, "data": data}
        if raise_on_error:
            return result["data"]
        return result

    except Exception as e:
        err = _error("unexpected_error", str(e), details=repr(e))
        if raise_on_error:
            from fhir_agent_tools._parse import FhirExtractError
            raise FhirExtractError(err["error"])
        return err


def get_care_plan_activities(
    care_plan: str | dict | Any,
    *,
    raise_on_error: bool = False,
) -> dict[str, Any]:
    """Get care plan activities."""
    try:
        if care_plan is None or (isinstance(care_plan, str) and care_plan.strip() == ""):
            err = _error("empty_input", "No input provided")
            if raise_on_error:
                from fhir_agent_tools._parse import FhirExtractError
                raise FhirExtractError(err["error"])
            return err

        resource = _parse_resource(care_plan, "CarePlan")
        if isinstance(resource, dict):
            if raise_on_error:
                from fhir_agent_tools._parse import FhirExtractError
                raise FhirExtractError(resource["error"])
            return resource

        activities = []
        for a in getattr(resource, "activity", None) or []:
            detail = getattr(a, "detail", None)
            if detail:
                kind = format_codeable_concept(getattr(detail, "kind", None))
                code = format_codeable_concept(getattr(detail, "code", None))
                status = str(getattr(detail, "status", None)) if getattr(detail, "status", None) else None
                activities.append({"kind": kind, "code": code, "status": status})

        result = {"success": True, "data": activities}
        if raise_on_error:
            return result["data"]
        return result

    except Exception as e:
        err = _error("unexpected_error", str(e), details=repr(e))
        if raise_on_error:
            from fhir_agent_tools._parse import FhirExtractError
            raise FhirExtractError(err["error"])
        return err
