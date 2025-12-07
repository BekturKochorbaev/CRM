import random
from typing import List, Optional
from app.models import SourceOperator, Operator


def choose_operator_by_weight(source_ops: List[SourceOperator]) -> Optional[SourceOperator]:

    if not source_ops:
        return None
    weights = [so.weight for so in source_ops]
    chosen = random.choices(source_ops, weights=weights, k=1)[0]
    return chosen
