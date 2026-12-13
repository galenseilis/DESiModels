"""Smoke tests for the public M/M/c entry point."""

import pytest
from desimodels.queues.mmc import mmc


def test_mmc_runs_and_returns_the_model():
    model = mmc(arrival_rate=2.0, service_rate=5.0, servers=2, max_time=10.0)

    assert model.total_customers > 0
    assert model.event_log
    assert model.total_wait_time >= 0.0


def test_mmc_accepts_a_single_server_and_short_horizon():
    model = mmc(arrival_rate=1.0, service_rate=10.0, servers=1, max_time=1.0)

    assert model.num_servers == 1
    assert model.max_time == 1.0


def test_mmc_rejects_unknown_backend():
    with pytest.raises(NotImplementedError):
        mmc(backend="simpy")
