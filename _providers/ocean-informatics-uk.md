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
- group: other
  href: https://artifacts.apis.io/ocean-informatics-uk/hosts/ocean-informatics-uk-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ocean-informatics-uk-hosts.yml
- group: other
  href: https://artifacts.apis.io/ocean-informatics-uk/vendors/ocean-informatics-uk-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ocean-informatics-uk-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://oceanhealthsystems.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://oceanhealthsystems.com/media/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/OceanHealthSystems
- group: auth
  href: https://artifacts.apis.io/ocean-informatics-uk/security/ocean-informatics-uk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ocean-informatics-uk-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://oceanhealthsystems.com
coverage:
  checked: '2026-11-30'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were discovered despite probing known hosts and documentation links.
  evidence:
  - status: 200
    url: https://oceanhealthsystems.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-30'
description: Ocean Health Systems, trading as Ocean Informatics Pty Ltd, provides clinical data integration solutions that enable healthcare organisations to govern, scale and share health information using open standards. Based in Australia and the UK, the company offers a suite of products including a Clinical Knowledge Manager, Immunize, Surveillance, and tools for archetype editing and template design, helping clients turn complex health data into actionable intelligence.
image: https://oceanhealthsystems.com/wp-content/uploads/2023/09/Asset-33@300x-e1695112566701.png
layout: provider
modified: '2026-11-30'
name: Ocean Health Systems
nav: Providers
network: true
overview: Ocean Health Systems is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Clinical Data, Standards, and Integration.
random_paper: 15
score:
  band: minimal
  composite: 6.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 12.1
      score: 3.9
      weight: 0.15
    base: 7.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.09
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 6.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 3.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Ocean Health Systems Domain Security
  slug: ocean-informatics-uk-domain-security
  summary_line: TLSv1.3 · DMARC
slug: ocean-informatics-uk
tags:
- Company
- Health
- Clinical Data
- Standards
- Integration
website: https://oceanhealthsystems.com
---
