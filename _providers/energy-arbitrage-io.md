---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source: []
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 0
common:
- group: other
  href: https://artifacts.apis.io/energy-arbitrage-io/hosts/energy-arbitrage-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/energy-arbitrage-io-hosts.yml
- group: company
  title: ''
  type: Website
  url: https://energy-arbitrage.io/
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/dornansgar390-hue/energy-oracle-group
coverage:
  checked: '2026-12-25'
  detail: 'The only advertised surface, the MCP endpoint https://energy-arbitrage.io/mcp, was retired by its author: the repository''s api/index.py answers every path with HTTP 410 ''permanently removed'', server.json carries remotes: [] and version 1.3.1-removed, and energy-arbitrage.io now fails the TLS handshake.'
  evidence:
  - status: 0
    url: https://energy-arbitrage.io/
  - status: 0
    url: https://energy-arbitrage.io/mcp
  - status: 200
    url: https://github.com/dornansgar390-hue/energy-oracle-group
  - status: 200
    url: https://raw.githubusercontent.com/dornansgar390-hue/energy-oracle-group/main/server.json
  - status: 200
    url: https://raw.githubusercontent.com/dornansgar390-hue/energy-oracle-group/main/api/index.py
  reason: defunct
  state: none
created: '2026-12-24'
description: 'PJM vs MISO Energy Arbitrage Oracle was a remote MCP server (registry name io.github.dornansgar390-hue/energy-oracle) that published a spatial electricity arbitrage signal between the PJM West Hub and MISO Indiana Hub wholesale markets, computed in an Intel TDX attested enclave and written on-chain to Arbitrum One, with paid subscription tiers settled in RLC. The author''s own repository now marks the service discontinued: its endpoint handler returns HTTP 410 with the message that the oracle has been permanently removed, the registry server.json lists no remotes, and energy-arbitrage.io no longer completes a TLS handshake.'
layout: provider
modified: '2026-12-25'
name: PJM vs MISO Energy Arbitrage Oracle
nav: Providers
network: true
overview: PJM vs MISO Energy Arbitrage Oracle is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Electricity Markets, MCP, and Oracle.
random_paper: 21
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 4
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 0.0
    operational_transparency: 0.0
  lifecycle: defunct
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
slug: energy-arbitrage-io
tags:
- Company
- Energy
- Electricity Markets
- MCP
- Oracle
- Arbitrum
- Defunct
website: https://energy-arbitrage.io/
---
