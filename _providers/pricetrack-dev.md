---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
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
api_count: 1
apis:
- description: REST API for PriceTrack providing pricing data, alerts, and webhooks. Documentation at https://pricetrack.dev/docs.
  name: PriceTrack API
  slug: pricetrack-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/pricetrack-dev/plans/pricetrack-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pricetrack-dev-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/pricetrack-dev/llms/pricetrack-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pricetrack-dev-llms.txt
- group: other
  href: https://artifacts.apis.io/pricetrack-dev/hosts/pricetrack-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pricetrack-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/pricetrack-dev/vendors/pricetrack-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pricetrack-dev-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://pricetrack.dev/auth/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://pricetrack.dev/dashboard/developer
- group: operate
  title: ''
  type: ChangeLog
  url: https://pricetrack.dev/changelog
- group: auth
  href: https://artifacts.apis.io/pricetrack-dev/security/pricetrack-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pricetrack-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pricetrack.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://pricetrack.dev/docs
- group: docs
  title: ''
  type: APIReference
  url: https://pricetrack.dev/api/mcp
- group: company
  title: ''
  type: About
  url: https://pricetrack.dev/about
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pricetrack.dev/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pricetrack.dev/terms
- group: commercial
  title: ''
  type: Pricing
  url: https://pricetrack.dev/pricing
coverage:
  checked: '2026-11-21'
  detail: API docs at https://pricetrack.dev/docs are a JavaScript‑rendered SPA, no machine‑readable spec was found.
  evidence:
  - status: 200
    url: https://pricetrack.dev/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-21'
description: PriceTrack provides a centralized source of truth for SaaS pricing, tracking price changes across thousands of SaaS products. It offers a searchable catalog, alerts for price movements, and an API for developers to integrate pricing data into their workflows. The platform aims to help businesses monitor software costs, compare plans, and stay informed about market pricing trends.
layout: provider
modified: '2026-11-21'
name: PriceTrack
nav: Providers
network: true
overview: 'PriceTrack is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Software-as-a-Service, Pricing, Data, and Monitoring.


  PriceTrack''s developer surface includes changelog, documentation, API reference, pricing, and 11 more developer resources.'
plans:
- name: PriceTrack Plans Pricing
  plan_count: 1
  slug: pricetrack-dev-plans-pricing
random_paper: 28
score:
  band: emerging
  composite: 21.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 22.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.27
  coverage:
    artifact_dirs: 9
    catalog_earned: 33.0
    catalog_earned_first_party: 8.0
    catalog_gap: 82.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 22.1
    discoverability: 51.8
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: PriceTrack Domain Security
  slug: pricetrack-dev-domain-security
  summary_line: TLSv1.3 · HSTS
slug: pricetrack-dev
tags:
- Software-as-a-Service
- Pricing
- Data
- Monitoring
website: https://pricetrack.dev/
---
