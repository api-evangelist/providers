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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://www.entropik.io/
- group: other
  title: ''
  type: Product
  url: https://getdecode.io/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.entropik.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://getdecode.io/user/signup
- group: start
  title: ''
  type: Login
  url: https://getdecode.io/user/login
- group: operate
  title: ''
  type: Support
  url: https://help.getdecode.io/
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.getdecode.io/
- group: company
  title: ''
  type: Blog
  url: https://www.entropik.io/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.entropik.io/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.entropik.io/privacy-policy/en
- group: auth
  title: ''
  type: TrustCenter
  url: https://trustcenter.entropik.io/
- group: auth
  title: ''
  type: Compliance
  url: https://trustcenter.entropik.io/
- group: auth
  title: ''
  type: Security
  url: https://trustcenter.entropik.io/
- group: auth
  href: https://artifacts.apis.io/entropik/security/entropik-trust-center.yml
  title: Trust Center artifact
  type: TrustCenter
  url: security/entropik-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/entropik/security/entropik-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/entropik-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/entropik/security/entropik-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/entropik-domain-security.yml
- group: design
  href: https://artifacts.apis.io/entropik/conformance/entropik-conformance.yml
  title: ''
  type: Conformance
  url: conformance/entropik-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/entropik/terms/entropik-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/entropik-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/entropik/privacy/entropik-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/entropik-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/entropik/compliance/entropik-compliance.yml
  title: ''
  type: Attestations
  url: compliance/entropik-compliance.yml
- group: other
  href: https://artifacts.apis.io/entropik/eligibility/entropik-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/entropik-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/entropik/ai-preferences/entropik-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/entropik-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/entropik/data-license/entropik-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/entropik-data-license.yml
created: '2026-07-17'
description: Entropik is a human-insights company whose Decode platform uses Emotion AI — facial coding, eye and gaze tracking, and voice-tonality analysis — to help enterprises understand consumer and user behavior at scale. Decode combines an AI Moderator for automated, human-like qualitative interviews, consumer and shopper insights, webcam-based UX and user research, AI creative attention and emotion prediction, and a centralized Insights Hub research repository with a research copilot. Entropik reports serving 150+ enterprise clients across CPG, technology and software, healthcare and pharma, financial services, and retail and e-commerce. The company is backed by Bessemer Venture Partners. Entropik does not currently publish a public developer API, OpenAPI, or developer portal; this profile captures the company's identity, product surface, trust and compliance posture, and domain security.
image: https://framerusercontent.com/images/foz3UmJZmfE255gwXm29hPNpkUU.png
layout: provider
modified: '2026-07-19'
name: Entropik
nav: Providers
network: true
overview: 'Entropik is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Emotion AI, Consumer Insights, and User Research.


  Entropik''s developer surface includes pricing, signup flow, support, engineering blog, and 19 more developer resources.'
random_paper: 36
score:
  band: emerging
  composite: 22.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.52
      facet: regulatory
      mean: 17.9
      score: 28.0
      weight: 0.15
    base: 20.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.41
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 9.5
  previous_composite: 22.4
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 28.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/entropik/entropik-2026-07-25T213442.png
security:
- kind: domain-security
  name: Entropik Domain Security
  slug: entropik-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Entropik Vulnerability Disclosure
  slug: entropik-vulnerability-disclosure
  summary_line: disclosure policy published
- kind: trust-center
  name: Entropik Trust Center
  slug: entropik-trust-center
  summary_line: SOC 2 Type II, ISO 27001, GDPR, CCPA
slug: entropik
tags:
- Company
- Artificial Intelligence
- Emotion AI
- Consumer Insights
- User Research
- Market Research
- Insights Platform
- Eye Tracking
- Software-as-a-Service
website: https://www.entropik.io/
---
