---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: full
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Saleor Agentic Access
  operation_count: 2
  slug: saleor-agentic-access
  summary_line: 2 operations · 1 acting
api_count: 1
apis:
- description: Single GraphQL endpoint exposing the entire Saleor commerce model - products, variants, categories, collections, channels, checkout, orders, payments, promotions, taxes, attributes, warehouses, and us
  name: Saleor GraphQL API
  slug: graphql-api
- description: TypeScript SDK for building Saleor Apps - background services that extend Saleor over the GraphQL API and react to webhooks. Handles app installation, auth, async webhooks, and metadata.
  name: Saleor App SDK
  slug: app-sdk
- description: Reference Next.js project for bootstrapping a Saleor App - install flow, webhook handlers, GraphQL clients, and a config UI mounted inside the Saleor Dashboard via the App Bridge.
  name: Saleor App Template
  slug: app-template
- description: Official TypeScript / JavaScript SDK wrapping the Saleor GraphQL API for storefronts and Apps - typed operations, auth, cart, and checkout helpers.
  name: saleor-sdk (TypeScript / JavaScript)
  slug: sdk-js
- description: Reference Next.js storefront talking to the Saleor GraphQL API - product browse, cart, checkout, account, and payments. Used as the canonical starting point for headless storefronts on Saleor.
  name: Saleor Storefront (Next.js Starter)
  slug: storefront
- description: Official React / TypeScript admin dashboard for Saleor - a thick client built entirely against the Saleor GraphQL API.
  name: Saleor Dashboard
  slug: dashboard
- description: Hosted, managed Saleor service - provisions Saleor cores per store with the same GraphQL API surface, plus environment management, deploys, and Apps marketplace.
  name: Saleor Cloud
  slug: cloud
- description: Source repository for the Saleor server - the Django / Python backend that implements the GraphQL API, business logic, persistence, and webhooks.
  name: Saleor Core (Server) Repository
  slug: core-repo
- baseURL: https://docs.saleor.io/api-reference/
  baseurl_source: declared
  description: The Saleor GraphQL API API from Saleor — 1 operation(s) for saleor graphql api.
  name: Saleor GraphQL API
  slug: saleor-saleor-graphql-api-api
artifact_total: 20
collections:
- collection_type: open
  name: Saleor GraphQL Saleor GraphQL API API
  slug: open-saleor-saleor-graphql-api-api
- collection_type: open
  name: Saleor GraphQL API
  slug: open-saleor
common:
- group: commercial
  href: https://artifacts.apis.io/saleor/plans/saleor-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/saleor-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/saleor/rate-limits/saleor-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/saleor-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/saleor/finops/saleor-finops.yml
  title: ''
  type: FinOps
  url: finops/saleor-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/saleor/saleor-app-sdk/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/saleor/saleor-app-sdk/releases
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/saleor/.github/blob/main/CODE_OF_CONDUCT.md
- group: commercial
  title: BSD-3-Clause
  type: License
  url: https://github.com/saleor/saleor-app-sdk/blob/main/LICENSE
- group: agent
  href: https://artifacts.apis.io/saleor/agentic-access/saleor-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/saleor-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/saleor/security/saleor-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/saleor-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/saleor/authentication/saleor-authentication.yml
  title: ''
  type: Authentication
  url: authentication/saleor-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://saleor.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.saleor.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.saleor.io/api-reference/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/saleor
- group: other
  title: ''
  type: Cloud
  url: https://cloud.saleor.io/
- group: operate
  title: ''
  type: Discord
  url: https://saleor.io/discord
- group: operate
  title: ''
  type: Status
  url: https://status.saleor.io/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/saleor-commerce/
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.saleor.io/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://saleor.io/blog
- group: commercial
  href: https://artifacts.apis.io/saleor/terms/saleor-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/saleor-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/saleor/data-license/saleor-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/saleor-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/saleor/agent-skills
created: '2026-05-23'
description: Saleor is an open-source, GraphQL-first commerce platform built in Python (Django) with a TypeScript dashboard. The entire commerce surface is exposed through a single GraphQL API used by storefronts, the Saleor Dashboard, and third-party Saleor Apps; mutations and queries cover products, channels, carts (checkout), orders, payments, promotions, taxes, attributes, and warehouses. Developer surface includes Saleor Cloud, the Saleor App SDK and App Template, a starter storefront, language SDKs (saleor-sdk for TS/JS), and an App Store of first-party and partner integrations.
finops:
- has_sources: false
  method: generated
  name: Saleor Finops
  primary_unit: ''
  service_category: API
  slug: saleor-finops
  template: true
graphqls:
- description: Single GraphQL endpoint exposing the entire Saleor commerce model - products, variants, categories, collections, channels, checkout, orders, payments, promotions, taxes, attributes, warehouses, and us
  name: Saleor GraphQL API
  slug: saleor-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/saleor.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.saleor.app over HTTP; 8 tools listed.
  name: Saleor MCP Server
  slug: saleor
modified: '2026-09-16'
name: Saleor
nav: Providers
network: true
overview: 'Saleor publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including GraphQL API, and 8 more. Tagged areas include Commerce, Headless, E-Commerce, GraphQL, and Open Source.


  The Saleor catalog on APIs.io includes 1 Spectral governance ruleset.


  Saleor''s developer surface includes authentication, documentation, API reference, GitHub presence, status page, engineering blog, and 17 more developer resources.'
plans:
- name: Saleor Plans Pricing
  plan_count: 1
  slug: saleor-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 2
  name: Saleor Rate Limits
  slug: saleor-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Saleor API Rules
  rule_count: 58
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 1
  slug: saleor-rules
score:
  band: thin
  composite: 35.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    - against: base
      contribution: 0.29
      facet: open_source
      score: 40.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.91
  coverage:
    artifact_dirs: 21
    catalog_earned: 45.5
    catalog_earned_first_party: 0.0
    catalog_gap: 69.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 13.6
    contract_quality: 58.0
    developer_ergonomics: 41.2
    discoverability: 75.0
    operational_transparency: 23.8
  open_source:
    applies: true
    score: 40.0
  previous_composite: 35.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/saleor/saleor-2026-06-20T193340.png
security:
- kind: authentication
  name: Saleor Authentication
  slug: saleor-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Saleor Domain Security
  slug: saleor-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: saleor
tags:
- Commerce
- Headless
- E-Commerce
- GraphQL
- Open Source
- Python
- TypeScript
website: https://saleor.io/
---
