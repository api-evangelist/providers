---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: platform
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 48.6
  scored_at: '2026-12-26'
api_count: 3
apis:
- baseURL: https://connect.wallapop.com
  baseurl_source: declared
  conformant_ops: 2
  description: A category is a classification for product listings, with specific attributes and constraints that products within the category must adhere to.
  name: Wallapop Categories API
  phrasing_intents:
  - id: getItemsCategories
    intent: List item categories
    question: What categories can I sell items in on Wallapop?
  - id: getCategoryAttributes
    intent: List attributes for an item category
    question: Which attributes are required or optional for a given item category?
  phrasing_ops: 2
  slug: wallapop-categories-api
- baseURL: https://connect.wallapop.com
  baseurl_source: declared
  description: The Delivery API from Wallapop — 1 operation(s) for delivery.
  name: Wallapop Delivery API
  phrasing_intents:
  - id: updateDeliveryStatus
    intent: Update a delivery's tracking status
    question: How do I update the tracking status of a delivery?
  phrasing_ops: 1
  slug: wallapop-delivery-api
- baseURL: https://connect.wallapop.com
  baseurl_source: declared
  description: The Disputes API from Wallapop — 1 operation(s) for disputes.
  name: Wallapop Disputes API
  phrasing_intents:
  - id: findDispute
    intent: Get a dispute
    question: What are the details of a dispute?
  phrasing_ops: 1
  slug: wallapop-disputes-api
- baseURL: https://connect.wallapop.com
  baseurl_source: declared
  conformant_ops: 2
  description: An item refers to a listing created by a user on the Wallapop marketplace, indicating their intent to sell. These items can include a diverse range of products.
  name: Wallapop Items API
  phrasing_intents:
  - id: createItem
    intent: Create and publish an item for sale
    question: How do I list a new item programmatically?
  - id: userItems
    intent: List my active items for sale
    question: Which items have I published for sale on Wallapop?
  - id: getItem
    intent: Get an item's details
    question: What are the details of one item I listed?
  - id: updateItem
    intent: Update an item I already listed
    question: How do I change the price or description of an item I already listed?
  - id: deleteItem
    intent: Delete an item I listed
    question: How do I remove an item from sale?
  - id: addItemImage
    intent: Add another image to an item
    question: How do I add a second photo to an item listing?
  - id: deleteItemImage
    intent: Remove an image from an item
    question: How do I delete a photo from an item listing?
  - id: markItemAsSold
    intent: Mark an item as sold after an outside sale
    question: How do I mark an item as sold when I sold it outside Wallapop?
  phrasing_ops: 16
  slug: wallapop-items-api
- baseURL: https://connect.wallapop.com
  baseurl_source: declared
  description: A shipping transaction is initiated when a seller accepts a shipping request.
  name: Wallapop Transactions API
  phrasing_intents:
  - id: sellerPendingRequests
    intent: List pending shipping requests
    question: Which shipping requests are waiting on me to accept them?
  - id: sellerRequest
    intent: Get a shipping request
    question: What details come with a shipping request?
  - id: acceptHomePickup
    intent: Accept a shipping request with home pickup
    question: How do I accept a shipping request when the carrier picks up at my home?
  - id: postTransactionsRequestsByRequestIdAcceptPostOffice
    intent: Accept a shipping request with post office drop-off
    question: What do I do when the buyer wants the item dropped at a post office?
  - id: sellerPendingTransactions
    intent: List pending shipping transactions
    question: Which shipping transactions are still pending?
  - id: sellerTransaction
    intent: Get a shipping transaction
    question: What are the details of a shipping transaction?
  - id: registerDelivery
    intent: Register a delivery for a transaction
    question: How do I record that a package was handed over to the carrier?
  phrasing_ops: 7
  slug: wallapop-transactions-api
