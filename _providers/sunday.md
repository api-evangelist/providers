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
- group: company
  title: ''
  type: Website
  url: https://getsunday.com
- group: company
  title: ''
  type: Blog
  url: https://www.getsunday.com/shed
- group: operate
  title: ''
  type: Support
  url: https://www.getsunday.com/help-center
- group: commercial
  title: ''
  type: Pricing
  url: https://www.getsunday.com/custom-lawn-plan
- group: agent
  href: https://artifacts.apis.io/sunday/llms/sunday-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sunday-llms.txt
- group: auth
  href: https://artifacts.apis.io/sunday/security/sunday-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sunday-domain-security.yml
created: '2026-07-17'
description: 'Sunday (Sunday Lawn Care, getsunday.com) is a direct-to-consumer, subscription lawn and yard care brand. It builds a personalized annual plan for each customer''s exact lot from satellite imagery, soil data, and local climate patterns, then ships pesticide-free, phosphorus-free fertilizer, weed control, grass seed, and pest-control products on a seasonal cadence. Plans include Sunny AI guidance and Yard Advisor expert support, plus regional lawn-care guides for 1,700+ US cities. Sunday is a consumer commerce company rather than an API provider: it publishes a machine-readable llms.txt for agents and runs an internal application API (api.getsunday.com), but exposes no public developer portal, OpenAPI, SDKs, or documented API surface. It was surfaced as a portfolio company of Bond Capital and added to the API Evangelist network.'
image: https://www.getsunday.com/images/square-logo-192.png
layout: provider
modified: '2026-07-21'
name: Sunday
nav: Providers
network: true
overview: 'Sunday is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Lawn Care, Consumer, Subscription, and E-Commerce.


  Sunday''s developer surface includes engineering blog, support, pricing, and 3 more developer resources.'
random_paper: 20
score:
  band: minimal
  composite: 6.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 8.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.87
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 6.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sunday/sunday-2026-09-02T161135.png
security:
- kind: domain-security
  name: Sunday Domain Security
  slug: sunday-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sunday
tags:
- Company
- Lawn Care
- Consumer
- Subscription
- E-Commerce
- Direct to Consumer
- Home & Garden
- Agriculture
website: https://getsunday.com
---
