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
    agent_card: flavored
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
  score: 1.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Search 1 billion people profiles across LinkedIn and GitHub for talent sourcing
  name: HeroHunt People Search
  slug: herohunt-people-search
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/herohunt-people-search/a2a/herohunt-people-search-a2a.yml
  title: A2A Agent Card
  type: AgentCard
  url: a2a/herohunt-people-search-a2a.yml
- group: auth
  href: https://artifacts.apis.io/herohunt-people-search/security/herohunt-people-search-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/herohunt-people-search-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.herohunt.ai/people-search-api
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
- group: company
  title: ''
  type: Blog
  url: https://www.herohunt.ai/rss.xml
- group: operate
  title: ''
  type: Support
  url: mailto:info@herohunt.ai
created: '2026-05-28'
description: Search 1 billion people profiles across LinkedIn and GitHub for talent sourcing
layout: provider
modified: '2026-05-28'
name: HeroHunt People Search
nav: Providers
network: true
overview: 'HeroHunt People Search is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Job, Public APIs, A2A, and Recruiting.


  HeroHunt People Search''s developer surface includes engineering blog, support, and 4 more developer resources.'
random_paper: 2
score:
  band: minimal
  composite: 5.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 7.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.62
  coverage:
    artifact_dirs: 7
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 42.9
    operational_transparency: 0.0
  previous_composite: 5.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/herohunt-people-search/herohunt-people-search-2026-06-20T182646.png
security:
- kind: domain-security
  name: HeroHunt People Search Domain Security
  slug: herohunt-people-search-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: herohunt-people-search
tags:
- Job
- Public APIs
- A2A
- Recruiting
website: https://www.herohunt.ai/people-search-api
---
