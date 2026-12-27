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
  url: https://www.portea.com
- group: company
  title: ''
  type: Blog
  url: https://www.portea.com/blogs/
- group: company
  title: ''
  type: About
  url: https://www.portea.com/about-us/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.portea.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.portea.com/terms-conditions/
- group: auth
  href: https://artifacts.apis.io/portea/security/portea-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/portea-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/portea/terms/portea-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/portea-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/portea/privacy/portea-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/portea-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/portea/data-license/portea-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/portea-data-license.yml
created: '2026-07-17'
description: Portea Medical is India's leading home healthcare provider, delivering clinical care to patients at home across 40+ cities. Services include physiotherapy, nursing care, doctor consultations, medical equipment rental, trained attendants, diagnostic and lab tests, counselling, and specialized programs for eldercare, mother and baby care, diabetes, critical care, and vaccination. Portea was surfaced as a portfolio company of Accel and added to the API Evangelist network. As a consumer home-healthcare operator it publishes no public developer API, OpenAPI, or developer portal at this time; this profile captures its identity and a live domain-security probe.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/portea.png
layout: provider
modified: '2026-07-20'
name: Portea
nav: Providers
network: true
overview: 'Portea is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Healthcare, Home Care, and Telehealth.


  Portea''s developer surface includes engineering blog and 8 more developer resources.'
random_paper: 11
score:
  band: minimal
  composite: 10.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 10.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.31
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 10.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/portea/portea-2026-09-02T151807.png
security:
- kind: domain-security
  name: Portea Domain Security
  slug: portea-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: portea
tags:
- Company
- Consumer
- Healthcare
- Home Care
- Telehealth
- Diagnostics
- India
website: https://www.portea.com
---
