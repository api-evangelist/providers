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
  href: https://artifacts.apis.io/rohlik-group/hosts/rohlik-group-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rohlik-group-hosts.yml
- group: other
  href: https://artifacts.apis.io/rohlik-group/vendors/rohlik-group-vendors.yml
  title: ''
  type: Vendors
  url: vendors/rohlik-group-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.rohlik.group/news
- group: start
  title: ''
  type: Login
  url: https://www.rohlik.group/user/login
- group: auth
  href: https://artifacts.apis.io/rohlik-group/security/rohlik-group-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rohlik-group-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.rohlik.group
- group: company
  title: ''
  type: Blog
  url: https://blog.rohlik.group/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.rohlik.group/privacy-policy
- group: docs
  title: ''
  type: Documentation
  url: https://www.rohlik.group/technology
- group: operate
  title: ''
  type: Support
  url: https://www.rohlik.group/general-contacts
- group: other
  title: ''
  type: x-coverage
  url: https://api.rohlik.group/openapi.json
created: '2026-12-14'
description: Rohlik Group is a European technology leader in e‑grocery, delivering a digital revolution in the retail food industry. It offers fast, precise delivery of a large assortment of items, often within 60 minutes or 15‑minute same‑day windows, emphasizing value for money and a superior customer experience across multiple countries.
layout: provider
modified: '2026-12-14'
name: Rohlik Group
nav: Providers
network: true
overview: 'Rohlik Group is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, E-grocery, Technology, Retail, and Europe.


  Rohlik Group''s developer surface includes engineering blog, documentation, support, and 8 more developer resources.'
random_paper: 11
score:
  band: minimal
  composite: 8.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 15.1
      score: 7.9
      weight: 0.15
    base: 9.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.52
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 46.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Rohlik Group Domain Security
  slug: rohlik-group-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: rohlik-group
tags:
- Company
- E-grocery
- Technology
- Retail
- Europe
website: https://www.rohlik.group
---
