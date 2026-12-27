---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 41
  human_in_the_loop: 1
  name: Wish Agentic Access
  operation_count: 102
  slug: wish-agentic-access
  summary_line: 102 operations · 41 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://merchant.wish.com/api/v3
  baseurl_source: declared
  description: The Brands API from Wish — 1 operation(s) for brands.
  name: Wish Brands API
  slug: wish-brands-api
- baseURL: https://merchant.wish.com/api/v3
  baseurl_source: declared
  description: Products endpoints which process requests asynchronously and triggers a running job
  name: Wish Bulk Products API
  slug: wish-bulk-products-api
- baseURL: https://merchant.wish.com/api/v3
  baseurl_source: declared
  description: The Currencies API from Wish — 1 operation(s) for currencies.
  name: Wish Currencies API
  slug: wish-currencies-api
- baseURL: https://merchant.wish.com/api/v3
  baseurl_source: declared
  description: APIs that support EU Product Compliance -- EU Regulation 2019/1020 on Market Surveillance and Compliance of Products (MSR).</br> For a product to be compliant with the MSR, a product must be linked wi
  name: Wish EU Product Compliance API
  slug: wish-eu-product-compliance-api
- baseURL: https://merchant.wish.com/api/v3
  baseurl_source: declared
  description: 'APIs that support France Extended Producer Responsibility (EPR) Compliance.</br> For a merchant to be compliant with the EPR regulation, a product category they intend to sell must be linked with one '
  name: Wish France EPR Compliance API
  slug: wish-france-epr-compliance-api
- baseURL: https://merchant.wish.com/api/v3
  baseurl_source: declared
  description: 'APIs that support Germany Extended Producer Responsibility (EPR) Compliance.</br> For a merchant to be compliant with the EPR regulation, their applicable products must be linked with one or more EPR '
  name: Wish Germany EPR Compliance API
  slug: wish-germany-epr-compliance-api
- baseURL: https://merchant.wish.com/api/v3
  baseurl_source: declared
  description: Merchant APIs
  name: Wish Merchant API
  slug: wish-merchant-api
- baseURL: https://merchant.wish.com/api/v3
  baseurl_source: declared
  description: The Orders API from Wish — 9 operation(s) for orders.
  name: Wish Orders API
  slug: wish-orders-api
- baseURL: https://merchant.wish.com/api/v3
  baseurl_source: declared
  description: Payments APIs
  name: Wish Payments API
  slug: wish-payments-api
- baseURL: https://merchant.wish.com/api/v3
  baseurl_source: declared
  description: The Penalties API from Wish — 3 operation(s) for penalties.
  name: Wish Penalties API
  slug: wish-penalties-api
- baseURL: https://merchant.wish.com/api/v3
  baseurl_source: declared
  description: The ProductBoost API from Wish — 7 operation(s) for productboost.
  name: Wish ProductBoost API
  slug: wish-productboost-api
- baseURL: https://merchant.wish.com/api/v3
  baseurl_source: declared
  description: Products APIs
  name: Wish Products API
  slug: wish-products-api
- baseURL: https://merchant.wish.com/api/v3
  baseurl_source: declared
  description: The Promotions Platform API from Wish — 6 operation(s) for promotions platform.
  name: Wish Promotions Platform API
  slug: wish-promotions-platform-api
- baseURL: https://merchant.wish.com/api/v3
  baseurl_source: declared
  description: The Ratings API from Wish — 2 operation(s) for ratings.
  name: Wish Ratings API
  slug: wish-ratings-api
- baseURL: https://merchant.wish.com/api/v3
  baseurl_source: declared
  description: Taxonomy APIs
  name: Wish Taxonomy API
  slug: wish-taxonomy-api
- baseURL: https://merchant.wish.com/api/v3
  baseurl_source: declared
  description: For each consumer question or complaint, a ticket is created to manage the dialogue between you, Wish, and the consumer. With this API, you can fetch tickets awaiting your response, fetch a specific t
  name: Wish Tickets API
  slug: wish-tickets-api
- baseURL: https://merchant.wish.com/api/v3
  baseurl_source: declared
  description: Unification Initiative APIs
  name: Wish Unification Initiative API
  slug: wish-unification-initiative-api
