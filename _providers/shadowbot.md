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
api_count: 1
apis:
- description: ShadowBot provides a browser gaming platform with HTML5 games accessible via web. Documentation is at https://shadowbot.tech/about
  name: ShadowBot API
  slug: shadowbot-api
artifact_total: 2
common:
- group: operate
  href: https://artifacts.apis.io/shadowbot/changelog/shadowbot-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/shadowbot-changelog.yml
- group: agent
  href: https://artifacts.apis.io/shadowbot/llms/shadowbot-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/shadowbot-llms.txt
- group: other
  href: https://artifacts.apis.io/shadowbot/hosts/shadowbot-hosts.yml
  title: ''
  type: Hosts
  url: hosts/shadowbot-hosts.yml
- group: start
  title: ''
  type: Login
  url: https://shadowbot.tech/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://shadowbot.tech/developers
- group: auth
  href: https://artifacts.apis.io/shadowbot/security/shadowbot-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shadowbot-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://shadowbot.tech/
- group: company
  title: ''
  type: Blog
  url: https://shadowbot.tech/blog
- group: docs
  title: ''
  type: Documentation
  url: https://shadowbot.tech/about
- group: start
  title: ''
  type: GettingStarted
  url: https://shadowbot.tech/faq
- group: operate
  title: ''
  type: Support
  url: https://shadowbot.tech/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://shadowbot.tech/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://shadowbot.tech/privacy
- group: commercial
  href: https://artifacts.apis.io/shadowbot/terms/shadowbot-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/shadowbot-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/shadowbot/privacy/shadowbot-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/shadowbot-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/shadowbot/eligibility/shadowbot-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/shadowbot-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/shadowbot/ai-preferences/shadowbot-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/shadowbot-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/shadowbot/data-license/shadowbot-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/shadowbot-data-license.yml
coverage:
  checked: '2026-10-22'
  detail: Documentation pages are rendered via JavaScript, preventing machine-readable spec discovery.
  evidence:
  - status: 200
    url: https://shadowbot.tech/about
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-22'
description: ShadowBot is a free browser gaming platform offering thousands of HTML5 games that can be played instantly without downloads or installations. It provides a wide catalog ranging from arcade classics to puzzles, racing, and strategy games, supporting daily challenges, tournaments, and community features like clans and leaderboards. The service aims to make gaming accessible to everyone across devices, with a focus on easy access and a vibrant collection for casual and dedicated players alike.
image: https://shadowbot.tech/opengraph-image?5d0623eb3eac3e38
layout: provider
modified: '2026-10-22'
name: ShadowBot
nav: Providers
network: true
overview: 'ShadowBot is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Gaming, HTML5, Free, and Browser.


  ShadowBot''s developer surface includes changelog, engineering blog, documentation, getting-started guide, support, and 13 more developer resources.'
random_paper: 11
score:
  band: minimal
  composite: 10.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 12.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.23
  coverage:
    artifact_dirs: 19
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.2
  provenance:
    conformance: unknown
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/shadowbot/shadowbot-2026-11-03T143109.png
security:
- kind: domain-security
  name: ShadowBot Domain Security
  slug: shadowbot-domain-security
  summary_line: TLSv1.3 · DMARC
slug: shadowbot
tags:
- Gaming
- HTML5
- Free
- Browser
website: https://shadowbot.tech/
---
