New-Item -ItemType Directory -Path .\referencias -Force | Out-Null
if (-not (Test-Path .\referencias\Agentops)) { git clone https://github.com/niharikabanothu/Agentops.git .\referencias\Agentops }
if (-not (Test-Path .\referencias\Universal-Decision-Agent-For-Customer-Support)) { git clone https://github.com/shilpamadini/Universal-Decision-Agent-For-Customer-Support.git .\referencias\Universal-Decision-Agent-For-Customer-Support }
if (-not (Test-Path .\referencias\ticket-triage-agent)) { git clone https://github.com/Dshikha13/ticket-triage-agent.git .\referencias\ticket-triage-agent }
if (-not (Test-Path .\referencias\zendesk-mcp)) { git clone https://github.com/markusvankempen/zendesk-mcp.git .\referencias\zendesk-mcp }
