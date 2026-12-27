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
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/goodwrx/hosts/goodwrx-hosts.yml
  title: ''
  type: Hosts
  url: hosts/goodwrx-hosts.yml
- group: company
  title: ''
  type: Blog
  url: https://goodwrx.com/blog/
- group: auth
  href: https://artifacts.apis.io/goodwrx/security/goodwrx-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/goodwrx-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://goodwrx.com/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://goodwrx.com/
  - status: 200
    url: https://www.nasdaqprivatemarket.com/
  reason: no-developer-program
  state: none
created: '2026-12-02'
description: Goodwrx provides an on-demand staffing and workforce management platform that helps businesses quickly fill open shifts with qualified workers while offering W2 benefits and flexible scheduling for temporary staff. The solution streamlines administrative tasks, reduces turnover, and improves productivity for both employers and workers, positioning Goodwrx as a modern workforce marketplace.
layout: provider
modified: '2026-12-02'
name: Goodwrx
nav: Providers
network: true
overview: 'Goodwrx is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Staffing, Workforce, On-Demand, Software-as-a-Service, and Human Resources.


  Goodwrx''s developer surface includes engineering blog and 3 more developer resources.'
random_paper: 18
score:
  band: minimal
  composite: 2.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.49
      facet: regulatory
      mean: 18.8
      score: 2.2
      weight: 0.15
    base: 4.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.43
  coverage:
    artifact_dirs: 10
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 44.6
    operational_transparency: 0.0
  previous_composite: 2.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/goodwrx/goodwrx-2026-12-08T212924.png
security:
- kind: domain-security
  name: Goodwrx Domain Security
  slug: goodwrx-domain-security
  summary_line: TLSv1.3 · DMARC
slug: goodwrx
tags:
- Staffing
- Workforce
- On-Demand
- Software-as-a-Service
- Human Resources
- Platform
website: https://goodwrx.com/
---
