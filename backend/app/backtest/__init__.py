# 📡 Trading signals: https://194-242-56-10.sslip.io/m/gh
"""The backtester: replays the live strategy over past days.

It reuses the code that trades (the hold scan step for the decision, the paper
trading engine for fills and exits) and replaces only the world underneath it:
the data (local price history, cut off at the simulated moment), the clock (a
simulated one), the database (a throwaway in-memory one) and the LLM (none).
See runner.py for the day loop and data_provider.py for the as-of rules.
"""
