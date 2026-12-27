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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 15.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'SilverStripe''s GraphQL API provides a content API layer for getting data in and out of the CMS. It supports schema generation from DataObject models, custom types and queries, and extensible schemas. '
  name: SilverStripe GraphQL API
  slug: graphql-api
- description: SilverStripe provides REST API capabilities via the restfulserver module, allowing CRUD operations on DataObject models over HTTP. Authentication supports API token headers (x-api-token) and session-b
  name: SilverStripe REST API
  slug: rest-api
artifact_total: 7
common:
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/silverstripe/silverstripe-restfulserver/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/silverstripe/silverstripe-restfulserver/releases
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/silverstripe/silverstripe-restfulserver/blob/3/code-of-conduct.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/silverstripe/.github/blob/master/CONTRIBUTING.md
- group: commercial
  title: BSD-3-Clause
  type: License
  url: https://github.com/silverstripe/silverstripe-restfulserver/blob/3/LICENSE
- group: auth
  href: https://artifacts.apis.io/silverstripe/security/silverstripe-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/silverstripe-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.silverstripe.org/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.silverstripe.org/
- group: docs
  title: ''
  type: APIReference
  url: https://api.silverstripe.org/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/silverstripe
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/silverstripe/
- group: company
  title: ''
  type: Blog
  url: https://www.silverstripe.org/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.silverstripe.org/software/
- group: operate
  title: ''
  type: StatusPage
  url: https://github.com/silverstripe/platform-status-page
- group: other
  title: ''
  type: X
  url: https://twitter.com/silverstripe
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.silverstripe.org/en/6/changelogs/
- group: commercial
  href: https://artifacts.apis.io/silverstripe/plans/silverstripe-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/silverstripe-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/silverstripe/rate-limits/silverstripe-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/silverstripe-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/silverstripe/finops/silverstripe-finops.yml
  title: ''
  type: FinOps
  url: finops/silverstripe-finops.yml
created: '2026-06-13'
description: SilverStripe is an open-source PHP content management system and framework with a GraphQL and REST API for managing pages, assets, versioning, and custom data objects. It powers 50,000+ live sites and provides a flexible, extensible platform for developers to build content-driven web applications with enterprise-level security and an intuitive editing experience.
finops:
- has_sources: false
  method: generated
  name: SilverStripe Finops
  primary_unit: ''
  service_category: ''
  slug: silverstripe-finops
  template: true
graphqls:
- description: SilverStripe CMS provides a GraphQL API via the optional `silverstripe/graphql` module. The schema is code-generated at build time from DataObject models configured in YAML. Types, queries, and mutati
  name: SilverStripe GraphQL API
  slug: silverstripe-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/silverstripe.png
layout: provider
modified: '2026-06-13'
name: SilverStripe
nav: Providers
network: true
overview: 'SilverStripe is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include CMS, Content Management, GraphQL, REST API, and PHP.


  SilverStripe''s developer surface includes documentation, API reference, engineering blog, pricing, changelog, and 14 more developer resources.'
plans:
- name: SilverStripe Plans Pricing
  plan_count: 2
  slug: silverstripe-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 3
  name: SilverStripe Rate Limits
  slug: silverstripe-rate-limits
score:
  band: thin
  composite: 30.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    - against: base
      contribution: 3.68
      facet: open_source
      score: 65.0
      weight: 0.1
    base: 28.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.78
  coverage:
    artifact_dirs: 10
    catalog_earned: 42.0
    catalog_earned_first_party: 0.0
    catalog_gap: 73.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 45.1
    developer_ergonomics: 20.9
    discoverability: 66.1
    operational_transparency: 40.5
  open_source:
    applies: true
    score: 65.0
  previous_composite: 30.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/silverstripe/silverstripe-2026-06-20T193925.png
security:
- kind: domain-security
  name: SilverStripe Domain Security
  slug: silverstripe-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: silverstripe
tags:
- CMS
- Content Management
- GraphQL
- REST API
- PHP
- Open Source
- Framework
- Pages
- Assets
- Versioning
website: https://www.silverstripe.org/
---
