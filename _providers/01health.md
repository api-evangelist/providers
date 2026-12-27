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
  href: https://artifacts.apis.io/01health/security/01health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/01health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://01health.ai/
- group: company
  title: ''
  type: About
  url: https://01health.ai/us/about
- group: start
  title: ''
  type: Login
  url: https://app.32co.com/signin
- group: commercial
  title: ''
  type: TermsOfService
  url: https://01health.ai/us/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://01health.ai/us/privacy
- group: commercial
  href: https://artifacts.apis.io/01health/terms/01health-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/01health-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/01health/privacy/01health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/01health-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/01health/eligibility/01health-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/01health-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/01health/ai-preferences/01health-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/01health-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/01health/data-license/01health-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/01health-data-license.yml
created: '2026-07-17'
description: 01Health is a UK-based health technology company building clinical infrastructure that lets specialist healthcare be delivered safely inside community and dental clinics rather than only in hospitals. Founded in 2022 by Dr Sonia Szamocki, its platform centralizes patient acquisition, clinical protocols, remote specialist oversight, treatment workflows, procurement, and financial management into a single system, currently spanning orthodontics (32Co) and sleep medicine (Aerox). 01Health is backed by Balderton Capital, Gresham House Ventures, Eka Ventures, and Wavemaker360. No public developer API, OpenAPI, or developer portal has been published to date; this profile captures the company identity and the security posture of its public web surface.
image: https://01health.ai/og-meta-01Health.png
layout: provider
modified: '2026-07-17'
name: 01health
nav: Providers
network: true
overview: 01health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Healthcare, Dental, and Clinical.
random_paper: 7
score:
  band: emerging
  composite: 12.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 13.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.83
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 12.8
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
screenshot: https://apis.io/screenshots/01health/01health-2026-07-25T181027.png
security:
- kind: domain-security
  name: 01health Domain Security
  slug: 01health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: 01health
tags:
- Company
- Health
- Healthcare
- Dental
- Clinical
- Digital Health
- Specialist Care
- Sleep Medicine
- Orthodontics
website: https://01health.ai/
---
