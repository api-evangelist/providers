---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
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
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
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
  score: 25.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote MCP server (streamable HTTP) exposing read-only named lookups and plan-scoped SQL over Tahoe public views of SEC Form D, Census, IRS, openFDA, US economic series and company registers. OAuth si
  name: Tahoe Data Connector MCP Server
  slug: tahoe-data-connector-mcp
artifact_total: 6
common:
- group: operate
  href: https://artifacts.apis.io/wilddoo-us/rate-limits/wilddoo-us-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/wilddoo-us-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/wilddoo-us/plans/wilddoo-us-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/wilddoo-us-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/wilddoo-us/authentication/wilddoo-us-authentication.yml
  title: ''
  type: Authentication
  url: authentication/wilddoo-us-authentication.yml
- group: agent
  href: https://artifacts.apis.io/wilddoo-us/well-known/wilddoo-us-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/wilddoo-us-well-known.yml
- group: other
  href: https://artifacts.apis.io/wilddoo-us/hosts/wilddoo-us-hosts.yml
  title: ''
  type: Hosts
  url: hosts/wilddoo-us-hosts.yml
- group: other
  href: https://artifacts.apis.io/wilddoo-us/vendors/wilddoo-us-vendors.yml
  title: ''
  type: Vendors
  url: vendors/wilddoo-us-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://wilddoo.us/platform/tahoe/docs
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/wilddoo
- group: company
  title: ''
  type: Website
  url: https://wilddoo.us/platform/tahoe/
- group: docs
  title: ''
  type: Documentation
  url: https://wilddoo.us/platform/tahoe/docs/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.wilddoo.us/
- group: commercial
  title: ''
  type: Pricing
  url: https://wilddoo.us/platform/tahoe/plans/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://wilddoo.us/legal/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://wilddoo.us/legal/privacy/
- group: auth
  href: https://artifacts.apis.io/wilddoo-us/security/wilddoo-us-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wilddoo-us-domain-security.yml
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://wilddoo.us/platform/tahoe/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-17'
description: 'The Tahoe Data Connector, from Wild Do Ó Consultancy (wilddoo.us, Azores and Melbourne), is a remote, read-only MCP server that lets Claude, ChatGPT, Cursor or VS Code query Tahoe, the company''s warehouse of open government and statistics data: SEC EDGAR Form D private raises, Census County Business Patterns and ACS, IRS nonprofits, openFDA recalls, BLS/BEA/Treasury/Federal Reserve and EIA series, and company registers (Companies House, ASIC, ABR, GLEIF, US state registries). Sign-in is by emailed one-time code over OAuth; a free Starter plan comes with every account, with paid Pro and Team plans.'
image: https://wilddoo.us/assets/images/logos/wdo_og_image.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.wilddoo.us over streamable HTTP requiring OAuth.
  name: Tahoe Data Connector MCP Server
  slug: tahoe-data-connector-mcp-server
modified: '2026-12-17'
name: Tahoe Data Connector (Wild Do Ó Consultancy)
nav: Providers
network: true
overview: 'Tahoe Data Connector (Wild Do Ó Consultancy) is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, MCP, Public Data, Government Data, and Economic Data.


  Tahoe Data Connector (Wild Do Ó Consultancy)''s developer surface includes authentication, getting-started guide, documentation, pricing, and 11 more developer resources.'
plans:
- name: Tahoe Data Connector (Wild Do Ó Consultancy) Plans Pricing
  plan_count: 3
  slug: wilddoo-us-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 4
  name: Tahoe Data Connector (Wild Do Ó Consultancy) Rate Limits
  slug: wilddoo-us-rate-limits
score:
  band: thin
  composite: 30.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.36
      facet: regulatory
      mean: 13.3
      score: 15.7
      weight: 0.15
    base: 29.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.12
  coverage:
    artifact_dirs: 9
    catalog_earned: 61.0
    catalog_earned_first_party: 24.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 41.9
    discoverability: 68.3
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.1
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 15.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Tahoe Data Connector (Wild Do Ó Consultancy) Authentication
  slug: wilddoo-us-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Tahoe Data Connector (Wild Do Ó Consultancy) Domain Security
  slug: wilddoo-us-domain-security
  summary_line: TLSv1.3 · DMARC
slug: wilddoo-us
tags:
- Company
- MCP
- Public Data
- Government Data
- Economic Data
- SEC Form D
- Census
- Read Only
website: https://wilddoo.us/platform/tahoe/
---
