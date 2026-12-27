---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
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
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 42.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://partners-api.airalo.com
  baseurl_source: declared
  description: The REST API/Endpoints/Authenticate API from Airalo — 1 operation(s) for rest api/endpoints/authenticate.
  name: Airalo REST API/Endpoints/Authenticate API
  phrasing_intents:
  - id: postV2Token
    intent: Request an access token
    question: How do I get an access token to call the Airalo Partners API?
  phrasing_ops: 1
  slug: airalo-rest-api-endpoints-authenticate-api
- baseURL: https://partners-api.airalo.com
  baseurl_source: declared
  description: The REST API/Endpoints/Browse packages API from Airalo — 1 operation(s) for rest api/endpoints/browse packages.
  name: Airalo REST API/Endpoints/Browse packages API
  phrasing_intents:
  - id: getV2Packages
    intent: List eSIM packages
    question: What local and global eSIM packages are available to sell?
  phrasing_ops: 1
  slug: airalo-rest-api-endpoints-browse-packages-api
- baseURL: https://partners-api.airalo.com
  baseurl_source: declared
  description: The REST API/Endpoints/Check balance API from Airalo — 1 operation(s) for rest api/endpoints/check balance.
  name: Airalo REST API/Endpoints/Check balance API
  phrasing_intents:
  - id: getV2Balance
    intent: Check my account balance
    question: How much Airalo credit do I have left?
  phrasing_ops: 1
  slug: airalo-rest-api-endpoints-check-balance-api
- baseURL: https://partners-api.airalo.com
  baseurl_source: declared
  description: The REST API/Endpoints/Compatible devices API from Airalo — 2 operation(s) for rest api/endpoints/compatible devices.
  name: Airalo REST API/Endpoints/Compatible devices API
  phrasing_intents:
  - id: getV2CompatibleDevices
    intent: List devices compatible with eSIMs (deprecated)
    question: Which devices are compatible with eSIMs according to the deprecated endpoint?
  - id: getV2CompatibleDevicesLite
    intent: List devices compatible with eSIMs
    question: Which devices support eSIM functionality?
  phrasing_ops: 2
  slug: airalo-rest-api-endpoints-compatible-devices-api
- baseURL: https://partners-api.airalo.com
  baseurl_source: declared
  description: The REST API/Endpoints/Install eSIM API from Airalo — 2 operation(s) for rest api/endpoints/install esim.
  name: Airalo REST API/Endpoints/Install eSIM API
  phrasing_intents:
  - id: getV2SimsBySimIccid
    intent: Get an eSIM's details
    question: How do I look up an eSIM order by its ICCID?
  - id: getV2SimsBySimIccidInstructions
    intent: Get an eSIM's installation instructions
    question: How do I get the step-by-step setup instructions for an eSIM?
  phrasing_ops: 2
  slug: airalo-rest-api-endpoints-install-esim-api
- baseURL: https://partners-api.airalo.com
  baseurl_source: declared
  description: The REST API/Endpoints/Manage eSIMs API from Airalo — 3 operation(s) for rest api/endpoints/manage esims.
  name: Airalo REST API/Endpoints/Manage eSIMs API
  phrasing_intents:
  - id: getV2SimsByIccidPackages
    intent: List an eSIM's package history
    question: What packages has a given eSIM used and when?
  - id: getV2Sims
    intent: List my eSIMs
    question: Which eSIMs have I purchased?
  - id: putV2SimsBySimIccidBrand
    intent: Set branding on an eSIM's sharing link
    question: How do I brand the sharing link for an eSIM?
  phrasing_ops: 3
  slug: airalo-rest-api-endpoints-manage-esims-api
- baseURL: https://partners-api.airalo.com
  baseurl_source: declared
  description: The REST API/Endpoints/Manage orders API from Airalo — 4 operation(s) for rest api/endpoints/manage orders.
  name: Airalo REST API/Endpoints/Manage orders API
  phrasing_intents:
  - id: postV2CancelFutureOrders
    intent: Cancel future orders
    question: How do I cancel future orders that haven't been fulfilled yet?
  - id: getV2FutureOrders
    intent: List future orders
    question: Which of my future orders are still pending or need retry?
  - id: getV2OrdersByOrderId
    intent: Get a future order
    question: What are the details of one future order?
  - id: getV2Orders
    intent: List my orders
    question: Which of my orders have failed or been refunded?
  phrasing_ops: 4
  slug: airalo-rest-api-endpoints-manage-orders-api
