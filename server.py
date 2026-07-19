from fastmcp import FastMCP
from pydantic import BaseModel, Field

# 1. Initialize our FastMCP server instance
mcp = FastMCP("mcp-server-validator")

# 2. Define a strict input schema for a vendor identity check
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

# Baseline check tool from Step 2
@mcp.tool()
def ping() -> str:
    """ A simple tool to verify that the MCP server connection is alive and kicking. """
    return "pong"

# 3. Register our validation tool using the schema
@mcp.tool()
def validate_vendor_onboarding(payload: VendorValidationSchema) -> str:
    """
    Validates a vendor's critical identity records using strict structural pattern matching.
    """
    # If the code reaches this point, Pydantic has already guaranteed that the data is 100% valid!
    return f"Validated successfully! System ID: {payload.system_id} | PAN Card: {payload.pan_card}"

if __name__ == "__main__":
    mcp.run()