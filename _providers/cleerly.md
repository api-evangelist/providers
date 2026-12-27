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
  url: https://cleerly.com/
- group: company
  title: ''
  type: Blog
  url: https://cleerly.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cleerly.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cleerly.com/terms-conditions
- group: operate
  title: ''
  type: Support
  url: https://cleerly.com/contact
- group: start
  title: ''
  type: Login
  url: https://labs.cleerlyhealth.com/login
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.cleerlyhealth.com/
- group: auth
  title: ''
  type: Compliance
  url: https://trust.cleerlyhealth.com/
- group: auth
  href: https://artifacts.apis.io/cleerly/security/cleerly-trust-center.yml
  title: Trust Center (Cleerly)
  type: TrustCenter
  url: security/cleerly-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/cleerly/security/cleerly-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cleerly-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/cleerly/terms/cleerly-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cleerly-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cleerly/privacy/cleerly-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cleerly-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cleerly/compliance/cleerly-compliance.yml
  title: ''
  type: Attestations
  url: compliance/cleerly-compliance.yml
- group: other
  href: https://artifacts.apis.io/cleerly/eligibility/cleerly-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cleerly-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cleerly/ai-preferences/cleerly-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cleerly-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/cleerly/data-license/cleerly-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cleerly-data-license.yml
created: '2026-07-17'
description: Cleerly is a digital healthcare company building an AI-powered platform for the diagnosis and management of coronary artery disease (heart disease). Its software analyzes coronary CT angiography (CCTA) imaging to automatically quantify and characterize atherosclerotic plaque, measure stenosis severity, and stage disease, giving physicians a precise, personalized picture of a patient's heart-disease risk. The goal is to move heart-disease care from symptom-based testing toward direct measurement of plaque, reducing unnecessary invasive procedures while improving diagnostic accuracy. Cleerly operates as an enterprise clinical SaaS delivered to health systems, cardiologists, and imaging centers rather than a public developer API program; it publishes a marketing and clinical-evidence site plus a clinician-facing application (Cleerly Labs) and a public trust center. Cleerly is backed by Battery Ventures and Insight Partners.
image: https://cleerly.com/hubfs/cleerly-ico-gradient.png
layout: provider
modified: '2026-07-18'
name: Cleerly
nav: Providers
network: true
overview: 'Cleerly is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Health, Cardiology, and Heart Disease.


  Cleerly''s developer surface includes engineering blog, support, and 14 more developer resources.'
random_paper: 32
score:
  band: emerging
  composite: 17.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.19
      facet: regulatory
      mean: 12.1
      score: 10.8
      weight: 0.15
    base: 18.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.95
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
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 17.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 10.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cleerly/cleerly-2026-07-25T205554.png
security:
- kind: domain-security
  name: Cleerly Domain Security
  slug: cleerly-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Cleerly Trust Center
  slug: cleerly-trust-center
  summary_line: SOC 2, HITRUST
slug: cleerly
tags:
- Company
- Healthcare
- Health
- Cardiology
- Heart Disease
- Medical Imaging
- Artificial Intelligence
- Diagnostics
- Clinical Software
- Digital Health
website: https://cleerly.com/
---
