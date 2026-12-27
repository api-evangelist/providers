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
  href: https://artifacts.apis.io/stats-training/hosts/stats-training-hosts.yml
  title: ''
  type: Hosts
  url: hosts/stats-training-hosts.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://stats.training/status
- group: start
  title: ''
  type: Login
  url: https://stats.training/login
- group: auth
  href: https://artifacts.apis.io/stats-training/security/stats-training-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stats-training-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://stats.training/
- group: start
  title: ''
  type: GettingStarted
  url: https://stats.training/connect
- group: operate
  title: ''
  type: Support
  url: https://stats.training/support
- group: company
  title: ''
  type: Blog
  url: https://stats.training/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://stats.training/
created: '2026-11-25'
description: stats.training provides a Garmin MCP server that connects your fitness data from Garmin or Strava to AI assistants like Claude and ChatGPT. Users can query their training metrics, sleep, HRV, and activity data in real time via AI, receiving personalized coaching insights without storing personal data on the server.
image: https://stats.training/static/favicon-1024.png
layout: provider
modified: '2026-11-25'
name: stats.training
nav: Providers
network: true
overview: 'stats.training is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Fitness, Artificial Intelligence, Data Integration, Health, and Garmin.


  stats.training''s developer surface includes getting-started guide, support, engineering blog, pricing, and 5 more developer resources.'
random_paper: 24
score:
  band: emerging
  composite: 12.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.69
      facet: regulatory
      mean: 12.1
      score: 0.8
      weight: 0.15
    base: 14.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.52
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 48.2
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 0.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: stats.training Domain Security
  slug: stats-training-domain-security
  summary_line: TLSv1.3 · DMARC
slug: stats-training
tags:
- Fitness
- Artificial Intelligence
- Data Integration
- Health
- Garmin
website: https://stats.training/
---
