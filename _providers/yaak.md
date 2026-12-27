---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Yaak is an open-source desktop API client for organizing and executing REST, GraphQL, WebSockets, Server Sent Events, and gRPC requests. Built with Tauri, Rust, and React, it is a privacy-first, fast '
  name: Yaak
  slug: yaak
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/yaak/plans/yaak-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/yaak-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/yaak/rate-limits/yaak-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/yaak-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/yaak/finops/yaak-finops.yml
  title: ''
  type: FinOps
  url: finops/yaak-finops.yml
- group: other
  href: https://artifacts.apis.io/yaak/vendor-facets/yaak-vendor-facets.yml
  title: ''
  type: VendorFacets
  url: vendor-facets/yaak-vendor-facets.yml
- group: auth
  href: https://artifacts.apis.io/yaak/security/yaak-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/yaak-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/yaak-io
- group: company
  title: ''
  type: Website
  url: https://yaak.app
- group: docs
  title: ''
  type: Documentation
  url: https://yaak.app/docs
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mountain-loop/yaak
- group: agent
  title: ''
  type: LlmsText
  url: https://yaak.app/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://yaak.app/rss.xml
created: '2026-03-16'
description: Yaak is an open-source desktop API client for organizing and executing REST, GraphQL, WebSockets, Server Sent Events, and gRPC requests. Built with Tauri, Rust, and React, it is a privacy-first, fast desktop client with no telemetry and no cloud lock-in.
finops:
- has_sources: false
  method: generated
  name: Yaak Finops
  primary_unit: request
  service_category: API
  slug: yaak-finops
  template: true
graphqls:
- description: 'Yaak is an open-source desktop API client for organizing and executing REST, GraphQL, WebSockets, Server Sent Events, and gRPC requests. Built with Tauri, Rust, and React, it is a privacy-first, fast '
  name: Yaak GraphQL API
  slug: yaak-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/yaak.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.yaak.app over HTTP.
  name: Yaak MCP Server
  slug: yaak
modified: '2026-03-27'
name: Yaak
nav: Providers
network: true
overview: 'Yaak is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include API Client, Clients, Developer Tools, GraphQL, and gRPC.


  Yaak''s developer surface includes documentation, engineering blog, and 9 more developer resources.'
plans:
- name: Yaak Plans Pricing
  plan_count: 3
  slug: yaak-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 5
  name: Yaak Rate Limits
  slug: yaak-rate-limits
score:
  band: emerging
  composite: 12.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.26
      facet: regulatory
      mean: 15.1
      score: 6.7
      weight: 0.15
    base: 14.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.9
  coverage:
    artifact_dirs: 13
    catalog_earned: 38.0
    catalog_earned_first_party: 0.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 66.7
    operational_transparency: 11.9
  previous_composite: 12.9
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/yaak/yaak-2026-06-20T201717.png
security:
- kind: domain-security
  name: Yaak Domain Security
  slug: yaak-domain-security
  summary_line: TLSv1.3 · DMARC
slug: yaak
tags:
- API Client
- Clients
- Developer Tools
- GraphQL
- gRPC
- REST
website: https://yaak.app
---
