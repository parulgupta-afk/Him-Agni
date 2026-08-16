from abc import ABC, abstractmethod

class BaseProvider(ABC):
    name = "base"

    @abstractmethod
    def ingest(self, date, cfg):
        raise NotImplementedError
