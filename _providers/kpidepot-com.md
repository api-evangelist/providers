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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/kpidepot-com/llms/kpidepot-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kpidepot-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/kpidepot-com/well-known/kpidepot-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kpidepot-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/kpidepot-com/hosts/kpidepot-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kpidepot-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/kpidepot-com/vendors/kpidepot-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kpidepot-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/kpidepot-com/security/kpidepot-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kpidepot-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kpidepot.com/
- group: docs
  title: ''
  type: Documentation
  url: https://kpidepot.com/about
- group: commercial
  title: ''
  type: Pricing
  url: https://kpidepot.com/plans
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kpidepot.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kpidepot.com/privacy
- group: company
  title: ''
  type: Blog
  url: https://kpidepot.com/blog
coverage:
  checked: '2026-11-14'
  detail: No machine‑readable API contract (OpenAPI/AsyncAPI/GraphQL) was found on the provider's hosts.
  evidence:
  - status: 200
    url: https://kpidepot.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-14'
description: KPI Depot is a subscription KPI library and benchmark database offering over 24,000 KPIs and 44,000 source‑attributed benchmarks across finance, strategy, operations, sales and many industries. Analysts, consultants and corporate teams use it to define KPIs, access formulas and set targets, exporting data for scorecards, dashboards and strategic planning. The service launched in 2025 and is operated by KPI Depot LLC.
image: https://kpidepot.com/images/kpidepot_homepage.gif
layout: provider
modified: '2026-11-14'
name: KPI Depot
nav: Providers
network: true
overview: 'KPI Depot is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include KPI, Data, Benchmarks, Finance, and Strategy.


  KPI Depot''s developer surface includes documentation, pricing, engineering blog, and 8 more developer resources.'
random_paper: 28
score:
  band: emerging
  composite: 12.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 12.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.81
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.8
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
screenshot: https://apis.io/screenshots/kpidepot-com/kpidepot-com-2026-12-08T223426.png
security:
- kind: domain-security
  name: KPI Depot Domain Security
  slug: kpidepot-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: kpidepot-com
tags:
- KPI
- Data
- Benchmarks
- Finance
- Strategy
website: https://kpidepot.com/
---
