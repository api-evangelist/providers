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
- group: other
  title: DraftKings
  type: ParentCompany
  url: https://apis.io/providers/draftkings/
- group: company
  title: ''
  type: Website
  url: https://jackpocket.com
- group: company
  title: ''
  type: Blog
  url: https://blog.jackpocket.com/
- group: operate
  title: ''
  type: Support
  url: https://support.jackpocket.com/hc/en-us
- group: operate
  title: ''
  type: HelpCenter
  url: https://jackpocket.com/faq
- group: commercial
  title: ''
  type: TermsOfService
  url: https://jackpocket.com/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://jackpocket.com/privacy
- group: auth
  href: https://artifacts.apis.io/jackpocket/security/jackpocket-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jackpocket-domain-security.yml
created: '2026-07-17'
description: Jackpocket is a third-party lottery courier and mobile app that lets users in supported US states order official state lottery tickets — Powerball, Mega Millions, and regional draw games — from their phone, with the physical tickets stored securely on their behalf and winnings paid out through the app. Founded in 2013 in New York City by Peter Sullivan, the company was acquired by DraftKings in 2024. Jackpocket is a consumer-facing gaming/lottery brand; it does not currently publish a public developer API, developer portal, SDKs, or webhook surface. This API Evangelist profile tracks the company as a network entity with its public web properties and domain-security posture.
image: https://7j66bvtd.media.zestyio.com/og-default.png
layout: provider
modified: '2026-07-19'
name: Jackpocket
nav: Providers
network: true
overview: 'Jackpocket is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Gaming, Lottery, Mobile App, and Consumer.


  Jackpocket''s developer surface includes engineering blog, support, and 6 more developer resources.'
random_paper: 15
score:
  band: minimal
  composite: 8.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 9.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.34
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 8.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Jackpocket Domain Security
  slug: jackpocket-domain-security
  summary_line: TLSv1.3 · DMARC
slug: jackpocket
tags:
- Company
- Gaming
- Lottery
- Mobile App
- Consumer
- Fintech
website: https://jackpocket.com
---
