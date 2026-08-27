from __future__ import annotations

import re
from typing import Any

from checkov.common.models.enums import CheckCategories, CheckResult
from checkov.terraform.checks.resource.base_resource_check import BaseResourceCheck

US_MULTI_REGION = re.compile(r"^US$", re.IGNORECASE)
US_DUAL_REGION = re.compile(r"^NAM4$", re.IGNORECASE)
US_REGION_OR_ZONE = re.compile(r"^us[-_]", re.IGNORECASE)


class GoogleStorageBucketUSLocation(BaseResourceCheck):
    def __init__(self) -> None:
        name = "Ensure Cloud Storage buckets reside in the United States or US multi-region"
        id = "CKV_GCP_130"
        supported_resources = ("google_storage_bucket",)
        categories = (CheckCategories.GENERAL_SECURITY,)
        super().__init__(name=name, id=id, categories=categories, supported_resources=supported_resources)

    def scan_resource_conf(self, conf: dict[str, list[Any]]) -> CheckResult:
        self.evaluated_keys = ["location"]
        location_values = conf.get("location")
        if not location_values:
            return CheckResult.PASSED

        location = location_values[0] if isinstance(location_values, list) else location_values
        if location is None or (isinstance(location, str) and not location.strip()):
            return CheckResult.PASSED

        if self._is_variable_dependant(location):
            return CheckResult.UNKNOWN

        if not isinstance(location, str):
            location = str(location)

        if _is_us_location(location):
            return CheckResult.PASSED
        return CheckResult.FAILED


def _is_us_location(location: str) -> bool:
    normalized = location.strip()
    if "+" in normalized:
        return all(_is_us_location_part(part.strip()) for part in normalized.split("+") if part.strip())
    return _is_us_location_part(normalized)


def _is_us_location_part(location: str) -> bool:
    return bool(
        US_MULTI_REGION.match(location)
        or US_DUAL_REGION.match(location)
        or US_REGION_OR_ZONE.match(location)
    )


check = GoogleStorageBucketUSLocation()
