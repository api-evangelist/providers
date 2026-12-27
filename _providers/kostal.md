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
- description: KOSTAL provides photovoltaic inverter, energy management and storage solutions; documentation is static HTML without machine‑readable specs.
  name: Kostal Solar API
  slug: kostal-solar-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/kostal/hosts/kostal-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kostal-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.kostal-solar-electric.com/de/ueber-uns/news/
- group: auth
  href: https://artifacts.apis.io/kostal/security/kostal-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kostal-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kostal-solar-electric.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.kostal-solar-electric.com/de/datenschutz/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.kostal-solar-electric.com/de/impressum/
- group: company
  title: ''
  type: Blog
  url: https://news.kostal.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.kostal-solar-electric.com/de/
- group: operate
  title: ''
  type: Support
  url: https://www.kostal-solar-electric.com/de/service-support/
coverage:
  checked: '2026-11-17'
  detail: Documentation pages are static HTML with no machine‑readable OpenAPI, GraphQL, AsyncAPI, gRPC or WSDL specifications.
  evidence:
  - status: 200
    url: https://www.kostal-solar-electric.com/de/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-16'
description: KOSTAL Solar Electric GmbH develops and manufactures photovoltaic inverters, battery storage systems, and energy management solutions for residential and commercial customers. Based in Germany, the company emphasizes Made in Germany quality, offering a portfolio that includes solar inverters, wallboxes, battery systems, and integrated solar solutions. Their products focus on reliable energy generation, storage, and smart control, supporting both private homes and businesses in transitioning to renewable energy.
layout: provider
modified: '2026-11-16'
name: KOSTAL Solar Electric
nav: Providers
network: true
overview: 'KOSTAL Solar Electric is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Solar, Inverters, Energy Storage, and Germany.


  KOSTAL Solar Electric''s developer surface includes engineering blog, documentation, support, and 6 more developer resources.'
random_paper: 14
score:
  band: emerging
  composite: 11.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 13.2
      score: 8.1
      weight: 0.15
    base: 12.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.44
  coverage:
    artifact_dirs: 10
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 11.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 8.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kostal/kostal-2026-12-08T223411.png
security:
- kind: domain-security
  name: KOSTAL Solar Electric Domain Security
  slug: kostal-domain-security
  summary_line: TLSv1.3 · HSTS
slug: kostal
tags:
- Company
- Solar
- Inverters
- Energy Storage
- Germany
website: https://kostal-solar-electric.com/
---
