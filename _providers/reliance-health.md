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
- group: auth
  href: https://artifacts.apis.io/reliance-health/security/reliance-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/reliance-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.getreliancehealth.com/
- group: company
  title: ''
  type: Blog
  url: https://www.getreliancehealth.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://www.getreliancehealth.com/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.getreliancehealth.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.getreliancehealth.com/privacy/
- group: commercial
  href: https://artifacts.apis.io/reliance-health/terms/reliance-health-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/reliance-health-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/reliance-health/privacy/reliance-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/reliance-health-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/reliance-health/eligibility/reliance-health-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/reliance-health-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/reliance-health/ai-preferences/reliance-health-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/reliance-health-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/reliance-health/data-license/reliance-health-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/reliance-health-data-license.yml
created: '2026-07-17'
description: Reliance Health (formerly RelianceHMO) is a healthtech company making quality healthcare accessible and affordable across emerging markets, with operations centered in Nigeria and expanding across Africa and the Middle East. It offers employer-sponsored and individual health plans covering preventative, emergency, and chronic care, telemedicine and doctor consultations through its mobile app, and a network of 3,800+ healthcare partners (hospitals, clinics, pharmacies, and diagnostic centers). Reliance Health combines insurance, its own clinics, and technology to deliver an end-to-end care experience for businesses and their employees. As of this enrichment pass the company publishes no public developer API, developer portal, SDKs, or OpenAPI surface; the reliancehmo.com application backend (api.reliancehmo.com) is an internal web-app origin, not a documented public API.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/reliance-health.png
layout: provider
modified: '2026-07-21'
name: Reliance Health
nav: Providers
network: true
overview: 'Reliance Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Health Insurance, HMO, and Telehealth.


  Reliance Health''s developer surface includes engineering blog, support, and 9 more developer resources.'
random_paper: 30
score:
  band: emerging
  composite: 11.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.34
      facet: regulatory
      mean: 16.6
      score: 7.7
      weight: 0.15
    base: 12.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.27
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - nigeria
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
  previous_composite: 11.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 7.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/reliance-health/reliance-health-2026-09-02T153314.png
security:
- kind: domain-security
  name: Reliance Health Domain Security
  slug: reliance-health-domain-security
  summary_line: TLSv1.3 · DMARC
slug: reliance-health
tags:
- Company
- Healthcare
- Health Insurance
- HMO
- Telehealth
- Employee Benefits
- Insurtech
- Africa
- Nigeria
website: https://www.getreliancehealth.com/
---
