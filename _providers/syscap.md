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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://syscap.com.mx
- group: start
  title: ''
  type: Login
  url: https://web.syscap.com.mx/login
- group: operate
  title: ''
  type: Support
  url: https://syscap.com.mx/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://syscap.com.mx/aviso_de_privacidad_soluciones_hexagono.pdf
- group: auth
  href: https://artifacts.apis.io/syscap/security/syscap-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/syscap-domain-security.yml
created: '2026-07-17'
description: Syscap is a Monterrey-based Mexican financial technology company that provides a private-credit and funding-management platform for non-bank financial intermediaries (SOFOMs and financieras). Its software helps loan originators manage funding lines, organize documentation, automate tax compliance, generate amortization tables and electronic signatures, and give funders a 24/7 transparency portal with balance reports and transaction tracking. More than 140 financial institutions across Mexico use Syscap to manage private debt. The company operates a web application and a mobile app; it does not publish a public API, developer portal, or API documentation.
image: https://syscap.com.mx/_nuxt/img/logo.69fd70d.webp
layout: provider
modified: '2026-07-21'
name: Syscap
nav: Providers
network: true
overview: 'Syscap is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Financial Services, Fintech, Private Credit, and Lending.


  Syscap''s developer surface includes support and 4 more developer resources.'
random_paper: 19
score:
  band: minimal
  composite: 5.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 6.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.01
  coverage:
    artifact_dirs: 4
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - mexico
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 5.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/syscap/syscap-2026-09-02T161643.png
security:
- kind: domain-security
  name: Syscap Domain Security
  slug: syscap-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: syscap
tags:
- Company
- Financial Services
- Fintech
- Private Credit
- Lending
- Mexico
- Software-as-a-Service
- Funding Management
website: https://syscap.com.mx
---
