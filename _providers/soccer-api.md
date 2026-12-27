---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'The advertised live football data API — REST plus a WebSocket stream — covering competitions, fixtures, live scores, match events, standings, teams, players, line-ups, statistics, head-to-head, odds, '
  name: Soccer API
  slug: soccer-api
artifact_total: 4
common:
- group: company
  title: ''
  type: Website
  url: https://soccer-api.com/
- group: docs
  title: ''
  type: Documentation
  url: https://soccer-api.com/api-documentation/
- group: commercial
  title: ''
  type: Pricing
  url: https://soccer-api.com/api-pricing/
- group: company
  title: ''
  type: Blog
  url: https://soccer-api.com/api-news/
- group: company
  title: ''
  type: BlogRSS
  url: https://soccer-api.com/feed/
- group: operate
  title: ''
  type: Support
  url: mailto:info@soccer-api.com
- group: commercial
  href: https://artifacts.apis.io/soccer-api/plans/soccer-api-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/soccer-api-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/soccer-api/rate-limits/soccer-api-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/soccer-api-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/soccer-api/llms/soccer-api-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/soccer-api-llms.txt
- group: auth
  href: https://artifacts.apis.io/soccer-api/security/soccer-api-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/soccer-api-domain-security.yml
coverage:
  checked: '2026-08-27'
  detail: 'Soccer API markets a football data API but does not yet operate one: its documentation, pricing and coverage pages each carry a notice declaring their own contents placeholders "until the final production Soccer API specification is supplied", the published base URL is the literal https://api.example.com/v1, and api.soccer-api.com does not resolve.'
  evidence:
  - status: 200
    url: https://soccer-api.com/api-documentation/
  - status: 200
    url: https://soccer-api.com/api-pricing/
  - status: 404
    url: https://soccer-api.com/openapi.json
  - status: 404
    url: https://soccer-api.com/.well-known/api-catalog
  - status: 404
    url: https://soccer-api.com/apis.json
  reason: no-developer-program
  state: none
created: '2026-08-24'
description: 'Soccer API (soccer-api.com) is a Spain-contacted vendor marketing live football data — fixtures, live scores, match events, standings, teams, players, line-ups, statistics, head-to-head, odds, predictions, historical seasons and a real-time WebSocket feed — to developers building sports, fantasy, media and betting applications. The site went live in August 2026 and publishes documentation, coverage and pricing pages plus a small tutorial blog. Re-probed on 2026-08-27, the product is announced but not shipped: every one of those three pages carries the vendor''s own notice declaring its contents placeholders pending a production specification, the documented base URL is the literal example host https://api.example.com/v1, the coverage matrix names no real competition, all paid prices read "$XX", and there is no sign-up, console, key issuance or machine-readable contract of any kind. Access is requested by WhatsApp or email.'
image: https://soccer-api.com/wp-content/uploads/2026/08/cropped-ChatGPT-Image-Aug-6-2026-02_59_14-PM-192x192.png
layout: provider
modified: '2026-08-27'
name: Soccer API
nav: Providers
network: true
overview: 'Soccer API is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Soccer, Live Scores, Odds, and Predictions.


  Soccer API''s developer surface includes documentation, pricing, engineering blog, support, and 6 more developer resources.'
plans:
- name: Soccer API Plans Pricing
  plan_count: 0
  slug: soccer-api-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 0
  name: Soccer API Rate Limits
  slug: soccer-api-rate-limits
score:
  band: minimal
  composite: 7.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 9.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.68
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
    developer_ergonomics: 16.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 7.7
  provenance: null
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
screenshot: https://apis.io/screenshots/soccer-api/soccer-api-2026-09-02T160030.png
security:
- kind: domain-security
  name: Soccer API Domain Security
  slug: soccer-api-domain-security
  summary_line: TLSv1.3 · DMARC
slug: soccer-api
tags:
- Soccer
- Live Scores
- Odds
- Predictions
website: https://soccer-api.com/
---
