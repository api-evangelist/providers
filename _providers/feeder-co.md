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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Feeder feed reader, documented at Getting Started page.
  name: Feeder API
  slug: feeder-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/feeder-co/plans/feeder-co-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/feeder-co-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/feeder-co/llms/feeder-co-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/feeder-co-llms.txt
- group: agent
  href: https://artifacts.apis.io/feeder-co/well-known/feeder-co-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/feeder-co-well-known.yml
- group: other
  href: https://artifacts.apis.io/feeder-co/hosts/feeder-co-hosts.yml
  title: ''
  type: Hosts
  url: hosts/feeder-co-hosts.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.feeder.co/
- group: auth
  title: ''
  type: Security
  url: https://feeder.co/discover/security
- group: company
  title: ''
  type: Newsroom
  url: https://feeder.co/news
- group: start
  title: ''
  type: Login
  url: https://feeder.co/login
- group: start
  title: ''
  type: GettingStarted
  url: https://feeder.co/help/category/get-started/
- group: company
  title: ''
  type: Blog
  url: https://feeder.co/blog
- group: auth
  href: https://artifacts.apis.io/feeder-co/security/feeder-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/feeder-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://feeder.co/
- group: docs
  title: ''
  type: Documentation
  url: https://feeder.co/help/
- group: commercial
  title: ''
  type: Pricing
  url: https://feeder.co/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://feeder.co/help/legal/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://feeder.co/help/legal/privacy-policy/
coverage:
  checked: '2026-11-07'
  detail: Getting started docs are HTML pages rendered via JavaScript, no machine‑readable spec found.
  evidence:
  - status: 200
    url: https://feeder.co/help/category/get-started/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-07'
description: Feeder is a feed reader for professionals who need to monitor a wide range of information sources for work, including news sites, regulatory updates, newsletters, YouTube channels, and Google News searches. It aggregates these feeds into a single list, offering customizable rules, notifications, and AI-generated summaries to help users stay informed efficiently.
image: https://assets.feedercdn.com/site/frontpage/screenshot@2x-f37c2261f116910ec8cef82a84a6364530d6c377362e7104dbb578e8812220c8.webp
layout: provider
modified: '2026-11-07'
name: Feeder
nav: Providers
network: true
overview: 'Feeder is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Feed Reader, RSS, Artificial Intelligence, and Notification.


  Feeder''s developer surface includes getting-started guide, engineering blog, documentation, pricing, and 12 more developer resources.'
plans:
- name: Feeder Plans Pricing
  plan_count: 8
  slug: feeder-co-plans-pricing
random_paper: 34
score:
  band: thin
  composite: 27.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.63
      facet: regulatory
      mean: 15.1
      score: 19.3
      weight: 0.15
    base: 26.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.33
  coverage:
    artifact_dirs: 12
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 66.1
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 27.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Feeder Domain Security
  slug: feeder-co-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: feeder-co
tags:
- Company
- Feed Reader
- RSS
- Artificial Intelligence
- Notification
- Productivity
website: https://feeder.co/
---
