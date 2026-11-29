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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.7
  scored_at: '2026-11-28'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/eorscope-com/plans/eorscope-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/eorscope-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/eorscope-com/llms/eorscope-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/eorscope-com-llms.txt
- group: other
  href: https://artifacts.apis.io/eorscope-com/hosts/eorscope-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/eorscope-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/eorscope-com/vendors/eorscope-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/eorscope-com-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://eorscope.com/pricing-changes/
- group: auth
  href: https://artifacts.apis.io/eorscope-com/security/eorscope-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eorscope-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://eorscope.com/
- group: other
  title: ''
  type: Sitemap
  url: https://eorscope.com/sitemap-index.xml
- group: company
  title: ''
  type: About
  url: https://eorscope.com/about/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://eorscope.com/
  reason: no-developer-program
  state: none
created: '2026-11-06'
description: EOR Scope offers a comprehensive Employer of Record cost calculator and comparison platform that aggregates official employer charges for 76 countries and dated EOR fees from 14 providers. Users can explore detailed breakdowns of statutory contributions, employer costs, and provider fees to accurately estimate monthly hiring expenses before engaging with a demo or service.
image: https://eorscope.com/og/home.png
layout: provider
modified: '2026-11-06'
name: EOR Scope
nav: Providers
network: true
overview: 'EOR Scope is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Employer of Record, Cost Calculator, International Hiring, Salary Comparison, and Human Resources.


  EOR Scope''s developer surface includes pricing and 8 more developer resources.'
plans:
- name: EOR Scope Plans Pricing
  plan_count: 14
  slug: eorscope-com-plans-pricing
random_paper: 6
score:
  band: minimal
  composite: 9.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.82
      facet: regulatory
      mean: 18.8
      score: 0.0
      weight: 0.15
    base: 12.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.52
  coverage:
    artifact_dirs: 9
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 0.0
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: EOR Scope Domain Security
  slug: eorscope-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: eorscope-com
tags:
- Employer of Record
- Cost Calculator
- International Hiring
- Salary Comparison
- Human Resources
website: https://eorscope.com/
---
