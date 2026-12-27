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
    cli: quarter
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
  score: 1.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Provides access to European energy datasets via the Clarigrid platform. Documentation is at the developer portal.
  name: Clarigrid API
  slug: clarigrid-api
artifact_total: 2
common:
- group: build
  href: https://artifacts.apis.io/clarigrid-energy/cli/clarigrid-energy-cli.yml
  title: ''
  type: CLI
  url: cli/clarigrid-energy-cli.yml
- group: other
  href: https://artifacts.apis.io/clarigrid-energy/hosts/clarigrid-energy-hosts.yml
  title: ''
  type: Hosts
  url: hosts/clarigrid-energy-hosts.yml
- group: other
  href: https://artifacts.apis.io/clarigrid-energy/vendors/clarigrid-energy-vendors.yml
  title: ''
  type: Vendors
  url: vendors/clarigrid-energy-vendors.yml
- group: build
  href: https://artifacts.apis.io/clarigrid-energy/packages/clarigrid-energy-packages.yml
  title: ''
  type: SDKs
  url: packages/clarigrid-energy-packages.yml
- group: build
  href: https://artifacts.apis.io/clarigrid-energy/packages/clarigrid-energy-packages.yml
  title: ''
  type: Packages
  url: packages/clarigrid-energy-packages.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.clarigrid.energy/us/privacy
- group: auth
  href: https://artifacts.apis.io/clarigrid-energy/security/clarigrid-energy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clarigrid-energy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://clarigrid.energy/
- group: other
  href: https://artifacts.apis.io/clarigrid-energy/privacy/clarigrid-energy-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/clarigrid-energy-privacy-policy.yml
coverage:
  checked: '2026-11-04'
  detail: Documentation pages are rendered via JavaScript and no machine‑readable OpenAPI spec was found.
  evidence:
  - status: 200
    url: https://www.clarigrid.energy/auth?mode=signup&market=us
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-03'
description: Clarigrid provides a standardized, developer‑friendly catalog of trusted U.S. federal, grid‑operator and global energy datasets. It aggregates data from agencies, grid operators, weather services and research organizations, offering clean, trusted American energy data in one place for researchers, climate‑tech teams, consultants and energy companies.
image: https://www.clarigrid.energy/og-image-us.png
layout: provider
modified: '2026-11-03'
name: Clarigrid
nav: Providers
network: true
overview: 'Clarigrid is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Energy Data, Datasets, Python SDK, Electricity Prices, and Weather.


  Clarigrid''s developer surface includes CLI and 8 more developer resources.'
random_paper: 0
score:
  band: minimal
  composite: 10.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 13.2
      score: 5.0
      weight: 0.15
    base: 11.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.3
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 10.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 5.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Clarigrid Domain Security
  slug: clarigrid-energy-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: clarigrid-energy
tags:
- Energy Data
- Datasets
- Python SDK
- Electricity Prices
- Weather
- Climate
- Emissions
website: https://clarigrid.energy/
---
