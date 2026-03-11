# tiger_api/bootstrap/registration.py

"""
Register all ORM schemas into DBManager and TableRegistry.

Rules:
- Import schema Base ONLY here
- Call register_all() exactly once at app startup
"""

from tiger_api.infra.transition.db_manager import DBManager

# Shapes representing each provider/region/sec_type combination.
# Additional providers can be registered by adding a new helper and
# including it in _PROVIDERS below.

# Keep track of what has already been registered so that calling
# the routines multiple times is safe (idempotent).
_registered_items: set[str] = set()


def register_all() -> None:
    """Register every configured provider.

    Historically ``init_runtime`` invoked this function once to make
    sure all schemas were registered before the application began
    interacting with the database.  We now support selective
    registration via :func:`register_provider`, but this convenience
    function still exists for backwards compatibility.  It simply
    iterates through ``_PROVIDERS`` and calls each helper.

    The underlying helpers are themselves idempotent, so calling
    ``register_all`` repeatedly is harmless.
    """
    for func in _PROVIDERS.values():
        func()


def register_provider(provider: str) -> None:
    """Register schemas for a single provider.

    ``provider`` must be one of the keys in ``_PROVIDERS``.  This
    allows consumer code to bring up only the pieces it actually needs
    (useful for tests or lightweight services).  A ``ValueError`` is
    raised if an unrecognised name is supplied.
    """
    try:
        _PROVIDERS[provider]()
    except KeyError:
        raise ValueError(f"unknown provider: {provider}")


def register_eod_us_stock() -> None:
    """Register the EOD US stock schema.

    The body of this function is deliberately minimal: importing the
    relevant modules causes SQLAlchemy models to be attached to the
    declarative ``Base`` before we hand that ``Base`` off to
    :class:`DBManager`.  We also track a simple key in
    ``_registered_items`` so that the function can be invoked multiple
    times without side effects.
    """
    key = "eod:us:stock"
    if key in _registered_items:
        return

    # import the Base and all submodules that define ORM models.  The
    # imports are important for their side effects – removing them will
    # result in tables not being created.
    from tiger_api.domains.eod.us.stock.base import Base as EOD_US_STOCK_BASE

    import tiger_api.domains.eod.us.stock.basics
    import tiger_api.domains.eod.us.stock.price
    import tiger_api.domains.eod.us.stock.technical
    import tiger_api.domains.eod.us.stock.fundamental

    DBManager.register_schema(
        provider="eod",
        region="us",
        sec_type="stock",
        base=EOD_US_STOCK_BASE,
    )
    _registered_items.add(key)


# map provider names to their registration functions.  Extend this
# dictionary to support additional providers; ``register_all`` and
# ``register_provider`` both rely on it.
_PROVIDERS: dict[str, callable[[], None]] = {
    "eod": register_eod_us_stock,
    # "fmp": register_fmp_us_stock,
    "simfin": lambda: None,  # placeholder until helper defined below
}

# placeholders for future providers (uncomment as needed)
# def register_fmp_us_stock() -> None:
#     ...
#

def register_simfin_us_stock() -> None:
    """Register schemas for the SimFin provider.

    SimFin's tables mirror those used by the original ``zvt_simfin_api``
    project.  Calling this function imports each module that defines a
    SQLAlchemy declarative base so that ``DBManager`` can pick it up.
    """
    key = "simfin:us:stock"
    if key in _registered_items:
        return

    # import modules for side effects; the actual Base classes are defined
    # inside each file and routed through DBManager.register_schema
    import tiger_api.domains.simfin.us.stock_1d_kdata
    # TODO: import additional schema modules as they are added

    DBManager.register_schema(
        provider="simfin",
        region="us",
        sec_type="stock",
        base=None,  # individual modules already register bases
    )
    _registered_items.add(key)

# update provider map now we have the helper defined
_PROVIDERS["simfin"] = register_simfin_us_stock
