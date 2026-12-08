"""Application entrypoint for running the portfolio monitor."""

from datetime import datetime

if __name__ == "__main__":
    print(f"{datetime.now().astimezone():%Y-%m-%d %H:%M:%S %Z}")
    from portfolio_monitor.orchestrator import monitor_portfolio

    monitor_portfolio()
