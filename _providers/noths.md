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
- group: company
  title: ''
  type: Website
  url: https://www.notonthehighstreet.com
- group: start
  title: ''
  type: SignUp
  url: https://www.notonthehighstreet.com/join/signup
- group: auth
  href: https://artifacts.apis.io/noths/security/noths-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/noths-domain-security.yml
created: '2026-07-17'
description: NOTHS (Not On The High Street, notonthehighstreet.com) is a UK online marketplace that curates and sells unique gifts, jewellery, homeware and personalised products made or sourced by thousands of small UK creative businesses. Founded in 2006 and backed by Index Ventures, the platform connects independent sellers ("partners") with consumers through a curated storefront, seller onboarding, and an affiliate programme. It exposes no public developer API, OpenAPI, SDK, or documentation surface; its api.notonthehighstreet.com host is a private backend serving the company's own web and mobile storefront. This profile is a VC-portfolio lead enriched by the API Evangelist pipeline via live domain/security probing.
image: https://static-files.notonthehighstreet.com/webapps/shared/img/logo/NOTHS_logo_2026-heart.svg
layout: provider
modified: '2026-07-20'
name: NOTHS
nav: Providers
network: true
overview: 'NOTHS is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Retail, E-Commerce, Marketplace, and Gifts.


  NOTHS''s developer surface includes signup flow and 2 more developer resources.'
random_paper: 36
score:
  band: minimal
  composite: 5.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 6.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.17
  coverage:
    artifact_dirs: 4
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
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 5.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/noths/noths-2026-10-11T191800.png
security:
- kind: domain-security
  name: NOTHS Domain Security
  slug: noths-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: noths
tags:
- Company
- Retail
- E-Commerce
- Marketplace
- Gifts
- Homeware
- Small Business
- United Kingdom
website: https://www.notonthehighstreet.com
---
