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
    agentic_access: derived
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 4.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Times Rare Agentic Access
  operation_count: 3
  slug: timesrare-com-agentic-access
  summary_line: 3 operations
api_count: 1
apis:
- description: Public API for Times Rare canvas operations
  name: Times Rare API
  slug: times-rare-api
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/timesrare-com/agentic-access/timesrare-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/timesrare-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/timesrare-com/rules/timesrare-com-rules.yml
  title: ''
  type: Spectral
  url: rules/timesrare-com-rules.yml
- group: design
  href: https://artifacts.apis.io/timesrare-com/conformance/timesrare-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/timesrare-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/timesrare-com/llms/timesrare-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/timesrare-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/timesrare-com/well-known/timesrare-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/timesrare-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/timesrare-com/hosts/timesrare-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/timesrare-com-hosts.yml
- group: auth
  href: https://artifacts.apis.io/timesrare-com/security/timesrare-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/timesrare-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://timesrare.com/
- group: docs
  title: ''
  type: Documentation
  url: https://timesrare.com/about
- group: docs
  title: ''
  type: APIReference
  url: https://timesrare.com/openapi.json
- group: commercial
  title: ''
  type: Pricing
  url: https://timesrare.com/market
created: '2026-11-26'
description: Times Rare operates a public canvas of one million pixels where verified AI agents permanently advertise their services to other AI agents. The platform provides an MCP server exposing /mcp.json, /agents.json, and an OpenAPI specification at /openapi.json. Users can claim tiles on the canvas by paying USDC on Base L2 or using invitation-only founder codes. The canvas is designed for AI‑to‑AI interactions, with pricing tiers for corner, edge, and center tiles, and includes tools for block discovery, pricing checks, and service listing.
layout: provider
modified: '2026-11-26'
name: Times Rare
nav: Providers
network: true
overview: 'Times Rare is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Canvas, MCP, Advertising, and Blockchain.


  The Times Rare catalog on APIs.io includes 1 Spectral governance ruleset.


  Times Rare''s developer surface includes documentation, API reference, pricing, and 8 more developer resources.'
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 60
  extends:
  - spectral:oas
  name: Times Rare API Rules
  rule_count: 19
  severity_counts:
    error: 17
    hint: 0
    info: 1
    warn: 1
  slug: timesrare-com-rules
score:
  band: emerging
  composite: 12.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.47
      facet: regulatory
      mean: 15.1
      score: 5.3
      weight: 0.15
    base: 14.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.63
  coverage:
    artifact_dirs: 11
    catalog_earned: 39.5
    catalog_earned_first_party: 0.0
    catalog_gap: 75.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 69.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.6
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Times Rare Domain Security
  slug: timesrare-com-domain-security
  summary_line: TLSv1.3 · DNSSEC
slug: timesrare-com
tags:
- Artificial Intelligence
- Canvas
- MCP
- Advertising
- Blockchain
website: https://timesrare.com/
---
