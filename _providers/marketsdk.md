---
access_model:
  confidence: high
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
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: unknown
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    pagination_ratio: paginated
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.3
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 46
  human_in_the_loop: 0
  name: MarketSDK Agentic Access
  operation_count: 85
  slug: marketsdk-agentic-access
  summary_line: 85 operations · 46 acting
api_count: 1
apis:
- baseURL: https://api.marketsdk.com
  baseurl_source: declared
  description: The Buyers API from MarketSDK — 2 operation(s) for buyers.
  name: MarketSDK Buyers API
  slug: marketsdk-buyers-api
- baseURL: https://api.marketsdk.com
  baseurl_source: declared
  description: The Categories API from MarketSDK — 3 operation(s) for categories.
  name: MarketSDK Categories API
  slug: marketsdk-categories-api
- baseURL: https://api.marketsdk.com
  baseurl_source: declared
  description: The Listings API from MarketSDK — 9 operation(s) for listings.
  name: MarketSDK Listings API
  slug: marketsdk-listings-api
- baseURL: https://api.marketsdk.com
  baseurl_source: declared
  description: The Marketplace API from MarketSDK — 1 operation(s) for marketplace.
  name: MarketSDK Marketplace API
  slug: marketsdk-marketplace-api
- baseURL: https://api.marketsdk.com
  baseurl_source: declared
  description: The Moderation API from MarketSDK — 4 operation(s) for moderation.
  name: MarketSDK Moderation API
  slug: marketsdk-moderation-api
- baseURL: https://api.marketsdk.com
  baseurl_source: declared
  description: The Orders API from MarketSDK — 10 operation(s) for orders.
  name: MarketSDK Orders API
  slug: marketsdk-orders-api
- baseURL: https://api.marketsdk.com
  baseurl_source: declared
  description: The Payments API from MarketSDK — 5 operation(s) for payments.
  name: MarketSDK Payments API
  slug: marketsdk-payments-api
- baseURL: https://api.marketsdk.com
  baseurl_source: declared
  description: The Reputation API from MarketSDK — 2 operation(s) for reputation.
  name: MarketSDK Reputation API
  slug: marketsdk-reputation-api
- baseURL: https://api.marketsdk.com
  baseurl_source: declared
  description: The Reviews API from MarketSDK — 2 operation(s) for reviews.
  name: MarketSDK Reviews API
  slug: marketsdk-reviews-api
- baseURL: https://api.marketsdk.com
  baseurl_source: declared
  description: The Search API from MarketSDK — 1 operation(s) for search.
  name: MarketSDK Search API
  slug: marketsdk-search-api
- baseURL: https://api.marketsdk.com
  baseurl_source: declared
  description: The Sellers API from MarketSDK — 5 operation(s) for sellers.
  name: MarketSDK Sellers API
  slug: marketsdk-sellers-api
- baseURL: https://api.marketsdk.com
  baseurl_source: declared
  description: The Trust API from MarketSDK — 10 operation(s) for trust.
  name: MarketSDK Trust API
  slug: marketsdk-trust-api
- baseURL: https://api.marketsdk.com
  baseurl_source: declared
  description: The Webhooks API from MarketSDK — 8 operation(s) for webhooks.
  name: MarketSDK Webhooks API
  slug: marketsdk-webhooks-api
artifact_total: 68
common:
- group: agent
  href: https://artifacts.apis.io/marketsdk/agentic-access/marketsdk-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/marketsdk-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/marketsdk/plans/marketsdk-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/marketsdk-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/marketsdk/rules/marketsdk-rules.yml
  title: ''
  type: Spectral
  url: rules/marketsdk-rules.yml
- group: design
  href: https://artifacts.apis.io/marketsdk/json-ld/marketsdk-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/marketsdk-context.jsonld
- group: design
  href: https://artifacts.apis.io/marketsdk/vocabulary/marketsdk-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/marketsdk-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/marketsdk/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/marketsdk/data-model/marketsdk-data-model.yml
  title: ''
  type: DataModel
  url: data-model/marketsdk-data-model.yml
- group: design
  href: https://artifacts.apis.io/marketsdk/conventions/marketsdk-conventions.yml
  title: ''
  type: Conventions
  url: conventions/marketsdk-conventions.yml
- group: start
  href: https://artifacts.apis.io/marketsdk/sandbox/marketsdk-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/marketsdk-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/marketsdk/security/marketsdk-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/marketsdk-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/marketsdk/authentication/marketsdk-authentication.yml
  title: ''
  type: Authentication
  url: authentication/marketsdk-authentication.yml
