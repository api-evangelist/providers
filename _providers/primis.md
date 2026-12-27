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
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 17.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 25
  human_in_the_loop: 1
  name: PRIMIS Agentic Access
  operation_count: 42
  slug: primis-agentic-access
  summary_line: 42 operations · 25 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.primis.cx
  baseurl_source: declared
  description: The Auth API from PRIMIS — 6 operation(s) for auth.
  name: PRIMIS Auth API
  slug: primis-auth-api
- baseURL: https://api.primis.cx
  baseurl_source: declared
  description: Billing API
  name: PRIMIS Billing API
  slug: primis-billing-api
- baseURL: https://api.primis.cx
  baseurl_source: declared
  description: Campaign API
  name: PRIMIS Campaign API
  slug: primis-campaign-api
- baseURL: https://api.primis.cx
  baseurl_source: declared
  description: Documents API
  name: PRIMIS Document API
  slug: primis-document-api
- baseURL: https://api.primis.cx
  baseurl_source: declared
  description: FAQ API
  name: PRIMIS FAQ API
  slug: primis-faq-api
- baseURL: https://api.primis.cx
  baseurl_source: declared
  description: Index API
  name: PRIMIS Index API
  slug: primis-index-api
- baseURL: https://api.primis.cx
  baseurl_source: declared
  description: The Invitation API from PRIMIS — 3 operation(s) for invitation.
  name: PRIMIS Invitation API
  slug: primis-invitation-api
- baseURL: https://api.primis.cx
  baseurl_source: declared
  description: Order API
  name: PRIMIS Order API
  slug: primis-order-api
- baseURL: https://api.primis.cx
  baseurl_source: declared
  description: Product API
  name: PRIMIS Product API
  slug: primis-product-api
- baseURL: https://api.primis.cx
  baseurl_source: declared
  description: Retailer API
  name: PRIMIS Retailer API
  slug: primis-retailer-api
- baseURL: https://api.primis.cx
  baseurl_source: declared
  description: Tracking Context API
  name: PRIMIS Tracking API
  slug: primis-tracking-api
- baseURL: https://api.primis.cx
  baseurl_source: declared
  description: User API
  name: PRIMIS User API
  slug: primis-user-api
artifact_total: 28
collections:
- collection_type: open
  name: REST Auth API
  slug: open-primis-auth-api
- collection_type: open
  name: REST Auth Billing API
  slug: open-primis-billing-api
- collection_type: open
  name: REST Auth Campaign API
  slug: open-primis-campaign-api
- collection_type: open
  name: REST Auth Document API
  slug: open-primis-document-api
- collection_type: open
  name: REST Auth FAQ API
  slug: open-primis-faq-api
- collection_type: open
  name: REST Auth Index API
  slug: open-primis-index-api
- collection_type: open
  name: REST Auth Invitation API
  slug: open-primis-invitation-api
- collection_type: open
  name: REST Auth Order API
  slug: open-primis-order-api
- collection_type: open
  name: REST Auth Product API
  slug: open-primis-product-api
- collection_type: open
  name: REST Auth Retailer API
  slug: open-primis-retailer-api
- collection_type: open
  name: REST Auth Tracking API
  slug: open-primis-tracking-api
- collection_type: open
  name: REST Auth User API
  slug: open-primis-user-api
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://primis.cx/feed/
- group: other
  href: https://artifacts.apis.io/primis/capabilities/primis-capability-edges.yml
  title: PRIMIS Business Capability Map
  type: CapabilityMap
  url: capabilities/primis-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/primis/mcp/primis-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/primis-mcp.yml
- group: other
  href: https://artifacts.apis.io/primis/overlays/primis-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/primis-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/primis/agentic-access/primis-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/primis-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/primis/security/primis-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/primis-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/primis/authentication/primis-authentication.yml
  title: ''
  type: Authentication
  url: authentication/primis-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://primis.cx
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.primis.cx/api-docs
- group: docs
  title: ''
  type: Documentation
  url: https://api.primis.cx/api-docs
- group: docs
  title: ''
  type: APIReference
  url: https://api.primis.cx/api-docs
- group: commercial
  title: ''
  type: Pricing
  url: https://primis.cx/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://retailer.primis.cx
- group: start
  title: ''
  type: Login
  url: https://retailer.primis.cx
- group: operate
  title: ''
  type: Support
  url: https://primis.cx/contact-us/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://primis.cx/privacy-centre/
- group: build
  title: ''
  type: Integrations
  url: https://primis.cx/integrations/
- group: agent
  href: https://artifacts.apis.io/primis/llms/primis-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/primis-llms.txt
- group: other
  href: https://artifacts.apis.io/primis/privacy/primis-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/primis-privacy-policy.yml
created: '2026-07-17'
description: Primis (Primis CX) is a post-purchase customer experience platform for eCommerce retailers, headquartered in the UK and backed by 500 Global. Its products — Primis Track (branded order tracking), Primis Ship (discounted multi-carrier shipping), Primis Returns (label-less returns processing), and Primis International (cross-border logistics across 120+ carriers) — reduce "where is my order?" support volume and drive repeat purchases. Primis exposes a REST API (OpenAPI 3.0.0, 42 operations) over HTTPS with bearer-token authentication, covering retailers, orders, shipments, products, campaigns, billing, users, tracking pages, FAQs, and documents, and integrates with Shopify, BigCommerce, Adobe Commerce/Magento, WooCommerce, and carriers such as DPD, DHL, USPS, Evri, UPS, and FedEx.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/primis.png
layout: provider
modified: '2026-10-06'
name: PRIMIS
nav: Providers
network: true
overview: 'PRIMIS publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Auth API, Billing API, Campaign API, and 9 more. Tagged areas include Company, E-Commerce, Logistics, Shipping, and Returns.


  The PRIMIS catalog on APIs.io includes 1 Spectral governance ruleset.


  PRIMIS''s developer surface includes authentication, documentation, API reference, pricing, signup flow, support, and 13 more developer resources.'
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: PRIMIS API Rules
  rule_count: 56
  severity_counts:
    error: 44
    hint: 0
    info: 3
    warn: 9
  slug: primis-rules
score:
  band: thin
  composite: 35.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 15.1
      score: 16.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.51
  coverage:
    artifact_dirs: 24
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 18.2
    contract_quality: 41.7
    developer_ergonomics: 48.8
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 35.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 12
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/primis/primis-2026-09-02T152023.png
security:
- kind: authentication
  name: PRIMIS Authentication
  slug: primis-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: PRIMIS Domain Security
  slug: primis-domain-security
  summary_line: TLSv1.3 · DMARC
slug: primis
tags:
- Company
- E-Commerce
- Logistics
- Shipping
- Returns
- Order Tracking
- Post-Purchase
- Customer Experience
- Fulfillment
website: https://primis.cx
---
