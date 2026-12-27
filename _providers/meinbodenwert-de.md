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
- description: API provides access to property valuation data as described on the site.
  name: MeinBodenwert API
  slug: meinbodenwert-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/meinbodenwert-de/llms/meinbodenwert-de-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/meinbodenwert-de-llms.txt
- group: other
  href: https://artifacts.apis.io/meinbodenwert-de/hosts/meinbodenwert-de-hosts.yml
  title: ''
  type: Hosts
  url: hosts/meinbodenwert-de-hosts.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://meinbodenwert.de/status
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://meinbodenwert.de/datenschutz
- group: auth
  href: https://artifacts.apis.io/meinbodenwert-de/security/meinbodenwert-de-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/meinbodenwert-de-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://meinbodenwert.de/
coverage:
  checked: '2026-11-18'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL contracts were found on the provider's hosts.
  evidence:
  - status: unreachable
    url: https://api.meinbodenwert.de/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-18'
description: MeinBodenwert.de provides free access to official German property valuation data, allowing users to input an address and view land value, official plot size and estimated property value across multiple federal states. The service aggregates data from BORIS and ALKIS, offers a clear source citation, and operates without tracking or user accounts.
image: https://meinbodenwert.de/opengraph-image?fc91e7d472ea8ed7
layout: provider
modified: '2026-11-18'
name: MeinBodenwert.de
nav: Providers
network: true
overview: MeinBodenwert.de is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Real Estate, Data, Germany, Open Data, and Property Valuation.
random_paper: 1
score:
  band: minimal
  composite: 8.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.11
      facet: regulatory
      mean: 13.3
      score: 5.9
      weight: 0.15
    base: 9.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.88
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 64.3
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/meinbodenwert-de/meinbodenwert-de-2026-12-08T230648.png
security:
- kind: domain-security
  name: MeinBodenwert.de Domain Security
  slug: meinbodenwert-de-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: meinbodenwert-de
tags:
- Real Estate
- Data
- Germany
- Open Data
- Property Valuation
website: https://meinbodenwert.de/
---