- group: design
  href: https://artifacts.apis.io/marketsdk/lifecycle/marketsdk-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/marketsdk-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/marketsdk/errors/marketsdk-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/marketsdk-problem-types.yml
- group: design
  href: https://artifacts.apis.io/marketsdk/conformance/marketsdk-conformance.yml
  title: ''
  type: Conformance
  url: conformance/marketsdk-conformance.yml
- group: other
  href: https://artifacts.apis.io/marketsdk/hosts/marketsdk-hosts.yml
  title: ''
  type: Hosts
  url: hosts/marketsdk-hosts.yml
- group: other
  href: https://artifacts.apis.io/marketsdk/vendors/marketsdk-vendors.yml
  title: ''
  type: Vendors
  url: vendors/marketsdk-vendors.yml
- group: build
  href: https://artifacts.apis.io/marketsdk/packages/marketsdk-packages.yml
  title: ''
  type: SDKs
  url: packages/marketsdk-packages.yml
- group: build
  href: https://artifacts.apis.io/marketsdk/packages/marketsdk-packages.yml
  title: ''
  type: Packages
  url: packages/marketsdk-packages.yml
- group: auth
  href: https://artifacts.apis.io/marketsdk/security/marketsdk-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/marketsdk-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/marketsdk/security/marketsdk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/marketsdk-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://marketsdk.com
- group: docs
  title: ''
  type: Documentation
  url: https://marketsdk.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://marketsdk.com/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://marketsdk.com/docs/quickstart
- group: commercial
  title: ''
  type: Pricing
  url: https://marketsdk.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://marketsdk.com/security
- group: commercial
  title: ''
  type: TermsOfService
  url: https://marketsdk.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://marketsdk.com/privacy
- group: commercial
  href: https://artifacts.apis.io/marketsdk/terms/marketsdk-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/marketsdk-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/marketsdk/privacy/marketsdk-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/marketsdk-privacy-policy.yml
created: '2026-10-30'
description: MarketSDK is a headless API for high‑trust peer‑to‑peer marketplaces. It enables SaaS platforms to add a marketplace where users can sell templates, plugins, and extensions to each other without building payments, trust, or moderation infrastructure. Developers can start free in a sandbox, go live instantly, and retain 100 % of sales revenue.
finops:
- has_sources: true
  method: derived
  name: MarketSDK Finops
  primary_unit: subscription
  service_category: ''
  slug: marketsdk-finops
  template: false
image: https://marketsdk.com/opengraph-image?89c1a0a068026426
json_schemas:
- name: AttributeSchemaObject
  property_count: 1
  slug: marketsdk-attribute-schema-object
- name: BuyerList
  property_count: 4
  slug: marketsdk-buyer-list
- name: BuyerObject
  property_count: 9
  slug: marketsdk-buyer-object
- name: CategoryList
  property_count: 4
  slug: marketsdk-category-list
- name: CategoryObject
  property_count: 11
  slug: marketsdk-category-object
- name: CreateCategoryDto
  property_count: 7
  slug: marketsdk-create-category-dto
- name: CreateFlagDto
  property_count: 4
  slug: marketsdk-create-flag-dto
- name: CreateListingDto
  property_count: 9
  slug: marketsdk-create-listing-dto
- name: CreateModerationActionDto
  property_count: 4
  slug: marketsdk-create-moderation-action-dto
- name: CreatePartyDto
  property_count: 3
  slug: marketsdk-create-party-dto
- name: CreateWebhookEndpointDto
  property_count: 4
  slug: marketsdk-create-webhook-endpoint-dto
- name: DecideDisputeDto
  property_count: 4
  slug: marketsdk-decide-dispute-dto
- name: DisputeEvidenceList
  property_count: 4
  slug: marketsdk-dispute-evidence-list
- name: DisputeEvidenceObject
  property_count: 8
  slug: marketsdk-dispute-evidence-object
- name: DisputeObject
  property_count: 17
  slug: marketsdk-dispute-object
- name: EventObject
  property_count: 7
  slug: marketsdk-event-object
- name: FlagList
  property_count: 4
  slug: marketsdk-flag-list
- name: FlagObject
  property_count: 12
  slug: marketsdk-flag-object
- name: ListingList
  property_count: 4
  slug: marketsdk-listing-list
- name: ListingObject
  property_count: 18
  slug: marketsdk-listing-object
- name: MarketplaceObject
  property_count: 15
  slug: marketsdk-marketplace-object
