---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - rate-limits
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
    mcp_server: platform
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Documented cricket endpoints (fixtures, live scores, ball-by-ball, statistics, odds, predictions, WebSocket) behind a sales-gated, undisclosed base URL. No machine-readable contract is published, and '
  name: Cricket API
  slug: cricket-api
artifact_total: 5
common:
- group: company
  title: ''
  type: Website
  url: https://cricket-api.net
- group: commercial
  title: ''
  type: Pricing
  url: https://cricket-api.net/api-pricing/
- group: company
  title: ''
  type: Blog
  url: https://cricket-api.net/api-news/
- group: company
  title: ''
  type: BlogRSS
  url: https://cricket-api.net/feed/
- group: auth
  href: https://artifacts.apis.io/cricket-api/security/cricket-api-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cricket-api-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/cricket-api/llms/cricket-api-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cricket-api-llms.txt
- group: commercial
  href: https://artifacts.apis.io/cricket-api/plans/cricket-api-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cricket-api-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/cricket-api/rate-limits/cricket-api-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cricket-api-rate-limits.yml
coverage:
  checked: '2026-09-04'
  detail: The public developer documentation is fully readable but describes every endpoint against the placeholder host api.example.com and prints its own implementation notice telling the reader to replace the base URL, paths, auth header, field names and quotas with the confirmed production specification, so there is nothing machine-readable and nothing callable to capture.
  evidence:
  - status: 200
    url: https://cricket-api.net/api-documentation/
  - status: 404
    url: https://cricket-api.net/openapi.json
  - status: 404
    url: https://cricket-api.net/.well-known/agent-card.json
  - status: 404
    url: https://cricket-api.net/this-does-not-exist-xyz
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-09-03'
description: 'A cricket data API advertised at cricket-api.net -- live scores, fixtures, ball-by-ball events, player and team statistics, betting odds and win-probability predictions, over REST and a documented WebSocket stream. ACCESS REALITY, stated plainly: the production base URL is not published; the docs describe every endpoint against the placeholder api.example.com and carry their own implementation notice that the base URL, paths, headers, quotas and responses are documentation examples to be replaced after signup. Four plan tiers are named but no price or quota is published for any of them. Listed on the surfaces that are actually served; the rating reflects what is published.'
image: https://cricket-api.net/wp-content/uploads/2026/08/cropped-cricket_-api-removebg-preview-1-192x192.png
layout: provider
mcp_servers:
- description: Remote MCP server at cricket-api.net over HTTP.
  name: Cricket API MCP Server
  slug: cricket-api
modified: '2026-09-04'
name: Cricket API
nav: Providers
network: true
overview: 'Cricket API is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Cricket, Sports, Sports Data, Live Scores, and Cricket Statistics.


  Cricket API''s developer surface includes pricing, engineering blog, and 6 more developer resources.'
plans:
- name: Cricket API Plans Pricing
  plan_count: 1
  slug: cricket-api-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 0
  name: Cricket API Rate Limits
  slug: cricket-api-rate-limits
score:
  band: emerging
  composite: 11.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 13.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.32
  coverage:
    artifact_dirs: 11
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 60.0
    operational_transparency: 0.0
  previous_composite: 11.3
  provenance:
    mcp: site-plugin
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cricket-api/cricket-api-2026-10-11T103344.png
security:
- kind: domain-security
  name: Cricket API Domain Security
  slug: cricket-api-domain-security
  summary_line: TLSv1.3 · DMARC
slug: cricket-api
tags:
- Cricket
- Sports
- Sports Data
- Live Scores
- Cricket Statistics
- Cricket Odds
- Cricket Predictions
website: https://cricket-api.net
---
