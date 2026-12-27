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
- description: Developer reference for Okestro services
  name: Okestro API
  slug: okestro-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/okestro/hosts/okestro-hosts.yml
  title: ''
  type: Hosts
  url: hosts/okestro-hosts.yml
- group: other
  href: https://artifacts.apis.io/okestro/vendors/okestro-vendors.yml
  title: ''
  type: Vendors
  url: vendors/okestro-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.okestro.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://www.okestro.com/newsroom/
- group: company
  title: ''
  type: Blog
  url: https://www.okestro.com/blog
- group: docs
  title: ''
  type: APIReference
  url: https://www.okestro.com/reference/
- group: auth
  href: https://artifacts.apis.io/okestro/security/okestro-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/okestro-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.okestro.com
coverage:
  checked: '2026-12-17'
  detail: Reference pages are HTML rendered by JavaScript with no machine‑readable spec discovered.
  evidence:
  - status: 200
    url: https://www.okestro.com/reference/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-17'
description: Okestro is a cloud‑native solutions provider based in Seoul, South Korea. The company offers a portfolio of services including cloud orchestration, AI‑driven analytics, and DevSecOps tooling. Its mission is to enable businesses to accelerate digital transformation by providing integrated platforms for infrastructure management, data processing, and security compliance. Okestro serves enterprises across various industries, emphasizing open‑source collaboration and innovative technology development.
image: https://www.okestro.com/wp-content/themes/okestro/assets/images/common/og.jpg
layout: provider
modified: '2026-12-17'
name: Okestro
nav: Providers
network: true
overview: 'Okestro is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cloud, Artificial Intelligence, DevSecOps, and Open Source.


  Okestro''s developer surface includes engineering blog, API reference, and 6 more developer resources.'
random_paper: 15
score:
  band: minimal
  composite: 7.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.56
      facet: regulatory
      mean: 15.1
      score: 4.7
      weight: 0.15
    base: 9.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.89
  coverage:
    artifact_dirs: 5
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 58.9
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - south-korea
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Okestro Domain Security
  slug: okestro-domain-security
  summary_line: TLSv1.3 · DMARC
slug: okestro
tags:
- Company
- Cloud
- Artificial Intelligence
- DevSecOps
- Open Source
website: https://www.okestro.com
---
