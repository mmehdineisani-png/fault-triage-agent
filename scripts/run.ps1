# Build and start the container. Requires $env:ANTHROPIC_API_KEY.
if (-not $env:ANTHROPIC_API_KEY) { Write-Error "ANTHROPIC_API_KEY is not set"; exit 1 }
docker build -t fault-triage .
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
docker run --rm -p 8000:8000 -e ANTHROPIC_API_KEY fault-triage
