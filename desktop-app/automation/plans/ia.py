"""
IA plan handler.

IA is a private plan and follows exactly the same rules as GS (accept,
copay waive, predictive difference waiving, drug-interaction intervention,
skip + flush on other rejections). It reuses the GS handler so any future
change to the private-plan rules applies to IA automatically.
"""
from automation.plans.gs import handle  # noqa: F401
