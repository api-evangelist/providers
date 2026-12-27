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
  score: 18.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'RESTful API for managing all Bagisto e-commerce operations including products, categories, customers, orders, inventory, cart, checkout, and administrative functions. Provides separate Shop and Admin '
  name: Bagisto REST API
  slug: bagisto-rest-api
- description: GraphQL API for Bagisto providing flexible query-based access to storefront and catalog data as an alternative to the REST API.
  name: Bagisto GraphQL API
  slug: bagisto-graphql-api
artifact_total: 7
common:
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/bagisto/bagisto/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/bagisto/bagisto/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/bagisto/bagisto/blob/2.4/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/bagisto/bagisto/blob/2.4/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/bagisto/bagisto/blob/2.4/.github/CONTRIBUTING.md
- group: commercial
  title: MIT
  type: License
  url: https://github.com/bagisto/bagisto/blob/2.4/LICENSE
- group: auth
  href: https://artifacts.apis.io/bagisto/security/bagisto-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bagisto-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bagisto.com/en/
- group: docs
  title: ''
  type: Documentation
  url: https://devdocs.bagisto.com/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/bagisto
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/bagisto/bagisto
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/bagisto/rest-api
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/bagisto/
- group: company
  title: ''
  type: Blog
  url: https://bagisto.com/en/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://bagisto.com/en/cloud-hosting/
- group: other
  title: ''
  type: X
  url: https://x.com/BagistoShop
- group: operate
  title: ''
  type: Forums
  url: https://forums.bagisto.com/
- group: commercial
  href: https://artifacts.apis.io/bagisto/plans/bagisto-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bagisto-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/bagisto/rate-limits/bagisto-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bagisto-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/bagisto/finops/bagisto-finops.yml
  title: ''
  type: FinOps
  url: finops/bagisto-finops.yml
- group: commercial
  href: https://artifacts.apis.io/bagisto/data-license/bagisto-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bagisto-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/bagisto/agent-skills
created: '2026-06-13'
description: Bagisto is a free and open-source Laravel e-commerce platform that provides REST and GraphQL APIs for managing products, categories, customers, orders, inventory, carts, and multi-channel selling. Built on Laravel Sanctum, the API offers both a public Storefront API and a full-control Admin API, making it suitable for headless commerce, mobile apps, and third-party integrations.
finops:
- has_sources: false
  method: generated
  name: Bagisto Finops
  primary_unit: ''
  service_category: ''
  slug: bagisto-finops
  template: true
graphqls:
- description: Bagisto provides a GraphQL API built on the [Lighthouse](https://lighthouse-php.com/) PHP GraphQL server library. The API covers both a **Shop API** (storefront, public and authenticated customer oper
  name: Bagisto GraphQL API
  slug: bagisto-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bagisto.png
layout: provider
modified: '2026-06-13'
name: Bagisto
nav: Providers
network: true
overview: 'Bagisto is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including REST API, and 1 more. Tagged areas include E-Commerce, Laravel, Open Source, Product, and Order.


  Bagisto''s developer surface includes documentation, engineering blog, pricing, and 19 more developer resources.'
plans:
- name: Bagisto Plans Pricing
  plan_count: 3
  slug: bagisto-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 3
  name: Bagisto Rate Limits
  slug: bagisto-rate-limits
score:
  band: thin
  composite: 38.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.1
      facet: regulatory
      mean: 15.1
      score: 14.4
      weight: 0.15
    - against: base
      contribution: 6.85
      facet: open_source
      score: 100.0
      weight: 0.1
    base: 31.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.28
  coverage:
    artifact_dirs: 12
    catalog_earned: 43.0
    catalog_earned_first_party: 0.0
    catalog_gap: 72.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 40.2
    developer_ergonomics: 34.2
    discoverability: 66.1
    operational_transparency: 35.7
  open_source:
    applies: true
    score: 100.0
  previous_composite: 38.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bagisto/bagisto-2026-06-20T172936.png
security:
- kind: domain-security
  name: Bagisto Domain Security
  slug: bagisto-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bagisto
tags:
- E-Commerce
- Laravel
- Open Source
- Product
- Order
- Customers
- Inventory
- Multi-Channel
- Headless Commerce
website: https://bagisto.com/en/
---
