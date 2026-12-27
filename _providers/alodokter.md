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
  type: Blog
  url: https://www.alodokter.com/blog
- group: company
  title: ''
  type: Website
  url: https://www.alodokter.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.alodokter.com/syarat-dan-ketentuan
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.alodokter.com/privasi
- group: operate
  title: Community (Tanya Dokter)
  type: Support
  url: https://www.alodokter.com/komunitas/diskusi/penyakit
- group: auth
  href: https://artifacts.apis.io/alodokter/security/alodokter-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/alodokter-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/alodokter/terms/alodokter-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/alodokter-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/alodokter/privacy/alodokter-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/alodokter-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/alodokter/eligibility/alodokter-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/alodokter-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/alodokter/ai-preferences/alodokter-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/alodokter-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/alodokter/data-license/alodokter-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/alodokter-data-license.yml
created: '2026-07-17'
description: Alodokter is Indonesia's leading digital health and telemedicine platform, founded in 2014 and operated by PT Alodokter Teknologi Solusi. It connects tens of millions of monthly active users with tens of thousands of licensed doctors through chat-based consultations (Tanya Dokter), online and in-person doctor appointment booking, a large library of medically reviewed health articles and a symptom and disease encyclopedia, health protection and insurance products, and a health commerce surface for medicines and health products. This API Evangelist profile was surfaced as a portfolio company of 500 Global and enriched from the provider's own public web surface; Alodokter does not publish a public developer API portal or OpenAPI at this time, so this profile focuses on company identity, legal and support surfaces, and domain security posture.
image: https://www.alodokter.com/assets/apple-touch-icon-fbe9a22f2fc74b52818c962ab91b40031f1e6dd2d614f376eb1efcc03c5bba0b.png
layout: provider
modified: '2026-10-06'
name: Alodokter
nav: Providers
network: true
overview: 'Alodokter is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Healthcare, Telehealth, and Digital Health.


  Alodokter''s developer surface includes engineering blog, support, and 9 more developer resources.'
random_paper: 5
score:
  band: emerging
  composite: 11.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.78
      facet: regulatory
      mean: 12.1
      score: 6.9
      weight: 0.15
    base: 12.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.82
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
    - indonesia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 11.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/alodokter/alodokter-2026-07-25T195742.png
security:
- kind: domain-security
  name: Alodokter Domain Security
  slug: alodokter-domain-security
  summary_line: TLSv1.3 · DMARC
slug: alodokter
tags:
- Company
- Health
- Healthcare
- Telehealth
- Digital Health
- Medical
- Doctors
- Insurance
- Indonesia
website: https://www.alodokter.com
---
