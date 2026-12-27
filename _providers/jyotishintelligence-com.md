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
  band: agent-aware
  dimensions:
    agent_card: near-conformant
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
  score: 8.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Query the Sealed Record API provides access to Jyotish Intelligence's sealed forecasts via MCP and HTTP endpoints.
  name: Sealed Record API
  slug: sealed-record
artifact_total: 4
common:
- group: auth
  title: ''
  type: Security
  url: https://jyotishintelligence.com/#/policies/terms
- group: agent
  href: https://artifacts.apis.io/jyotishintelligence-com/llms/jyotishintelligence-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/jyotishintelligence-com-llms.txt
- group: other
  href: https://artifacts.apis.io/jyotishintelligence-com/a2a/jyotishintelligence-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/jyotishintelligence-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/jyotishintelligence-com/mcp/jyotishintelligence-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/jyotishintelligence-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/jyotishintelligence-com/well-known/jyotishintelligence-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/jyotishintelligence-com-security.txt
- group: agent
  href: https://artifacts.apis.io/jyotishintelligence-com/well-known/jyotishintelligence-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/jyotishintelligence-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/jyotishintelligence-com/hosts/jyotishintelligence-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/jyotishintelligence-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/jyotishintelligence-com/vendors/jyotishintelligence-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/jyotishintelligence-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://jyotishintelligence.com/policies/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://jyotishintelligence.com/policies/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://jyotishintelligence.com/press
- group: auth
  href: https://artifacts.apis.io/jyotishintelligence-com/security/jyotishintelligence-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/jyotishintelligence-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/jyotishintelligence-com/security/jyotishintelligence-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jyotishintelligence-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://jyotishintelligence.com/
coverage:
  checked: '2026-11-13'
  detail: Documentation page https://jyotishintelligence.com/api returns HTML with no machine‑readable OpenAPI, GraphQL, AsyncAPI, or gRPC spec.
  evidence:
  - status: 200
    url: https://jyotishintelligence.com/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-13'
description: JYOTINT is an independent strategic‑intelligence firm that provides launch mission‑assurance forecasts for the U.S. Space Force and strategic indications & warning analysis for the U.S. Space Command. It delivers sealed, verifiable forecasts on space, defense and global‑security events to help agencies and operators anticipate risks before they occur.
image: https://jyotishintelligence.com/og-default.jpg?v=20260702
layout: provider
mcp_servers:
- description: Remote MCP server at jyotishintelligence.com.
  name: jyotishintelligence-com MCP Server
  slug: jyotishintelligence-com-mcp-yml
modified: '2026-11-13'
name: jyotishintelligence-com
nav: Providers
network: true
overview: jyotishintelligence-com is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Space, Defense, Global Security, Strategic Intelligence, and Mission Assurance.
random_paper: 9
score:
  band: emerging
  composite: 12.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.68
      facet: regulatory
      mean: 15.1
      score: 19.6
      weight: 0.15
    base: 11.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.53
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 78.3
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.5
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/jyotishintelligence-com/jyotishintelligence-com-2026-12-08T222257.png
security:
- kind: domain-security
  name: jyotishintelligence-com Domain Security
  slug: jyotishintelligence-com-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: jyotishintelligence-com Vulnerability Disclosure
  slug: jyotishintelligence-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: jyotishintelligence-com
tags:
- Space
- Defense
- Global Security
- Strategic Intelligence
- Mission Assurance
- Launch Forecasting
- US Space Force
- US Space Command
website: https://jyotishintelligence.com/
---
