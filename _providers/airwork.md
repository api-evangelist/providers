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
- description: Airwork provides on-demand staffing services; the API is not publicly documented.
  name: Airwork API
  slug: airwork-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/airwork/plans/airwork-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/airwork-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/airwork/conformance/airwork-conformance.yml
  title: ''
  type: Conformance
  url: conformance/airwork-conformance.yml
- group: agent
  href: https://artifacts.apis.io/airwork/llms/airwork-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/airwork-llms.txt
- group: other
  href: https://artifacts.apis.io/airwork/hosts/airwork-hosts.yml
  title: ''
  type: Hosts
  url: hosts/airwork-hosts.yml
- group: other
  href: https://artifacts.apis.io/airwork/vendors/airwork-vendors.yml
  title: ''
  type: Vendors
  url: vendors/airwork-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.airworkhq.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.airworkhq.com/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://www.airworkhq.com/guides/on-demand-staffing-gta
- group: company
  title: ''
  type: Blog
  url: https://www.airworkhq.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.airworkhq.com/account-setup-for-companies
- group: auth
  href: https://artifacts.apis.io/airwork/security/airwork-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/airwork-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.airworkhq.com
coverage:
  checked: '2026-12-08'
  detail: Pricing page provides HTML docs but no OpenAPI or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://www.airworkhq.com/pricing
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-07'
description: Airwork is a Y Combinator‑backed on‑demand staffing platform serving the Greater Toronto Area and Ottawa. It connects businesses with the top 5 % of hourly workers for warehouse, event, hospitality, manufacturing and general labour roles, handling interviewing, scheduling, payroll and WSIB coverage, and charging a flat 30 % platform fee.
image: https://www.airworkhq.com/images/photos/forklift.webp
layout: provider
modified: '2026-12-07'
name: Airwork
nav: Providers
network: true
overview: 'Airwork is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Staffing, On-Demand, Workforce, and Y Combinator.


  Airwork''s developer surface includes pricing, documentation, engineering blog, getting-started guide, and 8 more developer resources.'
plans:
- name: Airwork Plans Pricing
  plan_count: 1
  slug: airwork-plans-pricing
random_paper: 7
score:
  band: emerging
  composite: 19.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 15.1
      score: 11.7
      weight: 0.15
    base: 20.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.56
  coverage:
    artifact_dirs: 11
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 64.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 19.6
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Airwork Domain Security
  slug: airwork-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: airwork
tags:
- Company
- Staffing
- On-Demand
- Workforce
- Y Combinator
- Canada
website: https://www.airworkhq.com
---
