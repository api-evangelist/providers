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
common:
- group: company
  title: ''
  type: Website
  url: https://unamo.com
- group: agent
  href: https://artifacts.apis.io/unamo/llms/unamo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/unamo-llms.txt
coverage:
  checked: '2026-08-13'
  detail: Unamo is dead — unamo.com returns NXDOMAIN with no A, NS or SOA records at all, and the pre-rebrand domain positionly.com is now a third-party WordPress rebuild of the 2017 Positionly marketing site whose own /api link 404s.
  evidence:
  - status: 0
    url: https://unamo.com
  - status: 404
    url: https://positionly.com/api
  - status: 404
    url: https://positionly.com/openapi.json
  - status: 404
    url: https://positionly.com/.well-known/agent-card.json
  - status: 200
    url: https://positionly.com/
  reason: defunct
  state: none
created: '2026-07-17'
description: Unamo was a Warsaw, Poland based SaaS suite offering SEO monitoring, social media monitoring, and conversion rate optimization, formerly known as Positionly, and backed by Point Nine Capital. The company appears defunct as of July 2026, with unamo.com no longer resolving in DNS and the pre-rebrand positionly.com site serving stale 2017-era content whose API, signup, terms, and privacy pages return 404. No public API surface, client packages, or developer documentation remain online.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/unamo.png
layout: provider
modified: '2026-09-16'
name: Unamo
nav: Providers
network: true
overview: Unamo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, SEO, Social Media, Analytics, and Monitoring.
random_paper: 24
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 3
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
slug: unamo
tags:
- Company
- SEO
- Social Media
- Analytics
- Monitoring
- Marketing
- Defunct
website: https://unamo.com
---
