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
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/pylonump-com/plans/pylonump-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pylonump-com-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/pylonump-com/hosts/pylonump-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/pylonump-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/pylonump-com/vendors/pylonump-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/pylonump-com-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/pylonump
- group: auth
  href: https://artifacts.apis.io/pylonump-com/security/pylonump-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pylonump-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pylonump.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://pylonump.com/pricing/
- group: company
  title: ''
  type: Blog
  url: https://pylonump.com/blog/
coverage:
  checked: '2026-12-23'
  detail: pylonump.com is a marketing site for a smart-metering Utility Management Platform sold via demo request and quotes; it links no docs or developer pages, /docs, /llms.txt and /robots.txt 404, docs.pylonump.com and api.pylonump.com do not resolve, and github.com/pylonump has no public repos.
  evidence:
  - status: 200
    url: https://pylonump.com/
  - status: 404
    url: https://pylonump.com/docs
  - status: 404
    url: https://pylonump.com/llms.txt
  - status: no-response
    url: https://docs.pylonump.com/
  - status: 200
    url: https://api.github.com/orgs/pylonump/repos
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Pylon is a Cairo/Giza, Egypt-based utility technology company founded in 2017 that builds a Utility Management Platform (UMP) for electricity and water utilities in emerging markets, combining smart meters, a vendor-independent head-end system, losses reduction analytics, revenue collection and billing, and load management, plus an Energy Management System for large energy consumers. It sells the platform as a licence, as Smart Meter as a Service, or as SaaS. No public developer API or documentation is published.
layout: provider
modified: '2026-12-23'
name: Pylon
nav: Providers
network: true
overview: 'Pylon is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Utilities, Smart Metering, Energy Management, and Water.


  Pylon''s developer surface includes pricing, engineering blog, and 6 more developer resources.'
plans:
- name: Pylon Plans Pricing
  plan_count: 3
  slug: pylonump-com-plans-pricing
random_paper: 24
score:
  band: minimal
  composite: 8.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.84
      facet: regulatory
      mean: 13.2
      score: 0.9
      weight: 0.15
    base: 10.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.8
  coverage:
    artifact_dirs: 6
    catalog_earned: 37.0
    catalog_earned_first_party: 12.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 44.6
    operational_transparency: 4.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 0.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Pylon Domain Security
  slug: pylonump-com-domain-security
  summary_line: no transport/DNS hardening detected
slug: pylonump-com
tags:
- Company
- Utilities
- Smart Metering
- Energy Management
- Water
- Electricity
- Emerging Markets
website: https://pylonump.com/
---
