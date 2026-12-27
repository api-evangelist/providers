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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/nestingcalc-com/llms/nestingcalc-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nestingcalc-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/nestingcalc-com/well-known/nestingcalc-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nestingcalc-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/nestingcalc-com/hosts/nestingcalc-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nestingcalc-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/nestingcalc-com/vendors/nestingcalc-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nestingcalc-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/nestingcalc-com/security/nestingcalc-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nestingcalc-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nestingcalc.com/
- group: company
  title: ''
  type: About
  url: https://nestingcalc.com/about/
- group: operate
  title: ''
  type: Contact
  url: https://nestingcalc.com/contact/
- group: docs
  title: ''
  type: Guides
  url: https://nestingcalc.com/guides/
- group: other
  title: ''
  type: CaseStudies
  url: https://nestingcalc.com/case-studies/
- group: other
  title: ''
  type: Benchmarks
  url: https://nestingcalc.com/benchmarks/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nestingcalc.com/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nestingcalc.com/terms/
- group: other
  title: ''
  type: CookiePolicy
  url: https://nestingcalc.com/cookie-policy/
coverage:
  checked: '2026-11-19'
  detail: NestingCalc offers only a web UI with no public API or developer program.
  evidence:
  - status: 200
    url: https://nestingcalc.com/guides/
  reason: no-developer-program
  state: none
created: '2026-11-19'
description: NestingCalc provides a free, web‑based cutting optimizer and nesting calculator for bars, pipes, profiles and sheets. Users can create cutting plans directly in the browser without sign‑up or installation. The tool is offered by LVT COMMERCE LLC, based in Buffalo, Wyoming, and aims to improve material utilization for manufacturers and hobbyists alike.
image: https://nestingcalc.com/og-default.png
layout: provider
modified: '2026-11-19'
name: NestingCalc
nav: Providers
network: true
overview: NestingCalc is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Cutting, Nesting, Optimizer, Manufacturing, and Free.
random_paper: 7
score:
  band: minimal
  composite: 9.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 10.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.19
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 66.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 9.2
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
  name: NestingCalc Domain Security
  slug: nestingcalc-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: nestingcalc-com
tags:
- Cutting
- Nesting
- Optimizer
- Manufacturing
- Free
website: https://nestingcalc.com/
---
