"""Service layer helper added from the collaborator account."""


class Registry:
    def __init__(self):
        self._items = {}

    def register(self, key, factory):
        if not callable(factory):
            raise TypeError("factory must be callable")
        self._items[key] = factory
        return factory

    def get(self, key):
        try:
            return self._items[key]
        except KeyError:
            raise KeyError("unregistered key: %r" % (key,))

    def keys(self):
        return sorted(self._items)


def build_registry(mapping):
    registry = Registry()
    for key, factory in mapping.items():
        registry.register(key, factory)
    return registry
