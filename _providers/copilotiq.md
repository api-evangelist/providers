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
  href: https://artifacts.apis.io/copilotiq/security/copilotiq-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/copilotiq-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://copilotiq.com/
- group: operate
  title: ''
  type: Support
  url: https://copilotiq.com/contact-us/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://copilotiq.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://copilotiq.com/terms-of-use/
- group: commercial
  href: https://artifacts.apis.io/copilotiq/terms/copilotiq-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/copilotiq-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/copilotiq/privacy/copilotiq-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/copilotiq-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/copilotiq/eligibility/copilotiq-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/copilotiq-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/copilotiq/ai-preferences/copilotiq-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/copilotiq-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/copilotiq/data-license/copilotiq-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/copilotiq-data-license.yml
created: '2026-07-17'
description: CopilotIQ is a Nashville, Tennessee remote patient monitoring and telehealth company, founded in 2021, that delivers AI-driven chronic-condition management to seniors and Medicare members living with type 2 diabetes and hypertension. Through connected in-home devices, predictive analytics, and clinical automation it captures daily biometric readings and pairs them with weekly nurse coaching to catch anomalies early, reduce hospitalizations, and lower costs for health plans and providers. In October 2024 CopilotIQ merged with in-home care company Biofourmis. It was surfaced as a portfolio company of Bessemer Venture Partners and the SoftBank Vision Fund. CopilotIQ operates as a clinical care service and does not publish a public developer API or documentation surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/copilotiq.png
layout: provider
modified: '2026-07-18'
name: CopilotIQ
nav: Providers
network: true
overview: 'CopilotIQ is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Remote Patient Monitoring, Telehealth, and Chronic Disease Management.


  CopilotIQ''s developer surface includes support and 9 more developer resources.'
random_paper: 20
score:
  band: minimal
  composite: 6.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 12.1
      score: 2.7
      weight: 0.15
    base: 7.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.39
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 6.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 2.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/copilotiq/copilotiq-2026-07-25T210411.png
security:
- kind: domain-security
  name: CopilotIQ Domain Security
  slug: copilotiq-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: copilotiq
tags:
- Company
- Healthcare
- Remote Patient Monitoring
- Telehealth
- Chronic Disease Management
- Digital Health
- Medicare
website: https://copilotiq.com/
---
