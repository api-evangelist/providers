---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
  score: 14.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Real‑time sold data and alerts for TikTok Shop listings (read‑only public data).
  name: SoldCount API
  slug: soldcount-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/soldcount-com/plans/soldcount-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/soldcount-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/soldcount-com/llms/soldcount-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/soldcount-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/soldcount-com/well-known/soldcount-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/soldcount-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/soldcount-com/hosts/soldcount-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/soldcount-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/soldcount-com/vendors/soldcount-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/soldcount-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://soldcount.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://soldcount.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://soldcount.com/pricing
- group: start
  title: ''
  type: Login
  url: https://soldcount.com/login
- group: company
  title: ''
  type: Blog
  url: https://soldcount.com/blog
- group: auth
  href: https://artifacts.apis.io/soldcount-com/security/soldcount-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/soldcount-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://soldcount.com/
coverage:
  checked: '2026-11-25'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found at the API host despite probing known endpoints.
  evidence:
  - status: 404
    url: https://api.soldcount.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-24'
description: SoldCount provides real‑time sold data and alerts for TikTok Shop listings. It tracks how fast any product is selling, compares its price against similar listings, and highlights changes in sales velocity week over week. Users receive push notifications when a competitor undercuts price, sales accelerate, or items sell out. The service is read‑only, using public TikTok data, and offers free starter plans with optional paid tiers for advanced alerts and analytics.
image: https://soldcount.com/og-image.png
layout: provider
modified: '2026-11-24'
name: SoldCount
nav: Providers
network: true
overview: 'SoldCount is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Analytics, TikTok, E-Commerce, Alerts, and Sales.


  SoldCount''s developer surface includes pricing, engineering blog, and 10 more developer resources.'
plans:
- name: SoldCount Plans Pricing
  plan_count: 4
  slug: soldcount-com-plans-pricing
random_paper: 31
score:
  band: emerging
  composite: 19.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 19.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.08
  coverage:
    artifact_dirs: 11
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SoldCount Domain Security
  slug: soldcount-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: soldcount-com
tags:
- Analytics
- TikTok
- E-Commerce
- Alerts
- Sales
website: https://soldcount.com/
---
