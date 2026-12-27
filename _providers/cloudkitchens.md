---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 42.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 58
  human_in_the_loop: 0
  name: CloudKitchens Agentic Access
  operation_count: 80
  slug: cloudkitchens-agentic-access
  summary_line: 80 operations · 58 acting
api_count: 1
apis:
- baseURL: https://api.cloudkitchens.com
  baseurl_source: declared
  description: Endpoints to manage store onboarding and status
  name: CloudKitchens Account Pairing Endpoints API
  slug: cloudkitchens-account-pairing-endpoints-api
- baseURL: https://api.cloudkitchens.com
  baseurl_source: declared
  description: Webhooks to manage store onboarding and status
  name: CloudKitchens Account Pairing Webhooks API
  slug: cloudkitchens-account-pairing-webhooks-api
- baseURL: https://api.cloudkitchens.com
  baseurl_source: declared
  description: Endpoints to handle token management.
  name: CloudKitchens Auth Endpoints API
  slug: cloudkitchens-auth-endpoints-api
- baseURL: https://api.cloudkitchens.com
  baseurl_source: declared
  description: Endpoints for callback management.
  name: CloudKitchens Callback Endpoints API
  slug: cloudkitchens-callback-endpoints-api
- baseURL: https://api.cloudkitchens.com
  baseurl_source: declared
  description: Endpoints to manage delivery.
  name: CloudKitchens Delivery Endpoints API
  slug: cloudkitchens-delivery-endpoints-api
- baseURL: https://api.cloudkitchens.com
  baseurl_source: declared
  description: Webhooks from the delivery domain.
  name: CloudKitchens Delivery Webhooks API
  slug: cloudkitchens-delivery-webhooks-api
- baseURL: https://api.cloudkitchens.com
  baseurl_source: declared
  description: Endpoints to get orders directly.
  name: CloudKitchens Direct Orders Endpoints API
  slug: cloudkitchens-direct-orders-endpoints-api
- baseURL: https://api.cloudkitchens.com
  baseurl_source: declared
  description: Endpoints to handle financial data.
  name: CloudKitchens Finance Endpoints API
  slug: cloudkitchens-finance-endpoints-api
- baseURL: https://api.cloudkitchens.com
  baseurl_source: declared
  description: Endpoints to interact with product inventory.
  name: CloudKitchens Inventory Endpoints API
  slug: cloudkitchens-inventory-endpoints-api
- baseURL: https://api.cloudkitchens.com
  baseurl_source: declared
  description: Endpoints to manage loyalty.
  name: CloudKitchens Manager Loyalty Endpoints API
  slug: cloudkitchens-manager-loyalty-endpoints-api
- baseURL: https://api.cloudkitchens.com
  baseurl_source: declared
  description: Endpoints for applications managing menus related data and operations.
  name: CloudKitchens Manager Menu Endpoints API
  slug: cloudkitchens-manager-menu-endpoints-api
- baseURL: https://api.cloudkitchens.com
  baseurl_source: declared
  description: Endpoints for applications that act on the merchant/store side of an order rather than as the ordering marketplace — typically Point-of-Sale (POS) systems, Business Intelligence (BI) tools, and report
  name: CloudKitchens Manager Order Endpoints API
  slug: cloudkitchens-manager-order-endpoints-api
- baseURL: https://api.cloudkitchens.com
  baseurl_source: declared
  description: Webhooks delivered to merchant-side applications (POS, BI, and reporting integrations) so they can react to changes in an order as it progresses through its lifecycle.
  name: CloudKitchens Manager Orders Webhooks API
  slug: cloudkitchens-manager-orders-webhooks-api
- baseURL: https://api.cloudkitchens.com
  baseurl_source: declared
  description: Endpoints for applications managing storefront related data and operations.
  name: CloudKitchens Manager Storefront Endpoints API
  slug: cloudkitchens-manager-storefront-endpoints-api
- baseURL: https://api.cloudkitchens.com
  baseurl_source: declared
  description: Endpoints to manage menus.
  name: CloudKitchens Menus Endpoints API
  slug: cloudkitchens-menus-endpoints-api
- baseURL: https://api.cloudkitchens.com
  baseurl_source: declared
  description: Webhooks from menus domain.
  name: CloudKitchens Menus Webhooks API
  slug: cloudkitchens-menus-webhooks-api
- baseURL: https://api.cloudkitchens.com
  baseurl_source: declared
  description: 'Endpoints used by ordering marketplaces and other order sources to send orders to a store and keep them up to date. This domain lets an order source submit new orders as customers place them, reflect '
  name: CloudKitchens Orders Endpoints API
  slug: cloudkitchens-orders-endpoints-api
- baseURL: https://api.cloudkitchens.com
  baseurl_source: declared
  description: Webhooks from orders domains.
  name: CloudKitchens Orders Webhooks API
  slug: cloudkitchens-orders-webhooks-api
- baseURL: https://api.cloudkitchens.com
  baseurl_source: declared
  description: Endpoints to interact with with organizations/brands/stores and with integration connections.
  name: CloudKitchens Organization Endpoints API
  slug: cloudkitchens-organization-endpoints-api
