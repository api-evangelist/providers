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
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://yana.ai
- group: agent
  href: https://artifacts.apis.io/yana/llms/yana-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/yana-llms.txt
- group: auth
  href: https://artifacts.apis.io/yana/security/yana-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/yana-domain-security.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://yana.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://yana.ai/privacy
- group: operate
  title: ''
  type: Support
  url: https://yana.ai/contact
- group: commercial
  href: https://artifacts.apis.io/yana/terms/yana-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/yana-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/yana/privacy/yana-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/yana-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/yana/eligibility/yana-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/yana-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/yana/ai-preferences/yana-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/yana-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/yana/data-license/yana-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/yana-data-license.yml
created: '2026-07-17'
description: Yana is an AI-powered emotional companion app (published by Yana App, S.A.P.I. de C.V., a 500 Global portfolio company) that gives millions of Spanish and English speakers a private space to talk through their feelings, reflect, and build daily emotional wellbeing. The product ships as consumer iOS and Android apps rather than a public API, and the company is currently rebuilding toward a new version of the companion.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/yana.png
layout: provider
modified: '2026-07-21'
name: Yana
nav: Providers
network: true
overview: 'Yana is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Mental Health, Emotional Wellness, AI Companion, and Chatbots.


  Yana''s developer surface includes support and 10 more developer resources.'
random_paper: 25
score:
  band: emerging
  composite: 12.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.78
      facet: regulatory
      mean: 12.1
      score: 6.9
      weight: 0.15
    base: 12.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.08
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 12.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/yana/yana-2026-09-02T171218.png
security:
- kind: domain-security
  name: Yana Domain Security
  slug: yana-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: yana
tags:
- Company
- Mental Health
- Emotional Wellness
- AI Companion
- Chatbots
- Mobile App
- Consumer
website: https://yana.ai
---
