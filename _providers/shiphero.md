---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: documented
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: ShipHero's primary public API built on GraphQL, providing programmatic access to warehouse management data and operations including inventory, orders, shipments, purchase orders, returns, wholesale or
  name: ShipHero GraphQL API
  slug: graphql-api
artifact_total: 9
common:
- group: auth
  href: https://artifacts.apis.io/shiphero/security/shiphero-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/shiphero-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/shiphero/security/shiphero-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shiphero-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://shiphero.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.shiphero.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.shiphero.com/getting-started/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Shiphero
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/shiphero
- group: company
  title: ''
  type: Blog
  url: https://shiphero.com/blog
- group: other
  title: ''
  type: X
  url: https://x.com/weareshiphero
- group: operate
  title: ''
  type: StatusPage
  url: https://status.shiphero.com/
- group: commercial
  href: https://artifacts.apis.io/shiphero/plans/shiphero-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/shiphero-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/shiphero/rate-limits/shiphero-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/shiphero-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/shiphero/finops/shiphero-finops.yml
  title: ''
  type: FinOps
  url: finops/shiphero-finops.yml
- group: other
  href: https://artifacts.apis.io/shiphero/compliance/shiphero-compliance.yml
  title: ''
  type: Attestations
  url: compliance/shiphero-compliance.yml
created: '2026-06-12'
description: ShipHero is a warehouse management system (WMS) and fulfillment platform designed for brands and third-party logistics (3PL) providers operating eCommerce direct-to-consumer fulfillment. The platform exposes a GraphQL public API with 69 queries, 120 mutations, and 599 types covering inventory, orders, shipments, purchase orders, returns, and warehouse operations. Authentication uses JWT bearer tokens obtained via username and password credentials, with access tokens valid for 28 days and refresh-token-based renewal. ShipHero enforces a credit-based rate limit system and supports 18 webhook event types for real-time integration with fulfillment workflows.
finops:
- has_sources: false
  method: generated
  name: ShipHero Finops
  primary_unit: ''
  service_category: ''
  slug: shiphero-finops
  template: true
graphqls:
- description: 'ShipHero exposes a single GraphQL endpoint that provides programmatic access to warehouse management and fulfillment operations. The API covers inventory, orders, shipments, purchase orders, returns, '
  name: ShipHero GraphQL API
  slug: shiphero-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/shiphero.png
jsonld:
- class_count: 46
  name: Shiphero Context
  property_count: 37
  slug: shiphero-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.shiphero.com over HTTP.
  name: ShipHero MCP Server
  slug: shiphero
modified: '2026-06-12'
name: ShipHero
nav: Providers
network: true
overview: 'ShipHero is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Warehouse Management, Fulfillment, E-Commerce, GraphQL, and Inventory.


  The ShipHero catalog on APIs.io includes 1 JSON-LD context.


  ShipHero''s developer surface includes documentation, getting-started guide, engineering blog, and 11 more developer resources.'
plans:
- name: ShipHero Plans Pricing
  plan_count: 3
  slug: shiphero-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 6
  name: ShipHero Rate Limits
  slug: shiphero-rate-limits
score:
  band: thin
  composite: 31.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.38
      facet: regulatory
      mean: 15.1
      score: 12.6
      weight: 0.15
    base: 31.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.96
  coverage:
    artifact_dirs: 13
    catalog_earned: 54.0
    catalog_earned_first_party: 0.0
    catalog_gap: 61.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 45.8
    developer_ergonomics: 23.3
    discoverability: 75.0
    operational_transparency: 33.3
  previous_composite: 31.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/shiphero/shiphero-2026-06-20T193816.png
security:
- kind: domain-security
  name: ShipHero Domain Security
  slug: shiphero-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: ShipHero Trust Center
  slug: shiphero-trust-center
  summary_line: SOC 2, GDPR
slug: shiphero
tags:
- Warehouse Management
- Fulfillment
- E-Commerce
- GraphQL
- Inventory
- Order
- Shipments
- 3PL
- Logistics
website: https://shiphero.com/
---
