---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-11-28'
api_count: 1
apis:
- description: Milkman is an extensible request/response workbench for various protocols like HTTP, gRPC, GraphQL, WebSocket, Socket.IO, JDBC/SQL, Cassandra, and MCP. The plugin-based desktop application supports wo
  name: Milkman
  slug: milkman
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/milkman/plans/milkman-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/milkman-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/milkman/rate-limits/milkman-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/milkman-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/milkman/finops/milkman-finops.yml
  title: ''
  type: FinOps
  url: finops/milkman-finops.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/milkmantechnologies
- group: company
  title: ''
  type: Website
  url: https://github.com/warmuuh/milkman
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/warmuuh/milkman#readme
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/warmuuh/milkman
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://github.com/warmuuh/milkman/releases
- group: operate
  title: ''
  type: Issues
  url: https://github.com/warmuuh/milkman/issues
- group: commercial
  title: ''
  type: License
  url: https://github.com/warmuuh/milkman/blob/master/LICENSE
- group: commercial
  href: https://artifacts.apis.io/milkman/terms/milkman-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/milkman-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/milkman/data-license/milkman-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/milkman-data-license.yml
created: '2026-03-27'
description: Milkman is an open-source, JavaFx-based, plugin-driven request/response workbench and desktop alternative to Postman and Insomnia. It supports multiple protocols including HTTP/REST, GraphQL, gRPC (with server reflection and streaming), WebSocket, Socket.IO, JDBC/SQL, Cassandra CQL, and Model Context Protocol (MCP).
finops:
- has_sources: false
  method: generated
  name: Milkman Finops
  primary_unit: request
  service_category: API
  slug: milkman-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/milkman.png
layout: provider
modified: '2026-04-28'
name: Milkman
nav: Providers
network: true
overview: 'Milkman is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include API Client, Cassandra, Desktop Application, GraphQL, and gRPC.


  Milkman''s developer surface includes documentation, release notes, and 10 more developer resources.'
plans:
- name: Milkman Plans Pricing
  plan_count: 3
  slug: milkman-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 5
  name: Milkman Rate Limits
  slug: milkman-rate-limits
score:
  band: emerging
  composite: 14.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 16.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.41
  coverage:
    artifact_dirs: 8
    catalog_earned: 38.0
    catalog_earned_first_party: 0.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 21.4
    discoverability: 64.3
    operational_transparency: 26.2
  previous_composite: 14.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/milkman/milkman-2026-06-20T185559.png
slug: milkman
tags:
- API Client
- Cassandra
- Desktop Application
- GraphQL
- gRPC
- HTTP Client
- JDBC
- MCP
- Open Source
- Socket.IO
- WebSocket
---
