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
  href: https://artifacts.apis.io/prax-health/security/prax-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/prax-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.praxhealth.com/
- group: company
  title: ''
  type: About
  url: https://www.praxhealth.com/about
- group: start
  title: ''
  type: SignUp
  url: https://www.praxhealth.com/signup/clinician-type
- group: start
  title: ''
  type: Login
  url: https://app.praxhealth.com/login
- group: start
  title: ''
  type: GettingStarted
  url: https://www.praxhealth.com/guides
- group: operate
  title: ''
  type: Support
  url: https://www.praxhealth.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.praxhealth.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.praxhealth.com/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/prax-health/terms/prax-health-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/prax-health-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/prax-health/privacy/prax-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/prax-health-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/prax-health/eligibility/prax-health-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/prax-health-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/prax-health/ai-preferences/prax-health-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/prax-health-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/prax-health/data-license/prax-health-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/prax-health-data-license.yml
created: '2026-07-17'
description: Prax Health is a healthcare platform that helps nurse practitioners launch and grow their own independent practices. It provides an all-in-one back office that handles business formation, regulatory and clinical compliance, medical billing, insurance credentialing, an integrated EHR, and ongoing practice consulting. The company's stated mission is to put healthcare back in the hands of providers by removing the administrative and operational burden that keeps clinicians from practicing independently. Prax Health is a venture-backed company (Canaan Partners) and operates a consumer/clinician web application rather than a public developer platform; as of this profile it exposes no public API, SDKs, or developer documentation.
image: https://www.praxhealth.com/favicon.ico
layout: provider
modified: '2026-07-20'
name: Prax Health
nav: Providers
network: true
overview: 'Prax Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Health Tech, Nurse Practitioners, and Independent Practice.


  Prax Health''s developer surface includes signup flow, getting-started guide, support, and 11 more developer resources.'
random_paper: 38
score:
  band: emerging
  composite: 16.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 16.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.96
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 16.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 16.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/prax-health/prax-health-2026-09-02T151900.png
security:
- kind: domain-security
  name: Prax Health Domain Security
  slug: prax-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: prax-health
tags:
- Company
- Healthcare
- Health Tech
- Nurse Practitioners
- Independent Practice
- Practice Management
- Electronic Health Records
- Medical Billing
- Insurance Credentialing
- Compliance
website: https://www.praxhealth.com/
---
