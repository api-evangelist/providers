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
  href: https://artifacts.apis.io/streamfold-com/hosts/streamfold-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/streamfold-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/streamfold-com/vendors/streamfold-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/streamfold-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/streamfold-com/packages/streamfold-com-packages.yml
  title: ''
  type: SDKs
  url: packages/streamfold-com-packages.yml
- group: build
  href: https://artifacts.apis.io/streamfold-com/packages/streamfold-com-packages.yml
  title: ''
  type: Packages
  url: packages/streamfold-com-packages.yml
- group: auth
  href: https://artifacts.apis.io/streamfold-com/security/streamfold-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/streamfold-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://streamfold.com
- group: company
  title: ''
  type: Blog
  url: https://rotel.dev/blog
- group: docs
  title: ''
  type: Documentation
  url: https://rotel.dev/docs
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/streamfold
coverage:
  checked: '2026-12-23'
  detail: streamfold.com is now a one-line holding page reading "Streamfold is joining Cursor" that links to the 2026-03-24 announcement, and the company never published a public HTTP API; its open-source Rotel collector continues independently under github.com/rotel-dev.
  evidence:
  - status: 200
    url: https://streamfold.com
  - status: 200
    url: https://rotel.dev/blog/streamfold-joining-cursor
  - status: 404
    url: https://streamfold.com/docs
  reason: defunct
  state: none
created: '2026-12-23'
description: Streamfold was the company behind Rotel, a lightweight, resource-efficient open-source OpenTelemetry collector written in Rust for edge, serverless (AWS Lambda), embedded and high-throughput gateway workloads. On 2026-03-24 Streamfold announced it had agreed to join Cursor; streamfold.com is now a holding page, and Rotel continues as an Apache-2.0 project under the rotel-dev GitHub organization. Streamfold never published a public HTTP API of its own. Backed by Heavybit, Uncork Capital, Sunflower and Essence.
layout: provider
modified: '2026-12-23'
name: Streamfold
nav: Providers
network: true
overview: 'Streamfold is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Defunct, Observability, OpenTelemetry, and Open Source.


  Streamfold''s developer surface includes engineering blog, documentation, and 7 more developer resources.'
random_paper: 37
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 6
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 0.0
    operational_transparency: 0.0
  lifecycle: defunct
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Streamfold Domain Security
  slug: streamfold-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: streamfold-com
tags:
- Company
- Defunct
- Observability
- OpenTelemetry
- Open Source
- Acquired
website: https://streamfold.com
---
