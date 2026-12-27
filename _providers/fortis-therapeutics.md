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
  href: https://artifacts.apis.io/fortis-therapeutics/hosts/fortis-therapeutics-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fortis-therapeutics-hosts.yml
- group: other
  href: https://artifacts.apis.io/fortis-therapeutics/vendors/fortis-therapeutics-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fortis-therapeutics-vendors.yml
- group: auth
  href: https://artifacts.apis.io/fortis-therapeutics/security/fortis-therapeutics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fortis-therapeutics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fortistx.com/
- group: docs
  title: ''
  type: Documentation
  url: https://fortistx.com/about-fortis-therapeutics/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fortistx.com/privacy-policy/
- group: company
  title: ''
  type: Blog
  url: https://fortistx.com/news/
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://fortistx.com/
  - status: 200
    url: https://www.nasdaqprivatemarket.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-01'
description: Fortis Therapeutics is a biotechnology company focused on developing novel, first‑in‑class therapeutics targeting the CD46 protein. Their proprietary approach aims to deliver precision therapies for cancer patients, emphasizing safety and efficacy. Based in La Jolla, California, Fortis combines advanced science with cutting‑edge technology to transform treatment outcomes.
layout: provider
modified: '2026-12-01'
name: Fortis Therapeutics
nav: Providers
network: true
overview: 'Fortis Therapeutics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Therapeutics, CD46, and Cancer.


  Fortis Therapeutics'' developer surface includes documentation, engineering blog, and 5 more developer resources.'
random_paper: 5
score:
  band: minimal
  composite: 6.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.71
      facet: regulatory
      mean: 15.1
      score: 3.7
      weight: 0.15
    base: 8.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.77
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 11.6
    discoverability: 44.6
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fortis-therapeutics/fortis-therapeutics-2026-12-08T210524.png
security:
- kind: domain-security
  name: Fortis Therapeutics Domain Security
  slug: fortis-therapeutics-domain-security
  summary_line: TLSv1.3
slug: fortis-therapeutics
tags:
- Company
- Biotechnology
- Therapeutics
- CD46
- Cancer
- Precision Medicine
website: https://fortistx.com/
---
