---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
- description: Bond API by ISIN REST JSON providing bond prices, yields, Z‑spreads, ratings and cash flows.
  name: Bond API
  slug: bond-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/bondbyisin-com/plans/bondbyisin-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bondbyisin-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/bondbyisin-com/conformance/bondbyisin-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bondbyisin-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/bondbyisin-com/hosts/bondbyisin-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bondbyisin-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/bondbyisin-com/vendors/bondbyisin-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bondbyisin-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://bondbyisin.com/login
- group: auth
  href: https://artifacts.apis.io/bondbyisin-com/security/bondbyisin-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bondbyisin-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bondbyisin.com
- group: docs
  title: ''
  type: Documentation
  url: https://bondbyisin.com/api
- group: commercial
  title: ''
  type: Pricing
  url: https://bondbyisin.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bondbyisin.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bondbyisin.com/privacy-policy
- group: operate
  title: ''
  type: Contact
  url: https://bondbyisin.com/contact
coverage:
  checked: '2026-12-13'
  detail: API documentation page renders via JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://bondbyisin.com/api
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-13'
description: 'BondByIsin is a company surfaced via the API Evangelist harvest backlog (source: new-submission) and added to the network as a stub for full-pipeline profiling.'
layout: provider
modified: '2026-12-13'
name: BondByIsin
nav: Providers
network: true
overview: 'BondByIsin is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Finance, Fixed Income, Bonds, and Data.


  BondByIsin''s developer surface includes documentation, pricing, and 10 more developer resources.'
plans:
- name: BondByIsin Plans Pricing
  plan_count: 1
  slug: bondbyisin-com-plans-pricing
random_paper: 37
score:
  band: emerging
  composite: 20.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.16
      facet: regulatory
      mean: 15.1
      score: 16.2
      weight: 0.15
    base: 20.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.21
  coverage:
    artifact_dirs: 7
    catalog_earned: 38.0
    catalog_earned_first_party: 8.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 53.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.2
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: BondByIsin Domain Security
  slug: bondbyisin-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bondbyisin-com
tags:
- Company
- Finance
- Fixed Income
- Bonds
- Data
website: https://bondbyisin.com
---
