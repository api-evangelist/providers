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
api_count: 1
apis:
- description: RateZip provides financial product rate data via its web platform. Documentation is at https://www.ratezip.com/mcp. No machine‑readable contract was found.
  name: RateZip API
  slug: ratezip-api
artifact_total: 2
common:
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ratezip.com/privacy-and-security
- group: agent
  href: https://artifacts.apis.io/ratezip-com/llms/ratezip-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ratezip-com-llms.txt
- group: other
  href: https://artifacts.apis.io/ratezip-com/hosts/ratezip-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ratezip-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/ratezip-com/vendors/ratezip-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ratezip-com-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.ratezip.com/news
- group: start
  title: ''
  type: GettingStarted
  url: https://mcp.ratezip.com/grok
- group: auth
  href: https://artifacts.apis.io/ratezip-com/security/ratezip-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ratezip-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ratezip.com/
- group: company
  title: ''
  type: About
  url: https://www.ratezip.com/about-us
- group: company
  title: ''
  type: Blog
  url: https://www.ratezip.com/blog
- group: docs
  title: ''
  type: Documentation
  url: https://www.ratezip.com/mcp
created: '2026-11-22'
description: RateZip provides a consumer‑focused platform that aggregates and compares financial product rates such as mortgages, savings accounts, CDs, auto and home insurance, and personal loans. Since 2007 it offers calculators, guides, and data visualizations to help users find the best rates across 200+ programs and 50 states, with real‑time updates and AI integration.
layout: provider
modified: '2026-11-22'
name: RateZip
nav: Providers
network: true
overview: 'RateZip is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Rates, Comparison, Mortgage, and Insurance.


  RateZip''s developer surface includes getting-started guide, engineering blog, documentation, and 8 more developer resources.'
random_paper: 11
score:
  band: minimal
  composite: 10.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.7
      facet: regulatory
      mean: 16.6
      score: 5.3
      weight: 0.15
    base: 12.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.92
  coverage:
    artifact_dirs: 8
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 62.5
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 5.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: RateZip Domain Security
  slug: ratezip-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ratezip-com
tags:
- Finance
- Rates
- Comparison
- Mortgage
- Insurance
website: https://www.ratezip.com/
---
