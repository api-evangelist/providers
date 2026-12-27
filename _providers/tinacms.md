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
  score: 16.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: A GraphQL API generated from your TinaCMS schema that serves Markdown and JSON content stored in Git repositories. Available locally via the tinacms dev CLI (localhost:4001) or hosted via TinaCloud wi
  name: TinaCMS GraphQL Content API
  slug: graphql-content-api
artifact_total: 7
common:
- group: auth
  href: https://artifacts.apis.io/tinacms/security/tinacms-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/tinacms-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/tinacms/security/tinacms-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tinacms-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tina.io
- group: docs
  title: ''
  type: Documentation
  url: https://tina.io/docs
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/tinacms
- group: company
  title: ''
  type: LinkedIn
  url: https://linkedin.com/company/tinacms
- group: company
  title: ''
  type: Blog
  url: https://tina.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://tina.io/pricing
- group: other
  title: ''
  type: X
  url: https://x.com/tinacms
- group: commercial
  href: https://artifacts.apis.io/tinacms/plans/tinacms-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tinacms-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/tinacms/rate-limits/tinacms-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tinacms-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tinacms/finops/tinacms-finops.yml
  title: ''
  type: FinOps
  url: finops/tinacms-finops.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/tinacms/tina-migration-skills
created: '2026-06-13'
description: TinaCMS is an open-source, Git-backed headless CMS that provides a GraphQL Content API for managing Markdown, MDX, and JSON content stored in Git repositories. It enables real-time visual editing for Next.js, Astro, and other frameworks, with TinaCloud offering a hosted Data Layer that indexes and serves content via per-project GraphQL endpoints with editorial workflow, media management, and authentication support.
finops:
- has_sources: false
  method: generated
  name: TinaCMS Finops
  primary_unit: ''
  service_category: ''
  slug: tinacms-finops
  template: true
graphqls:
- description: TinaCMS generates a GraphQL Content API from your schema definitions in `tina/config.ts`. The API exposes every content collection you define as both single-document queries (`<collection>(relativePat
  name: TinaCMS GraphQL API
  slug: tinacms-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tinacms.png
layout: provider
modified: '2026-06-13'
name: TinaCMS
nav: Providers
network: true
overview: 'TinaCMS is listed with 1 API on the [APIs.io](https://apis.io/) network: GraphQL Content API. Tagged areas include CMS, Headless CMS, GraphQL, Version Control, and Content Management.


  TinaCMS''s developer surface includes documentation, engineering blog, pricing, and 10 more developer resources.'
plans:
- name: TinaCMS Plans Pricing
  plan_count: 5
  slug: tinacms-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 3
  name: TinaCMS Rate Limits
  slug: tinacms-rate-limits
score:
  band: emerging
  composite: 26.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    base: 26.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.14
  coverage:
    artifact_dirs: 10
    catalog_earned: 43.0
    catalog_earned_first_party: 0.0
    catalog_gap: 72.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 39.0
    developer_ergonomics: 17.9
    discoverability: 73.2
    operational_transparency: 21.4
  previous_composite: 26.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tinacms/tinacms-2026-06-20T195408.png
security:
- kind: domain-security
  name: TinaCMS Domain Security
  slug: tinacms-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: TinaCMS Vulnerability Disclosure
  slug: tinacms-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: tinacms
tags:
- CMS
- Headless CMS
- GraphQL
- Version Control
- Content Management
- Visual Editing
- Markdown
- Open Source
website: https://tina.io
---
