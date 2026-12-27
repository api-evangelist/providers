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
  href: https://artifacts.apis.io/planet42/hosts/planet42-hosts.yml
  title: ''
  type: Hosts
  url: hosts/planet42-hosts.yml
- group: other
  href: https://artifacts.apis.io/planet42/vendors/planet42-vendors.yml
  title: ''
  type: Vendors
  url: vendors/planet42-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://planet42.com/terms-conditions-planet42.pdf
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://planet42.com/privacy-policy-3-march-2026.pdf
- group: auth
  href: https://artifacts.apis.io/planet42/security/planet42-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/planet42-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://planet42.com
coverage:
  checked: '2026-12-18'
  detail: No public API documentation or machine‑readable contract was found on the provider’s hosts.
  evidence:
  - status: '000'
    url: https://api.planet42.com/openapi.json
  reason: tenant-only
  state: none
created: '2026-12-17'
description: Planet42 offers a rent‑to‑own car subscription service, making vehicle ownership accessible through transparent, affordable monthly payments. Based in South Africa, the company provides a flexible alternative to traditional car financing, allowing customers to drive a new vehicle while building equity over time. Their platform combines financing, insurance, and maintenance into a single subscription, aiming to democratise vehicle ownership for private clients.
image: https://planet42.com/car-subscription-sa.jpg
layout: provider
modified: '2026-12-17'
name: Planet42
nav: Providers
network: true
overview: Planet42 is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Vehicles, Subscription, Finance, and South Africa.
random_paper: 26
score:
  band: minimal
  composite: 7.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 8.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.56
  coverage:
    artifact_dirs: 7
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
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - south-africa
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Planet42 Domain Security
  slug: planet42-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: planet42
tags:
- Company
- Vehicles
- Subscription
- Finance
- South Africa
website: https://planet42.com
---
