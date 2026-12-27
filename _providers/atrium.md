---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
  - security
  - '{''url'': ''https://www.atriumhq.com'', ''status'': 301, ''note'': ''declared website redirects to https://www.fullcast.com/product/fullcast-performance/ — a different registrable domain (atriumhq.com -> fullcast.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/atrium/plans/atrium-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/atrium-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/atrium/rate-limits/atrium-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/atrium-rate-limits.yml
- group: other
  title: Fullcast
  type: ParentCompany
  url: https://apis.io/providers/fullcast/
- group: auth
  href: https://artifacts.apis.io/atrium/security/atrium-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/atrium-domain-security.yml
- group: design
  href: https://artifacts.apis.io/atrium/lifecycle/atrium-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/atrium-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/atrium/llms/atrium-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/atrium-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.atriumhq.com
- group: start
  title: ''
  type: Login
  url: https://app.atriumhq.com/auth/login
coverage:
  checked: '2026-08-13'
  detail: Atrium was acquired by Fullcast and now ships as Fullcast Performance — every path on atriumhq.com, including /.well-known/*, answers a blanket HTTP 301 to https://www.fullcast.com/product/fullcast-performance/, and the only Atrium host still resolving is the customer application login at app.atriumhq.com.
  evidence:
  - status: 301
    url: https://www.atriumhq.com/
  - status: 404
    url: https://app.atriumhq.com/.well-known/agent-card.json
  - status: 0
    url: https://docs.atriumhq.com/
  reason: defunct
  state: none
created: '2026-07-17'
description: Atrium is a sales-effectiveness and sales-performance business intelligence platform for revenue teams. It continuously monitors sales KPIs to surface anomalies in rep and team performance, detects which behaviors and activities are driving (or dragging) output, and delivers AI-powered coaching recommendations to managers and reps. The product connects directly to Salesforce, HubSpot, data warehouses, and communication tools rather than exposing a public developer API. Founded in San Francisco by Jason Heidema (CEO) and Peter Kazanjy and backed by Andreessen Horowitz (a16z), Bullpen Capital, and Electric Capital, Atrium was acquired by Fullcast in 2025 and is now offered as Fullcast Performance; atriumhq.com redirects to fullcast.com and only the customer application login at app.atriumhq.com remains on the Atrium domain.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/atrium.png
layout: provider
modified: '2026-08-13'
name: Atrium
nav: Providers
network: true
overview: Atrium is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Sales, Analytics, Business Intelligence, and Sales Performance.
plans:
- name: Atrium Plans Pricing
  plan_count: 0
  slug: atrium-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 0
  name: Atrium Rate Limits
  slug: atrium-rate-limits
score:
  band: minimal
  composite: 5.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 6.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.01
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 5.0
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
screenshot: https://apis.io/screenshots/atrium/atrium-2026-07-25T201627.png
security:
- kind: domain-security
  name: Atrium Domain Security
  slug: atrium-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: atrium
tags:
- Company
- Sales
- Analytics
- Business Intelligence
- Sales Performance
- Revenue Operations
- CRM
website: https://www.atriumhq.com
---
