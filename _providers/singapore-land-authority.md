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
  href: https://artifacts.apis.io/singapore-land-authority/hosts/singapore-land-authority-hosts.yml
  title: ''
  type: Hosts
  url: hosts/singapore-land-authority-hosts.yml
- group: other
  href: https://artifacts.apis.io/singapore-land-authority/vendors/singapore-land-authority-vendors.yml
  title: ''
  type: Vendors
  url: vendors/singapore-land-authority-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sla.gov.sg/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sla.gov.sg/privacy-statement/
- group: company
  title: ''
  type: Newsroom
  url: https://www.sla.gov.sg/news/
- group: auth
  href: https://artifacts.apis.io/singapore-land-authority/security/singapore-land-authority-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/singapore-land-authority-domain-security.yml
- group: company
  title: ''
  type: Website
  url: http://www.sla.gov.sg
- group: commercial
  href: https://artifacts.apis.io/singapore-land-authority/terms/singapore-land-authority-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/singapore-land-authority-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/singapore-land-authority/privacy/singapore-land-authority-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/singapore-land-authority-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/singapore-land-authority/data-license/singapore-land-authority-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/singapore-land-authority-data-license.yml
created: '2026-10-26'
description: The Singapore Land Authority (SLA) is a Singapore government agency that manages about 11,000 hectares of state land and 2,600 properties, provides geospatial technology and data services, and acts as the national land registration and survey authority. It delivers land‑resource optimisation, geospatial ecosystem development and regulatory frameworks for owners, developers, businesses and the public.
image: https://isomer-user-content.by.gov.sg/73/8611e39c-ecfa-4529-9299-0fa073f6af32/Lvl02-Oblique-Forward-063-16940_ss1.jpg
layout: provider
modified: '2026-10-26'
name: Singapore Land Authority
nav: Providers
network: true
overview: Singapore Land Authority is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Geospatial Data, Regulatory, and State Assets.
random_paper: 34
score:
  band: minimal
  composite: 9.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 15.1
      score: 11.9
      weight: 0.15
    base: 9.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.17
  coverage:
    artifact_dirs: 9
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 41.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Singapore Land Authority Domain Security
  slug: singapore-land-authority-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: singapore-land-authority
tags:
- Geospatial Data
- Regulatory
- State Assets
website: http://www.sla.gov.sg
---