- baseURL: https://merchant.wish.com/api/v3
  baseurl_source: declared
  description: Variations APIs
  name: Wish Variations API
  slug: wish-variations-api
- baseURL: https://merchant.wish.com/api/v3
  baseurl_source: declared
  description: Merchant Videos APIs
  name: Wish Videos API
  slug: wish-videos-api
- baseURL: https://merchant.wish.com/api/v3
  baseurl_source: declared
  description: APIs for managing webhook subscriptions. Merchants can use webhook subscriptions to receive notifications about particular events, instead of having to make API calls periodically to check their statu
  name: Wish Webhook API
  slug: wish-webhook-api
- baseURL: https://merchant.wish.com/api/v3
  baseurl_source: declared
  description: The OAuth API from Wish — 3 operation(s) for oauth.
  name: Wish O Auth API
  slug: wish-oauth-api
artifact_total: 52
asyncapis:
- description: ''
  name: Wish Webhooks
  slug: wish-webhooks
collections:
- collection_type: open
  name: Wish Marketplace V3 Brands API
  slug: open-wish-brands-api
- collection_type: open
  name: Wish Marketplace V3 Brands Bulk Products API
  slug: open-wish-bulk-products-api
- collection_type: open
  name: Wish Marketplace V3 Brands Currencies API
  slug: open-wish-currencies-api
- collection_type: open
  name: Wish Marketplace V3 Brands EU Product Compliance API
  slug: open-wish-eu-product-compliance-api
- collection_type: open
  name: Wish Marketplace V3 Brands France EPR Compliance API
  slug: open-wish-france-epr-compliance-api
- collection_type: open
  name: Wish Marketplace V3 Brands Germany EPR Compliance API
  slug: open-wish-germany-epr-compliance-api
- collection_type: open
  name: Wish Marketplace V3 Brands Merchant API
  slug: open-wish-merchant-api
- collection_type: open
  name: Wish Marketplace V3 Brands OAuth API
  slug: open-wish-oauth-api
- collection_type: open
  name: Wish Marketplace V3 Brands Orders API
  slug: open-wish-orders-api
- collection_type: open
  name: Wish Marketplace V3 Brands Payments API
  slug: open-wish-payments-api
- collection_type: open
  name: Wish Marketplace V3 Brands Penalties API
  slug: open-wish-penalties-api
- collection_type: open
  name: Wish Marketplace V3 Brands ProductBoost API
  slug: open-wish-productboost-api
- collection_type: open
  name: Wish Marketplace V3 Brands Products API
  slug: open-wish-products-api
- collection_type: open
  name: Wish Marketplace V3 Brands Promotions Platform API
  slug: open-wish-promotions-platform-api
- collection_type: open
  name: Wish Marketplace V3 Brands Ratings API
  slug: open-wish-ratings-api
- collection_type: open
  name: Wish Marketplace V3 Brands Taxonomy API
  slug: open-wish-taxonomy-api
- collection_type: open
  name: Wish Marketplace V3 Brands Tickets API
  slug: open-wish-tickets-api
- collection_type: open
  name: Wish Marketplace V3 Brands Unification Initiative API
  slug: open-wish-unification-initiative-api
- collection_type: open
  name: Wish Marketplace V3 Brands Variations API
  slug: open-wish-variations-api
- collection_type: open
  name: Wish Marketplace V3 Brands Videos API
  slug: open-wish-videos-api
- collection_type: open
  name: Wish Marketplace V3 Brands Webhook API
  slug: open-wish-webhook-api
common:
- group: operate
  href: https://artifacts.apis.io/wish/rate-limits/wish-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/wish-rate-limits.yml
- group: other
  href: https://artifacts.apis.io/wish/capabilities/wish-capability-edges.yml
  title: Wish Business Capability Map
  type: CapabilityMap
  url: capabilities/wish-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/wish/skills/wish-fulfill-orders.md
  title: ''
  type: AgentSkill
  url: skills/wish-fulfill-orders.md
- group: agent
  href: https://artifacts.apis.io/wish/mcp/wish-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/wish-mcp.yml
- group: other
  href: https://artifacts.apis.io/wish/overlays/wish-marketplace-v3-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/wish-marketplace-v3-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/wish/agentic-access/wish-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/wish-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/wish/security/wish-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wish-domain-security.yml
