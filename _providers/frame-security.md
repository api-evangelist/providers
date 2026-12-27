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
  type: Blog
  url: https://framesecurity.com/newsroom
- group: company
  title: ''
  type: Website
  url: https://framesecurity.com
- group: commercial
  title: ''
  type: Pricing
  url: https://framesecurity.com/pricing
- group: start
  title: ''
  type: Login
  url: https://admin.framesecurity.com/auth/sign-in
- group: operate
  title: ''
  type: Support
  url: https://framesecurity.com/contact-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://framesecurity.com/legal#terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://framesecurity.com/legal#privacy-policy
- group: auth
  href: https://artifacts.apis.io/frame-security/security/frame-security-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/frame-security-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.framesecurity.com/
- group: auth
  href: https://artifacts.apis.io/frame-security/security/frame-security-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/frame-security-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/frame-security/terms/frame-security-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/frame-security-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/frame-security/privacy/frame-security-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/frame-security-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/frame-security/eligibility/frame-security-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/frame-security-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/frame-security/data-license/frame-security-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/frame-security-data-license.yml
created: '2026-07-17'
description: Frame Security is an AI-powered human risk management and security awareness platform that defends organizations against human-targeted attacks such as phishing, deepfakes, and social engineering. Frame generates personalized security awareness training in 70+ languages, hyper-realistic email, voice, and video phishing and deepfake simulations built from an organization's own context, employee risk scoring with targeted interventions, automated phishing triage of reported suspicious emails, and cross-platform reporting and integrations. The company is backed by Index Ventures and raised a $50M round in 2026.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/frame-security.png
layout: provider
modified: '2026-10-06'
name: Frame Security
nav: Providers
network: true
overview: 'Frame Security is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Security Awareness, Human Risk Management, and Phishing Simulation.


  Frame Security''s developer surface includes engineering blog, pricing, support, and 11 more developer resources.'
random_paper: 16
score:
  band: emerging
  composite: 18.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.46
      facet: regulatory
      mean: 17.9
      score: 14.8
      weight: 0.15
    base: 18.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.1
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 18.1
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 14.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/frame-security/frame-security-2026-07-25T215108.png
security:
- kind: domain-security
  name: Frame Security Domain Security
  slug: frame-security-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Frame Security Trust Center
  slug: frame-security-trust-center
  summary_line: SOC 2 Type 2, ISO/IEC 27001, ISO/IEC 27701:2019, CSA STAR, GDPR
slug: frame-security
tags:
- Company
- Security
- Security Awareness
- Human Risk Management
- Phishing Simulation
- Deepfake Detection
- Cybersecurity Training
- Compliance
website: https://framesecurity.com
---
