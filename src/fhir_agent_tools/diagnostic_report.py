"""Extract data from FHIR DiagnosticReport resources."""

from __future__ import annotations

from typing import Any

from fhir_agent_tools._parse import _error, _parse_resource
from fhir_agent_tools._utils import format_codeable_concept, format_reference


def get_diagnostic_report_summary(
    diagnostic_report: str | dict | Any,
    *,
    raise_on_error: bool = False,
) -> dict[str, Any]:
    """Extract key DiagnosticReport fields for LLM consumption."""
    try:
        if diagnostic_report is None or (
            isinstance(diagnostic_report, str) and diagnostic_report.strip() == ""
        ):
            err = _error("empty_input", "No input provided")
            if raise_on_error:
                from fhir_agent_tools._parse import FhirExtractError
                raise FhirExtractError(err["error"])
            return err

        resource = _parse_resource(diagnostic_report, "DiagnosticReport")
        if isinstance(resource, dict):
            if raise_on_error:
                from fhir_agent_tools._parse import FhirExtractError
                raise FhirExtractError(resource["error"])
            return resource

        data = {
            "id": getattr(resource, "id", None),
            "code": format_codeable_concept(getattr(resource, "code", None)),
            "status": str(getattr(resource, "status", None)) if getattr(resource, "status", None) else None,
            "effectiveDateTime": str(getattr(resource, "effectiveDateTime", None)) if getattr(resource, "effectiveDateTime", None) else None,
            "conclusion": str(getattr(resource, "conclusion", None)) if getattr(resource, "conclusion", None) else None,
            "subject": format_reference(getattr(resource, "subject", None)),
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


def get_diagnostic_report_code(
    diagnostic_report: str | dict | Any,
    *,
    raise_on_error: bool = False,
) -> dict[str, Any]:
    """Get diagnostic report code."""
    try:
        if diagnostic_report is None or (
            isinstance(diagnostic_report, str) and diagnostic_report.strip() == ""
        ):
            err = _error("empty_input", "No input provided")
            if raise_on_error:
                from fhir_agent_tools._parse import FhirExtractError
                raise FhirExtractError(err["error"])
            return err

        resource = _parse_resource(diagnostic_report, "DiagnosticReport")
        if isinstance(resource, dict):
            if raise_on_error:
                from fhir_agent_tools._parse import FhirExtractError
                raise FhirExtractError(resource["error"])
            return resource

        code = format_codeable_concept(getattr(resource, "code", None))
        result = {"success": True, "data": code}
        if raise_on_error:
            return result["data"]
        return result

    except Exception as e:
        err = _error("unexpected_error", str(e), details=repr(e))
        if raise_on_error:
            from fhir_agent_tools._parse import FhirExtractError
            raise FhirExtractError(err["error"])
        return err


def get_diagnostic_report_conclusion(
    diagnostic_report: str | dict | Any,
    *,
    raise_on_error: bool = False,
) -> dict[str, Any]:
    """Get diagnostic report conclusion."""
    try:
        if diagnostic_report is None or (
            isinstance(diagnostic_report, str) and diagnostic_report.strip() == ""
        ):
            err = _error("empty_input", "No input provided")
            if raise_on_error:
                from fhir_agent_tools._parse import FhirExtractError
                raise FhirExtractError(err["error"])
            return err

        resource = _parse_resource(diagnostic_report, "DiagnosticReport")
        if isinstance(resource, dict):
            if raise_on_error:
                from fhir_agent_tools._parse import FhirExtractError
                raise FhirExtractError(resource["error"])
            return resource

        conclusion = str(getattr(resource, "conclusion", None)) if getattr(resource, "conclusion", None) else None
        result = {"success": True, "data": conclusion}
        if raise_on_error:
            return result["data"]
        return result

    except Exception as e:
        err = _error("unexpected_error", str(e), details=repr(e))
        if raise_on_error:
            from fhir_agent_tools._parse import FhirExtractError
            raise FhirExtractError(err["error"])
        return err
