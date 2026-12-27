---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: true
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: documented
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote Model Context Protocol server (Streamable HTTP / SSE) exposing AIxEnergy project, interconnection queue, substation, transmission, tariff, environmental, policy and capital intelligence tools t
  name: AIxEnergy MCP Server
  slug: aixenergy-mcp
artifact_total: 9
common:
- group: agent
  href: https://artifacts.apis.io/aixenergy-io/mcp/aixenergy-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/aixenergy-io-mcp.yml
- group: operate
  href: https://artifacts.apis.io/aixenergy-io/rate-limits/aixenergy-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/aixenergy-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/aixenergy-io/plans/aixenergy-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aixenergy-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/aixenergy-io/conventions/aixenergy-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/aixenergy-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/aixenergy-io/conventions/aixenergy-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/aixenergy-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/aixenergy-io/sandbox/aixenergy-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/aixenergy-io-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/aixenergy-io/security/aixenergy-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/aixenergy-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/aixenergy-io/authentication/aixenergy-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/aixenergy-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/aixenergy-io/scopes/aixenergy-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/aixenergy-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/aixenergy-io/conformance/aixenergy-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aixenergy-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/aixenergy-io/llms/aixenergy-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aixenergy-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/aixenergy-io/well-known/aixenergy-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aixenergy-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/aixenergy-io/hosts/aixenergy-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/aixenergy-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/aixenergy-io/vendors/aixenergy-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/aixenergy-io-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.aixenergy.io/security/
- group: auth
  href: https://artifacts.apis.io/aixenergy-io/security/aixenergy-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aixenergy-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aixenergy.io/
- group: docs
  title: ''
  type: Documentation
  url: https://map.aixenergy.io/docs/mcp
- group: commercial
  title: ''
  type: Pricing
  url: https://www.aixenergy.io/membership/
- group: operate
  title: ''
  type: Support
  url: https://www.aixenergy.io/support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.aixenergy.io/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.aixenergy.io/terms-of-service/
- group: company
  title: ''
  type: Newsroom
  url: https://www.aixenergy.io/press/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.aixenergy.io/privacy-policy/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://capital.aixenergy.io/mcp
  - status: 401
    url: https://analyst.aixenergy.io/api/mcp
  - status: 401
    url: https://chat.aixenergy.io/api/mcp
  - status: 200
    url: https://aixenergy.io/
  reason: partner-login
  state: gated
created: '2026-12-24'
description: 'AIxEnergy (Clean Energy Research, LLC dba AIxEnergy) publishes intelligence on where artificial intelligence meets the power grid: a reconciled database of AI and hyperscale data center campuses, ISO/RTO interconnection queues, substation capacity headroom and capital flows, delivered through the AIxEnergy Journal, the Map, Large Load Monitor, Capital, Chat and Analyst apps, quarterly GIS data packs, and a remote Model Context Protocol server that lets AI agents query siting, grid, queue and capital data.'
image: https://storage.ghost.io/c/e3/c9/e3c9e740-20f7-4e9c-9a31-131fc1166819/content/images/2026/12/aixenergy-share-1200x630-italic-x-1.png
layout: provider
mcp_servers:
- description: Remote MCP server (Streamable HTTP / SSE) connecting AIxEnergy Map (physical siting), Monitor (ISO interconnection queues) and Capital (capital flows) with power-systems simulation tools for AI data c
  name: AIxEnergy Unified Intelligence MCP Server
  slug: aixenergy-unified-intelligence-mcp-server
modified: '2026-12-24'
name: AIxEnergy
nav: Providers
network: true
overview: 'AIxEnergy is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Data Center, Power Grid, and MCP.


  AIxEnergy''s developer surface includes sandbox, authentication, documentation, pricing, support, and 19 more developer resources.'
plans:
- name: AIxEnergy Plans Pricing
  plan_count: 7
  slug: aixenergy-io-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 2
  name: AIxEnergy Rate Limits
  slug: aixenergy-io-rate-limits
scopes:
- name: AIxEnergy Scopes
  scope_count: 60
  slug: aixenergy-io-scopes
  summary_line: 60 scopes
score:
  band: thin
  composite: 33.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.44
      facet: regulatory
      mean: 13.2
      score: 36.1
      weight: 0.15
    base: 30.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.75
  coverage:
    artifact_dirs: 15
    catalog_earned: 57.0
    catalog_earned_first_party: 20.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 76.7
    operational_transparency: 28.6
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 36.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: AIxEnergy Authentication
  slug: aixenergy-io-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: AIxEnergy Domain Security
  slug: aixenergy-io-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: AIxEnergy Vulnerability Disclosure
  slug: aixenergy-io-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: AIxEnergy Trust Center
  slug: aixenergy-io-trust-center
  summary_line: trust center published
slug: aixenergy-io
tags:
- Company
- Energy
- Data Center
- Power Grid
- MCP
- Geospatial
- Interconnection Queues
- Market Intelligence
website: https://aixenergy.io/
---
