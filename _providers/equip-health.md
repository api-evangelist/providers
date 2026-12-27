---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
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
  url: https://equip.health/
- group: company
  title: ''
  type: About
  url: https://equip.health/company
- group: company
  title: ''
  type: Blog
  url: https://equip.health/articles
- group: operate
  title: ''
  type: Support
  url: https://equip.health/faqs
- group: start
  title: ''
  type: Login
  url: https://my.equip.health/login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://equip.health/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://equip.health/terms-of-use
- group: company
  title: ''
  type: Press
  url: https://equip.health/press
- group: auth
  href: https://artifacts.apis.io/equip-health/security/equip-health-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/equip-health-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://equip.health/security
- group: auth
  href: https://artifacts.apis.io/equip-health/security/equip-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/equip-health-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/equip-health/llms/equip-health-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/equip-health-llms.txt
- group: commercial
  href: https://artifacts.apis.io/equip-health/terms/equip-health-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/equip-health-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/equip-health/privacy/equip-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/equip-health-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/equip-health/compliance/equip-health-compliance.yml
  title: ''
  type: Attestations
  url: compliance/equip-health-compliance.yml
- group: other
  href: https://artifacts.apis.io/equip-health/eligibility/equip-health-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/equip-health-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/equip-health/ai-preferences/equip-health-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/equip-health-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/equip-health/data-license/equip-health-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/equip-health-data-license.yml
created: '2026-07-17'
description: 'Equip Health is a virtual, evidence-based eating disorder treatment provider founded in 2019 by Kristina Saffran and Erin Parks. Equip delivers 100% remote, insurance-covered care for all eating disorder diagnoses — anorexia, bulimia, binge eating disorder (BED), ARFID, atypical anorexia, and OSFED — using Family-Based Treatment (FBT) and other evidence-based approaches. Every patient is matched with a five-person care team: a therapist, medical provider, dietitian, family mentor, and peer mentor. Equip serves patients across the United States with no waitlist, publishes an extensive library of clinical and recovery articles, partners with providers and health plans, and operates a patient portal at my.equip.health. This profile catalogs Equip''s public web, legal, security, and content surfaces; Equip publishes no public developer API, SDK, or documentation program at this time.'
image: https://equip.health/logo.svg
layout: provider
modified: '2026-07-19'
name: Equip Health
nav: Providers
network: true
overview: 'Equip Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Digital Health, Telehealth, and Mental Health.


  Equip Health''s developer surface includes engineering blog, support, and 16 more developer resources.'
random_paper: 23
score:
  band: emerging
  composite: 19.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 12.1
      score: 12.4
      weight: 0.15
    base: 19.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.08
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 19.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/equip-health/equip-health-2026-07-25T213556.png
security:
- kind: domain-security
  name: Equip Health Domain Security
  slug: equip-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Equip Health Trust Center
  slug: equip-health-trust-center
  summary_line: SOC 2 Type I, HIPAA
slug: equip-health
tags:
- Company
- Healthcare
- Digital Health
- Telehealth
- Mental Health
- Eating Disorder Treatment
- Virtual Care
- Health Insurance
website: https://equip.health/
---
