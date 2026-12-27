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
api_count: 1
apis:
- description: Lumus does not expose a public machine‑readable API. The company provides AR optics hardware and related services.
  name: Lumus API
  slug: lumus-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/lumus/hosts/lumus-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lumus-hosts.yml
- group: other
  href: https://artifacts.apis.io/lumus/vendors/lumus-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lumus-vendors.yml
- group: build
  href: https://artifacts.apis.io/lumus/packages/lumus-packages.yml
  title: ''
  type: SDKs
  url: packages/lumus-packages.yml
- group: build
  href: https://artifacts.apis.io/lumus/packages/lumus-packages.yml
  title: ''
  type: Packages
  url: packages/lumus-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lumus.com/terms-privacy
- group: company
  title: ''
  type: Newsroom
  url: https://lumus.com/news
- group: company
  title: ''
  type: Blog
  url: https://lumus.com/blog
- group: auth
  href: https://artifacts.apis.io/lumus/security/lumus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lumus-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lumus.com/
coverage:
  checked: '2026-12-15'
  detail: Lumus provides AR optics hardware and does not offer a public API surface.
  evidence:
  - status: 200
    url: https://lumus.com/
  reason: tenant-only
  state: none
created: '2026-12-15'
description: Lumus is an Israeli technology company specializing in advanced augmented reality (AR) display optics based on geometric waveguide technology. Founded in 2000, Lumus creates near‑eye displays for wearable glasses used in medical, military, and consumer markets, partnering with firms such as Thales, Lenovo, and Meta. Their products include the Z‑Lens, Maximus, Vision, and TD‑2020 optical engines, delivering high brightness, wide field‑of‑view, and low power consumption for real‑world AR applications.
image: https://cdn.prod.website-files.com/6970d705213263e706c1572a/6a4f6849fd0fac81a1b5f4f1_Lumus%20Open%20Graph%201200%20x%20630px.jpg
layout: provider
modified: '2026-12-15'
name: Lumus
nav: Providers
network: true
overview: 'Lumus is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Augmented Reality, Optics, Wearable Tech, and Israeli Tech.


  Lumus'' developer surface includes engineering blog and 8 more developer resources.'
random_paper: 6
score:
  band: minimal
  composite: 7.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.29
      facet: regulatory
      mean: 15.1
      score: 6.5
      weight: 0.15
    base: 8.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.27
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 50.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - israel
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 7.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Lumus Domain Security
  slug: lumus-domain-security
  summary_line: TLSv1.3 · HSTS
slug: lumus
tags:
- Augmented Reality
- Optics
- Wearable Tech
- Israeli Tech
website: https://lumus.com/
---
