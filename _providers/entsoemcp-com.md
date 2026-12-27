---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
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
api_count: 1
apis:
- description: API reference discovered at https://entsoemcp.com/api but no machine‑readable contract was found.
  name: ENTSO-E MCP API
  slug: entso-e-mcp-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/entsoemcp-com/llms/entsoemcp-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/entsoemcp-com-llms.txt
- group: other
  href: https://artifacts.apis.io/entsoemcp-com/hosts/entsoemcp-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/entsoemcp-com-hosts.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://entsoemcp.com/status
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://entsoemcp.com/privacy
- group: auth
  href: https://artifacts.apis.io/entsoemcp-com/security/entsoemcp-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/entsoemcp-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://entsoemcp.com/
- group: docs
  title: ''
  type: Documentation
  url: https://entsoemcp.com/llms.txt
- group: docs
  title: ''
  type: APIReference
  url: https://entsoemcp.com/.well-known/mcp.json
coverage:
  checked: '2026-11-07'
  detail: API reference page https://entsoemcp.com/api returns 404, and no machine‑readable spec is available; docs are not publicly parsable.
  evidence:
  - status: 404
    url: https://entsoemcp.com/api
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-06'
description: A self-hosted MCP server exposing 11+ years of European power-market data — prices, load, generation, flows, outages — across 47 bidding zones, from ENTSO‑E plus native GB, Nordic and Baltic sources. Queryable by Claude, ChatGPT, Perplexity, Microsoft Copilot, or Mistral Le Chat. This platform provides AI agents with comprehensive market data for analysis and forecasting.
image: https://entsoemcp.com/og-default.png
layout: provider
modified: '2026-11-06'
name: ENTSO-E MCP
nav: Providers
network: true
overview: 'ENTSO-E MCP is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Power, Markets, and Data.


  ENTSO-E MCP''s developer surface includes documentation, API reference, and 6 more developer resources.'
random_paper: 18
score:
  band: emerging
  composite: 12.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.14
      facet: regulatory
      mean: 13.2
      score: 5.6
      weight: 0.15
    base: 13.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.11
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 64.3
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 5.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ENTSO-E MCP Domain Security
  slug: entsoemcp-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: entsoemcp-com
tags:
- Company
- Energy
- Power
- Markets
- Data
- Artificial Intelligence
website: https://entsoemcp.com/
---
