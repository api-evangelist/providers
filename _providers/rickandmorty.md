---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - plans
  - security
  trial: false
  try_now: true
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
api_count: 2
apis:
- description: RESTful API providing access to characters, locations, and episodes from the Rick and Morty animated series. Returns paginated JSON responses with up to 20 results per page.
  name: Rick and Morty REST API
  slug: rick-and-morty-rest-api
- description: GraphQL endpoint for querying Rick and Morty characters, locations, and episodes with flexible field selection and filtering.
  name: Rick and Morty GraphQL API
  slug: rick-and-morty-graphql-api
artifact_total: 7
common:
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/afuh/rick-and-morty-api/issues
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/afuh/rick-and-morty-api/blob/master/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/afuh/rick-and-morty-api/blob/master/CONTRIBUTING.md
- group: auth
  href: https://artifacts.apis.io/rickandmorty/security/rickandmorty-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rickandmorty-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rickandmortyapi.com
- group: docs
  title: ''
  type: Documentation
  url: https://rickandmortyapi.com/documentation
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/afuh
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/afuh/rick-and-morty-api
- group: company
  title: ''
  type: Blog
  url: https://github.com/afuh/rick-and-morty-api/blob/master/CHANGELOG.md
- group: commercial
  title: ''
  type: Pricing
  url: https://rickandmortyapi.com/support-us
- group: operate
  title: ''
  type: StatusPage
  url: https://status.rickandmortyapi.com
- group: commercial
  href: https://artifacts.apis.io/rickandmorty/plans/rickandmorty-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rickandmorty-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/rickandmorty/rate-limits/rickandmorty-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rickandmorty-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/rickandmorty/finops/rickandmorty-finops.yml
  title: ''
  type: FinOps
  url: finops/rickandmorty-finops.yml
- group: commercial
  title: ''
  type: License
  url: https://github.com/afuh/rick-and-morty-api/blob/master/LICENSE
created: '2026-06-13'
description: Free REST and GraphQL API providing data about characters, locations, and episodes from the Rick and Morty animated series. No authentication required. Offers access to 826 characters, 126 locations, and 51 episodes with filtering, pagination, and character images.
finops:
- has_sources: false
  method: generated
  name: Rick and Morty API Finops
  primary_unit: ''
  service_category: ''
  slug: rickandmorty-finops
  template: true
graphqls:
- description: The Rick and Morty GraphQL API provides a flexible query interface for accessing data from the Rick and Morty animated series. It exposes three core data types — Character, Location, and Episode — and
  name: Rick and Morty GraphQL API
  slug: rickandmorty-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/rickandmorty.png
layout: provider
modified: '2026-06-13'
name: Rick and Morty API
nav: Providers
network: true
overview: 'Rick and Morty API is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including Rick and Morty REST API, and 1 more. Tagged areas include Rick and Morty, Characters, Episodes, Entertainment, and GraphQL.


  Rick and Morty API''s developer surface includes documentation, engineering blog, pricing, and 12 more developer resources.'
plans:
- name: Rick and Morty API Plans Pricing
  plan_count: 1
  slug: rickandmorty-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 2
  name: Rick and Morty API Rate Limits
  slug: rickandmorty-rate-limits
score:
  band: emerging
  composite: 22.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    - against: base
      contribution: 1.77
      facet: open_source
      score: 40.0
      weight: 0.1
    base: 22.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.33
  coverage:
    artifact_dirs: 12
    catalog_earned: 41.0
    catalog_earned_first_party: 0.0
    catalog_gap: 74.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 34.1
    developer_ergonomics: 9.3
    discoverability: 66.1
    operational_transparency: 21.4
  open_source:
    applies: true
    score: 40.0
  previous_composite: 22.3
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
screenshot: https://apis.io/screenshots/rickandmorty/rickandmorty-2026-06-20T193112.png
security:
- kind: domain-security
  name: Rick and Morty API Domain Security
  slug: rickandmorty-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: rickandmorty
tags:
- Rick and Morty
- Characters
- Episodes
- Entertainment
- GraphQL
- REST
- Free
- Open Source
website: https://rickandmortyapi.com
---
