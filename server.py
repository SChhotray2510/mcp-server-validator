from fastmcp import FastMCP
from pydantic import BaseModel, Field

mcp = FastMCP("mcp-server-validator")

# 1. Simulate a live database using a stateful Python dictionary.
# This represents vendors that are already locked in our system.
MOCK_VENDOR_DB = {
    "ABCDE1234F": "SYS-88888-OLD"
}

class VendorValidationSchema(BaseModel):
    system_id: str = Field(
        ...,
        pattern=r"^SYS-[0-9]{5}-[A-Z]{3}$",
        description="Internal system identifier. Format must match: SYS-12345-XYZ"
    )
    pan_card: str = Field(
        ...,
        pattern=r"^[A-Z]{5}[0-9]{4}[A-Z]{1}$",
        description="Indian PAN Card number. Format must match: 5 uppercase letters, 4 digits, 1 uppercase letter"
    )

@mcp.tool()
def ping() -> str:
    """ A simple tool to verify that the MCP server connection is alive and kicking. """
    return "pong"

@mcp.tool()
def validate_vendor_onboarding(payload: VendorValidationSchema) -> str:
    """
    Validates onboarding details against system rules and our database.
    """
    incoming_pan = payload.pan_card
    incoming_sys_id = payload.system_id

    # 2. Check for real-world database conflicts
    if incoming_pan in MOCK_VENDOR_DB:
        assigned_sys_id = MOCK_VENDOR_DB[incoming_pan]
        
        if assigned_sys_id != incoming_sys_id:
            # Instead of crashing the server, we hand the AI agent an actionable map to fix itself
            return (
                f"ERROR [DATABASE_CONFLICT]: The PAN Card '{incoming_pan}' is already legally tied "
                f"to vendor '{assigned_sys_id}'. You provided '{incoming_sys_id}'. "
                f"FIX ACTION: Update your system_id target to match the existing assignment or verify the PAN card accuracy."
            )

    # 3. If everything clears, commit it to our mock database memory
    MOCK_VENDOR_DB[incoming_pan] = incoming_sys_id
    return f"SUCCESS: Vendor records matched and securely committed to DB. System ID: {incoming_sys_id}"

if __name__ == "__main__":
    mcp.run()