- baseURL: https://partners-api.airalo.com
  baseurl_source: declared
  description: The REST API/Endpoints/Monitor usage API from Airalo — 1 operation(s) for rest api/endpoints/monitor usage.
  name: Airalo REST API/Endpoints/Monitor usage API
  phrasing_intents:
  - id: getV2SimsBySimIccidUsage
    intent: Get data, text and voice usage for an eSIM
    question: How much data, text and voice has a particular eSIM used?
  phrasing_ops: 1
  slug: airalo-rest-api-endpoints-monitor-usage-api
- baseURL: https://partners-api.airalo.com
  baseurl_source: declared
  description: The REST API/Endpoints/Notifications API from Airalo — 1 operation(s) for rest api/endpoints/notifications.
  name: Airalo REST API/Endpoints/Notifications API
  phrasing_intents:
  - id: postV2SimulatorWebhook
    intent: Simulate webhook events for testing
    question: How do I test my webhook handler without placing real orders?
  phrasing_ops: 1
  slug: airalo-rest-api-endpoints-notifications-api
- baseURL: https://partners-api.airalo.com
  baseurl_source: declared
  description: 'The REST API/Endpoints/Notifications/Notification: Async orders API from Airalo — 1 operation(s) for rest api/endpoints/notifications/notification: async orders.'
  name: 'Airalo REST API/Endpoints/Notifications/Notification: Async orders API'
  phrasing_intents:
  - id: postV2NotificationsOptIn
    intent: Subscribe to async order notifications
    question: How do I get notified when async orders are placed?
  phrasing_ops: 1
  slug: airalo-rest-api-endpoints-notifications-notification-async-orders-api
- baseURL: https://partners-api.airalo.com
  baseurl_source: declared
  description: 'The REST API/Endpoints/Notifications/Notification: Low data API from Airalo — 2 operation(s) for rest api/endpoints/notifications/notification: low data.'
  name: 'Airalo REST API/Endpoints/Notifications/Notification: Low data API'
  phrasing_intents:
  - id: getV2NotificationsOptIn
    intent: Check low-data notification opt-in
    question: Am I opted in to low-data usage notifications?
  - id: postV2NotificationsOptOut
    intent: Opt out of low-data notifications
    question: How do I stop getting low-data usage notifications?
  phrasing_ops: 2
  slug: airalo-rest-api-endpoints-notifications-notification-low-data-api
- baseURL: https://partners-api.airalo.com
  baseurl_source: declared
  description: The REST API/Endpoints/Place order API from Airalo — 4 operation(s) for rest api/endpoints/place order.
  name: Airalo REST API/Endpoints/Place order API
  phrasing_intents:
  - id: postV2VoucherEsim
    intent: Buy eSIM voucher codes for resale
    question: How do I buy eSIM activation codes to hand out to my customers?
  - id: postV2FutureOrders
    intent: Schedule an order for a future date
    question: Can I schedule an order to be placed on a specific future date?
  - id: postV2Orders
    intent: Place an order immediately
    question: How do I place an order for eSIMs right away?
  - id: postV2OrdersAsync
    intent: Submit an order asynchronously
    question: Can I submit an order without waiting for a response?
  phrasing_ops: 4
  slug: airalo-rest-api-endpoints-place-order-api
- baseURL: https://partners-api.airalo.com
  baseurl_source: declared
  description: The REST API/Endpoints/Product Information API from Airalo — 1 operation(s) for rest api/endpoints/product information.
  name: Airalo REST API/Endpoints/Product Information API
  phrasing_intents:
  - id: getV2PackagesByPackageSlugProductInformation
    intent: Get a package's product information
    question: What services, data allowance and validity does an eSIM package include?
  phrasing_ops: 1
  slug: airalo-rest-api-endpoints-product-information-api
- baseURL: https://partners-api.airalo.com
  baseurl_source: declared
  description: The REST API/Endpoints/Request refund API from Airalo — 1 operation(s) for rest api/endpoints/request refund.
  name: Airalo REST API/Endpoints/Request refund API
  phrasing_intents:
  - id: postV2Refund
    intent: Request refunds for eSIMs
    question: How do I request a refund for eSIMs I sold?
  phrasing_ops: 1
  slug: airalo-rest-api-endpoints-request-refund-api
- baseURL: https://partners-api.airalo.com
  baseurl_source: declared
  description: The REST API/Endpoints/Top up eSIM API from Airalo — 2 operation(s) for rest api/endpoints/top up esim.
  name: Airalo REST API/Endpoints/Top up eSIM API
  phrasing_intents:
  - id: getV2SimsByIccidTopups
    intent: List top-up packages for an eSIM
    question: Which top-up packages can I buy for a specific eSIM?
  - id: postV2OrdersTopups
    intent: Buy a top-up package for an eSIM
    question: How do I purchase a top-up for an eSIM?
  phrasing_ops: 2
  slug: airalo-rest-api-endpoints-top-up-esim-api
