---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 43.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Resollo Agentic Access
  operation_count: 6
  slug: resollo-com-agentic-access
  summary_line: 6 operations · 3 acting
api_count: 1
apis:
- baseURL: https://resollo.com/api/agent/v1
  baseurl_source: declared
  description: The Orders API from Resollo — 1 operation(s) for orders.
  name: Resollo Orders API
  slug: resollo-com-orders-api
- baseURL: https://resollo.com/api/agent/v1
  baseurl_source: declared
  description: The Products API from Resollo — 3 operation(s) for products.
  name: Resollo Products API
  slug: resollo-com-products-api
- baseURL: https://resollo.com/api/agent/v1
  baseurl_source: declared
  description: The Seller Status API from Resollo — 1 operation(s) for seller status.
  name: Resollo Seller Status API
  slug: resollo-com-seller-status-api
artifact_total: 15
common:
- group: other
  href: https://artifacts.apis.io/resollo-com/capabilities/resollo-com-capability-edges.yml
  title: Resollo Business Capability Map
  type: CapabilityMap
  url: capabilities/resollo-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/resollo-com/agentic-access/resollo-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/resollo-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/resollo-com/rules/resollo-com-rules.yml
  title: ''
  type: Spectral
  url: rules/resollo-com-rules.yml
- group: design
  href: https://artifacts.apis.io/resollo-com/json-ld/resollo-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/resollo-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/resollo-com/vocabulary/resollo-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/resollo-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/resollo-com/data-model/resollo-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/resollo-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/resollo-com/errors/resollo-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/resollo-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/resollo-com/conformance/resollo-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/resollo-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/resollo-com/llms/resollo-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/resollo-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/resollo-com/mcp/resollo-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/resollo-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/resollo-com/well-known/resollo-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/resollo-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/resollo-com/hosts/resollo-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/resollo-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/resollo-com/vendors/resollo-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/resollo-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://www.resollo.com/en/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/resollo
- group: auth
  href: https://artifacts.apis.io/resollo-com/authentication/resollo-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/resollo-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/resollo-com/security/resollo-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/resollo-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.resollo.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.resollo.com/en/guides
- group: docs
  title: ''
  type: APIReference
  url: https://www.resollo.com/.well-known/api-catalog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.resollo.com/en
- group: commercial
  title: ''
  type: Pricing
  url: https://www.resollo.com/en/subscriptions/plans
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.resollo.com/en/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.resollo.com/en/privacy
- group: operate
  title: ''
  type: Support
  url: https://www.resollo.com/en/contact
- group: company
  title: ''
  type: Blog
  url: https://www.resollo.com/en/guides
created: '2026-11-23'
description: Resollo is an AI‑assisted marketplace that enables buying, selling and auctioning of products. It offers AI‑driven listing creation, automated pricing, and integrated shipping, with free plans for sellers and no hidden fees. The platform provides tools for sellers to upload photos, generate product descriptions, and connect AI agents like Claude to enhance listings. Buyers can browse curated collections, and the service includes features such as AI‑generated product profiles, automated background removal, and a subscription model for premium features. Resollo aims to streamline e‑commerce through AI, offering both free and commission‑based plans, and emphasizes privacy and data security.
image: https://www.resollo.com/en/opengraph-image?a6b19ca40f471b6c
json_schemas:
- name: DraftListing
  property_count: 5
  slug: resollo-com-draft-listing
- name: PhotoUploadSession
  property_count: 5
  slug: resollo-com-photo-upload-session
- name: PlaceOrderRequest
  property_count: 8
  slug: resollo-com-place-order-request
- name: PlaceOrderResponse
  property_count: 9
  slug: resollo-com-place-order-response
- name: ProductDetail
  property_count: 23
  slug: resollo-com-product-detail
- name: SellerStatus
  property_count: 17
  slug: resollo-com-seller-status
jsonld:
- class_count: 13
  name: Resollo Com Context
  property_count: 67
  slug: resollo-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at www.resollo.com.
  name: Resollo MCP Server
  slug: resollo-com-mcp-yml
modified: '2026-11-23'
name: Resollo
nav: Providers
network: true
overview: 'Resollo publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Orders API, Products API, and Seller Status API. Tagged areas include Marketplace, Artificial Intelligence, Auctions, and Fixed‑price sales.


  The Resollo catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Resollo''s developer surface includes authentication, documentation, API reference, getting-started guide, pricing, support, engineering blog, and 19 more developer resources.'
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Resollo API Rules
  rule_count: 54
  severity_counts:
    error: 51
    hint: 0
    info: 2
    warn: 1
  slug: resollo-com-rules
score:
  band: developing
  composite: 46.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.96
  coverage:
    artifact_dirs: 21
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 74.8
    developer_ergonomics: 46.5
    discoverability: 76.7
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 46.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Resollo Authentication
  slug: resollo-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Resollo Domain Security
  slug: resollo-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: resollo-com
tags:
- Marketplace
- Artificial Intelligence
- Auctions
- Fixed‑price sales
website: https://www.resollo.com/
---