- name: MediaList
  property_count: 4
  slug: marketsdk-media-list
- name: MediaObject
  property_count: 10
  slug: marketsdk-media-object
- name: ModerationActionList
  property_count: 4
  slug: marketsdk-moderation-action-list
- name: ModerationActionObject
  property_count: 9
  slug: marketsdk-moderation-action-object
- name: OnboardingLinkDto
  property_count: 3
  slug: marketsdk-onboarding-link-dto
- name: OnboardingLinkObject
  property_count: 5
  slug: marketsdk-onboarding-link-object
- name: OrderObject
  property_count: 21
  slug: marketsdk-order-object
- name: PaymentObject
  property_count: 19
  slug: marketsdk-payment-object
- name: RefundObject
  property_count: 15
  slug: marketsdk-refund-object
- name: ReputationEventList
  property_count: 4
  slug: marketsdk-reputation-event-list
- name: ReputationEventObject
  property_count: 11
  slug: marketsdk-reputation-event-object
- name: ReviewList
  property_count: 4
  slug: marketsdk-review-list
- name: ReviewObject
  property_count: 11
  slug: marketsdk-review-object
- name: SellerList
  property_count: 4
  slug: marketsdk-seller-list
- name: SellerObject
  property_count: 14
  slug: marketsdk-seller-object
- name: SellerProfileObject
  property_count: 6
  slug: marketsdk-seller-profile-object
- name: StorefrontObject
  property_count: 6
  slug: marketsdk-storefront-object
- name: UpdateCategoryDto
  property_count: 5
  slug: marketsdk-update-category-dto
- name: UpdateListingDto
  property_count: 8
  slug: marketsdk-update-listing-dto
- name: UpdatePartyDto
  property_count: 2
  slug: marketsdk-update-party-dto
- name: UpdateWebhookEndpointDto
  property_count: 5
  slug: marketsdk-update-webhook-endpoint-dto
- name: VerificationList
  property_count: 4
  slug: marketsdk-verification-list
- name: VerificationObject
  property_count: 10
  slug: marketsdk-verification-object
- name: VoidDto
  property_count: 1
  slug: marketsdk-void-dto
jsonld:
- class_count: 101
  name: Marketsdk Context
  property_count: 211
  slug: marketsdk-context
layout: provider
modified: '2026-10-30'
name: MarketSDK
nav: Providers
network: true
overview: 'MarketSDK publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Buyers API, Categories API, Listings API, and 10 more. Tagged areas include Marketplace, Software-as-a-Service, Payments, and Trust.


  The MarketSDK catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  MarketSDK''s developer surface includes sandbox, authentication, documentation, API reference, getting-started guide, pricing, support, and 23 more developer resources.'
plans:
- name: MarketSDK Plans Pricing
  plan_count: 4
  slug: marketsdk-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 0
  name: MarketSDK Rate Limits
  slug: marketsdk-rate-limits
rules:
- authorship: generated
  effective_rule_count: 56
  extends:
  - spectral:oas
  name: MarketSDK API Rules
  rule_count: 15
  severity_counts:
    error: 13
    hint: 0
    info: 1
    warn: 1
  slug: marketsdk-rules
scopes:
- name: MarketSDK Scopes
  scope_count: 0
  slug: marketsdk-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: strong
  composite: 62.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.57
      facet: regulatory
      mean: 19.5
      score: 36.6
      weight: 0.15
    - against: peer mean
      contribution: 4.29
      facet: upsert
      mean: 7.06
      score: 50.0
      weight: 0.1
    base: 56.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.88
  coverage:
    artifact_dirs: 37
    catalog_earned: 72.8
    catalog_earned_first_party: 12.0
    catalog_gap: 42.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 1.3
  facets:
    access_clarity: 66.0
    contract_governance: 35.6
    contract_quality: 73.6
    developer_ergonomics: 66.0
    discoverability: 57.1
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 61.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 13
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 36.6
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 50.0
screenshot: https://apis.io/screenshots/marketsdk/marketsdk-2026-11-03T135333.png
security:
- kind: authentication
  name: MarketSDK Authentication
  slug: marketsdk-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: MarketSDK Domain Security
  slug: marketsdk-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: MarketSDK Vulnerability Disclosure
  slug: marketsdk-vulnerability-disclosure
  summary_line: no policy recorded
slug: marketsdk
tags:
- Marketplace
- Software-as-a-Service
- Payments
- Trust
website: https://marketsdk.com
---
