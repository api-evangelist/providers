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
- group: auth
  href: https://artifacts.apis.io/rezo/security/rezo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rezo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.rezo.ai/
- group: company
  title: ''
  type: About
  url: https://www.rezo.ai/about-us
- group: company
  title: ''
  type: Blog
  url: https://www.rezo.ai/our-blogs
- group: operate
  title: ''
  type: Support
  url: https://www.rezo.ai/contact-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.rezo.ai/terms-and-condition
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.rezo.ai/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://my.rezo.ai/
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.rezo.ai/trust-and-compliance
- group: auth
  title: ''
  type: Compliance
  url: https://www.rezo.ai/trust-and-compliance
- group: auth
  title: ''
  type: VulnerabilityDisclosure
  url: https://www.rezo.ai/vulnerability-disclosure-program
- group: auth
  title: ''
  type: Security
  url: https://www.rezo.ai/vulnerability-disclosure-program
- group: auth
  href: https://artifacts.apis.io/rezo/security/rezo-trust-center.yml
  title: Trust Center detail
  type: TrustCenter
  url: security/rezo-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/rezo/security/rezo-vulnerability-disclosure.yml
  title: Vulnerability disclosure detail
  type: VulnerabilityDisclosure
  url: security/rezo-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/rezo/llms/rezo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rezo-llms.txt
- group: commercial
  href: https://artifacts.apis.io/rezo/terms/rezo-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/rezo-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/rezo/privacy/rezo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/rezo-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/rezo/compliance/rezo-compliance.yml
  title: ''
  type: Attestations
  url: compliance/rezo-compliance.yml
- group: other
  href: https://artifacts.apis.io/rezo/eligibility/rezo-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/rezo-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/rezo/data-license/rezo-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/rezo-data-license.yml
created: '2026-07-17'
description: Rezo.ai is an enterprise customer-experience (CX) company building a unified, agentic-AI contact-center platform. Founded in 2018 in Noida, India by Dr. Rashi Gupta and Dr. Manish Gupta, Rezo automates and augments customer interactions across voice, chat, email, and social channels with AI voice agents, speech and sentiment analytics, real-time agent assist, and robotic process automation, supporting 30+ languages. Its Agentic AI Suite spans customer support, sales, and marketing use cases for enterprises across banking, telecom, e-commerce, and other verticals, with product surfaces including the "Central Data Hub" (my.rezo.ai) and the "Autonomous Conversation Matrix" (az-converse.rezo.ai). Rezo operates offices in India, the USA, and the UAE, and holds ISO 27701:2019 with GDPR compliance. Rezo does not currently publish a public API, developer portal, SDKs, or OpenAPI specification; this profile captures its public identity, trust/compliance posture, and vulnerability disclosure
  program.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/rezo.png
layout: provider
modified: '2026-07-21'
name: Rezo
nav: Providers
network: true
overview: 'Rezo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Customer Experience, Contact Center, Conversational AI, and AI Agents.


  Rezo''s developer surface includes engineering blog, support, and 18 more developer resources.'
random_paper: 8
score:
  band: emerging
  composite: 20.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.29
      facet: regulatory
      mean: 17.9
      score: 26.5
      weight: 0.15
    base: 19.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.95
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 9.5
  previous_composite: 20.9
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/rezo/rezo-2026-09-02T153745.png
security:
- kind: domain-security
  name: Rezo Domain Security
  slug: rezo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Rezo Vulnerability Disclosure
  slug: rezo-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Rezo Trust Center
  slug: rezo-trust-center
  summary_line: ISO 27701:2019, GDPR
slug: rezo
tags:
- Company
- Customer Experience
- Contact Center
- Conversational AI
- AI Agents
- Customer Service
- Speech Analytics
- Automation
website: https://www.rezo.ai/
---