- group: build
  href: https://artifacts.apis.io/wish/packages/wish-packages.yml
  title: ''
  type: Packages
  url: packages/wish-packages.yml
- group: agent
  href: https://artifacts.apis.io/wish/well-known/wish-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/wish-well-known.yml
- group: agent
  href: https://artifacts.apis.io/wish/llms/wish-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wish-llms.txt
- group: company
  title: ''
  type: Website
  url: https://wish.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://merchant.wish.com/
- group: docs
  title: ''
  type: Documentation
  url: https://merchant.wish.com/documentation/api/v3/reference
- group: docs
  title: ''
  type: APIReference
  url: https://merchant.wish.com/documentation/api/v3/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://merchant.wish.com/documentation/api/v3/oauth
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ContextLogic
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.wish.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.wish.com/privacy_policy
- group: start
  title: ''
  type: SignUp
  url: https://merchant.wish.com/
- group: commercial
  href: https://artifacts.apis.io/wish/terms/wish-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/wish-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/wish/privacy/wish-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/wish-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/wish/eligibility/wish-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/wish-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/wish/ai-preferences/wish-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/wish-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/wish/data-license/wish-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/wish-data-license.yml
created: '2026-07-17'
description: 'Wish, operated by ContextLogic Inc., is a global mobile-first e-commerce marketplace that connects value-conscious consumers with merchants and manufacturers around the world, with a large share of inventory shipped direct from suppliers. The Wish Marketplace V3 API lets sellers and ERP partners programmatically manage their storefront and operations: create and update products and variations, synchronize inventory and pricing, retrieve and fulfill orders, modify tracking and shipping-carrier assignments, run bulk create/download jobs, manage support tickets, penalties and infractions, run ProductBoost and promotion campaigns, meet EU/EPR product compliance obligations, and subscribe to webhooks for real-time order and product events. Authentication is OAuth 2.0 (authorization code flow with 37 scopes) plus OpenID Connect, using bearer access tokens over HTTPS, with production and sandbox environments.'
image: https://logo.clearbit.com/wish.com
layout: provider
modified: '2026-07-21'
name: Wish
nav: Providers
network: true
overview: 'Wish publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 21 APIs, including Brands API, Bulk Products API, Currencies API, and 18 more. Tagged areas include Company, E-Commerce, Marketplace, Retail, and Merchants.


  The Wish catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Wish''s developer surface includes documentation, API reference, getting-started guide, signup flow, and 20 more developer resources.'
random_paper: 3
rate_limits:
- limit_count: 0
  name: Wish Rate Limits
  slug: wish-rate-limits
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Wish API Rules
  rule_count: 65
  severity_counts:
    error: 51
    hint: 0
    info: 4
    warn: 10
  slug: wish-rules
scopes:
- name: Wish Scopes
  scope_count: 39
  slug: wish-scopes
  summary_line: 39 scopes · authorizationCode
score:
  band: developing
  composite: 47.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.77
      facet: regulatory
      mean: 19.5
      score: 24.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.32
  coverage:
    artifact_dirs: 35
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 67.5
    developer_ergonomics: 57.6
    discoverability: 66.1
    operational_transparency: 11.9
  previous_composite: 47.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 21
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 24.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/wish/wish-2026-08-17T082925.png
security:
- kind: authentication
  name: Wish Authentication
  slug: wish-authentication
  summary_line: oauth2/openIdConnect · 2 schemes
- kind: domain-security
  name: Wish Domain Security
  slug: wish-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Fulfill Wish orders
  slug: wish-fulfill-orders
  url: https://artifacts.apis.io/wish/skills/wish-fulfill-orders.md
- name: Manage Wish products and variations
  slug: wish-manage-products
  url: https://artifacts.apis.io/wish/skills/wish-manage-products.md
- name: Subscribe to Wish webhooks
  slug: wish-webhook-subscriptions
  url: https://artifacts.apis.io/wish/skills/wish-webhook-subscriptions.md
slug: wish
tags:
- Company
- E-Commerce
- Marketplace
- Retail
- Merchants
- Order
- Product
- Fulfillment
- Shopping
- OAuth
- Authentication
website: https://wish.com
---
