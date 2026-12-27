---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - security
  trial: false
  try_now: true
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
    mcp_registry_listing: hosted
    mcp_server: documented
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
  score: 4.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public unauthenticated MCP endpoint offering AI assistants access to scientific computation tools. Documentation at https://scorecompute.com/docs/.
  name: ScoreCompute API
  slug: scorecompute-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/scorecompute-com/plans/scorecompute-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/scorecompute-com-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/scorecompute-com/security/scorecompute-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/scorecompute-com-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/scorecompute-com/llms/scorecompute-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/scorecompute-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/scorecompute-com/mcp/scorecompute-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/scorecompute-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/scorecompute-com/well-known/scorecompute-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/scorecompute-com-security.txt
- group: agent
  href: https://artifacts.apis.io/scorecompute-com/well-known/scorecompute-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/scorecompute-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/scorecompute-com/hosts/scorecompute-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/scorecompute-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/scorecompute-com/vendors/scorecompute-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/scorecompute-com-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://scorecompute.com/trust/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://scorecompute.com/terms/
- group: operate
  title: ''
  type: StatusPage
  url: https://scorecompute.com/status/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://scorecompute.com/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://scorecompute.com/pricing/
- group: docs
  title: ''
  type: Documentation
  url: https://scorecompute.com/docs/
- group: auth
  href: https://artifacts.apis.io/scorecompute-com/security/scorecompute-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/scorecompute-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/scorecompute-com/security/scorecompute-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scorecompute-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://scorecompute.com/
coverage:
  checked: '2026-11-24'
  detail: No OpenAPI, AsyncAPI, GraphQL, or MCP spec is published; only HTML docs are available.
  evidence:
  - status: 404
    url: https://scorecompute.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-23'
description: ScoreCompute provides a public, unauthenticated MCP (Model Context Protocol) endpoint that offers AI assistants access to a suite of scientific computation tools written in Rust. The platform hosts 40 tools, including 24 scientific engines for tasks such as uncertainty propagation, Monte Carlo simulations, and numerical calculations. It emphasizes transparency by exposing evidence cards for each tool, detailing assumptions, limits, and source hashes. Users can explore demos, pricing, and documentation without an API key, and optional personal keys enable higher usage limits. The service is part of the ScoreZenith ecosystem and is published by TENDIL COURTAGE.
image: https://scorecompute.com/art/compute.webp
layout: provider
mcp_servers:
- description: Remote MCP server at scorecompute.com.
  name: ScoreCompute MCP Server
  slug: scorecompute-com-mcp-yml
modified: '2026-11-23'
name: ScoreCompute
nav: Providers
network: true
overview: 'ScoreCompute is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Scientific Computing, MCP, and Rust.


  ScoreCompute''s developer surface includes pricing, documentation, and 15 more developer resources.'
plans:
- name: ScoreCompute Plans Pricing
  plan_count: 2
  slug: scorecompute-com-plans-pricing
random_paper: 29
score:
  band: emerging
  composite: 23.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.13
      facet: regulatory
      mean: 15.1
      score: 22.6
      weight: 0.15
    base: 22.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.53
  coverage:
    artifact_dirs: 9
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 76.7
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.5
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ScoreCompute Domain Security
  slug: scorecompute-com-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: ScoreCompute Vulnerability Disclosure
  slug: scorecompute-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: scorecompute-com
tags:
- Company
- Artificial Intelligence
- Scientific Computing
- MCP
- Rust
website: https://scorecompute.com/
---
