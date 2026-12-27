---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/cignara/security/cignara-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cignara-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cignara.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cignara.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cignara.com/terms-of-use
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.cignara.com
- group: start
  title: ''
  type: SignUp
  url: https://calendly.com/steve-cignara/30min
- group: commercial
  href: https://artifacts.apis.io/cignara/terms/cignara-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cignara-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cignara/privacy/cignara-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cignara-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cignara/compliance/cignara-compliance.yml
  title: ''
  type: Attestations
  url: compliance/cignara-compliance.yml
- group: other
  href: https://artifacts.apis.io/cignara/eligibility/cignara-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cignara-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cignara/ai-preferences/cignara-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cignara-ai-preferences.yml
created: '2026-07-17'
description: Cignara is an enterprise AI platform that replaces traditional customer support (FAQ bots and IVR menus) with governed voice and chat AI agents that serve, sell, and grow. Its agents handle inbound and outbound phone and chat conversations end to end across 32+ languages, pulling customer context, applying business policy, executing transactions (checkout, scheduling, refunds, retention), and offering a real-time human copilot for support teams. The platform emphasizes in-region data sovereignty and hallucination-free, policy-bound actions grounded in each enterprise's own knowledge base. Founded 2026 (Y Combinator, Spring 2026) in San Francisco; legal entity ShopAdvisor Inc.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cignara.png
layout: provider
modified: '2026-07-18'
name: Cignara
nav: Providers
network: true
overview: 'Cignara is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Conversational AI, Customer Service, and Voice Agents.


  Cignara''s developer surface includes signup flow and 10 more developer resources.'
random_paper: 5
score:
  band: emerging
  composite: 12.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.18
      facet: regulatory
      mean: 17.9
      score: 10.0
      weight: 0.15
    base: 13.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.58
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 12.6
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cignara/cignara-2026-07-25T205344.png
security:
- kind: domain-security
  name: Cignara Domain Security
  slug: cignara-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cignara
tags:
- Company
- Artificial Intelligence
- Conversational AI
- Customer Service
- Voice Agents
- Chat Agents
- Contact Center
- Enterprise AI
- AI Agents
website: https://cignara.com
---
