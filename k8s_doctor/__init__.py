"""Kubernetes cluster diagnostic tool that checks pod health, resource limits, network policies, and generates remediation reports"""

from .core import K8sDoctor

__all__ = ["K8sDoctor"]
__version__ = "1.0.0"
