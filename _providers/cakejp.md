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
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/cakejp/vendors/cakejp-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cakejp-vendors.yml
- group: other
  href: https://artifacts.apis.io/cakejp/hosts/cakejp-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cakejp-hosts.yml
- group: operate
  title: ''
  type: Support
  url: https://support.cake.jp/hc/ja
- group: auth
  title: ''
  type: Security
  url: https://cake.jp/security/login_link
- group: start
  title: ''
  type: Login
  url: https://cake.jp/carts/login/
- group: auth
  href: https://artifacts.apis.io/cakejp/security/cakejp-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cakejp-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cake.jp
coverage:
  checked: '2026-10-06'
  detail: The homepage returns a JavaScript shell with no machine‑readable API documentation.
  evidence:
  - status: 200
    url: https://cake.jp
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-06'
description: Cake.jp is a Japanese e‑commerce platform specializing in the online sale and delivery of cakes, sweets, and assorted confectionery. The site offers a wide range of products for occasions such as birthdays, holidays, and themed events, with options for custom designs, character cakes, and seasonal specialties. Customers can browse categories, place orders, and arrange delivery across Japan, while the platform provides membership, loyalty points, and promotional campaigns.
image: https://assets.cake.jp/bp/img/brand/og_image/new_sns_logo.jpg
layout: provider
modified: '2026-10-06'
name: Cakejp
nav: Providers
network: true
overview: 'Cakejp is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, E-Commerce, Japan, Confectionery, and Online Retail.


  Cakejp''s developer surface includes support and 6 more developer resources.'
random_paper: 22
score:
  band: minimal
  composite: 6.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    base: 7.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.79
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - japan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  previous_composite: 6.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cakejp/cakejp-2026-11-03T123001.png
security:
- kind: domain-security
  name: Cakejp Domain Security
  slug: cakejp-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: cakejp
tags:
- Company
- E-Commerce
- Japan
- Confectionery
- Online Retail
website: https://cake.jp
---
