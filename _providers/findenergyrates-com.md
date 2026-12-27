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
    protected_resource_metadata: documented
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 4.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/findenergyrates-com/plans/findenergyrates-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/findenergyrates-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/findenergyrates-com/llms/findenergyrates-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/findenergyrates-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/findenergyrates-com/well-known/findenergyrates-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/findenergyrates-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/findenergyrates-com/hosts/findenergyrates-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/findenergyrates-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://findenergyrates.com/terms
- group: operate
  title: ''
  type: Support
  url: https://findenergyrates.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://findenergyrates.com/privacy
- group: start
  title: ''
  type: Login
  url: https://findenergyrates.com/signin
- group: start
  title: ''
  type: DeveloperPortal
  url: https://findenergyrates.com/developers/mcp
- group: auth
  href: https://artifacts.apis.io/findenergyrates-com/security/findenergyrates-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/findenergyrates-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://findenergyrates.com/
- group: docs
  title: ''
  type: Documentation
  url: https://findenergyrates.com/resources
- group: start
  title: ''
  type: GettingStarted
  url: https://findenergyrates.com/compare-rates
- group: company
  title: ''
  type: About
  url: https://findenergyrates.com/about
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://findenergyrates.com/mcp
  - status: 200
    url: https://findenergyrates.com/
  reason: partner-login
  state: gated
created: '2026-11-08'
description: Find Energy Rates helps consumers compare electricity rates across multiple providers by ZIP code, offering real-time offers and tools to lower bills. The platform aggregates rates from Texas, Ohio, Massachusetts, Illinois and more, providing detailed plan information, pricing, and savings calculators to assist homeowners and businesses in selecting the best energy plan.
image: https://findenergyrates.com/form-background.jpg
layout: provider
modified: '2026-11-08'
name: Find Energy Rates
nav: Providers
network: true
overview: 'Find Energy Rates is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Energy, Utilities, Comparison, Consumer, and Rates.


  Find Energy Rates'' developer surface includes support, documentation, getting-started guide, and 11 more developer resources.'
plans:
- name: Find Energy Rates Plans Pricing
  plan_count: 1
  slug: findenergyrates-com-plans-pricing
random_paper: 14
score:
  band: emerging
  composite: 20.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.61
      facet: regulatory
      mean: 13.2
      score: 9.1
      weight: 0.15
    base: 21.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.85
  coverage:
    artifact_dirs: 8
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 20.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 9.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Find Energy Rates Domain Security
  slug: findenergyrates-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: findenergyrates-com
tags:
- Energy
- Utilities
- Comparison
- Consumer
- Rates
website: https://findenergyrates.com/
---
