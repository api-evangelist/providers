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
- group: auth
  href: https://artifacts.apis.io/ixlayer/security/ixlayer-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/ixlayer-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/ixlayer/security/ixlayer-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ixlayer-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ixlayer.com
- group: other
  title: ''
  type: Platform
  url: https://ixlayer.com/platform/
- group: company
  title: ''
  type: Blog
  url: https://ixlayer.com/resources
- group: auth
  title: ''
  type: Compliance
  url: https://trust.ixlayer.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ixlayer.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ixlayer.com/terms-of-service/
- group: commercial
  href: https://artifacts.apis.io/ixlayer/terms/ixlayer-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ixlayer-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ixlayer/compliance/ixlayer-compliance.yml
  title: ''
  type: Attestations
  url: compliance/ixlayer-compliance.yml
- group: other
  href: https://artifacts.apis.io/ixlayer/eligibility/ixlayer-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ixlayer-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/ixlayer/ai-preferences/ixlayer-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/ixlayer-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/ixlayer/data-license/ixlayer-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ixlayer-data-license.yml
created: '2026-07-17'
description: Ixlayer is a direct-to-patient healthcare technology company that helps biopharmaceutical companies transform the patient experience through an integrated, AI-enabled platform. Its unified platform spans virtual patient onboarding and intake, telehealth for primary and specialty care, at-home and in-center lab testing with mobile phlebotomy, prescription fulfillment (retail, specialty, and home delivery), benefits verification and claims, connected care with provider directories and scheduling, and the ixAI patient concierge for AI-powered support and care coordination. Ixlayer says it has powered more than 1,100 nationwide programs and enabled over 4 million patient care journeys, and states its services are SOC 2 Type 2, HIPAA, and GDPR compliant. The company is backed by General Catalyst.
image: https://ixlayer.com/wp-content/uploads/2024/11/favicon-1-300x300.png
layout: provider
modified: '2026-07-19'
name: Ixlayer
nav: Providers
network: true
overview: 'Ixlayer is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Digital Health, Biopharma, and Telehealth.


  Ixlayer''s developer surface includes engineering blog and 12 more developer resources.'
random_paper: 6
score:
  band: emerging
  composite: 14.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.06
      facet: regulatory
      mean: 12.1
      score: 12.5
      weight: 0.15
    base: 14.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.28
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 14.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 12.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ixlayer/ixlayer-2026-07-25T223024.png
security:
- kind: domain-security
  name: Ixlayer Domain Security
  slug: ixlayer-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Ixlayer Trust Center
  slug: ixlayer-trust-center
  summary_line: SOC 2, HIPAA, GDPR
slug: ixlayer
tags:
- Company
- Healthcare
- Digital Health
- Biopharma
- Telehealth
- Lab Testing
- Diagnostics
- Direct-to-Patient
- Prescription Fulfillment
- Artificial Intelligence
website: https://ixlayer.com
---
