import os
import unittest

from checkov.runner_filter import RunnerFilter
from checkov.terraform.checks.resource.gcp.GoogleStorageBucketUSLocation import check
from checkov.terraform.runner import Runner


class TestGoogleStorageBucketUSLocation(unittest.TestCase):
    def test(self):
        runner = Runner()
        current_dir = os.path.dirname(os.path.realpath(__file__))

        test_files_dir = current_dir + "/example_GoogleStorageBucketUSLocation"
        report = runner.run(root_folder=test_files_dir, runner_filter=RunnerFilter(checks=[check.id]))
        summary = report.get_summary()

        passing_resources = {
            "google_storage_bucket.pass_us_multi",
            "google_storage_bucket.pass_us_region",
            "google_storage_bucket.pass_us_lowercase",
            "google_storage_bucket.pass_us_east1",
            "google_storage_bucket.pass_nam4",
            "google_storage_bucket.pass_default_location",
        }
        failing_resources = {
            "google_storage_bucket.fail_eu",
            "google_storage_bucket.fail_asia",
            "google_storage_bucket.fail_europe_region",
            "google_storage_bucket.fail_canada",
        }

        passed_check_resources = {c.resource for c in report.passed_checks}
        failed_check_resources = {c.resource for c in report.failed_checks}

        self.assertEqual(summary["passed"], len(passing_resources))
        self.assertEqual(summary["failed"], len(failing_resources))
        self.assertEqual(summary["skipped"], 0)
        self.assertEqual(summary["parsing_errors"], 0)

        self.assertEqual(passing_resources, passed_check_resources)
        self.assertEqual(failing_resources, failed_check_resources)


if __name__ == "__main__":
    unittest.main()
