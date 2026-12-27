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
- description: The 8base GraphQL API provides auto-generated queries, mutations, and subscriptions for every data table in a workspace, covering full CRUD operations out-of-the-box. Each workspace is assigned a uniq
  name: 8base GraphQL API
  slug: graphql-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/8base/security/8base-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/8base-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.8base.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.8base.com/backend/graphql-api/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/8base
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/8base
- group: commercial
  title: ''
  type: Pricing
  url: https://www.8base.com/pricing
- group: commercial
  href: https://artifacts.apis.io/8base/plans/8base-plans.md
  title: ''
  type: Plans
  url: plans/8base-plans.md
- group: operate
  href: https://artifacts.apis.io/8base/rate-limits/8base-rate-limits.md
  title: ''
  type: RateLimits
  url: rate-limits/8base-rate-limits.md
- group: commercial
  href: https://artifacts.apis.io/8base/finops/8base-finops.md
  title: ''
  type: FinOps
  url: finops/8base-finops.md
- group: company
  title: ''
  type: Blog
  url: https://www.8base.com/blog
created: 2026-06-14
description: 8base is a comprehensive Backend-as-a-Service platform that transforms the entire software development lifecycle by providing AI-assisted design, auto-generated serverless GraphQL infrastructure powered by AWS, and low-code full-stack App Builder tools. The platform enables developers and digital agencies to build scalable, production-grade cloud applications with SOC 2 and HIPAA compliance options without managing DevOps complexity.
graphqls:
- description: 'The 8base GraphQL API provides auto-generated queries, mutations, and subscriptions for every data table in a workspace. Each workspace gets a unique endpoint and receives full CRUD operations out of '
  name: 8base GraphQL API
  slug: 8base-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/8base.png
layout: provider
modified: '2026-06-14'
name: 8base
nav: Providers
network: true
overview: '8base is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include GraphQL, Backend-as-a-Service, Low-Code, Serverless, and App Builder.


  8base''s developer surface includes documentation, pricing, engineering blog, and 7 more developer resources.'
random_paper: 27
score:
  band: emerging
  composite: 19.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 21.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.53
  coverage:
    artifact_dirs: 10
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 40.2
    developer_ergonomics: 11.6
    discoverability: 66.1
    operational_transparency: 4.8
  previous_composite: 19.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/8base/8base-2026-06-20T162859.png
security:
- kind: domain-security
  name: 8base Domain Security
  slug: 8base-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: 8base
tags:
- GraphQL
- Backend-as-a-Service
- Low-Code
- Serverless
- App Builder
- Database
- Cloud Platform
website: https://www.8base.com
---
