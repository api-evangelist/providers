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
  band: human-only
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Local, build-time GraphQL data layer exposed by the Gatsby framework to query content sourced from plugins (CMSs, filesystem, APIs). This is not a hosted public API; it runs inside a developer's Gatsb
  name: Gatsby GraphQL Data Layer
  slug: graphql-data-layer
artifact_total: 3
common:
- group: company
  title: ''
  type: Blog
  url: https://www.gatsbyjs.com/blog/
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/gatsbyjs/gatsby/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/gatsbyjs/gatsby/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/gatsbyjs/gatsby/blob/master/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/gatsbyjs/gatsby/blob/master/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/gatsbyjs/gatsby/blob/master/CONTRIBUTING.md
- group: commercial
  title: MIT
  type: License
  url: https://github.com/gatsbyjs/gatsby/blob/master/LICENSE
- group: auth
  href: https://artifacts.apis.io/gatsby/security/gatsby-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gatsby-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/gatsbyjs
- group: company
  title: ''
  type: Website
  url: https://www.gatsbyjs.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.gatsbyjs.com/docs/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/gatsbyjs
- group: other
  title: ''
  type: Netlify (Successor Hosting)
  url: https://www.netlify.com/gatsby/
- group: operate
  title: ''
  type: Community
  url: https://www.gatsbyjs.com/contributing/community/
created: '2026-05-11'
description: Gatsby is an open-source, React-based framework for building fast, secure, content-driven websites and applications using GraphQL data sourcing, static site generation (SSG), server-side rendering (SSR), and deferred static generation (DSG). Gatsby is now stewarded by Netlify, which acquired the company in 2023 and sunset the hosted Gatsby Cloud build and preview service, migrating customers to Netlify's unified platform. Gatsby itself is a build-time framework and does not expose a public hosted REST API; integrations are performed locally through its GraphQL data layer and plugin ecosystem.
graphqls:
- description: Local, build-time GraphQL data layer exposed by the Gatsby framework to query content sourced from plugins (CMSs, filesystem, APIs). This is not a hosted public API; it runs inside a developer's Gatsb
  name: Gatsby GraphQL API
  slug: gatsby-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/gatsby.png
layout: provider
modified: '2026-10-06'
name: Gatsby
nav: Providers
network: true
overview: 'Gatsby is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Static Site Generator, JAMstack, React, GraphQL, and Build Tools.


  Gatsby''s developer surface includes engineering blog, documentation, and 12 more developer resources.'
random_paper: 10
score:
  band: emerging
  composite: 21.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 15.1
      score: 8.9
      weight: 0.15
    - against: base
      contribution: 8.64
      facet: open_source
      score: 100.0
      weight: 0.1
    base: 13.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.3
  coverage:
    artifact_dirs: 7
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 66.1
    operational_transparency: 28.6
  open_source:
    applies: true
    score: 100.0
  previous_composite: 21.3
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
screenshot: https://apis.io/screenshots/gatsby/gatsby-2026-06-20T181654.png
security:
- kind: domain-security
  name: Gatsby Domain Security
  slug: gatsby-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: gatsby
tags:
- Static Site Generator
- JAMstack
- React
- GraphQL
- Build Tools
- Frontend Framework
- Web Development
website: https://www.gatsbyjs.com
---
