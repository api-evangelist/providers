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
  href: https://artifacts.apis.io/curve-biosciences/hosts/curve-biosciences-hosts.yml
  title: ''
  type: Hosts
  url: hosts/curve-biosciences-hosts.yml
- group: other
  href: https://artifacts.apis.io/curve-biosciences/vendors/curve-biosciences-vendors.yml
  title: ''
  type: Vendors
  url: vendors/curve-biosciences-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.curvebio.com/media
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/curvebio
- group: auth
  href: https://artifacts.apis.io/curve-biosciences/security/curve-biosciences-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/curve-biosciences-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.curvebio.com/
coverage:
  checked: '2026-10-12'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found at the API host.
  evidence:
  - status: 0
    url: https://api.curvebio.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-12'
description: Curve Biosciences develops whole-body intelligence platforms that use extensive tissue atlases and advanced blood tests to monitor chronic diseases across multiple organs. By leveraging a large collection of curated tissue samples, the company provides comprehensive health insights, enabling early detection and management of conditions such as liver disease, cardiovascular issues, and metabolic disorders. Their technology aims to transform preventive healthcare through minimally invasive testing and data-driven diagnostics.
layout: provider
modified: '2026-10-12'
name: Curve Biosciences
nav: Providers
network: true
overview: Curve Biosciences is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Health Tech, Diagnostics, and Whole-Body Intelligence.
random_paper: 33
score:
  band: minimal
  composite: 3.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.54
      facet: regulatory
      mean: 12.1
      score: 1.8
      weight: 0.15
    base: 5.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.72
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 46.4
    operational_transparency: 4.8
  previous_composite: 3.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 1.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/curve-biosciences/curve-biosciences-2026-11-03T125917.png
security:
- kind: domain-security
  name: Curve Biosciences Domain Security
  slug: curve-biosciences-domain-security
  summary_line: TLSv1.3 · HSTS
slug: curve-biosciences
tags:
- Company
- Biotechnology
- Health Tech
- Diagnostics
- Whole-Body Intelligence
website: https://www.curvebio.com/
---