- baseURL: https://connect.wallapop.com
  baseurl_source: declared
  description: Webhooks allow you to receive event notifications.
  name: Wallapop Webhooks API
  phrasing_intents:
  - id: createWebhook
    intent: Register a webhook for events
    question: How do I start receiving event notifications by registering a webhook?
  - id: findMyWebhooks
    intent: List my webhooks
    question: Which webhooks have I registered for event notifications?
  - id: updateWebhook
    intent: Change a webhook's URL or events
    question: Can I point an existing webhook at a different URL?
  - id: deleteWebhook
    intent: Delete a webhook
    question: How do I stop receiving event notifications by deleting a webhook?
  - id: updateWebhookToken
    intent: Rotate a webhook signing token
    question: How do I rotate the signing token on a webhook for better security?
  phrasing_ops: 5
  slug: wallapop-webhooks-api
artifact_total: 25
asyncapis:
- description: ''
  name: Wallapop Webhooks Catalog
  slug: wallapop-webhooks-catalog
collections:
- collection_type: open
  name: Items Connect Categories API
  slug: open-wallapop-categories-api
- collection_type: open
  name: Items Connect Categories Delivery API
  slug: open-wallapop-delivery-api
- collection_type: open
  name: Items Connect Categories Disputes API
  slug: open-wallapop-disputes-api
- collection_type: open
  name: Connect Categories Items API
  slug: open-wallapop-items-api
- collection_type: open
  name: Items Connect Categories Transactions API
  slug: open-wallapop-transactions-api
- collection_type: open
  name: Items Connect Categories Webhooks API
  slug: open-wallapop-webhooks-api
common:
- group: other
  href: https://artifacts.apis.io/wallapop/capabilities/wallapop-capability-edges.yml
  title: Wallapop Business Capability Map
  type: CapabilityMap
  url: capabilities/wallapop-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/wallapop/plans/wallapop-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/wallapop-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/wallapop/overlays/wallapop-items-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/wallapop-items-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.wallapop.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.wallapop.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.wallapop.com/intro
- group: docs
  title: ''
  type: APIReference
  url: https://developers.wallapop.com/apis/
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.wallapop.com/pages/guides/quickstart
- group: operate
  title: ''
  type: Support
  url: https://ayuda.wallapop.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Wallapop
- group: commercial
  title: ''
  type: Pricing
  url: https://es.wallapop.com/wallapop-pro
- group: start
  title: ''
  type: SignUp
  url: https://es.wallapop.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://es.wallapop.com/toc
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://es.wallapop.com/privacy
- group: operate
  href: https://artifacts.apis.io/wallapop/changelog/wallapop-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/wallapop-changelog.yml
- group: auth
  href: https://artifacts.apis.io/wallapop/authentication/wallapop-authentication.yml
  title: ''
  type: Authentication
  url: authentication/wallapop-authentication.yml
- group: auth
  href: https://artifacts.apis.io/wallapop/scopes/wallapop-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/wallapop-scopes.yml
- group: auth
  href: https://artifacts.apis.io/wallapop/security/wallapop-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wallapop-domain-security.yml
- group: operate
  href: https://artifacts.apis.io/wallapop/rate-limits/wallapop-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/wallapop-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/wallapop/conventions/wallapop-conventions.yml
  title: ''
  type: Conventions
  url: conventions/wallapop-conventions.yml
- group: design
  href: https://artifacts.apis.io/wallapop/errors/wallapop-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/wallapop-problem-types.yml
- group: design
  href: https://artifacts.apis.io/wallapop/lifecycle/wallapop-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/wallapop-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/wallapop/conformance/wallapop-conformance.yml
  title: ''
  type: Conformance
  url: conformance/wallapop-conformance.yml
- group: design
  href: https://artifacts.apis.io/wallapop/data-model/wallapop-data-model.yml
  title: ''
  type: DataModel
  url: data-model/wallapop-data-model.yml
- group: design
  href: https://artifacts.apis.io/wallapop/asyncapi/wallapop-webhooks-catalog.yml
  title: ''
  type: Webhooks
  url: asyncapi/wallapop-webhooks-catalog.yml
- group: agent
  href: https://artifacts.apis.io/wallapop/mcp/wallapop-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/wallapop-mcp.yml
