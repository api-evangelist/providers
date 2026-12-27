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
  href: https://artifacts.apis.io/reken/security/reken-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/reken-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://reken.ai
- group: start
  title: ''
  type: SignUp
  url: https://reken.ai/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://reken.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://reken.ai/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/reken-ai
- group: commercial
  href: https://artifacts.apis.io/reken/terms/reken-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/reken-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/reken/privacy/reken-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/reken-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/reken/eligibility/reken-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/reken-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/reken/ai-preferences/reken-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/reken-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/reken/data-license/reken-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/reken-data-license.yml
created: '2026-07-17'
description: 'Reken is an AI security company building a trust layer for the Internet to combat generative-AI-enabled fraud, phishing, scams, deepfakes, and automated social engineering. Co-founded by Shuman Ghosemajumder (who founded Google''s Trust & Safety group) and Rich Griffiths, both formerly of Shape Security, Reken centers on the on-device Reken Private Core: the Reken Model Zero detection ensemble, the Reken Trust Sensor for verifying human activity, and an embedded Reken API that lets applications connect to the core while keeping data on-device with local AI models and zero AI token cost. Protected applications form the Reken Network, a self-assembling zero-trust mesh. The company is pre-launch, offering an Early Access Program; it does not yet publish a public developer API, SDKs, or documentation.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/reken.png
layout: provider
modified: '2026-07-21'
name: Reken
nav: Providers
network: true
overview: 'Reken is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Security, Cybersecurity, and Fraud Prevention.


  Reken''s developer surface includes signup flow and 10 more developer resources.'
random_paper: 13
score:
  band: emerging
  composite: 12.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 17.9
      score: 8.7
      weight: 0.15
    base: 13.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.96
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
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 12.0
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/reken/reken-2026-10-11T192124.png
security:
- kind: domain-security
  name: Reken Domain Security
  slug: reken-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: reken
tags:
- Company
- Artificial Intelligence
- Security
- Cybersecurity
- Fraud Prevention
- Anti-Phishing
- Deepfakes
- Trust and Safety
- On-Device AI
website: https://reken.ai
---
