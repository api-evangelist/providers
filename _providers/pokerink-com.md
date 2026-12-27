---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 3.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/pokerink-com/plans/pokerink-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pokerink-com-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/pokerink-com/changelog/pokerink-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/pokerink-com-changelog.yml
- group: auth
  href: https://artifacts.apis.io/pokerink-com/security/pokerink-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/pokerink-com-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/pokerink-com/llms/pokerink-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pokerink-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/pokerink-com/well-known/pokerink-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/pokerink-com-security.txt
- group: agent
  href: https://artifacts.apis.io/pokerink-com/well-known/pokerink-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pokerink-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/pokerink-com/hosts/pokerink-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pokerink-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pokerink.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pokerink.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://pokerink.com/pricing
- group: start
  title: ''
  type: Login
  url: https://pokerink.com/login
- group: docs
  title: ''
  type: APIReference
  url: https://pokerink.com/developers
- group: auth
  href: https://artifacts.apis.io/pokerink-com/security/pokerink-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/pokerink-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/pokerink-com/security/pokerink-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pokerink-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pokerink.com/
created: '2026-11-21'
description: PokerInk provides a live poker journal app with AI coaching, allowing players to log every No-Limit Hold’em hand via tap, voice, or photo. The AI analyzes play, detects leaks with 16 automated rules, offers on-demand coaching, and shows live pot odds. Available free on iPhone, Android, and web, it aims to help grinders improve their game through detailed hand tracking and analytics.
image: https://pokerink.com/og-image.png
layout: provider
modified: '2026-11-21'
name: PokerInk
nav: Providers
network: true
overview: 'PokerInk is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Poker, Artificial Intelligence, Mobile App, and Gaming.


  PokerInk''s developer surface includes changelog, pricing, API reference, and 12 more developer resources.'
plans:
- name: PokerInk Plans Pricing
  plan_count: 2
  slug: pokerink-com-plans-pricing
random_paper: 31
score:
  band: emerging
  composite: 22.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.78
      facet: regulatory
      mean: 15.1
      score: 20.3
      weight: 0.15
    base: 21.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.52
  coverage:
    artifact_dirs: 9
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 66.1
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: PokerInk Domain Security
  slug: pokerink-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: PokerInk Vulnerability Disclosure
  slug: pokerink-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: pokerink-com
tags:
- Company
- Poker
- Artificial Intelligence
- Mobile App
- Gaming
website: https://pokerink.com/
---
