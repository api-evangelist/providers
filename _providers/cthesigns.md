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
  href: https://artifacts.apis.io/cthesigns/security/cthesigns-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cthesigns-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.cthesigns.com/
- group: company
  title: ''
  type: Blog
  url: https://www.cthesigns.com/media-centre/news
- group: operate
  title: ''
  type: Support
  url: https://www.cthesigns.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cthesigns.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cthesigns.com/privacy
- group: start
  title: ''
  type: Login
  url: https://app.cthesigns.co.uk/app
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/c-the-signs
- group: commercial
  href: https://artifacts.apis.io/cthesigns/terms/cthesigns-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cthesigns-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cthesigns/privacy/cthesigns-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cthesigns-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cthesigns/eligibility/cthesigns-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cthesigns-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cthesigns/ai-preferences/cthesigns-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cthesigns-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/cthesigns/data-license/cthesigns-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cthesigns-data-license.yml
created: '2026-07-17'
description: C the Signs is a London-based healthcare technology company, founded in 2016 by Dr Bea Bakshi and Dr Miles Payling, that uses artificial intelligence to help clinicians detect and refer patients at risk of cancer at the earliest, most treatable stage. Registered as an MHRA Class I medical device, its clinical decision support platform analyzes more than 1,000 validated, evidence-based data points across signs, symptoms and risk factors to recommend the right investigations or urgent referrals in under 60 seconds. The platform is used widely across the UK's NHS and health systems, has helped identify over 70,000 patients with cancer across 100+ cancer types at reported 99% sensitivity, and is backed by an $8M Series A investment from Khosla Ventures. It has no public developer API; this profile tracks the company as an API Evangelist network lead.
image: https://cdn.prod.website-files.com/6835b4acc23dc9ae3af0bfbe/685e805ce4decbac2b595d9c_fav_large.png
layout: provider
modified: '2026-07-18'
name: C the Signs
nav: Providers
network: true
overview: 'C the Signs is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Artificial Intelligence, Cancer Detection, and Clinical Decision Support.


  C the Signs'' developer surface includes engineering blog, support, and 11 more developer resources.'
random_paper: 8
score:
  band: emerging
  composite: 14.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.46
      facet: regulatory
      mean: 12.1
      score: 9.0
      weight: 0.15
    base: 14.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.28
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 14.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cthesigns/cthesigns-2026-07-25T210845.png
security:
- kind: domain-security
  name: C the Signs Domain Security
  slug: cthesigns-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cthesigns
tags:
- Company
- Healthcare
- Artificial Intelligence
- Cancer Detection
- Clinical Decision Support
- Medical Devices
- Digital Health
- NHS
website: https://www.cthesigns.com/
---
