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
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://www.mindoktor.se/
- group: auth
  href: https://artifacts.apis.io/min-doktor/security/min-doktor-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/min-doktor-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/min-doktor/security/min-doktor-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/min-doktor-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://skandia.mindoktor.se/responsible-disclosure-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mindoktor
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mindoktor.se/integritetspolicy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.mindoktor.se/anvandarvillkor/
- group: commercial
  href: https://artifacts.apis.io/min-doktor/terms/min-doktor-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/min-doktor-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/min-doktor/privacy/min-doktor-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/min-doktor-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/min-doktor/eligibility/min-doktor-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/min-doktor-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/min-doktor/data-license/min-doktor-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/min-doktor-data-license.yml
created: '2026-07-17'
description: Min Doktor is a Swedish digital healthcare provider (operated by MD International AB) offering online primary care through its mobile app and web service. Founded in 2013 as one of Sweden's first digital-first care providers, it connects patients with doctors, psychologists and nurses for consultations, prescriptions, referrals and vaccinations, and also runs white-label care services for partners such as Skandia. It was surfaced as a portfolio company of EQT Ventures. Min Doktor operates as a consumer/patient-facing service and does not publish a public developer API or documentation surface; this profile captures its verifiable public security, identity and compliance footprint.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/min-doktor.png
layout: provider
modified: '2026-07-20'
name: Min Doktor
nav: Providers
network: true
overview: Min Doktor is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health Tech, Telehealth, Digital Health, and Primary Care.
random_paper: 28
score:
  band: emerging
  composite: 13.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.83
      facet: regulatory
      mean: 12.1
      score: 17.6
      weight: 0.15
    base: 12.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.46
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - sweden
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  previous_composite: 13.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 17.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/min-doktor/min-doktor-2026-08-07T172920.png
security:
- kind: domain-security
  name: Min Doktor Domain Security
  slug: min-doktor-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Min Doktor Vulnerability Disclosure
  slug: min-doktor-vulnerability-disclosure
  summary_line: Hackerone · contact published
slug: min-doktor
tags:
- Company
- Health Tech
- Telehealth
- Digital Health
- Primary Care
- Healthcare
- Sweden
website: https://www.mindoktor.se/
---
