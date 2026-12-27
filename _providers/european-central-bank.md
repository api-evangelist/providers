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
- group: auth
  href: https://artifacts.apis.io/european-central-bank/well-known/european-central-bank-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/european-central-bank-www-security.txt
- group: agent
  href: https://artifacts.apis.io/european-central-bank/well-known/european-central-bank-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/european-central-bank-well-known.yml
- group: other
  href: https://artifacts.apis.io/european-central-bank/hosts/european-central-bank-hosts.yml
  title: ''
  type: Hosts
  url: hosts/european-central-bank-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://data.ecb.europa.eu/privacy-statement-ecb-data-portal
- group: company
  title: ''
  type: Newsroom
  url: https://www.ecb.europa.eu/press/calendars/statscal/html/index.en.html
- group: start
  title: ''
  type: Login
  url: https://data.ecb.europa.eu/user/login
- group: auth
  href: https://artifacts.apis.io/european-central-bank/security/european-central-bank-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/european-central-bank-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://data.ecb.europa.eu/
- group: docs
  title: ''
  type: Documentation
  url: https://data.ecb.europa.eu/help/api/overview
- group: company
  title: ''
  type: Blog
  url: https://data.ecb.europa.eu/ecb-data-blog
- group: operate
  title: ''
  type: Support
  url: https://data.ecb.europa.eu/help/api/overview
- group: other
  href: https://artifacts.apis.io/european-central-bank/privacy/european-central-bank-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/european-central-bank-privacy-policy.yml
coverage:
  checked: '2026-10-27'
  detail: The ECB Data Portal provides HTML documentation but no discoverable OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts.
  evidence:
  - status: 200
    url: https://data.ecb.europa.eu/help/api/overview
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-27'
description: The European Central Bank (ECB) Data Portal provides access to a wide range of statistical data, economic indicators, and financial datasets published by the ECB. It offers APIs and downloadable resources for researchers, analysts, and developers to integrate official euro area data into applications, dashboards, and analytical tools. The portal includes macroeconomic statistics, monetary policy information, and market data, supporting transparency and data-driven decision making.
layout: provider
modified: '2026-10-27'
name: ECB Data Portal
nav: Providers
network: true
overview: 'ECB Data Portal is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Banking, European Union, Economic Data, and Statistics.


  ECB Data Portal''s developer surface includes documentation, engineering blog, support, and 9 more developer resources.'
random_paper: 30
score:
  band: emerging
  composite: 11.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.53
      facet: regulatory
      mean: 20.4
      score: 10.2
      weight: 0.15
    base: 12.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.24
  coverage:
    artifact_dirs: 10
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 57.1
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 10.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/european-central-bank/european-central-bank-2026-11-03T131638.png
security:
- kind: domain-security
  name: ECB Data Portal Domain Security
  slug: european-central-bank-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: european-central-bank
tags:
- Finance
- Banking
- European Union
- Economic Data
- Statistics
- Open Data
website: https://data.ecb.europa.eu/
---
