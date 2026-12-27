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
- description: Real-time GraphQL content API for querying and mutating content stored in Caisy projects. Supports filtering, pagination, sorting, nested document referencing, and rich text as AST. Each project expos
  name: Caisy API
  slug: api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/caisy/security/caisy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/caisy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://caisy.io/
- group: docs
  title: ''
  type: Documentation
  url: https://caisy.io/developer/docs
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/cyclus-digital
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/caisy-io
- group: commercial
  title: ''
  type: Pricing
  url: https://caisy.io/pricing
- group: operate
  title: ''
  type: ChangeLog
  url: https://caisy.io/changelog
- group: company
  title: ''
  type: Blog
  url: https://caisy.io/blog
- group: commercial
  href: https://artifacts.apis.io/caisy/plans/caisy-plans.md
  title: ''
  type: Plans
  url: plans/caisy-plans.md
- group: operate
  href: https://artifacts.apis.io/caisy/rate-limits/caisy-rate-limits.md
  title: ''
  type: RateLimits
  url: rate-limits/caisy-rate-limits.md
- group: commercial
  href: https://artifacts.apis.io/caisy/finops/caisy-finops.md
  title: ''
  type: FinOps
  url: finops/caisy-finops.md
created: 2026-06-14
description: GraphQL-native headless CMS with a real-time GraphQL content API, rich text as AST, multi-site support, and component-based content blueprints.
graphqls:
- description: Caisy's entire content API is GraphQL-native, built on the Relay specification. Every project gets its own dedicated GraphQL endpoint.
  name: Caisy GraphQL API
  slug: caisy-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/caisy.png
layout: provider
modified: '2026-06-14'
name: Caisy
nav: Providers
network: true
overview: 'Caisy is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include GraphQL, Headless CMS, Content Management, Content API, and Multi-Site.


  Caisy''s developer surface includes documentation, pricing, changelog, engineering blog, and 7 more developer resources.'
random_paper: 17
score:
  band: emerging
  composite: 20.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 22.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.48
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 11.6
    discoverability: 57.1
    operational_transparency: 19.0
  previous_composite: 20.5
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
screenshot: https://apis.io/screenshots/caisy/caisy-2026-06-20T173839.png
security:
- kind: domain-security
  name: Caisy Domain Security
  slug: caisy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: caisy
tags:
- GraphQL
- Headless CMS
- Content Management
- Content API
- Multi-Site
website: https://caisy.io/
---
