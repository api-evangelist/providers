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
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/freightfa-com/plans/freightfa-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/freightfa-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/freightfa-com/llms/freightfa-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/freightfa-com-llms.txt
- group: other
  href: https://artifacts.apis.io/freightfa-com/hosts/freightfa-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/freightfa-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/freightfa-com/vendors/freightfa-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/freightfa-com-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://freightfa.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://freightfa.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://freightfa.com/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://freightfa.com/guides/carrier-vetting
- group: company
  title: ''
  type: Blog
  url: https://freightfa.com/blog
- group: auth
  href: https://artifacts.apis.io/freightfa-com/security/freightfa-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/freightfa-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://freightfa.com/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://freightfa.com/
  reason: no-developer-program
  state: none
created: '2026-11-08'
description: FreightFA is an AI‑powered freight intelligence platform that helps shippers, brokers, and supply‑chain teams benchmark rates, forecast capacity, and build RFPs. It provides real‑time market trends, carrier vetting, and automated freight invoice audits. The service is not a broker or carrier and does not sell freight capacity; its rates are independent benchmarks for planning and negotiating. Users can access tools such as rate estimators, AI chat, carrier lookup, and RFP builder without signing in, with free tier limits and paid Pro and Desk plans.
image: https://freightfa.com/og-image.jpg
layout: provider
modified: '2026-11-08'
name: FreightFA
nav: Providers
network: true
overview: 'FreightFA is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Freight, Logistics, and Rate Benchmarks.


  FreightFA''s developer surface includes support, pricing, documentation, engineering blog, and 7 more developer resources.'
plans:
- name: FreightFA Plans Pricing
  plan_count: 3
  slug: freightfa-com-plans-pricing
random_paper: 28
score:
  band: emerging
  composite: 15.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.44
      facet: regulatory
      mean: 15.1
      score: 5.5
      weight: 0.15
    base: 17.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.88
  coverage:
    artifact_dirs: 10
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 15.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/freightfa-com/freightfa-com-2026-12-08T210820.png
security:
- kind: domain-security
  name: FreightFA Domain Security
  slug: freightfa-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: freightfa-com
tags:
- Company
- Artificial Intelligence
- Freight
- Logistics
- Rate Benchmarks
website: https://freightfa.com/
---
