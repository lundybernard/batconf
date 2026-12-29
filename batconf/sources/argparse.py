from batconf.sources.types import SourceInterfaceP
from batconf.sources._compat import (
    deprecated_module,
    make_deprecated_getattr,
)

from argparse import Namespace


class NamespaceSource(SourceInterfaceP):
    """A configuration source
    that retrieves values from an argparse.Namespace object.

    A namespace value is used regardless of whether it was supplied on the
    command line or set as an argparse default. If this source is placed
    before environment or file sources, a non-empty parser default takes
    precedence over those sources. Use a schema default instead, with
    ``default=None`` or ``default=argparse.SUPPRESS`` in the parser, if lower
    priority sources should be able to provide the value.

    parameters
    ----------
    namespace : argparse.Namespace:
        An argparse.Namespace instance.

    Examples
    --------
    >>> import argparse
    >>> parser = argparse.ArgumentParser()
    >>> _ = parser.add_argument('--host', dest='root.host', default=None)
    >>> args = parser.parse_args(['--host', 'localhost'])
    >>> config = NamespaceSource(args)
    >>> config.get('root.host')
    'localhost'
    """

    def __init__(self, namespace: Namespace) -> None:
        self._data = namespace

    def get(
        self,
        key: str,
        path: str | None = None,
        module: str | None = None,
    ) -> str | None:
        path = deprecated_module(path, module)
        attr = '.'.join((path, key)) if path else key
        return getattr(self._data, attr, None)

    def __str__(self):
        return f'Namespace Source: {repr(self)}'

    def __repr__(self):
        return f'{self.__class__.__name__}(namespace={self._data})'


__getattr__ = make_deprecated_getattr(
    deprecated={'NamespaceConfig': 'NamespaceSource'},
    module_globals=globals(),
    module_name=__name__,
)
