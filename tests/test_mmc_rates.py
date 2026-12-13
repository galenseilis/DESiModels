"""Rate-parameterisation tests for the desimpy M/M/c implementation."""

import desimodels.queues.mmc._desimpy as mmc_impl


def test_schedule_arrival_passes_arrival_rate_to_expovariate(monkeypatch):
    seen = []

    def fake_expovariate(rate):
        seen.append(rate)
        return 1.0

    monkeypatch.setattr(mmc_impl.random, "expovariate", fake_expovariate)
    model = mmc_impl.MMc(
        arrival_rate=2.0, service_rate=5.0, num_servers=1, max_time=10.0
    )

    model.schedule_arrival()

    assert seen == [2.0]


def test_start_service_passes_service_rate_to_expovariate(monkeypatch):
    seen = []

    def fake_expovariate(rate):
        seen.append(rate)
        return 1.0

    monkeypatch.setattr(mmc_impl.random, "expovariate", fake_expovariate)
    model = mmc_impl.MMc(
        arrival_rate=2.0, service_rate=5.0, num_servers=1, max_time=10.0
    )
    customer = mmc_impl.Customer(customer_id=0, arrival_time=0.0)

    model.start_service(customer, server_id=0)

    assert seen == [5.0]
