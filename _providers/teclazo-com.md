---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    consent_identity: signal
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Keyword research API for Mercado Libre sellers, providing keyword insights and market data.
  name: Teclazo API
  slug: teclazo-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/teclazo-com/plans/teclazo-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/teclazo-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/teclazo-com/llms/teclazo-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/teclazo-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/teclazo-com/mcp/teclazo-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/teclazo-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/teclazo-com/well-known/teclazo-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/teclazo-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/teclazo-com/hosts/teclazo-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/teclazo-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/teclazo-com/vendors/teclazo-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/teclazo-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://teclazo.com/login
- group: auth
  href: https://artifacts.apis.io/teclazo-com/security/teclazo-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/teclazo-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://teclazo.com/
- group: company
  title: ''
  type: About
  url: https://teclazo.com/about
- group: commercial
  title: ''
  type: Pricing
  url: https://teclazo.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://teclazo.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://teclazo.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://teclazo.com/terms
created: '2026-11-25'
description: Teclazo is a self‑service keyword research tool for sellers on Mercado Libre, the largest e‑commerce platform in Latin America. It aggregates over 50 million keywords and 135 million keyword‑product appearances by tapping Mercado Libre’s autocomplete API across 18 markets. The platform offers searchable insights into buyer demand, competition and opportunity without opaque pricing or sales‑only contracts. Users can start for free and upgrade as needed, with transparent plans and the ability to cancel anytime. Built by sellers for sellers, Teclazo operates in Spanish, English, Portuguese and Chinese, targeting the LATAM market.
image: https://teclazo.com/og-default.png
layout: provider
mcp_servers:
- description: Remote MCP server at teclazo.com requiring an API key.
  name: Teclazo MCP Server
  slug: teclazo-com-mcp-yml
modified: '2026-11-25'
name: Teclazo
nav: Providers
network: true
overview: 'Teclazo is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Keyword Research, E-Commerce, Latin America, Marketplace, and Software-as-a-Service.


  Teclazo''s developer surface includes pricing, engineering blog, and 12 more developer resources.'
plans:
- name: Teclazo Plans Pricing
  plan_count: 3
  slug: teclazo-com-plans-pricing
random_paper: 38
score:
  band: emerging
  composite: 19.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 19.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.32
  coverage:
    artifact_dirs: 11
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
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
  previous_composite: 19.3
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Teclazo Domain Security
  slug: teclazo-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: teclazo-com
tags:
- Keyword Research
- E-Commerce
- Latin America
- Marketplace
- Software-as-a-Service
website: https://teclazo.com/
---