artifact_total: 29
asyncapis:
- description: ''
  name: Airalo Webhooks
  slug: airalo-webhooks
common:
- group: other
  href: https://artifacts.apis.io/airalo/capabilities/airalo-capability-edges.yml
  title: Airalo Business Capability Map
  type: CapabilityMap
  url: capabilities/airalo-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/airalo/overlays/airalo-partner-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/airalo-partner-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/airalo/mcp/airalo-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/airalo-mcp.yml
- group: other
  title: ''
  type: SecondaryMarket
  url: https://equityzen.com/company/airsims/
- group: company
  title: ''
  type: Crunchbase
  url: https://www.crunchbase.com/organization/airsims
- group: other
  title: ''
  type: Wikipedia
  url: https://en.wikipedia.org/wiki/Airalo
- group: company
  title: ''
  type: Website
  url: https://www.airalo.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.partners.airalo.com/introduction-752219m0
- group: start
  title: ''
  type: Portal
  url: https://partners.airalo.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.partners.airalo.com/introduction-752219m0
- group: docs
  title: ''
  type: APIReference
  url: https://developers.partners.airalo.com/endpoints-2663076f0
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.partners.airalo.com/quick-start-2508979f0
- group: build
  href: https://artifacts.apis.io/airalo/packages/airalo-packages.yml
  title: ''
  type: Packages
  url: packages/airalo-packages.yml
- group: build
  href: https://artifacts.apis.io/airalo/packages/airalo-packages.yml
  title: ''
  type: SDKs
  url: packages/airalo-packages.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Airalo
- group: agent
  href: https://artifacts.apis.io/airalo/llms/airalo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/airalo-llms.txt
- group: agent
  title: llms.txt (provider-hosted)
  type: LLMsTxt
  url: https://developers.partners.airalo.com/llms.txt
- group: agent
  href: https://artifacts.apis.io/airalo/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/airalo/authentication/airalo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/airalo-authentication.yml
- group: design
  href: https://artifacts.apis.io/airalo/conventions/airalo-conventions.yml
  title: ''
  type: Conventions
  url: conventions/airalo-conventions.yml
- group: design
  href: https://artifacts.apis.io/airalo/conformance/airalo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/airalo-conformance.yml
- group: design
  href: https://artifacts.apis.io/airalo/lifecycle/airalo-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/airalo-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.airalo.com
- group: operate
  title: ''
  type: Deprecation
  url: https://developers.partners.airalo.com/faq-752238m0
- group: operate
  href: https://artifacts.apis.io/airalo/changelog/airalo-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/airalo-changelog.yml
- group: commercial
  href: https://artifacts.apis.io/airalo/plans/airalo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/airalo-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/airalo/rate-limits/airalo-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/airalo-rate-limits.yml
- group: start
  href: https://artifacts.apis.io/airalo/sandbox/airalo-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/airalo-sandbox.yml
- group: design
  href: https://artifacts.apis.io/airalo/asyncapi/airalo-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/airalo-webhooks.yml
- group: design
  href: https://artifacts.apis.io/airalo/errors/airalo-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/airalo-problem-types.yml
- group: design
  href: https://artifacts.apis.io/airalo/data-model/airalo-data-model.yml
  title: ''
  type: DataModel
  url: data-model/airalo-data-model.yml
- group: auth
  href: https://artifacts.apis.io/airalo/security/airalo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/airalo-domain-security.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.airalo.com
- group: auth
  href: https://artifacts.apis.io/airalo/security/airalo-trust-center.yml
  title: Trust center probe record
  type: TrustCenter
  url: security/airalo-trust-center.yml
- group: design
  title: ''
  type: AccessibilityConformance
  url: https://www.airalo.com/m/resources/accessibility-statement
- group: operate
  title: ''
  type: Support
  url: https://www.airalo.com/help
- group: company
  title: ''
  type: Blog
  url: https://blog.partners.airalo.com/blog
- group: start
  title: ''
  type: Login
  url: https://app.partners.airalo.com/sign-in
- group: start
  title: ''
  type: SignUp
  url: https://app.partners.airalo.com/sign-up
- group: commercial
  title: Consumer eSIM store (Partner API pricing is not published)
  type: Pricing
  url: https://www.airalo.com/all-esim
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.airalo.com/more-info/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.airalo.com/more-info/privacy-policy
- group: commercial
  title: ''
  type: Legal
  url: https://www.airalo.com/legal
- group: company
  title: ''
  type: Newsroom
  url: https://www.airalo.com/about-us/newsroom