- baseURL: https://api.cloudkitchens.com
  baseurl_source: declared
  description: Endpoints to ping and test system authentication.
  name: CloudKitchens Ping Endpoints API
  slug: cloudkitchens-ping-endpoints-api
- baseURL: https://api.cloudkitchens.com
  baseurl_source: declared
  description: Webhooks to ping and test the system integration.
  name: CloudKitchens Ping Webhooks API
  slug: cloudkitchens-ping-webhooks-api
- baseURL: https://api.cloudkitchens.com
  baseurl_source: declared
  description: Endpoints to reports generation operations
  name: CloudKitchens Reports Endpoints API
  slug: cloudkitchens-reports-endpoints-api
- baseURL: https://api.cloudkitchens.com
  baseurl_source: declared
  description: Webhooks from the reports generation operations
  name: CloudKitchens Reports Webhooks API
  slug: cloudkitchens-reports-webhooks-api
- baseURL: https://api.cloudkitchens.com
  baseurl_source: declared
  description: Endpoints for review operations
  name: CloudKitchens Reviews Endpoints API
  slug: cloudkitchens-reviews-endpoints-api
- baseURL: https://api.cloudkitchens.com
  baseurl_source: declared
  description: Endpoints to manage storefront state
  name: CloudKitchens Storefront Endpoints API
  slug: cloudkitchens-storefront-endpoints-api
- baseURL: https://api.cloudkitchens.com
  baseurl_source: declared
  description: Webhooks from storefront domain.
  name: CloudKitchens Storefront Webhooks API
  slug: cloudkitchens-storefront-webhooks-api
- baseURL: https://api.cloudkitchens.com
  baseurl_source: declared
  description: The Market Intel Endpoints API from CloudKitchens — 1 operation(s) for market intel endpoints.
  name: CloudKitchens Market Intel Endpoints API
  slug: cloudkitchens-market-intel-endpoints-api
artifact_total: 41
asyncapis:
- description: ''
  name: Cloudkitchens Webhooks
  slug: cloudkitchens-webhooks
collections:
- collection_type: open
  name: Public API
  slug: open-cloudkitchens-public-api
common:
- group: other
  href: https://artifacts.apis.io/cloudkitchens/capabilities/cloudkitchens-capability-edges.yml
  title: CloudKitchens Business Capability Map
  type: CapabilityMap
  url: capabilities/cloudkitchens-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/cloudkitchens/mcp/cloudkitchens-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/cloudkitchens-mcp.yml
- group: company
  title: ''
  type: Website
  url: https://www.cloudkitchens.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.cloudkitchens.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer-guides.cloudkitchens.com/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://developer-guides.cloudkitchens.com/api-reference/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer-guides.cloudkitchens.com/docs/onboard-application/
- group: operate
  title: ''
  type: Support
  url: https://support.cloudkitchens.com/
- group: operate
  title: ''
  type: HelpCenter
  url: https://cloudkitchens.com/faq
- group: company
  title: ''
  type: Blog
  url: https://cloudkitchens.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cloudkitchens.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cloudkitchens.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/cloudkitchens/authentication/cloudkitchens-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cloudkitchens-authentication.yml
- group: other
  href: https://artifacts.apis.io/cloudkitchens/well-known/cloudkitchens-openid-configuration.json
  title: ''
  type: OpenIDConnect
  url: well-known/cloudkitchens-openid-configuration.json
- group: auth
  href: https://artifacts.apis.io/cloudkitchens/scopes/cloudkitchens-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/cloudkitchens-scopes.yml
- group: agent
  href: https://artifacts.apis.io/cloudkitchens/well-known/cloudkitchens-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cloudkitchens-well-known.yml
- group: design
  href: https://artifacts.apis.io/cloudkitchens/conventions/cloudkitchens-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cloudkitchens-conventions.yml
- group: design
  href: https://artifacts.apis.io/cloudkitchens/errors/cloudkitchens-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cloudkitchens-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/cloudkitchens/rate-limits/cloudkitchens-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cloudkitchens-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/cloudkitchens/lifecycle/cloudkitchens-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cloudkitchens-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://developer-guides.cloudkitchens.com/api-reference/
- group: design
  href: https://artifacts.apis.io/cloudkitchens/conformance/cloudkitchens-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cloudkitchens-conformance.yml
- group: design
  href: https://artifacts.apis.io/cloudkitchens/asyncapi/cloudkitchens-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/cloudkitchens-webhooks.yml
- group: design
  href: https://artifacts.apis.io/cloudkitchens/data-model/cloudkitchens-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cloudkitchens-data-model.yml
- group: start
  href: https://artifacts.apis.io/cloudkitchens/sandbox/cloudkitchens-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/cloudkitchens-sandbox.yml
- group: build
  href: https://artifacts.apis.io/cloudkitchens/packages/cloudkitchens-packages.yml
  title: ''
  type: Packages
  url: packages/cloudkitchens-packages.yml
- group: other
  href: https://artifacts.apis.io/cloudkitchens/overlays/cloudkitchens-public-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cloudkitchens-public-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/cloudkitchens/llms/cloudkitchens-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cloudkitchens-llms.txt
