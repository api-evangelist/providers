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
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://www.alifehealth.com
- group: company
  title: ''
  type: Blog
  url: https://www.alifehealth.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://www.alifehealth.com/contact/
- group: start
  title: ''
  type: SignUp
  url: https://www.alifehealth.com/request-a-demo/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.alifehealth.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.alifehealth.com/privacy/
- group: auth
  title: ''
  type: Security
  url: https://www.alifehealth.com/security/
- group: auth
  href: https://artifacts.apis.io/alife/security/alife-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/alife-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.alifehealth.com/security/
- group: auth
  title: ''
  type: Compliance
  url: https://www.alifehealth.com/security/
- group: auth
  href: https://artifacts.apis.io/alife/security/alife-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/alife-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/alife/llms/alife-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/alife-llms.txt
- group: commercial
  href: https://artifacts.apis.io/alife/terms/alife-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/alife-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/alife/privacy/alife-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/alife-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/alife/compliance/alife-compliance.yml
  title: ''
  type: Attestations
  url: compliance/alife-compliance.yml
- group: other
  href: https://artifacts.apis.io/alife/eligibility/alife-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/alife-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/alife/ai-preferences/alife-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/alife-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/alife/data-license/alife-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/alife-data-license.yml
created: '2026-07-17'
description: Alife Health is an AI-powered fertility technology company building clinical decision-support tools for IVF clinics and fertility patients. Its Alife Assist platform integrates directly with clinic EMR systems and layers machine-learning models across the IVF cycle - Embryo Predict for AI-assisted embryo assessment and transfer decisions, Schedule Predict for optimizing egg-retrieval scheduling, and Success Predictor for patient success-likelihood modeling - alongside a patient-facing Alife App. Backed by Union Square Ventures. Alife does not currently publish a public API, developer portal, or SDK; this profile captures its public web, security, and compliance surface.
image: https://www.alifehealth.com/AlifeLogo.png
layout: provider
modified: '2026-07-17'
name: Alife
nav: Providers
network: true
overview: 'Alife is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Healthcare, Fertility, and IVF.


  Alife''s developer surface includes engineering blog, support, signup flow, and 15 more developer resources.'
random_paper: 33
score:
  band: emerging
  composite: 21.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.96
      facet: regulatory
      mean: 12.1
      score: 18.5
      weight: 0.15
    base: 20.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.06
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
    discoverability: 55.4
    operational_transparency: 9.5
  previous_composite: 21.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 18.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/alife/alife-2026-07-25T195619.png
security:
- kind: domain-security
  name: Alife Domain Security
  slug: alife-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Alife Vulnerability Disclosure
  slug: alife-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Alife Trust Center
  slug: alife-trust-center
  summary_line: SOC 2
slug: alife
tags:
- Company
- Health
- Healthcare
- Fertility
- IVF
- Reproductive Health
- Artificial Intelligence
- Machine Learning
- Clinical Decision Support
- Digital Health
website: https://www.alifehealth.com
---
