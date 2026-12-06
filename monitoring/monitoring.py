class PipelineMonitor:

    def __init__(self):
        self.total_events = 0
        self.successful_events = 0
        self.failed_events = 0
        self.schema_versions = {}
        self.drift_events = 0

    def record_success(self, version):
        self.total_events += 1
        self.successful_events += 1

        self.schema_versions[version] = (
            self.schema_versions.get(version, 0) + 1
        )

    def record_failure(self):
        self.total_events += 1
        self.failed_events += 1

    def record_drift(self):
        self.drift_events += 1

    def show_report(self):
        print("\n========== PIPELINE MONITORING ==========")
        print("Total Events:", self.total_events)
        print("Successful Events:", self.successful_events)
        print("Failed Events:", self.failed_events)
        print("Schema Drift Events:", self.drift_events)
        print("Schema Version Counts:", self.schema_versions)
        print("=========================================")
