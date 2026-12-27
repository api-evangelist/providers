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
  url: https://www.kelahealth.com/news
- group: auth
  href: https://artifacts.apis.io/kelahealth/security/kelahealth-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kelahealth-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kelahealth.com/
- group: other
  title: ''
  type: Product
  url: https://kelahealth.com/product-1
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kelahealth.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kelahealth.com/terms-of-use
- group: auth
  title: ''
  type: Compliance
  url: https://kelahealth.com/privacy-policy
- group: design
  href: https://artifacts.apis.io/kelahealth/conformance/kelahealth-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kelahealth-conformance.yml
- group: agent
  href: https://artifacts.apis.io/kelahealth/llms/kelahealth-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kelahealth-llms.txt
- group: commercial
  href: https://artifacts.apis.io/kelahealth/terms/kelahealth-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/kelahealth-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/kelahealth/privacy/kelahealth-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/kelahealth-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/kelahealth/eligibility/kelahealth-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/kelahealth-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/kelahealth/data-license/kelahealth-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/kelahealth-data-license.yml
created: '2026-07-17'
description: kelaHealth is a healthcare AI company that improves surgical outcomes through its Surgical Intelligence Service, an AI-enabled API delivering patient-specific predictive insights at critical decision points across the perioperative process. Models trained on millions of surgical procedures predict individual patient risk across nine major complication categories, identify modifiable factors, and recommend stratified interventions tailored to hospital standards. The service integrates into existing medtech and healthcare software applications using EHR, robotic, and social-determinants-of-health data to help providers improve growth, efficiency, quality, and safety. kelaHealth is HIPAA compliant and backed by Techstars. It does not publish a public developer portal, OpenAPI specification, or SDKs; its API is delivered through partner integrations.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/kelahealth.png
layout: provider
modified: '2026-10-06'
name: kelaHealth
nav: Providers
network: true
overview: 'kelaHealth is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Surgery, Artificial Intelligence, and Predictive Analytics.


  kelaHealth''s developer surface includes engineering blog and 12 more developer resources.'
random_paper: 3
score:
  band: emerging
  composite: 15.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.21
      facet: regulatory
      mean: 12.1
      score: 13.5
      weight: 0.15
    base: 15.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.63
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 15.6
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 13.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kelahealth/kelahealth-2026-07-25T223601.png
security:
- kind: domain-security
  name: kelaHealth Domain Security
  slug: kelahealth-domain-security
  summary_line: TLSv1.3 · HSTS
slug: kelahealth
tags:
- Company
- Healthcare
- Surgery
- Artificial Intelligence
- Predictive Analytics
- Perioperative
- Machine Learning
- Medical Technology
- Patient Risk
- HIPAA
website: https://kelahealth.com/
---
