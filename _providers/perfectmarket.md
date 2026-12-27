---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source: []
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
artifact_total: 0
coverage:
  checked: '2026-08-13'
  detail: Perfect Market was acquired by Taboola in August 2014 and absorbed into the Taboola-X publisher product; perfectmarket.com still has delegated nameservers and Google Workspace mail but publishes no A or CNAME record on the apex, www, api, developer or docs names, so every HTTP request fails at DNS and no web host, developer portal or API contract survives anywhere under the name.
  evidence:
  - status: 0
    url: https://perfectmarket.com/
  - status: 0
    url: https://api.perfectmarket.com/
  - status: 0
    url: https://developer.perfectmarket.com/
  - status: 404
    url: https://perfectmarket.ai/.well-known/agent-card.json
  - status: 404
    url: https://perfectmarket.ai/openapi.json
  - status: 404
    url: https://pypi.org/pypi/perfectmarket/json
  reason: defunct
  state: none
created: '2026-07-17'
description: 'Perfect Market, Inc. was a digital publishing technology company founded by Idealab in 2007 and backed by Trinity Ventures, building on the Idealab/Overture paid-search lineage. It sold software for driving traffic, engagement and advertising revenue to premium publishers, and claimed more than 200 customers including LATimes.com, ChicagoTribune.com, NBCNews.com, Mediaite.com and BusinessInsider.com. Taboola acquired Perfect Market in August 2014 for cash and stock and folded its programmatic advertising technology into the Taboola-X publisher monetization product. The company no longer operates independently and publishes no API surface: perfectmarket.com retains delegated nameservers and Google Workspace mail but resolves to no web host on the apex, www, api, developer or docs names, so there is no website, developer portal, documentation, or contract to profile.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/perfectmarket.png
layout: provider
modified: '2026-09-15'
name: PerfectMarket
nav: Providers
network: true
overview: PerfectMarket is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketing, Advertising, Publishing, and Content Monetization.
random_paper: 29
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 0
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 0.0
    operational_transparency: 0.0
  lifecycle: defunct
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: no_resolvable_host
    - owner: catalog
      reason: never_enriched
  previous_composite: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
slug: perfectmarket
tags:
- Company
- Marketing
- Advertising
- Publishing
- Content Monetization
- Programmatic Advertising
- Acquired
- Defunct
---
