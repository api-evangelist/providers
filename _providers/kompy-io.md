---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 54.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Walmart MCP Server by Kompy Agentic Access
  operation_count: 22
  slug: kompy-io-agentic-access
  summary_line: 22 operations
api_count: 1
apis:
- baseURL: https://api.kompy.io/api/v1
  baseurl_source: declared
  description: The Account API from Walmart MCP Server by Kompy, for account.
  name: Walmart MCP Server by Kompy Account API
  slug: kompy-io-account-api
- baseURL: https://api.kompy.io/api/v1
  baseurl_source: declared
  description: The Categories API from Walmart MCP Server by Kompy, for categories.
  name: Walmart MCP Server by Kompy Categories API
  slug: kompy-io-categories-api
- baseURL: https://api.kompy.io/api/v1
  baseurl_source: declared
  description: The History API from Walmart MCP Server by Kompy, for history.
  name: Walmart MCP Server by Kompy History API
  slug: kompy-io-history-api
- baseURL: https://api.kompy.io/api/v1
  baseurl_source: declared
  description: The Offers API from Walmart MCP Server by Kompy, for offers.
  name: Walmart MCP Server by Kompy Offers API
  slug: kompy-io-offers-api
- baseURL: https://api.kompy.io/api/v1
  baseurl_source: declared
  description: The Products API from Walmart MCP Server by Kompy, for products.
  name: Walmart MCP Server by Kompy Products API
  slug: kompy-io-products-api
- baseURL: https://api.kompy.io/api/v1
  baseurl_source: declared
  description: The Reviews API from Walmart MCP Server by Kompy, for reviews.
  name: Walmart MCP Server by Kompy Reviews API
  slug: kompy-io-reviews-api
- baseURL: https://api.kompy.io/api/v1
  baseurl_source: declared
  description: The Search API from Walmart MCP Server by Kompy, for search.
  name: Walmart MCP Server by Kompy Search API
  slug: kompy-io-search-api
- baseURL: https://api.kompy.io/api/v1
  baseurl_source: declared
  description: The Sellers API from Walmart MCP Server by Kompy, for sellers.
  name: Walmart MCP Server by Kompy Sellers API
  slug: kompy-io-sellers-api
- baseURL: https://api.kompy.io/api/v1
  baseurl_source: declared
  description: The System API from Walmart MCP Server by Kompy, for system.
  name: Walmart MCP Server by Kompy System API
  slug: kompy-io-system-api
artifact_total: 21
common:
- group: agent
  href: https://artifacts.apis.io/kompy-io/agentic-access/kompy-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/kompy-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/kompy-io/plans/kompy-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kompy-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/kompy-io/rules/kompy-io-rules.yml
  title: ''
  type: Spectral
  url: rules/kompy-io-rules.yml
- group: design
  href: https://artifacts.apis.io/kompy-io/json-ld/kompy-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/kompy-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/kompy-io/vocabulary/kompy-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/kompy-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/kompy-io/data-model/kompy-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/kompy-io-data-model.yml
- group: auth
  href: https://artifacts.apis.io/kompy-io/authentication/kompy-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kompy-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/kompy-io/errors/kompy-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/kompy-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/kompy-io/conformance/kompy-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kompy-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/kompy-io/llms/kompy-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kompy-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/kompy-io/well-known/kompy-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kompy-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/kompy-io/hosts/kompy-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/kompy-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/kompy-io/vendors/kompy-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/kompy-io-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://kompy.io/login
- group: auth
  href: https://artifacts.apis.io/kompy-io/security/kompy-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kompy-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kompy.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://kompy.io/docs
- group: docs
  title: ''
  type: Documentation
  url: https://kompy.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://kompy.io/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://kompy.io/docs/authentication
- group: operate
  title: ''
  type: Support
  url: https://kompy.io/contact
- group: company
  title: ''
  type: Blog
  url: https://kompy.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://kompy.io/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kompy.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kompy.io/privacy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://api.kompy.io/mcp
  - status: 200
    url: https://kompy.io/
  reason: partner-login
  state: gated
created: '2026-12-25'
description: Kompy provides a Walmart MCP Server offering developers and AI agents access to comprehensive product data, including detailed product information, search capabilities, seller details, customer reviews, and full price‑history tracking. The service delivers clean JSON via REST endpoints and MCP, enabling integration into applications, analytics pipelines, and price‑monitoring tools. It is an independent platform that aggregates Walmart catalog data for programmatic use.
image: https://kompy.io/og.jpg?v=0352c796
json_schemas:
- name: Badge
  property_count: 2
  slug: kompy-io-badge
- name: CategoryLink
  property_count: 7
  slug: kompy-io-category-link
- name: ContentSection
  property_count: 7
  slug: kompy-io-content-section
- name: CustomerReview
  property_count: 9
  slug: kompy-io-customer-review
- name: ProductTile
  property_count: 32
  slug: kompy-io-product-tile
- name: SellerReview
  property_count: 21
  slug: kompy-io-seller-review
jsonld:
- class_count: 9
  name: Kompy Io Context
  property_count: 69
  slug: kompy-io-context
layout: provider
modified: '2026-12-25'
name: Walmart MCP Server by Kompy
nav: Providers
network: true
overview: 'Walmart MCP Server by Kompy publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Account API, Categories API, History API, and 6 more. Tagged areas include Company, Walmart, Data, and MCP.


  The Walmart MCP Server by Kompy catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Walmart MCP Server by Kompy''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 18 more developer resources.'
plans:
- name: Walmart MCP Server by Kompy Plans Pricing
  plan_count: 3
  slug: kompy-io-plans-pricing
random_paper: 21
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Walmart MCP Server by Kompy API Rules
  rule_count: 62
  severity_counts:
    error: 50
    hint: 0
    info: 5
    warn: 7
  slug: kompy-io-rules
score:
  band: developing
  composite: 52.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 52.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.91
  coverage:
    artifact_dirs: 20
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 79.2
    developer_ergonomics: 55.8
    discoverability: 64.3
    operational_transparency: 0.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: Walmart MCP Server by Kompy Authentication
  slug: kompy-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Walmart MCP Server by Kompy Domain Security
  slug: kompy-io-domain-security
  summary_line: TLSv1.3 · HSTS
slug: kompy-io
tags:
- Company
- Walmart
- Data
- MCP
website: https://kompy.io/
---
