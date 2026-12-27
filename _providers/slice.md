---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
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
  score: 19.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Slice Agentic Access
  operation_count: 10
  slug: slice-agentic-access
  summary_line: 10 operations · 6 acting
api_count: 2
apis:
- description: Create, retrieve, update, and cancel orders against a Slice shop.
  name: Slice Orders API
  phrasing_intents:
  - id: createOrder
    intent: Place a new order at a shop
    question: How do I place a new pizza order through the Slice API?
  - id: getOrder
    intent: Get an order
    question: What is the status of a particular order?
  - id: updateOrder
    intent: Update an existing order
    question: Can I change an order after it has been placed?
  - id: deleteOrder
    intent: Cancel an order
    question: How do I cancel an order I placed by mistake?
  phrasing_ops: 4
  slug: slice-orders-api
- description: Discover pizzerias (shops) in the Slice network.
  name: Slice Shops API
  phrasing_intents:
  - id: getShops
    intent: List pizzerias in the Slice network
    question: Which independent pizzerias are available to order from in the Slice network?
  phrasing_ops: 1
  slug: slice-shops-api
- description: Logical, modeled grouping for a shop's menu - categories, items, sizes, toppings, and pricing (the Owner's Portal exposes shop menu items at owners.slicelife.com/shops/{id}/menu/items). No public endp
  name: Slice Menu API (Modeled)
  slug: slice-menu-api
- description: 'Logical, modeled grouping for the diner accounts, order history, and marketing/loyalty relationships that Slice manages on behalf of shops (consumer identity is handled via Auth0). No public endpoint '
  name: Slice Customers API (Modeled)
  slug: slice-customers-api
artifact_total: 16
collections:
- collection_type: open
  name: Slice Public Orders API
  slug: open-slice-orders-api
- collection_type: open
  name: Slice Public API
  slug: open-slice-public-api-v1
- collection_type: open
  name: Slice Public API
  slug: open-slice-public-api-v2
- collection_type: open
  name: Slice Public Orders Shops API
  slug: open-slice-shops-api
common:
- group: agent
  href: https://artifacts.apis.io/slice/agentic-access/slice-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/slice-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/slice/security/slice-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/slice-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/slice/authentication/slice-authentication.yml
  title: ''
  type: Authentication
  url: authentication/slice-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://slicelife.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.slicelife.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.slicelife.com/docs/Getting-started.md
- group: commercial
  title: ''
  type: Pricing
  url: https://slice.com/pricing/
- group: operate
  title: ''
  type: Support
  url: https://slicelife.com/pages/support
- group: operate
  title: API Support
  type: Contact
  url: mailto:api-support@slicelife.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/slicelife
- group: commercial
  href: https://artifacts.apis.io/slice/plans/slice-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/slice-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/slice/rate-limits/slice-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/slice-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/slice/finops/slice-finops.yml
  title: ''
  type: FinOps
  url: finops/slice-finops.yml
- group: design
  href: https://artifacts.apis.io/slice/vocabulary/slice-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/slice-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/slice/rules/slice-rules.yml
  title: ''
  type: SpectralRules
  url: rules/slice-rules.yml
- group: company
  title: ''
  type: Blog
  url: https://blog.slicelife.com/feed/
- group: company
  title: ''
  type: Blog
  url: https://blog.slicelife.com/
created: '2026-06-02'
description: Slice is an online ordering and management platform built specifically for independent local pizzerias, giving small shops digital ordering, marketing, loyalty, and back-office tools that compete with large delivery marketplaces at a low flat per-order fee. For technology partners, Slice publishes a Slice Public API documented on a Stoplight developer portal, exposing pizzeria-oriented resources such as shops and orders over a RESTful HTTP interface in two versions (v1 and v2). The platform serves pizzeria owners and the partners that integrate ordering, POS, and operations into the Slice network across thousands of locations.
finops:
- has_sources: true
  method: generated
  name: Slice Finops
  primary_unit: ''
  service_category: ''
  slug: slice-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/slice.png
jsonld:
- class_count: 4
  name: Slice Context
  property_count: 4
  slug: slice-context
layout: provider
modified: '2026-06-03'
name: Slice
nav: Providers
network: true
overview: 'Slice publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Orders API, Shops API, and 2 more. Tagged areas include Restaurant, Pizza, Online Ordering, Local Commerce, and Menus.


  The Slice catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Slice''s developer surface includes authentication, documentation, getting-started guide, pricing, support, engineering blog, and 11 more developer resources.'
plans:
- name: Slice Plans Pricing
  plan_count: 3
  slug: slice-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 2
  name: Slice Rate Limits
  slug: slice-rate-limits
rules:
- authorship: unmarked
  effective_rule_count: 55
  extends:
  - spectral:oas
  name: Slice API Rules
  rule_count: 14
  severity_counts:
    error: 3
    hint: 0
    info: 0
    warn: 11
  slug: slice-rules
score:
  band: thin
  composite: 31.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.24
      facet: regulatory
      mean: 15.1
      score: 13.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.73
  coverage:
    artifact_dirs: 18
    catalog_earned: 50.3
    catalog_earned_first_party: 0.0
    catalog_gap: 64.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 25.0
    contract_quality: 56.7
    developer_ergonomics: 27.9
    discoverability: 57.1
    operational_transparency: 9.5
  previous_composite: 31.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 2
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/slice/slice-2026-06-20T194029.png
security:
- kind: authentication
  name: Slice Authentication
  slug: slice-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Slice Domain Security
  slug: slice-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: slice
tags:
- Restaurant
- Pizza
- Online Ordering
- Local Commerce
- Menus
- Order
website: https://slicelife.com/
---
