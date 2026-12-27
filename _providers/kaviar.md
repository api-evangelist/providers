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
    agentic_commerce: platform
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/kaviar/llms/kaviar-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kaviar-llms.txt
- group: agent
  href: https://artifacts.apis.io/kaviar/well-known/kaviar-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kaviar-well-known.yml
- group: other
  href: https://artifacts.apis.io/kaviar/hosts/kaviar-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kaviar-hosts.yml
- group: other
  href: https://artifacts.apis.io/kaviar/vendors/kaviar-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kaviar-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sturia.com/pages/mentions-legales
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sturia.com/pages/politique-de-confidentialite
- group: company
  title: ''
  type: Newsroom
  url: https://www.sturia.com/blogs/news
- group: auth
  href: https://artifacts.apis.io/kaviar/security/kaviar-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kaviar-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.sturia.com
coverage:
  checked: '2026-12-05'
  detail: No machine-readable API specification was found; the API reference URL returned 404.
  evidence:
  - status: 404
    url: https://www.sturia.com/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-04'
description: Kaviar is a French caviar producer and retailer offering premium caviar products sourced from Aquitaine. The company operates an online store, provides detailed guides on caviar selection, recipes, and sustainability practices, and engages customers through a blog and social media channels. It aims to deliver high-quality, sustainably sourced caviar to gourmet enthusiasts worldwide.
image: http://www.sturia.com/cdn/shop/files/Sans_titre-1_copie.jpg?v=1722352851
layout: provider
modified: '2026-12-04'
name: Kaviar
nav: Providers
network: true
overview: Kaviar is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Food, Caviar, Gourmet, and Retail.
random_paper: 38
score:
  band: minimal
  composite: 8.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 9.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.29
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kaviar/kaviar-2026-12-08T222519.png
security:
- kind: domain-security
  name: Kaviar Domain Security
  slug: kaviar-domain-security
  summary_line: TLSv1.3 · HSTS
slug: kaviar
tags:
- Company
- Food
- Caviar
- Gourmet
- Retail
- France
website: https://www.sturia.com
---
