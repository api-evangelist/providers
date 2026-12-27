---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: open
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 13.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: MCP (Model Context Protocol) endpoint for the find.codes directory. A live tools/list request to https://find.codes/api/mcp returned three read-only tools (list_brands, get_code, search_codes) with op
  name: find.codes MCP API
  slug: find-codes-mcp-api
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/find-codes/authentication/find-codes-authentication.yml
  title: ''
  type: Authentication
  url: authentication/find-codes-authentication.yml
- group: agent
  href: https://artifacts.apis.io/find-codes/llms/find-codes-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/find-codes-llms.txt
- group: agent
  href: https://artifacts.apis.io/find-codes/well-known/find-codes-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/find-codes-well-known.yml
- group: other
  href: https://artifacts.apis.io/find-codes/hosts/find-codes-hosts.yml
  title: ''
  type: Hosts
  url: hosts/find-codes-hosts.yml
- group: other
  href: https://artifacts.apis.io/find-codes/vendors/find-codes-vendors.yml
  title: ''
  type: Vendors
  url: vendors/find-codes-vendors.yml
- group: auth
  href: https://artifacts.apis.io/find-codes/security/find-codes-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/find-codes-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://find.codes/
- group: company
  title: ''
  type: Blog
  url: https://find.codes/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://find.codes/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://find.codes/terms-of-service
created: '2026-11-07'
description: find.codes is a directory of verified promo, referral and discount codes for crypto exchanges, crypto cards, hardware wallets, trading analytics tools, eSIM travel services, creator tools, dining deals, home & design brands and AI tools. Each code is checked first-hand before publication and dated with the latest verification, and the site publishes no ads, no popups and no redirects. The provider also exposes an MCP endpoint so that AI agents can look up current codes programmatically.
image: https://find.codes/opengraph-image-35z9bs?1a18825a87ba1211
layout: provider
mcp_servers:
- description: ''
  name: find.codes MCP Server
  slug: mcp
modified: '2026-11-07'
name: find.codes
nav: Providers
network: true
overview: 'find.codes is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Promo Codes, Referral Codes, Discount Codes, Affiliates, and Cryptocurrency.


  find.codes'' developer surface includes authentication, engineering blog, and 8 more developer resources.'
random_paper: 28
score:
  band: emerging
  composite: 12.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.78
      facet: regulatory
      mean: 20.6
      score: 15.4
      weight: 0.15
    base: 13.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.92
  coverage:
    artifact_dirs: 11
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 12.9
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: find.codes Authentication
  slug: find-codes-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: find.codes Domain Security
  slug: find-codes-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: find-codes
tags:
- Promo Codes
- Referral Codes
- Discount Codes
- Affiliates
- Cryptocurrency
- Exchange
- Travel eSIM
- MCP
website: https://find.codes/
---
