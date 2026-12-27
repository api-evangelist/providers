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
  url: https://chatous.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.chatous.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.chatous.com/terms
- group: auth
  href: https://artifacts.apis.io/chatous/security/chatous-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chatous-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/chatous/terms/chatous-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/chatous-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/chatous/privacy/chatous-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/chatous-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/chatous/eligibility/chatous-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/chatous-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/chatous/ai-preferences/chatous-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/chatous-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/chatous/data-license/chatous-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/chatous-data-license.yml
created: '2026-07-17'
description: Chatous is a consumer messaging application for random, anonymous chat with real people from around the world over text and video. It connects strangers by shared interests using topic hashtags, letting users make friends and start conversations across iOS and Android. Chatous is a mobile-first social product backed by Slow Ventures; it publishes a consumer website, privacy policy, and terms of service but does not expose a public developer API, SDK, or documented API program at this time.
image: https://chatous.com/img/chatous_image.jpg
layout: provider
modified: '2026-07-18'
name: chatous
nav: Providers
network: true
overview: chatous is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Messaging, Chat, Social, and Consumer.
random_paper: 39
score:
  band: minimal
  composite: 10.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 11.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.21
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 10.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/chatous/chatous-2026-07-25T205118.png
security:
- kind: domain-security
  name: chatous Domain Security
  slug: chatous-domain-security
  summary_line: TLSv1.3 · DMARC
slug: chatous
tags:
- Company
- Messaging
- Chat
- Social
- Consumer
- Video Chat
- Mobile
website: https://chatous.com
---
