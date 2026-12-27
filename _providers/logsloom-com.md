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
  href: https://artifacts.apis.io/logsloom-com/hosts/logsloom-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/logsloom-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/logsloom-com/vendors/logsloom-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/logsloom-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/logsloom-com/packages/logsloom-com-packages.yml
  title: ''
  type: SDKs
  url: packages/logsloom-com-packages.yml
- group: build
  href: https://artifacts.apis.io/logsloom-com/packages/logsloom-com-packages.yml
  title: ''
  type: Packages
  url: packages/logsloom-com-packages.yml
- group: start
  title: ''
  type: Login
  url: https://app.logsloom.com/login
- group: docs
  title: ''
  type: Documentation
  url: https://logsloom.com/docs/mcp
- group: operate
  title: ''
  type: ChangeLog
  url: https://logsloom.com/changelog
- group: auth
  href: https://artifacts.apis.io/logsloom-com/security/logsloom-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/logsloom-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://logsloom.com/
coverage:
  checked: '2026-11-17'
  detail: Provider documentation at https://logsloom.com/docs/mcp is markdown without a published OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contract.
  evidence:
  - status: 200
    url: https://logsloom.com/docs/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-17'
description: LogsLoom provides a simple logging inbox for micro‑SaaS and indie developers. It offers a generous free tier, searchable logs, retention options, and integrates via an HTTP API, SDKs, or its MCP command‑line client. The service emphasizes low‑overhead observability without dashboards, supporting agents, curl, and various AI tools. Pricing plans include Free, Pro, and Team tiers with increasing project limits and retention periods.
image: https://logsloom.com/og.png
layout: provider
modified: '2026-11-17'
name: LogsLoom
nav: Providers
network: true
overview: 'LogsLoom is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Logging, Software-as-a-Service, Microservices, and Indie.


  LogsLoom''s developer surface includes documentation, changelog, and 7 more developer resources.'
random_paper: 0
score:
  band: minimal
  composite: 9.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 11.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.07
  coverage:
    artifact_dirs: 8
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 39.3
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/logsloom-com/logsloom-com-2026-12-08T225217.png
security:
- kind: domain-security
  name: LogsLoom Domain Security
  slug: logsloom-com-domain-security
  summary_line: TLSv1.3
slug: logsloom-com
tags:
- Logging
- Software-as-a-Service
- Microservices
- Indie
website: https://logsloom.com/
---
