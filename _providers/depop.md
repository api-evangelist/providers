---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: derived
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    pagination_ratio: partial
    protected_resource_metadata: false
    rate_limit_signal: verified
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.8
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 31
  human_in_the_loop: 0
  name: depop Agentic Access
  operation_count: 49
  slug: depop-agentic-access
  summary_line: 49 operations · 31 acting
api_count: 1
apis:
- baseURL: https://partnerapi.depop.com
  baseurl_source: declared
  description: Service health and status endpoints
  name: depop API status API
  slug: depop-api-status-api
- baseURL: https://partnerapi.depop.com
  baseurl_source: declared
  description: OAuth 2.0 authentication endpoints for partner integration
  name: depop Authentication API
  slug: depop-authentication-api
- baseURL: https://partnerapi.depop.com
  baseurl_source: declared
  description: The Docs API from depop — 1 operation(s) for docs.
  name: depop Docs API
  slug: depop-docs-api
- baseURL: https://partnerapi.depop.com
  baseurl_source: declared
  description: Shop and product insights
  name: depop Insights API
  slug: depop-insights-api
- baseURL: https://partnerapi.depop.com
  baseurl_source: declared
  description: Order management and fulfillment operations
  name: depop Orders API
  slug: depop-orders-api
- baseURL: https://partnerapi.depop.com
  baseurl_source: declared
  description: ML-powered price recommendations and pricing guidance
  name: depop Pricing Inspiration API
  slug: depop-pricing-inspiration-api
- baseURL: https://partnerapi.depop.com
  baseurl_source: declared
  description: General product operations
  name: depop Products API
  slug: depop-products-api
- baseURL: https://partnerapi.depop.com
  baseurl_source: declared
  description: Product operations using internal product ID identifiers
  name: depop Products - By Product ID API
  slug: depop-products-by-product-id-api
- baseURL: https://partnerapi.depop.com
  baseurl_source: declared
  description: Product operations using SKU (Stock Keeping Unit) identifiers
  name: depop Products - By SKU API
  slug: depop-products-by-sku-api
- baseURL: https://partnerapi.depop.com
  baseurl_source: declared
  description: Product operations using URL-friendly slug identifiers
  name: depop Products - By Slug API
  slug: depop-products-by-slug-api
- baseURL: https://partnerapi.depop.com
  baseurl_source: declared
  description: Deprecated product endpoints - use By SKU or By Product ID alternatives instead
  name: depop Products - Legacy (Deprecated) API
  slug: depop-products-legacy-deprecated-api
- baseURL: https://partnerapi.depop.com
  baseurl_source: declared
  description: Shop and seller information endpoints
  name: depop Shop Management API
  slug: depop-shop-management-api
- baseURL: https://partnerapi.depop.com
  baseurl_source: declared
  description: The Seller API API from depop — 0 operation(s) for seller api.
  name: depop Seller API
  slug: depop-seller-api-api
- baseURL: https://partnerapi.depop.com
  baseurl_source: declared
  description: Webhook configuration management for receiving Depop event notifications
  name: depop Webhook Configuration API
  slug: depop-webhook-configuration-api
arazzos:
- description: Create/update a Depop listing by SKU, verify it, then mark it as sold.
  name: List a product and mark it sold
  slug: depop-list-and-sell.arazzo
- description: Read an order, mark a parcel shipped with tracking, optionally refund.
  name: Order fulfillment
  slug: depop-order-fulfillment.arazzo
artifact_total: 39
asyncapis:
- description: Event surface for the Depop Selling API, generated from the webhooks section of the OpenAPI 3.1 document. Depop delivers order and product engagement events to a partner-registered HTTPS endpoint. Eve
  name: Depop Selling API — Webhooks
  slug: depop-webhooks-asyncapi
collections:
- collection_type: open
  name: Seller API status API
  slug: open-depop-api-status-api
- collection_type: open
  name: Seller API status Authentication API
  slug: open-depop-authentication-api
- collection_type: open
  name: Seller API status Docs API
  slug: open-depop-docs-api
- collection_type: open
  name: Seller API status Insights API
  slug: open-depop-insights-api
- collection_type: open
  name: Seller API status Orders API
  slug: open-depop-orders-api
- collection_type: open
  name: Seller API status Pricing Inspiration API
  slug: open-depop-pricing-inspiration-api
- collection_type: open
  name: Seller API status Products API
  slug: open-depop-products-api
- collection_type: open
  name: Seller API status Products - By Product ID API
  slug: open-depop-products-by-product-id-api
- collection_type: open
  name: Seller API status Products - By SKU API
  slug: open-depop-products-by-sku-api
- collection_type: open
  name: Seller API status Products - By Slug API
  slug: open-depop-products-by-slug-api
- collection_type: open
  name: Seller API status Products - Legacy (Deprecated) API
  slug: open-depop-products-legacy-deprecated-api
- collection_type: open
  name: Seller API status Shop Management API
  slug: open-depop-shop-management-api
common:
- group: operate
  href: https://artifacts.apis.io/depop/rate-limits/depop-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/depop-rate-limits.yml
- group: other
  href: https://artifacts.apis.io/depop/capabilities/depop-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/depop-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/depop/overlays/depop-selling-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/depop-selling-overlay.yaml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://partnerapi.depop.com/api-docs/
- group: docs
  title: ''
  type: Documentation
  url: https://partnerapi.depop.com/api-docs/
- group: docs
  title: ''
  type: APIReference
  url: https://partnerapi.depop.com/api-docs/reference/
