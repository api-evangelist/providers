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
- description: Extendable GraphQL API for WordPress that exposes posts, pages, custom post types, users, menus, taxonomies, media, and settings as GraphQL types and connections. Supports queries, mutations, and subs
  name: WPGraphQL API
  slug: wpgraphql-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/wpgraphql/security/wpgraphql-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wpgraphql-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.wpgraphql.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.wpgraphql.com/docs/introduction
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/wp-graphql
- group: company
  title: ''
  type: Blog
  url: https://www.wpgraphql.com/blog
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/in/jason-bahl/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.wpgraphql.com/
- group: build
  title: ''
  type: WordPressPlugin
  url: https://wordpress.org/plugins/wp-graphql/
- group: other
  title: ''
  type: OpenCollective
  url: https://opencollective.com/wp-graphql
- group: commercial
  href: https://artifacts.apis.io/wpgraphql/plans/wpgraphql-plans.md
  title: ''
  type: Plans
  url: plans/wpgraphql-plans.md
- group: operate
  href: https://artifacts.apis.io/wpgraphql/rate-limits/wpgraphql-rate-limits.md
  title: ''
  type: RateLimits
  url: rate-limits/wpgraphql-rate-limits.md
- group: commercial
  href: https://artifacts.apis.io/wpgraphql/finops/wpgraphql-finops.md
  title: ''
  type: FinOps
  url: finops/wpgraphql-finops.md
created: '2026-06-14'
description: Open-source WordPress plugin that exposes a full-featured extendable GraphQL API for WordPress data including posts, pages, users, menus, taxonomies, media, and plugins. Created by Jason Bahl and now supported by Automattic as a Canonical Plugin, WPGraphQL enables headless WordPress development with modern JavaScript frameworks like Next.js, Svelte, and Astro. The plugin ships with a GraphiQL IDE in the WordPress dashboard and supports custom post types, ACF fields, WooCommerce, and dozens of extension plugins through a flexible schema registration system.
graphqls:
- description: 'WPGraphQL is an open-source WordPress plugin that adds a full-featured, extendable GraphQL API to any WordPress installation. It exposes WordPress content — including posts, pages, custom post types, '
  name: WPGraphQL GraphQL API
  slug: wpgraphql-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/wpgraphql.png
layout: provider
modified: '2026-06-14'
name: WPGraphQL
nav: Providers
network: true
overview: 'WPGraphQL is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include GraphQL, WordPress, Headless CMS, Content Management, and Open Source.


  WPGraphQL''s developer surface includes documentation, engineering blog, pricing, and 9 more developer resources.'
random_paper: 22
score:
  band: emerging
  composite: 26.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 15.1
      score: 8.9
      weight: 0.15
    base: 27.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.26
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
    contract_quality: 45.1
    developer_ergonomics: 34.9
    discoverability: 66.1
    operational_transparency: 4.8
  previous_composite: 26.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/wpgraphql/wpgraphql-2026-06-20T201626.png
security:
- kind: domain-security
  name: WPGraphQL Domain Security
  slug: wpgraphql-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: wpgraphql
tags:
- GraphQL
- WordPress
- Headless CMS
- Content Management
- Open Source
- Plugins
- Decoupled WordPress
website: https://www.wpgraphql.com/
---
