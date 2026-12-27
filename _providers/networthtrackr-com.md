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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 23.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API reference for NetWorthTrackr providing endpoints for personal finance data.
  name: NetWorthTrackr API
  slug: networthtrackr-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/networthtrackr-com/plans/networthtrackr-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/networthtrackr-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/networthtrackr-com/llms/networthtrackr-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/networthtrackr-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/networthtrackr-com/well-known/networthtrackr-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/networthtrackr-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/networthtrackr-com/hosts/networthtrackr-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/networthtrackr-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/networthtrackr-com/vendors/networthtrackr-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/networthtrackr-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.networthtrackr.com/terms
- group: operate
  title: ''
  type: Support
  url: https://www.networthtrackr.com/help
- group: auth
  title: ''
  type: Security
  url: https://www.networthtrackr.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.networthtrackr.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.networthtrackr.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.networthtrackr.com/blog
- group: auth
  href: https://artifacts.apis.io/networthtrackr-com/security/networthtrackr-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/networthtrackr-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://networthtrackr.com/
coverage:
  checked: '2026-11-19'
  detail: API reference page returns 404 with no machine‑readable specification.
  evidence:
  - status: 404
    url: https://www.networthtrackr.com/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-19'
description: NetWorthTrackr provides a free, no‑bank‑login net‑worth tracking service supporting 31 currencies. Users manually input assets and liabilities, with automatic market pricing for stocks, ETFs and crypto across global exchanges. The platform offers AI‑driven agents, calculators, dashboards, and multi‑currency support, all hosted without requiring any banking credentials. It emphasizes privacy‑by‑design, human‑centric design, and transparent terms.
image: https://www.networthtrackr.com/opengraph-image?f67e44932ea5a590
layout: provider
modified: '2026-11-19'
name: NetWorthTrackr
nav: Providers
network: true
overview: 'NetWorthTrackr is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Finance, Personal Finance, Net Worth, and Free.


  NetWorthTrackr''s developer surface includes support, pricing, engineering blog, and 10 more developer resources.'
plans:
- name: NetWorthTrackr Plans Pricing
  plan_count: 1
  slug: networthtrackr-com-plans-pricing
random_paper: 22
score:
  band: emerging
  composite: 18.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.54
      facet: regulatory
      mean: 20.4
      score: 16.8
      weight: 0.15
    base: 18.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.12
  coverage:
    artifact_dirs: 11
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 75.0
    operational_transparency: 9.5
  previous_composite: 18.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 16.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: NetWorthTrackr Domain Security
  slug: networthtrackr-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: networthtrackr-com
tags:
- Company
- Finance
- Personal Finance
- Net Worth
- Free
- No Bank Login
website: https://networthtrackr.com/
---
