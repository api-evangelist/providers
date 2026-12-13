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
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-12'
api_count: 1
apis:
- description: SteamMaho API provides access to game mechanics data and predictive analytics.
  name: SteamMaho API
  slug: steammaho-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/steammaho-com/plans/steammaho-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/steammaho-com-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/steammaho-com/security/steammaho-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/steammaho-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/steammaho-com/well-known/steammaho-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/steammaho-com-security.txt
- group: agent
  href: https://artifacts.apis.io/steammaho-com/well-known/steammaho-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/steammaho-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/steammaho-com/hosts/steammaho-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/steammaho-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/steammaho-com/vendors/steammaho-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/steammaho-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://steammaho.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://steammaho.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://steammaho.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://steammaho.com/news
- group: start
  title: ''
  type: Login
  url: https://steammaho.com/login
- group: auth
  href: https://artifacts.apis.io/steammaho-com/security/steammaho-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/steammaho-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/steammaho-com/security/steammaho-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/steammaho-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://steammaho.com/
coverage:
  checked: '2026-11-26'
  detail: Cloudflare JavaScript challenge blocks access to OpenAPI spec URLs.
  evidence:
  - status: 403
    url: https://steammaho.com/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-26'
description: SteamMaho provides a comprehensive game mechanics database and predictive analytics for Steam game sales. It catalogs thousands of game mechanics, links them to Steam titles, and offers forecasting tools that predict ownership, revenue, and launch performance based on historical data. The platform also publishes public reports, pricing information, and a research hub for developers and analysts interested in game design trends and market dynamics.
image: https://steammaho.com/static/og_card.png
layout: provider
modified: '2026-11-26'
name: SteamMaho
nav: Providers
network: true
overview: 'SteamMaho is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Gaming, Analytics, Database, Steam, and Game Design.


  SteamMaho''s developer surface includes pricing and 13 more developer resources.'
plans:
- name: SteamMaho Plans Pricing
  plan_count: 2
  slug: steammaho-com-plans-pricing
random_paper: 7
score:
  band: emerging
  composite: 19.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.68
      facet: regulatory
      mean: 15.1
      score: 19.6
      weight: 0.15
    base: 18.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.51
  coverage:
    artifact_dirs: 7
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 69.6
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.6
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SteamMaho Domain Security
  slug: steammaho-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: SteamMaho Vulnerability Disclosure
  slug: steammaho-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: steammaho-com
tags:
- Gaming
- Analytics
- Database
- Steam
- Game Design
website: https://steammaho.com/
---
