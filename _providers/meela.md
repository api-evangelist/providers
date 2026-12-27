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
  type: Website
  url: https://www.meela.ai/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.meela.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://rides.meela.ai/auth/sign-in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.meela.ai/consumer-terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.meela.ai/privacy-policy
- group: operate
  title: ''
  type: Support
  url: mailto:support@meela.ai
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.meela.ai/frequently-asked-questions
- group: company
  title: ''
  type: Blog
  url: https://www.meela.ai/news
- group: auth
  href: https://artifacts.apis.io/meela/security/meela-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/meela-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/meela/terms/meela-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/meela-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/meela/privacy/meela-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/meela-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/meela/eligibility/meela-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/meela-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/meela/ai-preferences/meela-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/meela-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/meela/data-license/meela-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/meela-data-license.yml
created: '2026-07-17'
description: Meela is an AI voice companion and voice-based ride service built for older adults, backed by Bain Capital Ventures. Members connect through scheduled phone calls with no app, device, or subscription required — Meela calls on a chosen schedule, remembers names, preferences, and past conversations, and shares select privacy-conscious insights with caregivers. A "Meela for Business" offering brings the same companionship to senior living facilities with care-team dashboards, mood/engagement alerts, and EHR documentation, and the company advertises HIPAA and SOC 2 compliance. Meela publishes only a consumer marketing site and a member sign-in portal; it exposes no public developer API, documentation, or SDK surface at this time.
image: https://cdn.prod.website-files.com/67f527c77d33c021a9560e39/6806c1a795d0fe2ba6b30d2a_seo.png
layout: provider
modified: '2026-07-20'
name: Meela
nav: Providers
network: true
overview: 'Meela is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Ai Apps, Artificial Intelligence, Voice AI, and AI Companion.


  Meela''s developer surface includes pricing, signup flow, support, engineering blog, and 10 more developer resources.'
random_paper: 36
score:
  band: emerging
  composite: 13.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.46
      facet: regulatory
      mean: 12.1
      score: 9.0
      weight: 0.15
    base: 14.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.62
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 13.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/meela/meela-2026-08-07T172416.png
security:
- kind: domain-security
  name: Meela Domain Security
  slug: meela-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: meela
tags:
- Company
- Ai Apps
- Artificial Intelligence
- Voice AI
- AI Companion
- Senior Care
- Elder Care
- Health
- Wellness
- Transportation
website: https://www.meela.ai/
---
