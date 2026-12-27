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
- group: company
  title: ''
  type: Website
  url: https://bumame.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bumame.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bumame.com/terms-condition
- group: company
  title: ''
  type: Blog
  url: https://bumame.com/news
- group: operate
  title: ''
  type: Support
  url: https://bumame.com/reach-us
- group: auth
  href: https://artifacts.apis.io/bumame/security/bumame-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bumame-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/bumame/terms/bumame-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bumame-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bumame/privacy/bumame-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bumame-privacy-policy.yml
created: '2026-07-17'
description: Bumame is an Indonesian healthcare provider ("Elevating Indonesian Healthcare") delivering global-standard health screening and preventive-care services to Indonesian families. It operates a network of clinics and offers medical check-up packages, laboratory testing, vaccination and boosters, maternal and child health services, early cancer screening and genetic DNA testing, vitamin infusions, home care, doctor consultations, and corporate health programs, with online appointment booking. Backed by 500 Global. Surfaced as a portfolio-company lead in the API Evangelist network; no public developer API surface has been found to date.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bumame.png
layout: provider
modified: '2026-07-18'
name: Bumame
nav: Providers
network: true
overview: 'Bumame is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Health Screening, Laboratory, and Diagnostics.


  Bumame''s developer surface includes engineering blog, support, and 6 more developer resources.'
random_paper: 31
score:
  band: minimal
  composite: 10.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 11.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.68
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - indonesia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 10.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bumame/bumame-2026-07-25T204103.png
security:
- kind: domain-security
  name: Bumame Domain Security
  slug: bumame-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bumame
tags:
- Company
- Healthcare
- Health Screening
- Laboratory
- Diagnostics
- Preventive Care
- Telehealth
- Indonesia
website: https://bumame.com
---
