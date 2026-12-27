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
  band: agent-ready
  band_gated_from: agent-native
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 42.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'Native GraphQL API that auto-generates queries, mutations, and real-time subscriptions from the project content schema. Supports content federation, multi-environment delivery, and a high-performance '
  name: Hygraph GraphQL Content API
  slug: graphql-content-api
- description: GraphQL API for programmatically managing Hygraph project schema, content models, fields, environments, webhooks, and API tokens. Used for schema migrations and automated project provisioning.
  name: Hygraph Management API
  slug: management-api
artifact_total: 5
common:
- group: auth
  href: https://artifacts.apis.io/hygraph/security/hygraph-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hygraph-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hygraph.com
- group: docs
  title: ''
  type: Documentation
  url: https://hygraph.com/docs
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/hygraph
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/hygraph
- group: company
  title: ''
  type: Blog
  url: https://hygraph.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://hygraph.com/pricing
- group: commercial
  title: ''
  type: Plans
  url: https://raw.githubusercontent.com/api-evangelist/hygraph/refs/heads/main/plans/hygraph-plans.md
- group: operate
  title: ''
  type: RateLimits
  url: https://raw.githubusercontent.com/api-evangelist/hygraph/refs/heads/main/rate-limits/hygraph-rate-limits.md
- group: commercial
  title: ''
  type: FinOps
  url: https://raw.githubusercontent.com/api-evangelist/hygraph/refs/heads/main/finops/hygraph-finops.md
- group: operate
  title: ''
  type: ChangeLog
  url: https://hygraph.com/changelog
- group: learn
  title: ''
  type: Learn
  url: https://hygraph.com/learn
- group: docs
  title: MCP Server
  type: MCPDocumentation
  url: https://hygraph.com/docs/hygraph-ai/mcp-server
created: '2026-06-14'
description: GraphQL-native headless CMS (formerly GraphCMS) with content federation, content environments, webhooks, and a flexible GraphQL Content API for building headless applications.
graphqls:
- description: Hygraph (formerly GraphCMS) is a GraphQL-native headless CMS that auto-generates a full GraphQL Content API from your project's content schema. Every content model you define becomes a set of queries,
  name: Hygraph GraphQL API
  slug: hygraph-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/hygraph.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.hygraph.com over HTTP.
  name: Hygraph MCP Server
  slug: hygraph
modified: '2026-07-25'
name: Hygraph
nav: Providers
network: true
overview: 'Hygraph is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include GraphQL, Headless CMS, Content Management, Content Federation, and Webhook.


  Hygraph''s developer surface includes documentation, engineering blog, pricing, changelog, and 9 more developer resources.'
random_paper: 35
score:
  band: emerging
  composite: 23.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    base: 24.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.34
  coverage:
    artifact_dirs: 12
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 45.1
    developer_ergonomics: 11.6
    discoverability: 66.7
    operational_transparency: 19.0
  previous_composite: 23.3
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hygraph/hygraph-2026-06-20T183039.png
security:
- kind: domain-security
  name: Hygraph Domain Security
  slug: hygraph-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hygraph
tags:
- GraphQL
- Headless CMS
- Content Management
- Content Federation
- Webhook
- Digital Experience
website: https://hygraph.com
---
