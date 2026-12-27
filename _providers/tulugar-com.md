---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 25.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Developer API for TuLugar real‑estate platform
  name: TuLugar API
  slug: tulugar-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/tulugar-com/plans/tulugar-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tulugar-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/tulugar-com/llms/tulugar-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tulugar-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/tulugar-com/mcp/tulugar-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/tulugar-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/tulugar-com/well-known/tulugar-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tulugar-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/tulugar-com/hosts/tulugar-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tulugar-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/tulugar-com/vendors/tulugar-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tulugar-com-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://tulugar.com/es/help
- group: commercial
  title: ''
  type: Pricing
  url: https://tulugar.com/en/pricing
- group: auth
  href: https://artifacts.apis.io/tulugar-com/security/tulugar-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tulugar-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tulugar.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tulugar.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tulugar.com/
coverage:
  checked: '2026-11-27'
  detail: API documentation is served as a JavaScript‑rendered HTML site with no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://tulugar.com/en/api-docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-27'
description: TuLugar is an open real‑estate platform operating in 19 Latin American countries, offering listings of houses, apartments and land for sale or rent, price‑map tools and free market data. It connects buyers, sellers and agents through a multilingual web portal, providing project details, pricing maps and contact options across Argentina, Brazil, Paraguay, Uruguay, Bolivia, Costa Rica, Panama, Dominican Republic, Venezuela, Guatemala, El Salvador, Nicaragua, Belize, Honduras and more.
image: https://tulugar.com/api/og/homepage
layout: provider
mcp_servers:
- description: Remote MCP server at tulugar.com.
  name: TuLugar MCP Server
  slug: tulugar-com-mcp-yml
modified: '2026-11-27'
name: TuLugar
nav: Providers
network: true
overview: 'TuLugar is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Real Estate, Platform, Latin America, Listings, and Property Data.


  TuLugar''s developer surface includes support, pricing, and 10 more developer resources.'
plans:
- name: TuLugar Plans Pricing
  plan_count: 6
  slug: tulugar-com-plans-pricing
random_paper: 16
score:
  band: emerging
  composite: 17.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 17.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.85
  coverage:
    artifact_dirs: 9
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 66.7
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.8
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: TuLugar Domain Security
  slug: tulugar-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tulugar-com
tags:
- Real Estate
- Platform
- Latin America
- Listings
- Property Data
website: https://tulugar.com/
---
