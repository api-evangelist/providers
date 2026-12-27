---
access_model:
  confidence: high
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - scopes
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 0
  name: Flexport Agentic Access
  operation_count: 30
  slug: flexport-agentic-access
  summary_line: 30 operations · 11 acting
api_count: 1
apis:
- description: Flexport REST API exposes shipment status, purchase orders, bookings, customs entries, invoices, products, network entities, ports, documents, and webhooks. Uses JSON request/response with v2 endpoint
  name: Flexport REST API
  slug: flexport-rest-api
- baseURL: https://api.flexport.com
  baseurl_source: declared
  description: The Bookings API from Flexport — 4 operation(s) for bookings.
  name: Flexport Bookings API
  slug: flexport-bookings-api
- baseURL: https://api.flexport.com
  baseurl_source: declared
  description: The Customs API from Flexport — 2 operation(s) for customs.
  name: Flexport Customs API
  slug: flexport-customs-api
- baseURL: https://api.flexport.com
  baseurl_source: declared
  description: The Documents API from Flexport — 1 operation(s) for documents.
  name: Flexport Documents API
  slug: flexport-documents-api
- baseURL: https://api.flexport.com
  baseurl_source: declared
  description: The Invoices API from Flexport — 1 operation(s) for invoices.
  name: Flexport Invoices API
  slug: flexport-invoices-api
- baseURL: https://api.flexport.com
  baseurl_source: declared
  description: The Network API from Flexport — 3 operation(s) for network.
  name: Flexport Network API
  slug: flexport-network-api
- baseURL: https://api.flexport.com
  baseurl_source: declared
  description: The Products API from Flexport — 1 operation(s) for products.
  name: Flexport Products API
  slug: flexport-products-api
- baseURL: https://api.flexport.com
  baseurl_source: declared
  description: The Shipments API from Flexport — 6 operation(s) for shipments.
  name: Flexport Shipments API
  slug: flexport-shipments-api
- baseURL: https://api.flexport.com
  baseurl_source: declared
  description: The Webhooks API from Flexport — 1 operation(s) for webhooks.
  name: Flexport Webhooks API
  slug: flexport-webhooks-api
- baseURL: https://api.flexport.com
  baseurl_source: declared
  description: The Purchase Orders API from Flexport — 2 operation(s) for purchase orders.
  name: Flexport Purchase Orders API
  slug: flexport-purchase-orders-api
artifact_total: 30
collections:
- collection_type: open
  name: Flexport REST Bookings API
  slug: open-flexport-bookings-api
- collection_type: open
  name: Flexport REST Bookings Customs API
  slug: open-flexport-customs-api
- collection_type: open
  name: Flexport REST Bookings Documents API
  slug: open-flexport-documents-api
- collection_type: open
  name: Flexport REST Bookings Invoices API
  slug: open-flexport-invoices-api
- collection_type: open
  name: Flexport REST Bookings Network API
  slug: open-flexport-network-api
- collection_type: open
  name: Flexport REST Bookings Products API
  slug: open-flexport-products-api
- collection_type: open
  name: Flexport REST Bookings PurchaseOrders API
  slug: open-flexport-purchaseorders-api
- collection_type: open
  name: Flexport REST Bookings Shipments API
  slug: open-flexport-shipments-api
- collection_type: open
  name: Flexport REST Bookings Webhooks API
  slug: open-flexport-webhooks-api
- collection_type: open
  name: Flexport REST API
  slug: open-flexport
common:
- group: other
  href: https://artifacts.apis.io/flexport/capabilities/flexport-capability-edges.yml
  title: Flexport Business Capability Map
  type: CapabilityMap
  url: capabilities/flexport-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/flexport/agentic-access/flexport-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/flexport-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/flexport/security/flexport-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/flexport-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/flexport/security/flexport-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flexport-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/flexport/authentication/flexport-authentication.yml
  title: ''
  type: Authentication
  url: authentication/flexport-authentication.yml
- group: auth
  href: https://artifacts.apis.io/flexport/scopes/flexport-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/flexport-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/flexport
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/flexport
- group: company
  title: ''
  type: Website
  url: https://www.flexport.com/
- group: docs
  title: ''
  type: Documentation
  url: https://apidocs.flexport.com/
- group: commercial
  href: https://artifacts.apis.io/flexport/plans/flexport-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/flexport-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/flexport/rate-limits/flexport-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/flexport-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/flexport/finops/flexport-finops.yml
  title: ''
  type: FinOps
  url: finops/flexport-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.flexport.com/blog
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/flexport/client-mcp-plugins
created: '2026-05-08'
description: Flexport is a digital freight forwarder and logistics platform that orchestrates global ocean, air, ground, and customs operations for shippers.
finops:
- has_sources: true
  method: generated
  name: Flexport Finops
  primary_unit: ''
  service_category: Logistics
  slug: flexport-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/flexport.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.flexport.com over HTTP.
  name: Flexport MCP Server
  slug: flexport
modified: '2026-05-08'
name: Flexport
nav: Providers
network: true
overview: 'Flexport publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Bookings API, Customs API, Documents API, and 7 more. Tagged areas include Logistics, Freight, Supply Chain, Customs, and B2B.


  The Flexport catalog on APIs.io includes 1 Spectral governance ruleset.


  Flexport''s developer surface includes authentication, documentation, engineering blog, and 12 more developer resources.'
plans:
- name: Flexport Plans Pricing
  plan_count: 1
  slug: flexport-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 1
  name: Flexport Rate Limits
  slug: flexport-rate-limits
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Flexport API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: flexport-rules
scopes:
- name: Flexport Scopes
  scope_count: 22
  slug: flexport-scopes
  summary_line: 22 scopes · clientCredentials
score:
  band: emerging
  composite: 19.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.13
      facet: regulatory
      mean: 15.1
      score: 29.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 17.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.96
  coverage:
    artifact_dirs: 20
    catalog_earned: 40.5
    catalog_earned_first_party: 0.0
    catalog_gap: 74.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 13.6
    contract_quality: 0.0
    developer_ergonomics: 29.5
    discoverability: 66.7
    operational_transparency: 19.0
  previous_composite: 19.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/flexport/flexport-2026-06-20T181310.png
security:
- kind: authentication
  name: Flexport Authentication
  slug: flexport-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Flexport Domain Security
  slug: flexport-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Flexport Vulnerability Disclosure
  slug: flexport-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
slug: flexport
tags:
- Logistics
- Freight
- Supply Chain
- Customs
- B2B
website: https://www.flexport.com/
---
