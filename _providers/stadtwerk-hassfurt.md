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
- description: Provides access to customer portal and utility data, referenced from the developer portal. No public machine‑readable contract was found.
  name: Stadtwerk Hassfurt API
  slug: stadtwerk-hassfurt-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/stadtwerk-hassfurt/hosts/stadtwerk-hassfurt-hosts.yml
  title: ''
  type: Hosts
  url: hosts/stadtwerk-hassfurt-hosts.yml
- group: other
  href: https://artifacts.apis.io/stadtwerk-hassfurt/vendors/stadtwerk-hassfurt-vendors.yml
  title: ''
  type: Vendors
  url: vendors/stadtwerk-hassfurt-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://stwhas.de/category/news/
- group: start
  title: ''
  type: Login
  url: https://kundenportal.stwhas.de/login
- group: auth
  href: https://artifacts.apis.io/stadtwerk-hassfurt/security/stadtwerk-hassfurt-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stadtwerk-hassfurt-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://stwhas.de/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://kundenportal.stwhas.de/
- group: operate
  title: ''
  type: Support
  url: https://stwhas.de/kontaktformulare/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://stwhas.de/datenschutz/
coverage:
  checked: '2026-11-17'
  detail: The provider's developer portal and documentation contain no publicly accessible OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract.
  evidence:
  - status: 401
    url: https://dashboard.stwhas.de/api/graphql
  - status: 200
    url: https://kundenportal.stwhas.de/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-16'
description: Stadtwerk Hassfurt GmbH is a municipal utility serving the town of Haßfurt in Bavaria, Germany. It provides electricity, gas, water, and heat to residential and business customers, emphasizing reliable, fair, and locally sourced energy. The company also offers digital services such as a customer portal, tariff information, and sustainability projects, and publishes detailed information about its services, tariffs, and regulatory compliance on its website.
layout: provider
modified: '2026-11-16'
name: Stadtwerk Hassfurt
nav: Providers
network: true
overview: 'Stadtwerk Hassfurt is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Energy, Utilities, Municipal, Germany, and Bavaria.


  Stadtwerk Hassfurt''s developer surface includes support and 8 more developer resources.'
random_paper: 30
score:
  band: minimal
  composite: 8.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.37
      facet: regulatory
      mean: 13.2
      score: 4.1
      weight: 0.15
    base: 10.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.94
  coverage:
    artifact_dirs: 9
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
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
  previous_composite: 8.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 4.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Stadtwerk Hassfurt Domain Security
  slug: stadtwerk-hassfurt-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: stadtwerk-hassfurt
tags:
- Energy
- Utilities
- Municipal
- Germany
- Bavaria
- Company
website: https://stwhas.de/
---
