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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 13.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Auto-generated GraphQL API served at /api/graphql that provides full CRUD operations for every list in the schema. Includes single-item queries, list queries with filtering and pagination, count queri
  name: KeystoneJS GraphQL API
  slug: keystonejs-graphql-api
artifact_total: 6
common:
- group: auth
  href: https://artifacts.apis.io/keystonejs/security/keystonejs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/keystonejs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://keystonejs.com
- group: docs
  title: ''
  type: Documentation
  url: https://keystonejs.com/docs
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/keystonejs
- group: company
  title: ''
  type: Blog
  url: https://keystonejs.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.thinkmill.com.au/services/keystone
- group: other
  title: ''
  type: X
  url: https://x.com/keystonejs
- group: commercial
  href: https://artifacts.apis.io/keystonejs/plans/keystonejs-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/keystonejs-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/keystonejs/rate-limits/keystonejs-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/keystonejs-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/keystonejs/finops/keystonejs-finops.yml
  title: ''
  type: FinOps
  url: finops/keystonejs-finops.yml
created: '2026-06-13'
description: KeystoneJS is an open-source headless CMS and GraphQL API platform for Node.js. It auto-generates a powerful GraphQL API and a beautiful management UI from schema definitions, enabling developers to manage content and user data without boilerplate. Built on TypeScript with Prisma for database migrations, it supports PostgreSQL, MySQL, and SQLite and includes access control, session management, hooks, and rich document editing out of the box.
finops:
- has_sources: false
  method: generated
  name: KeystoneJS Finops
  primary_unit: ''
  service_category: ''
  slug: keystonejs-finops
  template: true
graphqls:
- description: KeystoneJS auto-generates a fully typed GraphQL API from its schema definition — every list defined in `keystone.ts` produces a standard set of queries and mutations without any manual resolver writin
  name: KeystoneJS GraphQL API
  slug: keystonejs-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/keystonejs.png
layout: provider
modified: '2026-06-13'
name: KeystoneJS
nav: Providers
network: true
overview: 'KeystoneJS is listed with 1 API on the [APIs.io](https://apis.io/) network: GraphQL API. Tagged areas include Headless CMS, GraphQL, Node.js, Content Management, and Open Source.


  KeystoneJS''s developer surface includes documentation, engineering blog, pricing, and 7 more developer resources.'
plans:
- name: KeystoneJS Plans Pricing
  plan_count: 4
  slug: keystonejs-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 0
  name: KeystoneJS Rate Limits
  slug: keystonejs-rate-limits
score:
  band: emerging
  composite: 21.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 23.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.36
  coverage:
    artifact_dirs: 10
    catalog_earned: 40.0
    catalog_earned_first_party: 0.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 40.2
    developer_ergonomics: 11.6
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 21.4
  provenance: null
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
screenshot: https://apis.io/screenshots/keystonejs/keystonejs-2026-06-20T184013.png
security:
- kind: domain-security
  name: KeystoneJS Domain Security
  slug: keystonejs-domain-security
  summary_line: TLSv1.3 · DMARC
slug: keystonejs
tags:
- Headless CMS
- GraphQL
- Node.js
- Content Management
- Open Source
- TypeScript
- Prisma
website: https://keystonejs.com
---