- group: start
  title: ''
  type: GettingStarted
  url: https://partnerapi.depop.com/api-docs/getting-started/your-first-listing/
- group: operate
  title: ''
  type: StatusPage
  url: https://depopstatus.com/
- group: operate
  title: ''
  type: Support
  url: https://depophelp.zendesk.com/
- group: company
  title: ''
  type: Blog
  url: https://engineering.depop.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/depop
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.depop.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.depop.com/privacy/
- group: company
  title: ''
  type: Website
  url: https://www.depop.com/
- group: auth
  href: https://artifacts.apis.io/depop/authentication/depop-authentication.yml
  title: ''
  type: Authentication
  url: authentication/depop-authentication.yml
- group: auth
  href: https://artifacts.apis.io/depop/scopes/depop-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/depop-scopes.yml
- group: design
  href: https://artifacts.apis.io/depop/errors/depop-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/depop-problem-types.yml
- group: design
  href: https://artifacts.apis.io/depop/conventions/depop-conventions.yml
  title: ''
  type: Conventions
  url: conventions/depop-conventions.yml
- group: operate
  href: https://artifacts.apis.io/depop/rate-limits/depop-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/depop-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/depop/lifecycle/depop-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/depop-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/depop/lifecycle/depop-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/depop-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/depop/changelog/depop-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/depop-changelog.yml
- group: start
  href: https://artifacts.apis.io/depop/sandbox/depop-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/depop-sandbox.yml
- group: design
  href: https://artifacts.apis.io/depop/conformance/depop-conformance.yml
  title: ''
  type: Conformance
  url: conformance/depop-conformance.yml
- group: design
  href: https://artifacts.apis.io/depop/data-model/depop-data-model.yml
  title: ''
  type: DataModel
  url: data-model/depop-data-model.yml
- group: design
  href: https://artifacts.apis.io/depop/asyncapi/depop-webhooks-asyncapi.yml
  title: ''
  type: Webhooks
  url: asyncapi/depop-webhooks-asyncapi.yml
- group: agent
  href: https://artifacts.apis.io/depop/mcp/depop-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/depop-mcp.yml
- group: agent
  href: https://artifacts.apis.io/depop/llms/depop-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/depop-llms.txt
- group: agent
  href: https://artifacts.apis.io/depop/well-known/depop-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/depop-well-known.yml
- group: agent
  href: https://artifacts.apis.io/depop/agentic-access/depop-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/depop-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/depop/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/depop/arazzo/depop-list-and-sell.arazzo.yml
  title: ''
  type: Arazzo
  url: arazzo/depop-list-and-sell.arazzo.yml
- group: design
  href: https://artifacts.apis.io/depop/arazzo/depop-order-fulfillment.arazzo.yml
  title: ''
  type: Arazzo
  url: arazzo/depop-order-fulfillment.arazzo.yml
- group: auth
  href: https://artifacts.apis.io/depop/security/depop-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/depop-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.depop.com/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/depop/security/depop-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/depop-domain-security.yml
created: '2026-07-17'
description: 'Depop is a peer-to-peer fashion marketplace where people buy, sell and discover secondhand and unique clothing. Its Selling API is an enterprise partner API that lets approved partners automate the seller experience on Depop: create and manage listings (by SKU, product id or slug), manage orders, mark parcels shipped, issue refunds, submit and automate offers, read seller and shipping details, and pull shop and product insights. The API is OpenAPI 3.1, secured with per-shop API keys and OAuth 2.0 (Authorization Code + PKCE) with granular scopes, documents rate limits, and emits webhooks for new orders, refunds and product likes. Access is by invitation via developers@depop.com. Depop is backed by Balderton Capital, Creandum, EQT Ventures and HV Capital and is owned by Etsy.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/depop.png
layout: provider
modified: '2026-07-18'
name: depop
nav: Providers
network: true
overview: 'depop publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including API status API, Authentication API, Docs API, and 11 more. Tagged areas include Company, Fashion, Marketplace, E-Commerce, and Resale.


  The depop catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  depop''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, authentication, changelog, and 29 more developer resources.'
random_paper: 16
rate_limits:
- limit_count: 2
  name: depop Rate Limits
  slug: depop-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: depop API Rules
  rule_count: 59
  severity_counts:
    error: 44
    hint: 0
    info: 4
    warn: 11
  slug: depop-rules
scopes:
- name: depop Scopes
  scope_count: 7
  slug: depop-scopes
  summary_line: 7 scopes · authorizationCode
score:
  band: strong
  composite: 59.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.77
      facet: regulatory
      mean: 15.1
      score: 40.2
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 52.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.32
  coverage:
    artifact_dirs: 33
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 67.6
    developer_ergonomics: 66.1
    discoverability: 73.2
    operational_transparency: 76.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 59.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 48.1
      total: 27
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 40.2
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/depop/depop-2026-07-25T211730.png
security:
- kind: authentication
  name: depop Authentication
  slug: depop-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: depop Domain Security
  slug: depop-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: depop Vulnerability Disclosure
  slug: depop-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: Connect a Depop seller via OAuth
  slug: depop-connect-seller-oauth
- name: Fulfill and refund a Depop order
  slug: depop-fulfill-order
- name: List a product on Depop
  slug: depop-list-product
slug: depop
tags:
- Company
- Fashion
- Marketplace
- E-Commerce
- Resale
- Retail
- Inventory
- Order
- Sustainability
website: https://www.depop.com/
---
