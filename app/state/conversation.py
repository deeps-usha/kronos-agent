from dataclasses import dataclass
from typing import Optional


@dataclass
class ConversationState:
    customer_id: Optional[str] = None
    authenticated: bool = False

    selected_product: Optional[str] = None
    quantity: Optional[int] = None

    shipping_address: Optional[str] = None