- group: build
  href: https://artifacts.apis.io/wallapop/packages/wallapop-packages.yml
  title: ''
  type: Packages
  url: packages/wallapop-packages.yml
- group: agent
  href: https://artifacts.apis.io/wallapop/well-known/wallapop-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/wallapop-well-known.yml
- group: agent
  href: https://artifacts.apis.io/wallapop/llms/wallapop-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wallapop-llms.txt
- group: agent
  href: https://artifacts.apis.io/wallapop/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/wallapop/terms/wallapop-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/wallapop-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/wallapop/privacy/wallapop-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/wallapop-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/wallapop/eligibility/wallapop-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/wallapop-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/wallapop/ai-preferences/wallapop-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/wallapop-ai-preferences.yml
created: '2026-07-17'
description: Wallapop is a Barcelona-based consumer marketplace for buying and selling second-hand items across Spain, Italy, and Portugal, backed by Accel, Insight Partners, and Northzone. Its Wallapop Connect API lets professional sellers and third-party integrators programmatically publish and manage listings (Items Connect API), accept shipping requests and track transactions through delivery (Transactions Connect API), and subscribe to signed event notifications (Webhooks Connect API), all secured with OAuth 2.0 Authorization Code + PKCE via its Keycloak-based identity service.
finops:
- has_sources: true
  method: derived
  name: Wallapop Finops
  primary_unit: subscription
  service_category: ''
  slug: wallapop-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/wallapop.png
layout: provider
mcp_servers:
- description: Remote MCP server at developers.wallapop.com over HTTP; 6 tools listed.
  name: Wallapop MCP Server
  slug: wallapop-connect-docs
modified: '2026-07-21'
name: Wallapop
nav: Providers
network: true
overview: 'Wallapop publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Categories API, Delivery API, Disputes API, and 3 more. Tagged areas include Company, Consumer, Marketplace, E-Commerce, and Secondhand.


  The Wallapop catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Wallapop''s developer surface includes documentation, API reference, getting-started guide, support, pricing, signup flow, changelog, and 27 more developer resources.'
plans:
- name: Wallapop Plans Pricing
  plan_count: 3
  slug: wallapop-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 3
  name: Wallapop Rate Limits
  slug: wallapop-rate-limits
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Wallapop API Rules
  rule_count: 65
  severity_counts:
    error: 54
    hint: 0
    info: 5
    warn: 6
  slug: wallapop-rules
scopes:
- name: Wallapop Scopes
  scope_count: 1
  slug: wallapop-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: strong
  composite: 60.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 59.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.85
  coverage:
    artifact_dirs: 37
    catalog_earned: 71.5
    catalog_earned_first_party: 24.0
    catalog_gap: 43.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 18.2
    contract_quality: 59.7
    developer_ergonomics: 55.2
    discoverability: 80.0
    operational_transparency: 54.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - spain
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 60.8
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/wallapop/wallapop-2026-08-17T082833.png
security:
- kind: authentication
  name: Wallapop Authentication
  slug: wallapop-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Wallapop Domain Security
  slug: wallapop-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: Fulfill a Wallapop sale
  slug: wallapop-fulfill-sale
  url: https://artifacts.apis.io/wallapop/skills/wallapop-fulfill-sale.md
- name: Manage Wallapop webhooks
  slug: wallapop-manage-webhooks
  url: https://artifacts.apis.io/wallapop/skills/wallapop-manage-webhooks.md
- name: Publish an item on Wallapop
  slug: wallapop-publish-item
  url: https://artifacts.apis.io/wallapop/skills/wallapop-publish-item.md
- name: Rotate Wallapop inventory within listing limits
  slug: wallapop-rotate-inventory
  url: https://artifacts.apis.io/wallapop/skills/wallapop-rotate-inventory.md
slug: wallapop
tags:
- Company
- Consumer
- Marketplace
- E-Commerce
- Secondhand
- Classifieds
- Shipping
- Webhook
website: https://www.wallapop.com
---
