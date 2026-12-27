---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 9.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote Model Context Protocol server (streamable HTTP) exposing Polystate relocation, visa, residency, company-formation, tax-treaty and crypto-tax data, plus service listing, eligibility checks and b
  name: Polystate MCP Server
  slug: polystate-mcp-server
artifact_total: 6
common:
- group: operate
  href: https://artifacts.apis.io/polystate-io/rate-limits/polystate-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/polystate-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/polystate-io/plans/polystate-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/polystate-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/polystate-io/conventions/polystate-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/polystate-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/polystate-io/authentication/polystate-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/polystate-io-authentication.yml
- group: agent
  href: https://artifacts.apis.io/polystate-io/llms/polystate-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/polystate-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/polystate-io/mcp/polystate-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/polystate-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/polystate-io/hosts/polystate-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/polystate-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/polystate-io/vendors/polystate-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/polystate-io-vendors.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://polystate.io/passports/methodology/changelog
- group: auth
  href: https://artifacts.apis.io/polystate-io/security/polystate-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/polystate-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://polystate.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://polystate.io/developers
- group: docs
  title: ''
  type: Documentation
  url: https://polystate.io/for-ai-agents
- group: start
  title: ''
  type: GettingStarted
  url: https://polystate.io/connect
- group: company
  title: ''
  type: Blog
  url: https://polystate.io/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://polystate.io/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://polystate.io/privacy-policy
- group: company
  title: ''
  type: Twitter
  url: https://x.com/polystate
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://polystate.io/privacy-policy
created: '2026-12-25'
description: Polystate (polystate.io, operated by Amagi Labs LLC) is a global mobility platform for digital nomads, expats and location-independent entrepreneurs, covering residency programs, citizenship-by-investment pathways, company formation and tax planning. For developers and AI agents it runs a public remote Model Context Protocol server that answers relocation, visa, residency, company-formation and crypto-tax questions for countries worldwide, usable without an account or with an optional free API key; a REST API and OpenAPI spec are announced as coming.
image: https://polystate.io/apple-touch-icon.png
layout: provider
mcp_servers:
- description: Remote MCP server at polystate-mcp-server.shy-surf-2fdf.workers.dev over streamable HTTP; 16 tools listed.
  name: Polystate MCP Server
  slug: polystate
modified: '2026-12-25'
name: Polystate
nav: Providers
network: true
overview: 'Polystate is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Global Mobility, Residency, Immigration, and Tax.


  Polystate''s developer surface includes authentication, changelog, documentation, getting-started guide, engineering blog, and 14 more developer resources.'
plans:
- name: Polystate Plans Pricing
  plan_count: 1
  slug: polystate-io-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 1
  name: Polystate Rate Limits
  slug: polystate-io-rate-limits
score:
  band: thin
  composite: 27.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.24
      facet: regulatory
      mean: 15.1
      score: 16.7
      weight: 0.15
    base: 27.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.71
  coverage:
    artifact_dirs: 12
    catalog_earned: 53.0
    catalog_earned_first_party: 16.0
    catalog_gap: 62.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 75.0
    operational_transparency: 33.3
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Polystate Authentication
  slug: polystate-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Polystate Domain Security
  slug: polystate-io-domain-security
  summary_line: TLSv1.3
slug: polystate-io
tags:
- Company
- Global Mobility
- Residency
- Immigration
- Tax
- Company Formation
- MCP
- AI Agents
website: https://polystate.io/
---
