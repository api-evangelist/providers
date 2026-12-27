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
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: three_quarters
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Podchaser's GraphQL API provides programmatic access to podcasts, episodes, creators, credits, reviews, and lists across the Podchaser database. Authentication is handled via OAuth-style API tokens an
  name: Podchaser GraphQL API
  slug: podchaser
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/podchaser/plans/podchaser-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/podchaser-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/podchaser/rate-limits/podchaser-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/podchaser-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/podchaser/finops/podchaser-finops.yml
  title: ''
  type: FinOps
  url: finops/podchaser-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.podchaser.com/blog/
- group: auth
  href: https://artifacts.apis.io/podchaser/security/podchaser-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/podchaser-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/podchaser
- group: company
  title: ''
  type: Website
  url: https://www.podchaser.com/
- group: docs
  title: ''
  type: Documentation
  url: https://api-docs.podchaser.com/
- group: start
  title: ''
  type: APIPortal
  url: https://www.podchaser.com/api
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.podchaser.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://podchaser.com/.well-known/agent-skills/index.json
created: '2025-05-02'
description: Podchaser provides one of the most comprehensive podcast databases, exposed through a GraphQL API designed to drive podcast discovery for listeners, podcasters, brands, and platform partners. The API surface is GraphQL-only and is therefore not represented as an OpenAPI specification in this index.
finops:
- has_sources: false
  method: generated
  name: Podchaser Finops
  primary_unit: request
  service_category: API
  slug: podchaser-finops
  template: true
graphqls:
- description: Podchaser's GraphQL API provides programmatic access to podcasts, episodes, creators, credits, reviews, and lists across the Podchaser database. Authentication is handled via OAuth-style API tokens an
  name: Podchaser GraphQL API
  slug: podchaser-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/podchaser.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.podchaser.com over HTTP; 2 tools listed.
  name: Podchaser MCP Server
  slug: podchaser
modified: '2026-10-06'
name: Podchaser
nav: Providers
network: true
overview: 'Podchaser is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Podcasts, Discovery, GraphQL, and Database.


  Podchaser''s developer surface includes engineering blog, documentation, and 9 more developer resources.'
plans:
- name: Podchaser Plans Pricing
  plan_count: 3
  slug: podchaser-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 5
  name: Podchaser Rate Limits
  slug: podchaser-rate-limits
score:
  band: minimal
  composite: 9.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 11.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.68
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 17.9
    discoverability: 60.0
    operational_transparency: 7.1
  previous_composite: 9.7
  provenance:
    mcp: first-party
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
screenshot: https://apis.io/screenshots/podchaser/podchaser-2026-10-11T192203.png
security:
- kind: domain-security
  name: Podchaser Domain Security
  slug: podchaser-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: podchaser
tags:
- Podcasts
- Discovery
- GraphQL
- Database
website: https://www.podchaser.com/
---
