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
api_count: 1
apis:
- description: Hourly usage energy report for Srp customers
  name: Srp Energy
  slug: srp-energy
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/srp-energy/hosts/srp-energy-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/srp-energy-hosts.yml
- group: other
  href: https://artifacts.apis.io/srp-energy/vendors/srp-energy-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/srp-energy-vendors.yml
- group: build
  href: https://artifacts.apis.io/srp-energy/packages/srp-energy-packages.yml
  title: ''
  type: SDKs
  url: packages/srp-energy-packages.yml
- group: build
  href: https://artifacts.apis.io/srp-energy/packages/srp-energy-packages.yml
  title: ''
  type: Packages
  url: packages/srp-energy-packages.yml
- group: auth
  href: https://artifacts.apis.io/srp-energy/security/srp-energy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/srp-energy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://srpenergy-api-client-python.readthedocs.io/en/latest/api.html
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
coverage:
  checked: '2026-12-20'
  detail: Documentation requires authentication and provides no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://srpenergy-api-client-python.readthedocs.io/en/latest/api.html
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-05-28'
description: Hourly usage energy report for Srp customers
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/srp-energy.png
layout: provider
modified: '2026-05-28'
name: Srp Energy
nav: Providers
network: true
overview: Srp Energy is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Environment, Public APIs, Energy Usage, API, and Hourly Data - Environment - Public APIs.
random_paper: 36
score:
  band: minimal
  composite: 6.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.69
      facet: regulatory
      mean: 13.2
      score: 1.9
      weight: 0.15
    base: 8.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.39
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 2.5
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 3.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 1.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/srp-energy/srp-energy-2026-06-20T194434.png
security:
- kind: domain-security
  name: Srp Energy Domain Security
  slug: srp-energy-domain-security
  summary_line: TLSv1.3 · HSTS
slug: srp-energy
tags:
- Environment
- Public APIs
- Energy Usage
- API
- Hourly Data - Environment - Public APIs
website: https://srpenergy-api-client-python.readthedocs.io/en/latest/api.html
---
