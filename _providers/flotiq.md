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
    agent_skills: verified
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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Auto-generated RESTful and GraphQL APIs derived from user-defined content type definitions, enabling full CRUD operations on content objects with OpenAPI schema support.
  name: Flotiq API
  slug: api
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/flotiq/security/flotiq-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flotiq-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://flotiq.com/
- group: docs
  title: ''
  type: Documentation
  url: https://flotiq.com/docs/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/flotiq
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/flotiq
- group: commercial
  title: ''
  type: Pricing
  url: https://flotiq.com/pricing/
- group: commercial
  href: https://artifacts.apis.io/flotiq/plans/flotiq-plans.md
  title: ''
  type: Plans
  url: plans/flotiq-plans.md
- group: operate
  href: https://artifacts.apis.io/flotiq/rate-limits/flotiq-rate-limits.md
  title: ''
  type: RateLimits
  url: rate-limits/flotiq-rate-limits.md
- group: commercial
  href: https://artifacts.apis.io/flotiq/finops/flotiq-finops.md
  title: ''
  type: FinOps
  url: finops/flotiq-finops.md
- group: company
  title: ''
  type: Blog
  url: https://flotiq.com/blog/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/flotiq/flotiq-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/flotiq/flotiq-ui-plugin-templates-plain-js
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/flotiq/flotiq-ui-plugin-data-model-diagram
created: 2026-06-14
description: Open-source headless CMS with auto-generated GraphQL and REST APIs from content type definitions, hosting both self-managed and cloud deployments.
graphqls:
- description: Flotiq provides a GraphQL API that is automatically generated from your content type definitions. The schema evolves dynamically as you add or modify content types in your account.
  name: Flotiq GraphQL
  slug: flotiq-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/flotiq.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.flotiq.com over HTTP.
  name: Flotiq MCP Server
  slug: flotiq
modified: '2026-06-14'
name: Flotiq
nav: Providers
network: true
overview: 'Flotiq is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include GraphQL, Headless CMS, Content Management, REST, and API-First.


  Flotiq''s developer surface includes documentation, pricing, engineering blog, and 10 more developer resources.'
random_paper: 15
score:
  band: emerging
  composite: 20.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 21.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.02
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 40.2
    developer_ergonomics: 17.9
    discoverability: 60.0
    operational_transparency: 4.8
  previous_composite: 20.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/flotiq/flotiq-2026-06-20T181326.png
security:
- kind: domain-security
  name: Flotiq Domain Security
  slug: flotiq-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: flotiq
tags:
- GraphQL
- Headless CMS
- Content Management
- REST
- API-First
website: https://flotiq.com/
---
