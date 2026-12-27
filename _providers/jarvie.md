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
  href: https://artifacts.apis.io/jarvie/security/jarvie-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jarvie-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://heyjarvie.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://heyjarvie.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://heyjarvie.com/privacy
- group: commercial
  href: https://artifacts.apis.io/jarvie/terms/jarvie-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/jarvie-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/jarvie/privacy/jarvie-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/jarvie-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/jarvie/eligibility/jarvie-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/jarvie-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/jarvie/ai-preferences/jarvie-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/jarvie-ai-preferences.yml
created: '2026-07-17'
description: Jarvie is a consumer AI assistant from All Day Technologies, Inc. that lives inside iMessage and SMS group chats. Marketed as "your group chat sidekick," it helps people who text together plan events, learn things, and have fun, and can draft emails and create calendar events on a user's behalf. It offers memory features to personalize responses across conversations. Jarvie is a mobile-messaging consumer product surfaced as a portfolio company of Lightspeed Venture Partners; as of this profile it does not publish a public API, developer portal, SDKs, or documentation surface.
image: https://heyjarvie.com/opengraph-image.jpg
layout: provider
modified: '2026-07-19'
name: Jarvie
nav: Providers
network: true
overview: Jarvie is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI Assistant, Messaging, I Message, and SMS.
random_paper: 1
score:
  band: minimal
  composite: 9.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.81
      facet: regulatory
      mean: 20.4
      score: 8.3
      weight: 0.15
    base: 10.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.97
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 9.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 8.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/jarvie/jarvie-2026-07-25T223059.png
security:
- kind: domain-security
  name: Jarvie Domain Security
  slug: jarvie-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: jarvie
tags:
- Company
- AI Assistant
- Messaging
- I Message
- SMS
- Group Chat
- Productivity
- Consumer
- Chatbots
website: https://heyjarvie.com
---
