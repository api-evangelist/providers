---
access_model:
  confidence: low
  label: Paid (free trial)
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: true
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
  href: https://artifacts.apis.io/alt-x/plans/alt-x-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/alt-x-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/alt-x/hosts/alt-x-hosts.yml
  title: ''
  type: Hosts
  url: hosts/alt-x-hosts.yml
- group: other
  href: https://artifacts.apis.io/alt-x/vendors/alt-x-vendors.yml
  title: ''
  type: Vendors
  url: vendors/alt-x-vendors.yml
- group: auth
  href: https://artifacts.apis.io/alt-x/security/alt-x-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/alt-x-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.alt-x.co/
- group: other
  title: Alt-X Excel Add-In
  type: Product
  url: https://excel.alt-x.co/excel
- group: commercial
  title: ''
  type: Pricing
  url: https://excel.alt-x.co/excel#pricing
- group: operate
  title: ''
  type: Support
  url: https://excel.alt-x.co/support
- group: other
  title: ''
  type: Enterprise
  url: https://excel.alt-x.co/enterprise
- group: commercial
  title: ''
  type: TermsOfService
  url: https://excel.alt-x.co/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://excel.alt-x.co/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/alt-x-financial/
- group: other
  title: ''
  type: X
  url: https://x.com/downloadaltx
- group: other
  title: ''
  type: YCombinator
  url: https://www.ycombinator.com/companies/alt-x
created: '2026-12-09'
description: Alt-X is a Y Combinator-backed financial technology company based in Los Angeles, founded in 2025, building a venue for private markets exposure that lets clients trade on pre-IPO companies (its site is titled "Alt-X — Perpetuals") with portfolio analytics for managing private securities. It also publishes the Alt-X Excel Add-In, an AI-powered modeling tool for PE, VC and real estate investors that extracts assumptions from documents, builds LBO, DCF and real estate waterfall models, auto-formats and audits spreadsheets. Its terms of service reference APIs among its services, but no public API documentation was found.
image: https://www.alt-x.co/Alt-X-Logo-v3.jpg
layout: provider
modified: '2026-12-09'
name: Alt-X
nav: Providers
network: true
overview: 'Alt-X is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Financial Services, Private Markets, Pre-IPO, and Trading.


  Alt-X''s developer surface includes pricing, support, and 12 more developer resources.'
plans:
- name: Alt-X Plans Pricing
  plan_count: 4
  slug: alt-x-plans-pricing
random_paper: 6
score:
  band: emerging
  composite: 14.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.19
      facet: regulatory
      mean: 20.6
      score: 12.7
      weight: 0.15
    base: 15.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.8
  coverage:
    artifact_dirs: 9
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 12.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Alt-X Domain Security
  slug: alt-x-domain-security
  summary_line: TLSv1.3 · HSTS
slug: alt-x
tags:
- Company
- Financial Services
- Private Markets
- Pre-IPO
- Trading
- Excel Add-In
- Artificial Intelligence
- Financial Modeling
website: https://www.alt-x.co/
---
