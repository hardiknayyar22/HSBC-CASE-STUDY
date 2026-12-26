from typing import Optional
from pydantic import BaseModel, ConfigDict

class CustomerTransactionResponse(BaseModel):
    transaction_id: Optional[str] = None
    customer_id: Optional[str] = None
    customer_name: Optional[str] = None
    account_number: Optional[str] = None
    branch_name: Optional[str] = None
    account_type: Optional[str] = None
    transaction_type: Optional[str] = None
    transaction_amount: Optional[str] = None
    transaction_date: Optional[str] = None
    transaction_channel: Optional[str] = None
    transaction_status: Optional[str] = None
    model_config = ConfigDict(from_attributes=True)