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
    markdown_negotiation: true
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/freetradelimited/plans/freetradelimited-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/freetradelimited-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/freetradelimited/llms/freetradelimited-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/freetradelimited-llms.txt
- group: auth
  href: https://artifacts.apis.io/freetradelimited/well-known/freetradelimited-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/freetradelimited-help-security.txt
- group: agent
  href: https://artifacts.apis.io/freetradelimited/well-known/freetradelimited-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/freetradelimited-well-known.yml
- group: other
  href: https://artifacts.apis.io/freetradelimited/hosts/freetradelimited-hosts.yml
  title: ''
  type: Hosts
  url: hosts/freetradelimited-hosts.yml
- group: other
  href: https://artifacts.apis.io/freetradelimited/vendors/freetradelimited-vendors.yml
  title: ''
  type: Vendors
  url: vendors/freetradelimited-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://freetrade.io/terms-and-conditions-2
- group: operate
  title: ''
  type: Support
  url: https://help.freetrade.io/en/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://freetrade.io/legal/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://freetrade.io/news/pricing-power-who-actually-has-it
- group: company
  title: ''
  type: Newsroom
  url: https://freetrade.io/news
- group: start
  title: ''
  type: Login
  url: https://web.freetrade.io/login
- group: company
  title: ''
  type: Blog
  url: https://freetrade.io/blog
- group: start
  title: ''
  type: GettingStarted
  url: http://help.freetrade.io/en/articles/1998247-what-do-i-need-to-setup-a-freetrade-account
- group: docs
  title: ''
  type: Documentation
  url: https://help.freetrade.io/
- group: auth
  href: https://artifacts.apis.io/freetradelimited/security/freetradelimited-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/freetradelimited-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://freetrade.io
coverage:
  checked: '2026-12-02'
  detail: The provider's public documentation pages contain no machine‑readable OpenAPI, GraphQL, AsyncAPI, gRPC or WSDL specifications.
  evidence:
  - status: 200
    url: https://freetrade.io/guides/investing-101
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-02'
description: Freetrade is a London‑based brokerage application offering commission‑free share dealing services. Founded in 2016, it provides a mobile platform for investing in stocks, ISAs, SIPPs and other products, targeting retail investors seeking low‑cost trading. The service is regulated in the UK and aims to democratise access to financial markets for everyday people.
image: https://cdn.prod.website-files.com/66289cd2c30bc8d40bd60733/6aecbae77471d21493bd1fdb_6fc40421e8c34d96a828e2990d8708b5_hp_iphone18-devices_261105.webp
layout: provider
modified: '2026-12-02'
name: Freetrade
nav: Providers
network: true
overview: 'Freetrade is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Finance, Brokerage, Investment, and United Kingdom.


  Freetrade''s developer surface includes support, pricing, engineering blog, getting-started guide, documentation, and 12 more developer resources.'
plans:
- name: Freetrade Plans Pricing
  plan_count: 3
  slug: freetradelimited-plans-pricing
random_paper: 10
score:
  band: emerging
  composite: 26.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 20.6
      score: 21.8
      weight: 0.15
    base: 25.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.13
  coverage:
    artifact_dirs: 11
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 67.9
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 21.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/freetradelimited/freetradelimited-2026-12-08T210810.png
security:
- kind: domain-security
  name: Freetrade Domain Security
  slug: freetradelimited-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: freetradelimited
tags:
- Company
- Finance
- Brokerage
- Investment
- United Kingdom
website: https://freetrade.io
---
