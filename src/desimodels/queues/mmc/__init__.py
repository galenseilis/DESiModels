def mmc(
    arrival_rate: float = 1,
    service_rate: float = 10,
    servers: int = 1,
    max_time: float = 2018,
    backend="desimpy",
):
    """Simulate an M/M/c queue and return the completed model.

    Args:
        arrival_rate (float): Arrival rate (lambda).
        service_rate (float): Per-server service rate (mu).
        servers (int): Number of servers.
        max_time (float): Simulation horizon.
        backend (str): Backend implementation of the simulation.

    Returns:
        The backend model after the simulation has run. The backend exposes
        ``total_customers``, ``total_wait_time``, and ``event_log``.

    Raises:
        NotImplementedError: If ``backend`` is not supported.
    """
    model_class = _import_backend_package(backend)
    model = model_class(
        arrival_rate=arrival_rate,
        service_rate=service_rate,
        num_servers=servers,
        max_time=max_time,
    )
    model.run()
    return model


def _import_backend_package(backend: str):
    """Import and return the backend model class."""
    if backend == "desimpy":
        from ._desimpy import MMc

        return MMc
    raise NotImplementedError(f"{backend=} not implemented.")
