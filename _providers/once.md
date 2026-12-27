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
  type: Blog
  url: https://www.getonce.com/blog
- group: auth
  href: https://artifacts.apis.io/once/security/once-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/once-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getonce.com/
- group: company
  title: ''
  type: Blog
  url: https://dating-expert.medium.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.getonce.com/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.getonce.com/policy/
- group: commercial
  href: https://artifacts.apis.io/once/terms/once-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/once-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/once/privacy/once-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/once-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/once/eligibility/once-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/once-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/once/ai-preferences/once-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/once-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/once/data-license/once-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/once-data-license.yml
created: '2026-07-17'
description: Once (getonce.com) is a consumer chat and connection platform positioned as an alternative to traditional dating apps, offering a pressure-free space for people seeking meaningful connections, improved social skills, and guidance in their personal lives. The mobile app surfaces a small number of daily matches based on shared interests and vibes, lets users join communities of like-minded people, and runs a rewards system called Sparks that members earn and spend on gifts and chat features. Once is a Consumer-sector portfolio company of the venture firm Partech. It ships as a consumer mobile application and does not currently expose a public developer API, developer portal, or API documentation.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/once.png
layout: provider
modified: '2026-10-06'
name: Once
nav: Providers
network: true
overview: 'Once is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Dating, Social, and Chat.


  Once''s developer surface includes engineering blog and 10 more developer resources.'
random_paper: 21
score:
  band: minimal
  composite: 6.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 8.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.49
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 6.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/once/once-2026-10-11T111846.png
security:
- kind: domain-security
  name: Once Domain Security
  slug: once-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: once
tags:
- Company
- Consumer
- Dating
- Social
- Chat
- Mobile
- Community
website: https://getonce.com/
---
