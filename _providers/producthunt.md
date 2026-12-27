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
  score: 17.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: A GraphQL API providing access to Product Hunt's platform data including daily product launches, votes, comments, maker profiles, topics, and collections. Supports OAuth 2.0 authentication with public
  name: Product Hunt GraphQL API
  slug: product-hunt-graphql-api
artifact_total: 6
common:
- group: company
  title: ''
  type: Blog
  url: https://www.producthunt.com/stories
- group: company
  title: ''
  type: BlogRSS
  url: https://www.producthunt.com/feed
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/producthunt/producthunt-api/issues
- group: auth
  href: https://artifacts.apis.io/producthunt/security/producthunt-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/producthunt-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.producthunt.com/
- group: other
  title: ''
  type: Developer
  url: https://api.producthunt.com/v2/docs
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/producthunt
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/producthunt/producthunt-api
- group: other
  title: ''
  type: Dashboard
  url: https://www.producthunt.com/v2/oauth/applications
- group: operate
  title: ''
  type: Support
  url: https://help.producthunt.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.producthunt.com/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.producthunt.com/legal/privacy
- group: commercial
  title: ''
  type: Plans
  url: https://raw.githubusercontent.com/api-evangelist/producthunt/refs/heads/main/plans/plans.yml
- group: operate
  title: ''
  type: RateLimits
  url: https://raw.githubusercontent.com/api-evangelist/producthunt/refs/heads/main/rate-limits/rate-limits.yml
- group: commercial
  title: ''
  type: FinOps
  url: https://raw.githubusercontent.com/api-evangelist/producthunt/refs/heads/main/finops/finops.yml
created: '2026-06-13'
description: Product Hunt is a product discovery platform providing a GraphQL API for accessing product launches, votes, comments, maker profiles, and collection data from the Product Hunt community. Developers can query posts, users, topics, and collections, and with approval, perform write operations such as posting comments and managing goals.
finops:
- has_sources: false
  method: generated
  name: Finops
  primary_unit: ''
  service_category: ''
  slug: finops
  template: true
graphqls:
- description: The Product Hunt GraphQL API (V2) provides access to the full Product Hunt platform, exposing product launches (Posts), voting data, comments, user profiles, topics, collections, maker groups, and mak
  name: Product Hunt GraphQL API
  slug: producthunt-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/producthunt.png
layout: provider
modified: '2026-10-06'
name: Product Hunt
nav: Providers
network: true
overview: 'Product Hunt is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Product Discovery, GraphQL, Community, Product, and Startups.


  Product Hunt''s developer surface includes engineering blog, support, and 13 more developer resources.'
plans:
- name: Plans
  plan_count: 3
  slug: plans
random_paper: 16
rate_limits:
- limit_count: 2
  name: Rate Limits
  slug: rate-limits
score:
  band: thin
  composite: 30.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 30.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.43
  coverage:
    artifact_dirs: 11
    catalog_earned: 42.0
    catalog_earned_first_party: 0.0
    catalog_gap: 73.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 45.1
    developer_ergonomics: 27.9
    discoverability: 73.2
    operational_transparency: 9.5
  previous_composite: 30.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/producthunt/producthunt-2026-06-20T192141.png
security:
- kind: domain-security
  name: Product Hunt Domain Security
  slug: producthunt-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: producthunt
tags:
- Product Discovery
- GraphQL
- Community
- Product
- Startups
- Launches
- Voting
- Tech
website: https://www.producthunt.com/
---
