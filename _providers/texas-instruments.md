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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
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
  score: 35.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Texas Instruments Agentic Access
  operation_count: 8
  slug: texas-instruments-agentic-access
  summary_line: 8 operations · 1 acting
api_count: 2
apis:
- baseURL: https://transact.ti.com/v2/store
  baseurl_source: declared
  description: Financial document and invoice retrieval
  name: Texas Instruments Financial API
  slug: texas-instruments-financial-api
- baseURL: https://transact.ti.com/v2/store
  baseurl_source: declared
  description: Order creation and retrieval
  name: Texas Instruments Orders API
  slug: texas-instruments-orders-api
- baseURL: https://transact.ti.com/v1
  baseurl_source: contract
  description: Product details and parametric data
  name: Texas Instruments Product Information API
  slug: texas-instruments-product-information-api
- baseURL: https://transact.ti.com/v1
  baseurl_source: contract
  description: Single-call product details including quality and reliability
  name: Texas Instruments Product Information Orchestrated API
  slug: texas-instruments-product-information-orchestrated-api
- baseURL: https://transact.ti.com/v2/store
  baseurl_source: declared
  description: Product inventory, pricing, and catalog endpoints
  name: Texas Instruments Products API
  slug: texas-instruments-products-api
- baseURL: https://transact.ti.com/v2/store
  baseurl_source: declared
  description: Advanced Ship Notice (ASN) retrieval
  name: Texas Instruments Shipments API
  slug: texas-instruments-shipments-api
artifact_total: 28
collections:
- collection_type: open
  name: Texas Instruments Product Information Financial API
  slug: open-texas-instruments-financial-api
- collection_type: open
  name: Texas Instruments Product Information Financial Orders API
  slug: open-texas-instruments-orders-api
- collection_type: open
  name: Texas Instruments Financial Product Information API
  slug: open-texas-instruments-product-information-api
- collection_type: open
  name: Texas Instruments Product Information Financial Product Information Orchestrated API
  slug: open-texas-instruments-product-information-orchestrated-api
- collection_type: open
  name: Texas Instruments Product Information API
  slug: open-texas-instruments-product-information
- collection_type: open
  name: Texas Instruments Product Information Financial Products API
  slug: open-texas-instruments-products-api
- collection_type: open
  name: Texas Instruments Product Information Financial Shipments API
  slug: open-texas-instruments-shipments-api
- collection_type: open
  name: Texas Instruments Store API
  slug: open-texas-instruments-store
common:
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/texas-instruments/overview
- group: commercial
  href: https://artifacts.apis.io/texas-instruments/plans/texas-instruments-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/texas-instruments-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/texas-instruments/rate-limits/texas-instruments-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/texas-instruments-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/texas-instruments/finops/texas-instruments-finops.yml
  title: ''
  type: FinOps
  url: finops/texas-instruments-finops.yml
- group: other
  href: https://artifacts.apis.io/texas-instruments/capabilities/texas-instruments-capability-edges.yml
  title: Texas Instruments Business Capability Map
  type: CapabilityMap
  url: capabilities/texas-instruments-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/texas-instruments/agentic-access/texas-instruments-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/texas-instruments-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/texas-instruments/security/texas-instruments-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/texas-instruments-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/texas-instruments/authentication/texas-instruments-authentication.yml
  title: ''
  type: Authentication
  url: authentication/texas-instruments-authentication.yml
- group: auth
  href: https://artifacts.apis.io/texas-instruments/scopes/texas-instruments-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/texas-instruments-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/TexasInstruments
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/texas-instruments
- group: company
  title: ''
  type: Website
  url: https://www.texas-instruments.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api-portal.ti.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.ti.com/developer-api/overview.html
- group: start
  title: ''
  type: GettingStarted
  url: https://api-portal.ti.com/store-api-getstarted
- group: operate
  title: ''
  type: Support
  url: https://api-portal.ti.com/support
- group: operate
  title: ''
  type: FAQ
  url: https://api-portal.ti.com/faq
- group: docs
  href: https://artifacts.apis.io/texas-instruments/openapi/_original/texas-instruments-store-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/texas-instruments-store-openapi.yml
- group: docs
  href: https://artifacts.apis.io/texas-instruments/openapi/_original/texas-instruments-product-information-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/texas-instruments-product-information-openapi.yml
- group: docs
  href: https://artifacts.apis.io/texas-instruments/json-schema/ti-product-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/ti-product-schema.json
