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
    agentic_commerce: platform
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
  score: 4.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/leagueonevolleyball/llms/leagueonevolleyball-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/leagueonevolleyball-llms.txt
- group: agent
  href: https://artifacts.apis.io/leagueonevolleyball/well-known/leagueonevolleyball-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/leagueonevolleyball-well-known.yml
- group: other
  href: https://artifacts.apis.io/leagueonevolleyball/hosts/leagueonevolleyball-hosts.yml
  title: ''
  type: Hosts
  url: hosts/leagueonevolleyball-hosts.yml
- group: other
  href: https://artifacts.apis.io/leagueonevolleyball/vendors/leagueonevolleyball-vendors.yml
  title: ''
  type: Vendors
  url: vendors/leagueonevolleyball-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.lovb.com/legal/terms-and-conditions
- group: start
  title: ''
  type: SignUp
  url: https://www.lovb.com/auth/create-account?came_from=%2Findex
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.lovb.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.lovb.com/news
- group: auth
  href: https://artifacts.apis.io/leagueonevolleyball/security/leagueonevolleyball-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/leagueonevolleyball-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.lovb.com
coverage:
  checked: '2026-12-05'
  detail: No public API contracts were found; attempts to fetch https://shop.lovb.com/api/graphql returned 404.
  evidence:
  - status: 404
    url: https://shop.lovb.com/api/graphql
  reason: tenant-only
  state: none
created: '2026-12-05'
description: League One Volleyball (LOVB) is a holistic volleyball ecosystem that supports players, coaches, clubs, and fans across youth, amateur, and professional levels. It operates a junior club network, a professional league, and a foundation promoting the sport, offering events, training, tickets, and community resources. The organization aims to grow volleyball participation and provide pathways from grassroots to elite competition.
image: https://www.lovb.com/api/media/file/opengraph-image-1200x630.webp?prefix=media
layout: provider
modified: '2026-12-05'
name: League One Volleyball
nav: Providers
network: true
overview: 'League One Volleyball is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Sports, Volleyball, Community, and Youth.


  League One Volleyball''s developer surface includes signup flow and 9 more developer resources.'
random_paper: 27
score:
  band: minimal
  composite: 10.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 11.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.59
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/leagueonevolleyball/leagueonevolleyball-2026-12-08T224159.png
security:
- kind: domain-security
  name: League One Volleyball Domain Security
  slug: leagueonevolleyball-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: leagueonevolleyball
tags:
- Company
- Sports
- Volleyball
- Community
- Youth
website: https://www.lovb.com
---