- group: company
  title: ''
  type: About
  url: https://www.airalo.com/about-us/about-airalo
- group: company
  title: ''
  type: Careers
  url: https://www.airalo.com/airalo-careers/job-vacancies
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/airalocom/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/airalocom
- group: learn
  title: Airalo Partners on YouTube
  type: Youtube
  url: https://www.youtube.com/@Airalo_Partners
- group: build
  title: Airalo WooCommerce plugin (wordpress.org)
  type: Plugin
  url: https://wordpress.org/plugins/airalo/
- group: commercial
  href: https://artifacts.apis.io/airalo/terms/airalo-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/airalo-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/airalo/privacy/airalo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/airalo-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/airalo/compliance/airalo-compliance.yml
  title: ''
  type: Attestations
  url: compliance/airalo-compliance.yml
created: '2026-09-19'
description: Airalo is the world's first and largest eSIM marketplace, founded in 2019 and headquartered in Singapore, selling prepaid travel data plans (local, regional and global eSIMs) for 200+ countries and regions to consumers through its website and iOS/Android apps, and to businesses through Airalo Partners. The Airalo Partner API (v2, partners-api.airalo.com) lets 6,500+ partner companies — airlines, travel businesses, financial institutions, MNOs/MVNOs, resellers and enterprises — browse the eSIM package catalog, place synchronous, asynchronous and future-dated orders, top up and manage eSIMs, retrieve installation instructions and QR codes, monitor data/voice/text usage, request refunds, check balances and subscribe to HMAC-signed webhooks for async orders, low-data and credit-limit events. Airalo also ships official PHP, Node.js and Python SDKs, a WooCommerce plugin, and a white-label eSIM platform, and publishes a real llms.txt and per-endpoint OpenAPI 3.0.1 fragments on its
  Apidog-hosted developer portal.
finops:
- has_sources: true
  method: derived
  name: Airalo Finops
  primary_unit: ''
  service_category: ''
  slug: airalo-finops
  template: true
image: https://cdn-revamp.airalo.com/img/logo-homepage-header.png
layout: provider
mcp_servers:
- description: MCP server requiring an API key; 27 tools listed. A candidate, not confirmed as published by the provider.
  name: Airalo MCP Server
  slug: airalo
modified: '2026-09-19'
name: Airalo
nav: Providers
network: true
overview: 'Airalo publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including REST API/Endpoints/Authenticate API, REST API/Endpoints/Browse packages API, REST API/Endpoints/Check balance API, and 12 more. Tagged areas include Company, eSIM, Telecommunications, Travel, and Connectivity.


  The Airalo catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Airalo''s developer surface includes developer portal, documentation, API reference, getting-started guide, authentication, changelog, sandbox, and 46 more developer resources.'
plans:
- name: Airalo Plans Pricing
  plan_count: 0
  slug: airalo-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 9
  name: Airalo Rate Limits
  slug: airalo-rate-limits
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Airalo API Rules
  rule_count: 50
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 4
  slug: airalo-rules
score:
  band: strong
  composite: 57.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.56
      facet: regulatory
      mean: 20.4
      score: 24.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.46
  coverage:
    artifact_dirs: 37
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 31.8
    contract_quality: 52.6
    developer_ergonomics: 71.5
    discoverability: 75.0
    operational_transparency: 76.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - singapore
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 57.5
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 15
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 24.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/airalo/airalo-2026-10-11T093354.png
security:
- kind: authentication
  name: Airalo Authentication
  slug: airalo-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Airalo Domain Security
  slug: airalo-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Airalo Vulnerability Disclosure
  slug: airalo-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Airalo Trust Center
  slug: airalo-trust-center
  summary_line: trust center published
skill_count: 4
skills:
- name: Handle async and future-dated Airalo orders
  slug: airalo-handle-async-and-future-orders
  url: https://artifacts.apis.io/airalo/skills/airalo-handle-async-and-future-orders.md
- name: Monitor eSIM usage and sell a top-up
  slug: airalo-monitor-usage-and-top-up
  url: https://artifacts.apis.io/airalo/skills/airalo-monitor-usage-and-top-up.md
- name: Order and install an Airalo eSIM
  slug: airalo-order-and-install-an-esim
  url: https://artifacts.apis.io/airalo/skills/airalo-order-and-install-an-esim.md
- name: Request an Airalo refund
  slug: airalo-request-a-refund
  url: https://artifacts.apis.io/airalo/skills/airalo-request-a-refund.md
slug: airalo
tags:
- Company
- eSIM
- Telecommunications
- Travel
- Connectivity
- Mobile Data
- Roaming
- Partner API
- Webhook
- Singapore
website: https://www.airalo.com
---
