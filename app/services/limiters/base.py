from abc import ABC, abstractmethod


class BaseLimiter(ABC):

    @abstractmethod
    def check(self, api_key: str):
        pass