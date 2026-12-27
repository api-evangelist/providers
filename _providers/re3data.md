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
- description: Programmatic access to repository records via the re3data API.
  name: re3data API
  slug: re3data-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/re3data/hosts/re3data-hosts.yml
  title: ''
  type: Hosts
  url: hosts/re3data-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.re3data.org/terms
- group: company
  title: ''
  type: Blog
  url: https://blog.re3data.org/
- group: auth
  href: https://artifacts.apis.io/re3data/security/re3data-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/re3data-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.re3data.org
- group: commercial
  href: https://artifacts.apis.io/re3data/terms/re3data-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/re3data-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/re3data/eligibility/re3data-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/re3data-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/re3data/data-license/re3data-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/re3data-data-license.yml
coverage:
  checked: '2026-10-14'
  detail: OpenAPI spec not found at https://api.re3data.org/openapi.json (404)
  evidence:
  - status: 404
    url: https://api.re3data.org/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-14'
description: re3data.org is a global registry of research data repositories, providing structured metadata and a searchable catalog of repositories across disciplines. It offers an API for programmatic access to repository records, supporting open science and data discovery. The platform also supplies documentation, schemas, and analytics to help researchers locate and reuse data assets worldwide.
layout: provider
modified: '2026-10-14'
name: re3data
nav: Providers
network: true
overview: 're3data is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Data, Registry, Open Science, and Metadata.


  re3data''s developer surface includes engineering blog and 7 more developer resources.'
random_paper: 36
score:
  band: minimal
  composite: 8.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 15.1
      score: 4.8
      weight: 0.15
    base: 10.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.57
  coverage:
    artifact_dirs: 11
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 62.5
    operational_transparency: 0.0
  previous_composite: 8.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/re3data/re3data-2026-11-03T142016.png
security:
- kind: domain-security
  name: re3data Domain Security
  slug: re3data-domain-security
  summary_line: TLSv1.3
slug: re3data
tags:
- Company
- Data
- Registry
- Open Science
- Metadata
- Research
website: https://www.re3data.org
---
