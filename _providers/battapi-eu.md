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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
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
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 22.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: BattAPI Agentic Access
  operation_count: 1
  slug: battapi-eu-agentic-access
  summary_line: 1 operation
api_count: 2
apis:
- baseURL: https://battapi.eu
  baseurl_source: declared
  description: One fictional battery model per request
  name: BattAPI Import API
  slug: battapi-eu-import-api
- baseURL: https://battapi.eu
  baseurl_source: declared
  description: The Validate API from BattAPI, for validate.
  name: BattAPI Validate API
  slug: battapi-eu-validate-api
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/battapi-eu/agentic-access/battapi-eu-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/battapi-eu-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/battapi-eu/rules/battapi-eu-rules.yml
  title: ''
  type: Spectral
  url: rules/battapi-eu-rules.yml
- group: design
  href: https://artifacts.apis.io/battapi-eu/conformance/battapi-eu-conformance.yml
  title: ''
  type: Conformance
  url: conformance/battapi-eu-conformance.yml
- group: agent
  href: https://artifacts.apis.io/battapi-eu/well-known/battapi-eu-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/battapi-eu-well-known.yml
- group: other
  href: https://artifacts.apis.io/battapi-eu/hosts/battapi-eu-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/battapi-eu-hosts.yml
- group: other
  href: https://artifacts.apis.io/battapi-eu/vendors/battapi-eu-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/battapi-eu-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://cloud.battapi.eu/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.battapi.eu/
- group: auth
  href: https://artifacts.apis.io/battapi-eu/security/battapi-eu-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/battapi-eu-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://battapi.eu/
- group: docs
  title: ''
  type: Documentation
  url: https://battapi.eu/docs
- group: docs
  title: ''
  type: APIReference
  url: https://battapi.eu/openapi.json
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/rental-c5983bbb-6718767/battapi-eu-battery-passport-api/collection/60976437-69bebcdf-6a0a-4b47-8ccd-2a73d6528dde
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/rental-dot/battapi-sdk
- group: commercial
  title: ''
  type: Pricing
  url: https://battapi.eu/preise
- group: commercial
  title: ''
  type: TermsOfService
  url: https://battapi.eu/impressum
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://battapi.eu/datenschutz
created: '2026-12-21'
description: BattAPI provides a self‑service REST API that enables manufacturers and distributors to create, manage and verify digital battery passports required by the EU Battery Regulation 2023/1542. The platform offers GS1 Digital Link resolution, QR‑code generation, and data validation tools for e‑bike, e‑scooter, PV‑storage and caravan battery serial numbers. Users can test data sheets, access a pilot sandbox, and retrieve pricing information without needing an account, supporting compliance checks across the European market.
image: https://battapi.eu/assets/pilot-bike-de-32.png
layout: provider
modified: '2026-12-21'
name: BattAPI
nav: Providers
network: true
overview: 'BattAPI publishes 2 API contracts indexed on the [APIs.io](https://apis.io/) network: Import API and Validate API. Tagged areas include E-Bikes, E-Scooter, and Caravan.


  The BattAPI catalog on APIs.io includes 1 Spectral governance ruleset.


  BattAPI''s developer surface includes documentation, API reference, pricing, and 14 more developer resources.'
random_paper: 4
rules:
- authorship: generated
  effective_rule_count: 73
  extends:
  - spectral:oas
  name: BattAPI API Rules
  rule_count: 32
  severity_counts:
    error: 30
    hint: 0
    info: 1
    warn: 1
  slug: battapi-eu-rules
score:
  band: thin
  composite: 34.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 35.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.86
  coverage:
    artifact_dirs: 13
    catalog_earned: 36.5
    catalog_earned_first_party: 0.0
    catalog_gap: 78.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 36.2
    contract_governance: 18.2
    contract_quality: 46.3
    developer_ergonomics: 30.2
    discoverability: 75.0
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: BattAPI Domain Security
  slug: battapi-eu-domain-security
  summary_line: TLSv1.3 · DMARC
slug: battapi-eu
tags:
- E-Bikes
- E-Scooter
- Caravan
website: https://battapi.eu/
---
