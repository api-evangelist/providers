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
  try_now: true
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
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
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
  score: 22.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Propel Agentic Access
  operation_count: 2
  slug: propel-data-agentic-access
  summary_line: 2 operations · 2 acting
api_count: 1
apis:
- baseURL: https://api.us-east-2.propeldata.com/graphql
  baseurl_source: declared
  description: The OAuth2 API from Propel — 1 operation(s) for oauth2.
  name: Propel O Auth2 API
  slug: propel-data-oauth2-api
- baseURL: https://api.us-east-2.propeldata.com/graphql
  baseurl_source: declared
  description: The Graph QL API from Propel — 1 operation(s) for graph ql.
  name: Propel Graph QL API
  slug: propel-data-graph-ql-api
artifact_total: 13
collections:
- collection_type: open
  name: Propel GraphQL API
  slug: open-propel-data-graphql-api
- collection_type: open
  name: Propel GraphQL OAuth2 API
  slug: open-propel-data-oauth2-api
- collection_type: open
  name: Propel API
  slug: open-propel-data
common:
- group: other
  href: https://artifacts.apis.io/propel-data/capabilities/propel-data-capability-edges.yml
  title: Propel Business Capability Map
  type: CapabilityMap
  url: capabilities/propel-data-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/propel-data/agentic-access/propel-data-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/propel-data-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/propel-data/security/propel-data-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/propel-data-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/propel-data/authentication/propel-data-authentication.yml
  title: ''
  type: Authentication
  url: authentication/propel-data-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/propeldata
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/propeldata
- group: company
  title: ''
  type: Website
  url: https://www.propeldata.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.propeldata.com/docs
- group: commercial
  href: https://artifacts.apis.io/propel-data/plans/propel-data-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/propel-data-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/propel-data/rate-limits/propel-data-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/propel-data-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/propel-data/finops/propel-data-finops.yml
  title: ''
  type: FinOps
  url: finops/propel-data-finops.yml
created: '2026-06-20'
description: Propel is a customer-facing analytics platform that puts a fast GraphQL analytics API in front of a data warehouse. Teams connect a Data Source (Snowflake, BigQuery, S3, Redshift, ClickHouse, Postgres, Kafka, webhooks), sync it into high-speed Data Pools, define Metrics, and serve sub-second Counter, Time Series, and Leaderboard queries to in-product dashboards, with multi-tenant Policies and OAuth2 Applications for access control.
finops:
- has_sources: true
  method: generated
  name: Propel Finops
  primary_unit: ''
  service_category: Analytics
  slug: propel-data-finops
  template: false
graphqls:
- description: GraphQL interface for the [Propel](https://www.propeldata.com/) customer-facing
  name: Propel GraphQL API
  slug: propel-data-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/propel-data.png
layout: provider
modified: '2026-06-20'
name: Propel
nav: Providers
network: true
overview: 'Propel publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: O Auth2 API and Graph QL API. Tagged areas include Analytics, GraphQL, Data Warehouse, Metrics, and Customer-Facing Analytics.


  The Propel catalog on APIs.io includes 1 Spectral governance ruleset.


  Propel''s developer surface includes authentication, documentation, and 9 more developer resources.'
plans:
- name: Propel Plans Pricing
  plan_count: 3
  slug: propel-data-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 4
  name: Propel Rate Limits
  slug: propel-data-rate-limits
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Propel API Rules
  rule_count: 52
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 1
  slug: propel-data-rules
score:
  band: thin
  composite: 27.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.26
      facet: regulatory
      mean: 15.1
      score: 6.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 29.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.15
  coverage:
    artifact_dirs: 16
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 59.1
    developer_ergonomics: 12.8
    discoverability: 73.2
    operational_transparency: 11.9
  previous_composite: 27.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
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
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/propel-data/propel-data-2026-06-20T192200.png
security:
- kind: authentication
  name: Propel Authentication
  slug: propel-data-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Propel Domain Security
  slug: propel-data-domain-security
  summary_line: TLSv1.3
slug: propel-data
tags:
- Analytics
- GraphQL
- Data Warehouse
- Metrics
- Customer-Facing Analytics
website: https://www.propeldata.com
---
