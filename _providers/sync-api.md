---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - finops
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
api_count: 3
apis:
- description: The Sync API bidder platform provides enterprise-grade APIs for the in-app advertising ecosystem. The platform supports real-time bidding (RTB), user acquisition optimization, LTV (Lifetime Value) for
  name: Sync API Platform
  slug: sync-api-platform
- description: User acquisition API leveraging advanced algorithms to optimize user acquisition strategies for mobile apps. Provides targeting across 1.2B+ global audiences with LTV forecasting and in-app event conv
  name: Sync API User Acquisition
  slug: sync-api-user-acquisition
- description: Re-engagement API that analyzes behavioral data to identify relevant content for target audiences, enabling advertisers to re-engage lapsed users through personalized in-app advertising campaigns.
  name: Sync API User Re-Engagement
  slug: sync-api-re-engagement
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/sync-api/plans/sync-api-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sync-api-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/sync-api/rate-limits/sync-api-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sync-api-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/sync-api/finops/sync-api-finops.yml
  title: ''
  type: FinOps
  url: finops/sync-api-finops.yml
- group: auth
  href: https://artifacts.apis.io/sync-api/security/sync-api-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sync-api-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/sync-api/llms/sync-api-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sync-api-llms.txt
- group: company
  title: ''
  type: Website
  url: https://sync-api.com
- group: operate
  title: ''
  type: Contact
  url: mailto:support@sync-api.com
coverage:
  checked: '2026-08-12'
  detail: 'Sync API markets itself as an "Enterprise API for the In-App advertising ecosystem" but ships no developer surface at all: the site is a five-page WordPress brochure with no docs, no reference, no signup and no SDKs, and the API host it advertised, api.sync-api.com, is authoritative NXDOMAIN on 8.8.8.8, 1.1.1.1 and 9.9.9.9 — so the placeholder baseURL was removed from this file. Every spec and /.well-known/ path returns the WordPress 404 template; the only machine-readable surface on the domain is the marketing site''s own WordPress REST API (/wp-json/, 268 CMS routes) and an auth-gated (401) WordPress MCP-adapter route, neither of which is the advertising product.'
  evidence:
  - status: 0
    url: https://api.sync-api.com
  - status: 404
    url: https://sync-api.com/openapi.json
  - status: 404
    url: https://sync-api.com/.well-known/agent-card.json
  - status: 404
    url: https://sync-api.com/docs
  - status: 401
    url: https://sync-api.com/wp-json/mcp/mcp-adapter-default-server
  - status: 200
    url: https://sync-api.com/
  reason: no-developer-program
  state: none
created: '2026-05-03'
description: Sync API is an enterprise API platform for the in-app mobile advertising ecosystem, delivering performance, transparency, and control for marketers. The platform provides a bidder platform and suite of APIs for user acquisition, mobile user growth, and user re-engagement. It enables data-driven, ROI-focused mobile advertising across 1.2 billion global audiences in 50+ countries, with 500+ robust API integrations and advanced algorithms for LTV forecasting and in-app event conversion tracking.
finops:
- has_sources: false
  method: generated
  name: Sync API Finops
  primary_unit: request
  service_category: API
  slug: sync-api-finops
  template: true
image: https://sync-api.com/favicon.ico
jsonld:
- class_count: 0
  name: Sync Api Context
  property_count: 25
  slug: sync-api-context
layout: provider
modified: '2026-08-12'
name: Sync API
nav: Providers
network: true
overview: 'Sync API is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Advertising, Digital Marketing, In-App Advertising, Mobile, and Programmatic.


  The Sync API catalog on APIs.io includes 1 JSON-LD context.'
plans:
- name: Sync API Plans Pricing
  plan_count: 0
  slug: sync-api-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 0
  name: Sync API Rate Limits
  slug: sync-api-rate-limits
score:
  band: minimal
  composite: 10.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    base: 12.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.77
  coverage:
    artifact_dirs: 12
    catalog_earned: 43.0
    catalog_earned_first_party: 0.0
    catalog_gap: 72.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 12.7
    developer_ergonomics: 9.3
    discoverability: 69.6
    operational_transparency: 0.0
  previous_composite: 10.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sync-api/sync-api-2026-06-20T194823.png
security:
- kind: domain-security
  name: Sync API Domain Security
  slug: sync-api-domain-security
  summary_line: TLSv1.3 · DMARC
slug: sync-api
tags:
- Advertising
- Digital Marketing
- In-App Advertising
- Mobile
- Programmatic
- Real-Time Bidding
- User Acquisition
website: https://sync-api.com
---
