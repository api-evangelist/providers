---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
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
  score: 27.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: tRPC Agentic Access
  operation_count: 4
  slug: trpc-agentic-access
  summary_line: 4 operations · 2 acting
api_count: 1
apis:
- baseURL: https://your-server.example.com/api/trpc
  baseurl_source: declared
  description: tRPC procedures exposed as REST endpoints
  name: tRPC Procedures API
  slug: trpc-procedures-api
artifact_total: 18
collections:
- collection_type: open
  name: tRPC OpenAPI Example Procedures API
  slug: open-trpc-procedures-api
- collection_type: open
  name: tRPC OpenAPI Example
  slug: open-trpc
common:
- group: commercial
  href: https://artifacts.apis.io/trpc/plans/trpc-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/trpc-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/trpc/rate-limits/trpc-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/trpc-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/trpc/finops/trpc-finops.yml
  title: ''
  type: FinOps
  url: finops/trpc-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/trpc/trpc/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/trpc/trpc/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/trpc/trpc/blob/main/SECURITY.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/trpc/trpc/blob/main/CONTRIBUTING.md
- group: commercial
  title: MIT
  type: License
  url: https://github.com/trpc/trpc/blob/main/LICENSE
- group: agent
  href: https://artifacts.apis.io/trpc/agentic-access/trpc-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/trpc-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/trpc/security/trpc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trpc-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/trpc/authentication/trpc-authentication.yml
  title: ''
  type: Authentication
  url: authentication/trpc-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://trpc.io/
- group: docs
  title: ''
  type: Documentation
  url: https://trpc.io/docs
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/trpc
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/trpc/trpc
- group: build
  title: ''
  type: NPM
  url: https://www.npmjs.com/package/@trpc/server
- group: operate
  title: ''
  type: Discord
  url: https://trpc.io/discord
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/alexdotjs
- group: agent
  title: ''
  type: LlmsText
  url: https://trpc.io/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://trpc.io/blog/rss.xml
- group: commercial
  href: https://artifacts.apis.io/trpc/data-license/trpc-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/trpc-data-license.yml
created: '2026-03-27'
description: tRPC is a TypeScript framework for building end-to-end typesafe APIs without code generation or schemas. It leverages TypeScript's type inference to provide full static typesafety and autocompletion between client and server, with zero runtime dependencies. tRPC v11 supports queries, mutations, and subscriptions via HTTP GET/POST and WebSocket adapters for Express, Fastify, Next.js, AWS Lambda, and edge runtimes.
examples:
- key_count: 3
  name: tRPC Mutation Procedure Example
  slug: trpc-mutation-procedure-example
- key_count: 3
  name: tRPC Query Procedure Example
  slug: trpc-query-procedure-example
finops:
- has_sources: true
  method: derived
  name: tRPC Finops
  primary_unit: subscription
  service_category: ''
  slug: trpc-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/trpc.png
json_schemas:
- name: tRPC Error
  property_count: 1
  slug: trpc-error
- name: tRPC Procedure
  property_count: 3
  slug: trpc-procedure
json_structures:
- name: tRPC Router Structure
  property_count: 0
  slug: trpc-router-structure
jsonld:
- class_count: 19
  name: Trpc Context
  property_count: 0
  slug: trpc-context
layout: provider
modified: '2026-05-19'
name: tRPC
nav: Providers
network: true
overview: 'tRPC publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Procedures API. Tagged areas include API Composition, API Framework, BFF, End-to-End Type Safety, and RPC.


  The tRPC catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  tRPC''s developer surface includes authentication, documentation, engineering blog, and 18 more developer resources.'
plans:
- name: tRPC Plans Pricing
  plan_count: 3
  slug: trpc-plans-pricing
- name: tRPC Price Estimates
  plan_count: 0
  slug: trpc-price-estimates
random_paper: 1
rate_limits:
- limit_count: 5
  name: tRPC Rate Limits
  slug: trpc-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: tRPC — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: trpc-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 49
  extends:
  - spectral:oas
  name: tRPC API Rules
  rule_count: 8
  severity_counts:
    error: 3
    hint: 3
    info: 0
    warn: 2
  slug: trpc-rules
score:
  band: developing
  composite: 49.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.6
      facet: regulatory
      mean: 15.1
      score: 19.1
      weight: 0.15
    - against: base
      contribution: 3.89
      facet: open_source
      score: 85.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.87
  coverage:
    artifact_dirs: 26
    catalog_earned: 81.0
    catalog_earned_first_party: 12.0
    catalog_gap: 34.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 27.3
    contract_quality: 64.6
    developer_ergonomics: 39.5
    discoverability: 73.2
    operational_transparency: 35.7
  open_source:
    applies: true
    score: 85.0
  previous_composite: 49.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 1
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/trpc/trpc-2026-06-20T195747.png
security:
- kind: authentication
  name: tRPC Authentication
  slug: trpc-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: tRPC Domain Security
  slug: trpc-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: trpc
tags:
- API Composition
- API Framework
- BFF
- End-to-End Type Safety
- RPC
- TypeScript
website: https://trpc.io/
---
