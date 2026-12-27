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
  href: https://artifacts.apis.io/minnas-io/hosts/minnas-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/minnas-io-hosts.yml
coverage:
  checked: '2026-12-25'
  detail: The minnas.io domain is unregistered (WHOIS "Domain not found", no DNS for minnas.io, www or api), so the MCP Registry remote https://api.minnas.io/mcp cannot resolve and the listed source repo sensoris/minnas-service returns 404.
  evidence:
  - status: 0
    url: https://minnas.io/
  - status: 0
    url: https://api.minnas.io/mcp
  - status: 404
    url: https://github.com/sensoris/minnas-service
  - status: 200
    url: http://web.archive.org/web/20251206064711/https://www.minnas.io/
  reason: defunct
  state: none
created: '2026-12-25'
description: 'Minnas was a team prompt- and context-sharing service ("Share prompts and context with your team and discover community collections") published to the official MCP Registry as io.minnas/mcp with a remote SSE endpoint at https://api.minnas.io/mcp and source at github.com/sensoris/minnas-service, apparently built by the Sensoris GitHub organization (makers of Semcache). As of 2026-12-25 the minnas.io domain is no longer registered (WHOIS: Domain not found, no DNS), the MCP endpoint does not resolve and the source repository returns 404; the last archived homepage is from 2025-12-06. The product is recorded as defunct.'
layout: provider
modified: '2026-12-25'
name: Minnas
nav: Providers
network: true
overview: Minnas is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, MCP, Prompts, Artificial Intelligence, and Collaboration.
random_paper: 27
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
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: no_resolvable_host
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
slug: minnas-io
tags:
- Company
- MCP
- Prompts
- Artificial Intelligence
- Collaboration
- Defunct
---
