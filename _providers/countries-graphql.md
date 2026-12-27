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
- description: A public, free GraphQL endpoint that exposes queryable fields for countries, continents, and languages. Countries can be filtered by code, currency, or continent, and each country record includes fiel
  name: Countries GraphQL API GraphQL API
  slug: graphql-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/countries-graphql/security/countries-graphql-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/countries-graphql-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://countries.trevorblades.com
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/trevorblades/countries
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/in/trevorblades/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/trevorblades
- group: commercial
  title: ''
  type: Pricing
  url: https://github.com/trevorblades/countries#readme
- group: commercial
  href: https://artifacts.apis.io/countries-graphql/plans/countries-graphql-plans.md
  title: ''
  type: Plans
  url: plans/countries-graphql-plans.md
- group: operate
  href: https://artifacts.apis.io/countries-graphql/rate-limits/countries-graphql-rate-limits.md
  title: ''
  type: RateLimits
  url: rate-limits/countries-graphql-rate-limits.md
- group: commercial
  href: https://artifacts.apis.io/countries-graphql/finops/countries-graphql-finops.md
  title: ''
  type: FinOps
  url: finops/countries-graphql-finops.md
created: 2026-06-14
description: Countries GraphQL API is a free, public GraphQL API that provides structured information about countries, continents, and languages around the world. Created by Trevor Blades, it draws from the Countries List dataset and the provinces npm package, returning data such as capital cities, currencies, languages, and AWS region mappings for every country.
graphqls:
- description: A free, public GraphQL API exposing queryable data about countries, continents, and languages worldwide. No authentication is required. The schema centers on three core object types — Country, Contine
  name: Countries GraphQL API GraphQL API
  slug: countries-graphql-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/countries-graphql.png
layout: provider
modified: '2026-06-14'
name: Countries GraphQL API
nav: Providers
network: true
overview: 'Countries GraphQL API is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include GraphQL, Countries, Geography, Open Data, and Free.


  Countries GraphQL API''s developer surface includes documentation, pricing, and 7 more developer resources.'
random_paper: 24
score:
  band: emerging
  composite: 16.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.0
      facet: regulatory
      mean: 13.3
      score: 0.0
      weight: 0.15
    base: 18.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.42
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 34.1
    developer_ergonomics: 9.3
    discoverability: 57.1
    operational_transparency: 4.8
  previous_composite: 16.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/countries-graphql/countries-graphql-2026-06-20T175102.png
security:
- kind: domain-security
  name: Countries GraphQL API Domain Security
  slug: countries-graphql-domain-security
  summary_line: TLSv1.3
slug: countries-graphql
tags:
- GraphQL
- Countries
- Geography
- Open Data
- Free
- Language
- Continents
website: https://countries.trevorblades.com
---
