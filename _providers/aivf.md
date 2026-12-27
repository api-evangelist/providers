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
  url: https://www.aivf.co/
- group: company
  title: ''
  type: Blog
  url: https://aivf.co/news/
- group: operate
  title: ''
  type: Support
  url: https://aivf.co/contact/
- group: start
  title: ''
  type: SignUp
  url: https://aivf.co/request-a-demo/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aivf.co/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aivf.co/terms-of-use/
- group: auth
  title: ''
  type: Security
  url: https://aivf.co/security/
- group: auth
  title: ''
  type: Compliance
  url: https://aivf.co/compliance/
- group: auth
  title: ''
  type: TrustCenter
  url: https://aivf.co/trust-center/
- group: auth
  href: https://artifacts.apis.io/aivf/security/aivf-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aivf-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/aivf/llms/aivf-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aivf-llms.txt
- group: commercial
  href: https://artifacts.apis.io/aivf/terms/aivf-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/aivf-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/aivf/privacy/aivf-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aivf-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/aivf/compliance/aivf-compliance.yml
  title: ''
  type: Attestations
  url: compliance/aivf-compliance.yml
- group: other
  href: https://artifacts.apis.io/aivf/eligibility/aivf-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/aivf-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/aivf/ai-preferences/aivf-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/aivf-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/aivf/data-license/aivf-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/aivf-data-license.yml
created: '2026-07-17'
description: AIVF develops AI-powered software for in vitro fertilization (IVF) clinics, embryology laboratories, and patients. Its EMA platform applies computer vision and machine learning to embryo evaluation (AIVF Day-3 and Day-5), genetics, outcomes analytics, and clinic-patient communication to improve embryo selection and IVF success rates, alongside ART Compass by AIVF for fertility-lab benchmarking. AIVF holds a CE mark and names ISO 27001, ISO 27799, ISO 13485, HIPAA, and GDPR compliance; in the US an AI component is an investigational device. AIVF was surfaced as an Insight Partners portfolio company and added to the API Evangelist network. It publishes no public developer API — this profile captures the company's identity, security, and compliance surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/aivf.png
layout: provider
modified: '2026-07-17'
name: AiVF
nav: Providers
network: true
overview: 'AiVF is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Fertility, IVF, and Artificial Intelligence.


  AiVF''s developer surface includes engineering blog, support, signup flow, and 14 more developer resources.'
random_paper: 22
score:
  band: minimal
  composite: 8.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.05
      facet: regulatory
      mean: 12.1
      score: 5.1
      weight: 0.15
    base: 9.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.31
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 8.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 5.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aivf/aivf-2026-07-25T195457.png
security:
- kind: domain-security
  name: AiVF Domain Security
  slug: aivf-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: AiVF Trust Center
  slug: aivf-trust-center
  summary_line: CE Mark, ISO 27001, ISO 27799, ISO 13485, HIPAA, GDPR
slug: aivf
tags:
- Company
- Healthcare
- Fertility
- IVF
- Artificial Intelligence
- Medical Devices
- Embryology
- Reproductive Health
website: https://www.aivf.co/
---
