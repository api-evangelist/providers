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
    agent_skills: verified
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
    markdown_negotiation: true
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
  score: 18.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: GraphQL API that enables Cube to deliver data over HTTP to GraphQL-enabled data applications. Exposes measures, dimensions, segments, and filters defined in the Cube semantic layer for use in front-en
  name: Cube GraphQL API
  slug: graphql-api
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/cube/security/cube-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/cube-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/cube/security/cube-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cube-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cube.dev
- group: docs
  title: ''
  type: Documentation
  url: https://cube.dev/docs
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/cube-dev
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cube-js
- group: commercial
  title: ''
  type: Pricing
  url: https://cube.dev/pricing
- group: commercial
  href: https://artifacts.apis.io/cube/plans/cube-plans.md
  title: ''
  type: Plans
  url: plans/cube-plans.md
- group: operate
  href: https://artifacts.apis.io/cube/rate-limits/cube-rate-limits.md
  title: ''
  type: RateLimits
  url: rate-limits/cube-rate-limits.md
- group: commercial
  href: https://artifacts.apis.io/cube/finops/cube-finops.md
  title: ''
  type: FinOps
  url: finops/cube-finops.md
- group: company
  title: ''
  type: Blog
  url: https://cube.dev/blog
- group: other
  href: https://artifacts.apis.io/cube/compliance/cube-compliance.yml
  title: ''
  type: Attestations
  url: compliance/cube-compliance.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/cube-js/cube-agent-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/cube-js/cube
created: 2026-06-14
description: Semantic layer and headless BI platform with a GraphQL API for querying measures, dimensions, and segments across any SQL database or data warehouse.
graphqls:
- description: Cube exposes a GraphQL API that sits on top of its semantic layer, allowing front-end applications and embedded analytics tools to query measures, dimensions, and time dimensions defined across any co
  name: Cube GraphQL API
  slug: cube-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cube.png
layout: provider
modified: '2026-06-14'
name: Cube
nav: Providers
network: true
overview: 'Cube is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include GraphQL, Semantic Layer, Business Intelligence, Embedded Analytics, and Data Warehouse.


  Cube''s developer surface includes documentation, pricing, engineering blog, and 11 more developer resources.'
random_paper: 15
score:
  band: emerging
  composite: 23.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.01
      facet: regulatory
      mean: 15.1
      score: 8.4
      weight: 0.15
    base: 24.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.2
  coverage:
    artifact_dirs: 12
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 39.0
    developer_ergonomics: 17.9
    discoverability: 64.3
    operational_transparency: 4.8
  previous_composite: 23.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cube/cube-2026-06-20T175326.png
security:
- kind: domain-security
  name: Cube Domain Security
  slug: cube-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Cube Trust Center
  slug: cube-trust-center
  summary_line: SOC 2, HIPAA, GDPR
slug: cube
tags:
- GraphQL
- Semantic Layer
- Business Intelligence
- Embedded Analytics
- Data Warehouse
- Analytics
- Artificial Intelligence
- Data Platform
- Enterprise
website: https://cube.dev
---