- group: design
  href: https://artifacts.apis.io/texas-instruments/json-ld/texas-instruments-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/texas-instruments-context.jsonld
- group: design
  href: https://artifacts.apis.io/texas-instruments/vocabulary/texas-instruments-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/texas-instruments-vocabulary.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/texasinstruments/ti-agentic-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/texasinstruments/pru-simulator
created: '2026-03-21'
description: Texas Instruments is an American technology company that designs and manufactures semiconductors and various integrated circuits for industrial, automotive, personal electronics, communications equipment, and enterprise systems markets. TI provides a developer API portal at api-portal.ti.com offering Store APIs for inventory, ordering, and shipment tracking, as well as Product Information APIs for accessing parametric data, quality, and reliability information on TI's extensive semiconductor catalog.
examples:
- key_count: 2
  name: Texas Instruments Store Create Order Example
  slug: texas-instruments-store-create-order-example
- key_count: 2
  name: Texas Instruments Store Get Product Example
  slug: texas-instruments-store-get-product-example
finops:
- has_sources: false
  method: generated
  name: Texas Instruments Finops
  primary_unit: request
  service_category: API
  slug: texas-instruments-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/texas-instruments.png
json_schemas:
- name: TI Product
  property_count: 20
  slug: ti-product
json_structures:
- name: Ti Product Structure
  property_count: 0
  slug: ti-product-structure
jsonld:
- class_count: 3
  name: Texas Instruments Context
  property_count: 26
  slug: texas-instruments-context
layout: provider
modified: '2026-05-19'
name: Texas Instruments
nav: Providers
network: true
overview: 'Texas Instruments publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Financial API, Orders API, Product Information API, and 3 more. Tagged areas include Electronics, Ordering, Semiconductors, Supply Chain, and Fortune 500.


  The Texas Instruments catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Texas Instruments'' developer surface includes authentication, documentation, getting-started guide, support, FAQ, and 19 more developer resources.'
plans:
- name: Texas Instruments Plans Pricing
  plan_count: 3
  slug: texas-instruments-plans-pricing
press:
- date: ''
  title: Texas Instruments boosts in-house chip output for AI ...
  url: https://www.facebook.com/nikkeiasia/posts/texas-instruments-boosts-in-house-chip-output-for-ai-infrastructure-boom/1391104596386135/
- date: ''
  title: 'Texas Instruments Earnings: All Aboard the AI Train'
  url: https://www.morningstar.com/stocks/texas-instruments-earnings-all-aboard-ai-train
- date: ''
  title: TI expands microcontroller portfolio and software ...
  url: https://www.prnewswire.com/news-releases/ti-expands-microcontroller-portfolio-and-software-ecosystem-to-enable-edge-ai-in-every-device-302708210.html
- date: ''
  title: Texas Instruments plans to invest more than $60 billion ...
  url: https://www.ti.com/about-ti/newsroom/news-releases/2025/texas-instruments-plans-to-invest-more-than--60-billion-to-manufacture-billions-of-foundational-semiconductors-in-the-us.html
- date: ''
  title: TI's new power-management solutions enable scalable AI ...
  url: https://www.ti.com/about-ti/newsroom/news-releases/2025/tis-new-power-management-solutions-enable-scalable-ai-infrastructures.html
random_paper: 22
rate_limits:
- limit_count: 5
  name: Texas Instruments Rate Limits
  slug: texas-instruments-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Texas Instruments — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: texas-instruments-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 48
  extends:
  - spectral:oas
  name: Texas Instruments API Rules
  rule_count: 7
  severity_counts:
    error: 2
    hint: 0
    info: 2
    warn: 3
  slug: texas-instruments-rules
scopes:
- name: Texas Instruments Scopes
  scope_count: 0
  slug: texas-instruments-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: thin
  composite: 38.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.99
      facet: regulatory
      mean: 15.1
      score: 21.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 38.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.87
  coverage:
    artifact_dirs: 24
    catalog_earned: 60.0
    catalog_earned_first_party: 0.0
    catalog_gap: 55.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 27.3
    contract_quality: 60.3
    developer_ergonomics: 54.0
    discoverability: 66.1
    operational_transparency: 11.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 38.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/texas-instruments/texas-instruments-2026-06-20T195203.png
security:
- kind: authentication
  name: Texas Instruments Authentication
  slug: texas-instruments-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Texas Instruments Domain Security
  slug: texas-instruments-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: texas-instruments
tags:
- Electronics
- Ordering
- Semiconductors
- Supply Chain
- Fortune 500
website: https://www.texas-instruments.com
---