- group: agent
  href: https://artifacts.apis.io/cloudkitchens/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/cloudkitchens/agentic-access/cloudkitchens-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cloudkitchens-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/cloudkitchens/security/cloudkitchens-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cloudkitchens-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/cloudkitchens/terms/cloudkitchens-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cloudkitchens-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cloudkitchens/privacy/cloudkitchens-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cloudkitchens-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cloudkitchens/eligibility/cloudkitchens-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cloudkitchens-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cloudkitchens/ai-preferences/cloudkitchens-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cloudkitchens-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/cloudkitchens/data-license/cloudkitchens-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cloudkitchens-data-license.yml
created: '2026-08-01'
description: 'CloudKitchens, operated by City Storage Systems, builds and runs delivery-only "ghost kitchen" facilities and the restaurant technology stack that runs them, with sites across roughly 30 countries. For integration partners it publishes the CloudKitchens Public API — an OpenAPI 3.0.1 contract of 80 operations and 27 webhook events, secured with OAuth 2.0 across 29 scopes and two flows (client credentials and authorization code), backed by an OpenID Connect identity provider at iam.cloudkitchens.com. The API spans order injection and fulfillment, menu upsert and publishing, storefront pause/resume, delivery dispatch callbacks, finance and payout reporting, inventory, reviews, loyalty, and organization/brand/store pairing. Access is partner-gated rather than self-serve: applications, webhook endpoints, and stores are onboarded manually by a CloudKitchens Account Representative, who issues the Application ID and Client Secret for the production and staging environments and provisions
  the partner-specific API base URL.'
image: https://developer.cloudkitchens.com/favicon.ico
layout: provider
modified: '2026-08-01'
name: CloudKitchens
nav: Providers
network: true
overview: 'CloudKitchens publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 27 APIs, including Account Pairing Endpoints API, Account Pairing Webhooks API, Auth Endpoints API, and 24 more. Tagged areas include Restaurant, Ghost Kitchens, Food Delivery, Order Management, and Menu Management.


  The CloudKitchens catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  CloudKitchens'' developer surface includes documentation, API reference, getting-started guide, support, engineering blog, authentication, sandbox, and 29 more developer resources.'
random_paper: 32
rate_limits:
- limit_count: 3
  name: CloudKitchens Rate Limits
  slug: cloudkitchens-rate-limits
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: CloudKitchens API Rules
  rule_count: 66
  severity_counts:
    error: 50
    hint: 0
    info: 5
    warn: 11
  slug: cloudkitchens-rules
scopes:
- name: CloudKitchens Scopes
  scope_count: 31
  slug: cloudkitchens-scopes
  summary_line: 31 scopes · clientCredentials/authorizationCode
score:
  band: developing
  composite: 48.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.26
      facet: regulatory
      mean: 15.1
      score: 30.2
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 43.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.09
  coverage:
    artifact_dirs: 37
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 18.2
    contract_quality: 59.5
    developer_ergonomics: 39.0
    discoverability: 73.2
    operational_transparency: 35.7
  previous_composite: 48.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 70.4
      total: 27
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/cloudkitchens/cloudkitchens-2026-08-07T163508.png
security:
- kind: authentication
  name: CloudKitchens Authentication
  slug: cloudkitchens-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: CloudKitchens Domain Security
  slug: cloudkitchens-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
skill_count: 6
skills:
- name: Authenticate with CloudKitchens and pair stores
  slug: cloudkitchens-authenticate-and-pair-stores
  url: https://artifacts.apis.io/cloudkitchens/skills/cloudkitchens-authenticate-and-pair-stores.md
- name: Serve CloudKitchens delivery requests as a delivery provider
  slug: cloudkitchens-fulfill-delivery-requests
  url: https://artifacts.apis.io/cloudkitchens/skills/cloudkitchens-fulfill-delivery-requests.md
- name: Generate CloudKitchens reports and reply to reviews
  slug: cloudkitchens-generate-reports-and-reply-to-reviews
  url: https://artifacts.apis.io/cloudkitchens/skills/cloudkitchens-generate-reports-and-reply-to-reviews.md
- name: Inject orders into CloudKitchens and drive them to fulfillment
  slug: cloudkitchens-inject-and-fulfill-orders
  url: https://artifacts.apis.io/cloudkitchens/skills/cloudkitchens-inject-and-fulfill-orders.md
- name: Pause and resume CloudKitchens storefronts
  slug: cloudkitchens-pause-and-resume-storefronts
  url: https://artifacts.apis.io/cloudkitchens/skills/cloudkitchens-pause-and-resume-storefronts.md
- name: Publish menus to CloudKitchens and suspend unavailable items
  slug: cloudkitchens-publish-and-suspend-menus
  url: https://artifacts.apis.io/cloudkitchens/skills/cloudkitchens-publish-and-suspend-menus.md
slug: cloudkitchens
tags:
- Restaurant
- Ghost Kitchens
- Food Delivery
- Order Management
- Menu Management
- Storefront
- Delivery
- Reporting
- Loyalty
- Real Estate
website: https://www.cloudkitchens.com/
---
