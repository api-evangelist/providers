---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 5.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/liquidstack/plans/liquidstack-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/liquidstack-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/liquidstack/rate-limits/liquidstack-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/liquidstack-rate-limits.yml
- group: company
  title: ''
  type: Website
  url: https://liquidstack.com/
- group: other
  title: ''
  type: ParentCompany
  url: https://www.tranetechnologies.com/
- group: company
  title: ''
  type: Blog
  url: https://liquidstack.com/blog
- group: operate
  title: ''
  type: Support
  url: https://liquidstack.com/contact-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://liquidstack.com/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://liquidstack.com/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/liquidstack/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/liquid_stack
- group: agent
  href: https://artifacts.apis.io/liquidstack/llms/liquidstack-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/liquidstack-llms.txt
- group: auth
  href: https://artifacts.apis.io/liquidstack/security/liquidstack-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/liquidstack-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/liquidstack/terms/liquidstack-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/liquidstack-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/liquidstack/privacy/liquidstack-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/liquidstack-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/liquidstack/eligibility/liquidstack-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/liquidstack-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/liquidstack/data-license/liquidstack-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/liquidstack-data-license.yml
coverage:
  checked: '2026-08-25'
  detail: LiquidStack sells liquid cooling hardware and services, not software — its own published page sitemap lists 31 pages with no developer, docs or API path, and the only API it documents is a native MODBUS TCP/IP or RESTful management interface embedded in its CDUs, reachable only at the unit's address on a customer's network.
  evidence:
  - status: 200
    url: https://web.archive.org/web/20251127160657/https://liquidstack.com/page-sitemap1.xml
  - status: 202
    url: https://liquidstack.com/.well-known/api-catalog
  - status: 404
    url: https://api.github.com/orgs/liquidstack
  reason: no-developer-program
  state: none
created: '2026-08-25'
description: 'LiquidStack is a data center liquid cooling company that designs, manufactures and services direct-to-chip and immersion cooling systems for AI, hyperscale, high performance computing, edge/5G and cryptocurrency workloads. Its product line spans direct-to-chip coolant distribution units — the CDU-1MW at up to 1,350kW of cooling at N+1 and the modular GigaModular CDU-10MW platform — alongside single-phase and two-phase immersion DataTank systems rated to 252kW, plus full lifecycle services covering consulting, installation, training and maintenance. The company spun out of Bitfury in 2021, raised $20 million from Tiger Global, is headquartered in Carrollton, Texas with engineering, R&D and manufacturing operations in Texas and Hong Kong, and was acquired by Trane Technologies in a deal completed in March 2026. LiquidStack sells capital equipment and services rather than software: it operates no developer program and publishes no public API, specification, SDK or developer portal.
  The only machine interface it documents is embedded in the hardware — its CDUs ship with native MODBUS TCP/IP or a RESTful API, plus BACnet/IP and SNMP, for remote management from a customer''s own building or data center management system.'
image: https://liquidstack.com/content/uploads/2021/03/liquid-stack-logo.svg
layout: provider
modified: '2026-08-25'
name: LiquidStack
nav: Providers
network: true
overview: 'LiquidStack is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Data Center, Liquid Cooling, Immersion Cooling, and Thermal Management.


  LiquidStack''s developer surface includes engineering blog, support, and 14 more developer resources.'
plans:
- name: LiquidStack Plans Pricing
  plan_count: 0
  slug: liquidstack-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 0
  name: LiquidStack Rate Limits
  slug: liquidstack-rate-limits
score:
  band: minimal
  composite: 6.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.71
      facet: regulatory
      mean: 13.2
      score: 1.8
      weight: 0.15
    base: 8.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.39
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 6.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 1.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/liquidstack/liquidstack-2026-09-02T150307.png
security:
- kind: domain-security
  name: LiquidStack Domain Security
  slug: liquidstack-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: liquidstack
tags:
- Company
- Data Center
- Liquid Cooling
- Immersion Cooling
- Thermal Management
- Infrastructure
- Hardware
- High Performance Computing
- Artificial Intelligence
- Energy Efficiency
- Sustainability
- Edge Computing
website: https://liquidstack.com/
---
