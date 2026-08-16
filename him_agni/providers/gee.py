from .base import BaseProvider

class GEEProvider(BaseProvider):
    name = "gee"

    def __init__(self):
        self.ee = None

    def _init(self, cfg):
        import ee
        project = cfg["processing"].get("gee_project")
        ee.Initialize(project=project) if project else ee.Initialize()
        self.ee = ee

    def ingest(self, date, cfg):
        self._init(cfg)
        from .gee_ingest import ingest_all
        return ingest_all(self.ee, date, cfg)
