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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: SwipeHarbor provides an ad‑spy platform aggregating advertising data from short‑form video and news apps, offering searchable library and export tools.
  name: SwipeHarbor API
  slug: swipeharbor-api
artifact_total: 2
common:
- group: operate
  href: https://artifacts.apis.io/swipeharbor-com/changelog/swipeharbor-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/swipeharbor-com-changelog.yml
- group: agent
  href: https://artifacts.apis.io/swipeharbor-com/llms/swipeharbor-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/swipeharbor-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/swipeharbor-com/well-known/swipeharbor-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/swipeharbor-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/swipeharbor-com/hosts/swipeharbor-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/swipeharbor-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://swipeharbor.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://swipeharbor.com/privacy
- group: start
  title: ''
  type: Login
  url: https://swipeharbor.com/sign-in
- group: operate
  title: ''
  type: ChangeLog
  url: https://swipeharbor.com/changelog
- group: auth
  href: https://artifacts.apis.io/swipeharbor-com/security/swipeharbor-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/swipeharbor-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://swipeharbor.com/
- group: company
  title: ''
  type: Blog
  url: https://swipeharbor.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://swipeharbor.com/sign-up?billing=year
created: '2026-11-25'
description: SwipeHarbor provides an ad‑spy platform that aggregates advertising data from major short‑form video and news apps such as NewsBreak, YouTube, and Rumble. Users can search, compare, and analyze ad creatives, targeting, and spend across multiple networks, helping marketers and agencies uncover competitor strategies and optimize their own campaigns. The service offers a searchable library, detailed breakdowns, and export tools for ad intelligence.
image: https://swipeharbor.com/share/boat-swipes-v1.jpg
layout: provider
modified: '2026-11-25'
name: SwipeHarbor
nav: Providers
network: true
overview: 'SwipeHarbor is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Advertising, Marketing, Analytics, Video, and Competitive Intelligence.


  SwipeHarbor''s developer surface includes changelog, engineering blog, pricing, and 9 more developer resources.'
random_paper: 34
score:
  band: emerging
  composite: 15.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 15.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.16
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 64.3
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.2
  provenance:
    mcp: derived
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
  name: SwipeHarbor Domain Security
  slug: swipeharbor-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: swipeharbor-com
tags:
- Advertising
- Marketing
- Analytics
- Video
- Competitive Intelligence
website: https://swipeharbor.com/
---
