# tiger_api/bootstrap/init_runtime.py



__INITED__ = False


def init_runtime(providers: list[str] | None = None) -> None:
    """Perform schema registration for the given providers.

    This function is safe to call multiple times; subsequent invocations
    are no‑ops.  If ``providers`` is omitted, all built‑in providers will
    be registered (it simply delegates to
    ``tiger_api.bootstrap.registration.register_all``).

    Example::

        # register only the EOD schemas
        init_runtime(providers=["eod"])

    Use this helper in processes that don't have an application startup
    hook, e.g. simple scripts or tests.
    """
    global __INITED__
    if __INITED__:
        return

    from tiger_api.bootstrap import registration

    if providers is None:
        registration.register_all()
    else:
        for prov in providers:
            registration.register_provider(prov)

    __INITED__ = True
