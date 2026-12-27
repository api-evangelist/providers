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
artifact_total: 2
common:
- group: auth
  title: ''
  type: Security
  url: https://security.hema.nl/disclosure/
- group: auth
  href: https://artifacts.apis.io/hema/security/hema-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/hema-vulnerability-disclosure.yml
- group: other
  href: https://artifacts.apis.io/hema/hosts/hema-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hema-hosts.yml
- group: other
  href: https://artifacts.apis.io/hema/vendors/hema-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hema-vendors.yml
- group: auth
  href: https://artifacts.apis.io/hema/security/hema-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hema-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.hema.nl/
- group: operate
  title: ''
  type: Support
  url: https://www.hema.nl/klantenservice
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.hema.nl/algemene-voorwaarden
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hema.nl/privacy-statement
- group: company
  title: ''
  type: Newsroom
  url: https://security.hema.nl/news/
coverage:
  checked: '2026-11-24'
  detail: HEMA runs a Salesforce Commerce Cloud storefront at www.hema.nl with no developer portal, API docs or contract; api.hema.nl and developer.hema.nl do not resolve, and partner.hema.nl is a TradeTracker affiliate redirect.
  evidence:
  - status: 200
    url: https://www.hema.nl/
  - status: 0
    url: https://api.hema.nl/
  - status: 404
    url: https://www.hema.nl/llms.txt
  - status: 200
    url: https://partner.hema.nl/
  reason: no-developer-program
  state: none
created: '2026-11-24'
description: HEMA is a Dutch variety-store retailer (Hollandsche Eenheidsprijzen Maatschappij Amsterdam) selling its own-brand household goods, clothing, food, photo prints and gift cards through stores and hema.nl. It publishes no public developer API; its public technical surface is a responsible disclosure program run by the HEMA Security Office at security.hema.nl.
image: https://www.hema.nl/images/open-graph-fallback.png
layout: provider
modified: '2026-11-24'
name: HEMA
nav: Providers
network: true
overview: 'HEMA is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Retail, E-Commerce, Consumer Goods, and Netherlands.


  HEMA''s developer surface includes support and 9 more developer resources.'
random_paper: 11
score:
  band: emerging
  composite: 11.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.19
      facet: regulatory
      mean: 15.1
      score: 23.0
      weight: 0.15
    base: 10.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.76
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 50.0
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - netherlands
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - benelux
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: HEMA Domain Security
  slug: hema-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: HEMA Vulnerability Disclosure
  slug: hema-vulnerability-disclosure
  summary_line: no policy recorded
slug: hema
tags:
- Company
- Retail
- E-Commerce
- Consumer Goods
- Netherlands
- Security
website: https://www.hema.nl/
---
