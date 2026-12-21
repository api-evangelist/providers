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
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-20'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/houzeo/hosts/houzeo-hosts.yml
  title: ''
  type: Hosts
  url: hosts/houzeo-hosts.yml
- group: other
  href: https://artifacts.apis.io/houzeo/vendors/houzeo-vendors.yml
  title: ''
  type: Vendors
  url: vendors/houzeo-vendors.yml
- group: auth
  href: https://artifacts.apis.io/houzeo/security/houzeo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/houzeo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://equityzen.com/company/houzeo
coverage:
  checked: '2026-12-03'
  detail: Public website returns HTML with no OpenAPI/Swagger/GraphQL spec at standard locations.
  evidence:
  - status: 202
    url: https://www.houzeo.com/openapi.json
  - status: 0
    url: https://api.houzeo.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-03'
description: Houzeo provides a modern, cloud‑based platform that simplifies the process of buying, selling, and managing real‑estate assets. Their API enables developers to integrate property listings, transaction workflows, and ownership records into third‑party applications, offering endpoints for searching properties, retrieving detailed asset data, and automating escrow and title services. By exposing these capabilities through RESTful services, Houzeo aims to increase transparency and efficiency in the real‑estate market, supporting both institutional investors and individual buyers.
layout: provider
modified: '2026-12-03'
name: Houzeo
nav: Providers
network: true
overview: Houzeo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company.
random_paper: 26
score:
  band: minimal
  composite: 1.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 3.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 1.64
  coverage:
    artifact_dirs: 5
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.3
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 35.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
    - owner: catalog
      reason: venue_as_website
  previous_composite: 1.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/houzeo/houzeo-2026-12-08T215149.png
security:
- kind: domain-security
  name: Houzeo Domain Security
  slug: houzeo-domain-security
  summary_line: TLSv1.3 · DMARC
slug: houzeo
tags:
- Company
website: https://equityzen.com/company/houzeo
---
