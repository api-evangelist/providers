---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 9.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Canadian Grocery Price Index API providing price panels and product data.
  name: GroceryPulse API
  slug: grocerypulse-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/grocerypulse-ca/plans/grocerypulse-ca-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/grocerypulse-ca-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/grocerypulse-ca/conformance/grocerypulse-ca-conformance.yml
  title: ''
  type: Conformance
  url: conformance/grocerypulse-ca-conformance.yml
- group: agent
  href: https://artifacts.apis.io/grocerypulse-ca/llms/grocerypulse-ca-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/grocerypulse-ca-llms.txt
- group: agent
  href: https://artifacts.apis.io/grocerypulse-ca/mcp/grocerypulse-ca-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/grocerypulse-ca-mcp.yml
- group: agent
  href: https://artifacts.apis.io/grocerypulse-ca/well-known/grocerypulse-ca-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/grocerypulse-ca-well-known.yml
- group: other
  href: https://artifacts.apis.io/grocerypulse-ca/hosts/grocerypulse-ca-hosts.yml
  title: ''
  type: Hosts
  url: hosts/grocerypulse-ca-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://grocerypulse.ca/terms
- group: operate
  title: ''
  type: Support
  url: https://grocerypulse.ca/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://grocerypulse.ca/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://grocerypulse.ca/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://grocerypulse.ca/press
- group: start
  title: ''
  type: Login
  url: https://grocerypulse.ca/login
- group: docs
  title: ''
  type: APIReference
  url: https://grocerypulse.ca/api/docs
- group: auth
  href: https://artifacts.apis.io/grocerypulse-ca/authentication/grocerypulse-ca-authentication.yml
  title: ''
  type: Authentication
  url: authentication/grocerypulse-ca-authentication.yml
- group: auth
  href: https://artifacts.apis.io/grocerypulse-ca/security/grocerypulse-ca-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/grocerypulse-ca-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://grocerypulse.ca/
created: '2026-11-10'
description: GroceryPulse is an independent Canadian price‑measurement publisher that provides free, dated grocery price comparisons across 16 cities and maintains the licensed Canadian Grocery Price Index (CGPI). The service tracks weekly prices for a 50‑item basket across major retailers, offering consumers and businesses insights into grocery inflation and cost‑saving opportunities.
layout: provider
mcp_servers:
- description: Remote MCP server at grocerypulse.ca.
  name: GroceryPulse MCP Server
  slug: grocerypulse-ca-mcp-yml
modified: '2026-11-10'
name: GroceryPulse
nav: Providers
network: true
overview: 'GroceryPulse is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Grocery, Price Data, Canada, and Retail.


  GroceryPulse''s developer surface includes support, pricing, API reference, authentication, and 12 more developer resources.'
plans:
- name: GroceryPulse Plans Pricing
  plan_count: 7
  slug: grocerypulse-ca-plans-pricing
random_paper: 37
score:
  band: thin
  composite: 26.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 25.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.58
  coverage:
    artifact_dirs: 14
    catalog_earned: 47.0
    catalog_earned_first_party: 12.0
    catalog_gap: 68.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 83.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.6
  provenance:
    conformance: derived
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/grocerypulse-ca/grocerypulse-ca-2026-12-08T213342.png
security:
- kind: authentication
  name: GroceryPulse Authentication
  slug: grocerypulse-ca-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: GroceryPulse Domain Security
  slug: grocerypulse-ca-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: grocerypulse-ca
tags:
- Company
- Grocery
- Price Data
- Canada
- Retail
website: https://grocerypulse.ca/
---
