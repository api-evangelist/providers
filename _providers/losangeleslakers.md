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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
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
  score: 6.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/losangeleslakers/llms/losangeleslakers-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/losangeleslakers-llms.txt
- group: auth
  href: https://artifacts.apis.io/losangeleslakers/well-known/losangeleslakers-store-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/losangeleslakers-store-security.txt
- group: agent
  href: https://artifacts.apis.io/losangeleslakers/well-known/losangeleslakers-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/losangeleslakers-well-known.yml
- group: other
  href: https://artifacts.apis.io/losangeleslakers/hosts/losangeleslakers-hosts.yml
  title: ''
  type: Hosts
  url: hosts/losangeleslakers-hosts.yml
- group: other
  href: https://artifacts.apis.io/losangeleslakers/vendors/losangeleslakers-vendors.yml
  title: ''
  type: Vendors
  url: vendors/losangeleslakers-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://support.watch.nba.com/hc/en-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.nba.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.nba.com/news
- group: other
  title: ''
  type: Leadership
  url: https://www.nba.com/lakers/team/roster-coaches?ls=nav_team
- group: docs
  title: ''
  type: Documentation
  url: https://developer.nba.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/NBA
- group: auth
  href: https://artifacts.apis.io/losangeleslakers/security/losangeleslakers-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/losangeleslakers-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.nba.com/lakers
coverage:
  checked: '2026-12-06'
  detail: Developer portal pages return HTML shells for spec URLs, no machine‑readable OpenAPI found.
  evidence:
  - status: 200
    url: https://developer.nba.com/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-06'
description: The Los Angeles Lakers are a professional basketball team based in Los Angeles, California. They compete in the National Basketball Association (NBA) as a member of the Western Conference Pacific Division. The organization operates a comprehensive digital presence, offering fans access to team news, schedules, ticketing, merchandise, and a range of APIs that provide data on games, player statistics, and multimedia content. Their brand is globally recognized, and they maintain official channels for developers and partners to integrate Lakers data into applications and services.
image: https://cdn.nba.com/teams/uploads/sites/1610612747/2021/12/lakers70x70.png
layout: provider
modified: '2026-12-06'
name: Los Angeles Lakers
nav: Providers
network: true
overview: 'Los Angeles Lakers is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Sports, Basketball, NBA, Los Angeles, and Team.


  Los Angeles Lakers'' developer surface includes support, documentation, and 11 more developer resources.'
random_paper: 31
score:
  band: emerging
  composite: 13.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.45
      facet: regulatory
      mean: 15.1
      score: 18.1
      weight: 0.15
    base: 13.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.77
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 69.6
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/losangeleslakers/losangeleslakers-2026-12-08T225340.png
security:
- kind: domain-security
  name: Los Angeles Lakers Domain Security
  slug: losangeleslakers-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: losangeleslakers
tags:
- Sports
- Basketball
- NBA
- Los Angeles
- Team
website: https://www.nba.com/lakers
---
