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
- description: Provides real‑estate related data and calculators as described in the public guides.
  name: Viacelere API
  slug: viacelere-api
artifact_total: 2
common:
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.viacelere.com/aviso-legal/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.viacelere.com/politica-de-privacidad/
- group: company
  title: ''
  type: Newsroom
  url: https://www.viacelere.com/en/news/
- group: docs
  title: ''
  type: Documentation
  url: https://www.viacelere.com/en/guides/
- group: company
  title: ''
  type: Website
  url: https://www.viacelere.com
- group: other
  href: https://artifacts.apis.io/viacelere/hosts/viacelere-hosts.yml
  title: ''
  type: Hosts
  url: hosts/viacelere-hosts.yml
- group: company
  title: ''
  type: Blog
  url: https://www.viacelere.com/blog/
- group: auth
  href: https://artifacts.apis.io/viacelere/security/viacelere-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/viacelere-domain-security.yml
coverage:
  checked: '2026-12-15'
  detail: OpenAPI spec at https://api.viacelere.com/openapi.json and similar paths returned no data.
  evidence:
  - status: null
    url: https://api.viacelere.com/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-14'
description: Viacelere is a Spanish real‑estate development company specializing in new‑build residential and commercial projects. It offers a portfolio of properties, including apartments, garages, and investment opportunities, and provides tools such as mortgage and energy‑efficiency calculators. The company maintains a customer‑service portal for inquiries and showcases its projects through a multilingual website.
layout: provider
modified: '2026-12-14'
name: Viacelere
nav: Providers
network: true
overview: 'Viacelere is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Real Estate, Development, Spain, Residential, and Commercial.


  Viacelere''s developer surface includes documentation, engineering blog, and 6 more developer resources.'
random_paper: 24
score:
  band: minimal
  composite: 10.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.74
      facet: regulatory
      mean: 15.1
      score: 10.2
      weight: 0.15
    base: 11.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.53
  coverage:
    artifact_dirs: 8
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - spain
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
  previous_composite: 10.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Viacelere Domain Security
  slug: viacelere-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: viacelere
tags:
- Real Estate
- Development
- Spain
- Residential
- Commercial
website: https://www.viacelere.com
---
