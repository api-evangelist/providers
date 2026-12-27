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
  href: https://artifacts.apis.io/okadoc/hosts/okadoc-hosts.yml
  title: ''
  type: Hosts
  url: hosts/okadoc-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.okadoc.com/en-ae/press
- group: company
  title: ''
  type: Blog
  url: https://www.okadoc.com/en-ae/blog
- group: auth
  href: https://artifacts.apis.io/okadoc/security/okadoc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/okadoc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.okadoc.com/en-ae
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.okadoc.com/en-ae
  reason: no-developer-program
  state: none
created: '2026-12-17'
description: Okadoc is a digital health platform that enables patients to book appointments with doctors online across the Middle East. The service offers a searchable directory of healthcare providers, video consultations, and appointment management tools, aiming to simplify access to medical care. Through its web and mobile applications, Okadoc connects patients with thousands of doctors, clinics, and hospitals, providing a seamless booking experience and supporting telemedicine services.
layout: provider
modified: '2026-12-17'
name: Okadoc
nav: Providers
network: true
overview: 'Okadoc is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Health, Appointments, Telehealth, Middle East, and Digital Health.


  Okadoc''s developer surface includes engineering blog and 4 more developer resources.'
random_paper: 25
score:
  band: minimal
  composite: 3.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.31
      facet: regulatory
      mean: 12.1
      score: 3.4
      weight: 0.15
    base: 5.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.8
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 46.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 3.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 3.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Okadoc Domain Security
  slug: okadoc-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: okadoc
tags:
- Health
- Appointments
- Telehealth
- Middle East
- Digital Health
website: https://www.okadoc.com/en-ae
---
