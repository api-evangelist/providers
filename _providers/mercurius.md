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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 15.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: GraphQL adapter for Fastify enabling high-performance GraphQL servers and gateways with JIT compilation, query caching, subscriptions, and federation.
  name: Mercurius API
  slug: api
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/mercurius/hosts/mercurius-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/mercurius-hosts.yml
- group: build
  href: https://artifacts.apis.io/mercurius/integrations/mercurius-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/mercurius-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/mercurius/vendors/mercurius-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/mercurius-vendors.yml
- group: build
  href: https://artifacts.apis.io/mercurius/packages/mercurius-packages.yml
  title: ''
  type: SDKs
  url: packages/mercurius-packages.yml
- group: build
  href: https://artifacts.apis.io/mercurius/packages/mercurius-packages.yml
  title: ''
  type: Packages
  url: packages/mercurius-packages.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://mercurius.dev/#/?id=quick-start
- group: auth
  href: https://artifacts.apis.io/mercurius/security/mercurius-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mercurius-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mercurius.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://mercurius.dev/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/mercuriusinc
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mercurius-js
- group: other
  title: ''
  type: Licensing
  url: https://github.com/mercurius-js/mercurius/blob/master/LICENSE
- group: commercial
  href: https://artifacts.apis.io/mercurius/plans/mercurius-plans.md
  title: ''
  type: Plans
  url: plans/mercurius-plans.md
- group: operate
  href: https://artifacts.apis.io/mercurius/rate-limits/mercurius-rate-limits.md
  title: ''
  type: RateLimits
  url: rate-limits/mercurius-rate-limits.md
- group: commercial
  href: https://artifacts.apis.io/mercurius/finops/mercurius-finops.md
  title: ''
  type: FinOps
  url: finops/mercurius-finops.md
coverage:
  checked: '2026-12-23'
  detail: Docs are served via Docsify SPA, providing only a JavaScript-rendered shell without a machine‑readable spec.
  evidence:
  - status: 404
    url: https://mercurius.dev/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-06-14'
description: Mercurius provides a high‑performance GraphQL server built for Fastify, leveraging Just‑In‑Time compilation via graphql‑jit, automatic query caching, and dataloader integration to prevent N+1 queries. It supports federation, WebSocket subscriptions, batched queries, and includes an integrated GraphQL Playground for development and testing. The solution aims to simplify building scalable, efficient GraphQL APIs with robust tooling and extensibility.
graphqls:
- description: Mercurius is a GraphQL adapter for Fastify. It exposes a GraphQL endpoint that handles queries, mutations, and subscriptions over HTTP and WebSocket.
  name: Mercurius GraphQL
  slug: mercurius-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mercurius.png
layout: provider
modified: '2026-06-14'
name: Mercurius
nav: Providers
network: true
overview: 'Mercurius is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include GraphQL, Fastify, Node.js, Federation, and WebSocket.


  Mercurius'' developer surface includes getting-started guide, documentation, and 13 more developer resources.'
random_paper: 31
score:
  band: emerging
  composite: 19.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 21.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.56
  coverage:
    artifact_dirs: 16
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 3.8
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 39.0
    developer_ergonomics: 27.9
    discoverability: 57.1
    operational_transparency: 4.8
  previous_composite: 15.8
  provenance:
    conformance: unknown
    mcp: derived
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
screenshot: https://apis.io/screenshots/mercurius/mercurius-2026-06-20T185212.png
security:
- kind: domain-security
  name: Mercurius Domain Security
  slug: mercurius-domain-security
  summary_line: TLSv1.3 · DMARC
slug: mercurius
tags:
- GraphQL
- Fastify
- Node.js
- Federation
- WebSocket
- Open Source
website: https://mercurius.dev/
---
