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
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: false
    consent_identity: false
    delegated_identity: documented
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
    openapi_examples: false
    operation_distinctiveness: false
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
  score: 29.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 44
  human_in_the_loop: 0
  name: Marsello Agentic Access
  operation_count: 90
  slug: marsello-agentic-access
  summary_line: 90 operations · 44 acting
api_count: 3
apis:
- description: Marsello Loyalty API provides endpoints for account, activities, checkins, customers and other loyalty features as documented in the reference.
  name: Marsello Loyalty API
  slug: marsello-loyalty-api
- baseURL: https://api.marsello.com
  baseurl_source: declared
  description: The Account API from Marsello, for account.
  name: Marsello Account API
  phrasing_intents:
  - id: getV1Account
    intent: Get loyalty account details (v1)
    question: What rewards, tiers and earn rules does my loyalty account have?
  - id: getV2Account
    intent: Get loyalty account details (v2)
    question: What does my loyalty account look like in the v2 API?
  - id: getV2AccountProviders
    intent: List active loyalty account providers
    question: Which loyalty providers are active on my account?
  - id: getV2AccountTokenInfo
    intent: Get Auth0 token info for debugging
    question: How can I debug Auth0 token information for my account?
  phrasing_ops: 4
  slug: marsello-account-api
- baseURL: https://api.marsello.com
  baseurl_source: declared
  description: The Activities API from Marsello, for activities.
  name: Marsello Activities API
  phrasing_intents:
  - id: getV1CustomersByCustomerIdActivities
    intent: List a customer's loyalty activities (v1)
    question: How do I see the loyalty activity history for a customer?
  - id: postV1CustomersByCustomerIdActivities
    intent: Add a manual points adjustment for a customer (v1)
    question: How do I manually add or remove points from a loyalty customer?
  - id: getV1CustomersByCustomerIdActivitiesByActivityType
    intent: Create an earn activity for a customer (v1)
    question: How do I record a customer earning points for a specific activity type?
  - id: getV1ActivitiesByCustomerIdByToken
    intent: Open an activity link for a customer (v1)
    question: How do I open a customer's activity link by token?
  - id: getV2CustomersByCustomerIdActivities
    intent: List a customer's loyalty activities (v2)
    question: How do I see a customer's loyalty activity history with the v2 API?
  - id: postV2CustomersByCustomerIdActivities
    intent: Give or take a customer's points manually
    question: How do I give a customer extra points by hand?
  - id: getV2CustomersByCustomerIdActivitiesByActivityType
    intent: Create an earn activity for a customer
    question: How do I mark a new points earn activity for a customer?
  - id: getV2ActivitiesByCustomerIdByToken
    intent: Open an activity link for a customer (v2)
    question: How do I open a customer's activity link by token with v2?
  phrasing_ops: 8
  slug: marsello-activities-api
- baseURL: https://api.marsello.com
  baseurl_source: declared
  description: The Apps API from Marsello, for apps.
  name: Marsello Apps API
  phrasing_intents:
  - id: getV2AppsWindowsByFileName
    intent: Get Windows desktop app versions
    question: Where can I download the Windows desktop app for my loyalty program?
  phrasing_ops: 1
  slug: marsello-apps-api
- baseURL: https://api.marsello.com
  baseurl_source: declared
  description: The CheckIns API from Marsello, for checkins.
  name: Marsello Check Ins API
  phrasing_intents:
  - id: postV1StoresByStoreIdCheckIns
    intent: Check a customer into a store (v1)
    question: How do I check a customer into a store with the v1 API?
  - id: postV2StoresByStoreIdCheckIns
    intent: Check a customer into a store (v2)
    question: How do I check a customer into a store with the v2 API?
  phrasing_ops: 2
  slug: marsello-checkins-api
- baseURL: https://api.marsello.com
  baseurl_source: declared
  description: The CustomerDisplayActiveCustomer API from Marsello, for customerdisplayactivecustomer.
  name: Marsello Customer Display Active Customer API
  phrasing_intents:
  - id: getV2CustomerDisplayActiveCustomerByCustomerDisplayDeviceId
    intent: Get the customer on a display
    question: Which customer is currently shown on a customer display?
  - id: putV2CustomerDisplayActiveCustomerUpdateByCustomerDisplayDeviceIdCustomerByCustomerId
    intent: Set the customer on a display
    question: How do I change which customer is shown on a display?
  phrasing_ops: 2
  slug: marsello-customerdisplayactivecustomer-api
- baseURL: https://api.marsello.com
  baseurl_source: declared
  description: The CustomerDisplaySettings API from Marsello, for customerdisplaysettings.
  name: Marsello Customer Display Settings API
  phrasing_intents:
  - id: getV2AccountCustomerdisplaysettings
    intent: Get account customer display settings
    question: What customer display settings are configured for my account?
  phrasing_ops: 1
  slug: marsello-customerdisplaysettings-api
- baseURL: https://api.marsello.com
  baseurl_source: declared
  description: The Customers API from Marsello, for customers.
  name: Marsello Customers API
  phrasing_intents:
  - id: getV1CustomersByCustomerId
    intent: Get a customer by id (v1)
    question: How do I look up a customer's profile by their id in the v1 API?
  - id: putV1CustomersByCustomerId
    intent: Update a customer (v1)
    question: How do I change a customer's phone number in the v1 API?
  - id: getV1CustomersEmailByEmail
    intent: Get a customer by email (v1)
    question: How do I find a customer using their email address in the v1 API?
  - id: getV1Customers
    intent: List customers (v1)
    question: How do I list all customers in my account with the v1 API?
  - id: postV1Customers
    intent: Create or update a customer (v1)
    question: How do I add a new customer to my account with the v1 API?
  - id: getV2CustomersByCustomerId
    intent: Get a customer by id (v2)
    question: How do I fetch a customer's profile by id with the v2 API?
  - id: putV2CustomersByCustomerId
    intent: Update a customer's profile
    question: Can I change a customer's phone number or birthday?
  - id: getV2CustomersEmailByEmail
    intent: Look up a customer by email
    question: How do I find a customer's profile from their email?
  phrasing_ops: 10
  slug: marsello-customers-api
- baseURL: https://api.marsello.com
  baseurl_source: declared
  description: The Devices API from Marsello, for devices.
  name: Marsello Devices API
  phrasing_intents:
  - id: postV1StoresByStoreIdDevices
    intent: Report a store device's details (v1)
    question: How do I tell Marsello which device a store is running on?
  - id: postV2StoresByStoreIdDevices
    intent: Report a store device's details (v2)
    question: How do I send a store's device details to the v2 API?
  phrasing_ops: 2
  slug: marsello-devices-api
- baseURL: https://api.marsello.com
  baseurl_source: declared
  description: The OrderDumps API from Marsello, for orderdumps.
  name: Marsello Order Dumps API
  phrasing_intents:
  - id: postV1StoresByStoreIdOrderDumpsByPosType
    intent: Upload a POS transaction dump (v1)
    question: How do I upload a transaction dump from my POS to a store?
  - id: postV2StoresByStoreIdOrderDumpsByPosType
    intent: Upload a POS transaction dump
    question: How do I send my point-of-sale sales dumps for processing?
  phrasing_ops: 2
  slug: marsello-orderdumps-api
- baseURL: https://api.marsello.com
  baseurl_source: declared
  description: The Orders API from Marsello, for orders.
  name: Marsello Orders API
  phrasing_intents:
  - id: postV1StoresByStoreIdOrders
    intent: Create an order (v1)
    question: How do I push a completed order from my store into Marsello?
  - id: deleteV1StoresByStoreIdOrdersBySourceId
    intent: Reverse an order (v1)
    question: How do I reverse an order that was already recorded?
  - id: postV2StoresByStoreIdOrders
    intent: Create a store order
    question: How do I create a new order in a store?
  - id: deleteV2StoresByStoreIdOrdersBySourceId
    intent: Reverse an order (v2)
    question: Can I reverse a v2 store order by its source id?
  phrasing_ops: 4
  slug: marsello-orders-api
- baseURL: https://api.marsello.com
  baseurl_source: declared
  description: The Rewards API from Marsello, for rewards.
  name: Marsello Rewards API
  phrasing_intents:
  - id: putV1StoresByStoreIdCustomersByCustomerIdRewardsByRewardId
    intent: Redeem a reward (v1)
    question: How do I redeem a loyalty reward for a customer in the v1 API?
  - id: deleteV1StoresByStoreIdCustomersByCustomerIdRewardsByRewardId
    intent: Reverse a reward redemption (v1)
    question: Can I undo a reward redemption made with the v1 API?
  - id: putV2StoresByStoreIdCustomersByCustomerIdRewardsByRewardId
    intent: Redeem a reward (v2)
    question: How do I redeem a reward for a customer in the v2 API?
  - id: deleteV2StoresByStoreIdCustomersByCustomerIdRewardsByRewardId
    intent: Reverse a reward redemption
    question: How do I undo a customer's reward redemption?
  - id: postV2StoresByStoreIdCustomersByCustomerIdCouponsByRewardId
    intent: Claim a reward and generate a code
    question: How do I spend points to claim a loyalty reward and get a code?
  phrasing_ops: 5
  slug: marsello-rewards-api
- baseURL: https://api.marsello.com
  baseurl_source: declared
  description: The Stores API from Marsello, for stores.
  name: Marsello Stores API
  phrasing_intents:
  - id: getV1Stores
    intent: List stores a user can access (v1)
    question: Which stores can I see in the v1 API?
  - id: getV1StoresByStoreId
    intent: Get loyalty details for a store (v1)
    question: What rewards and earn rules does a store have?
  - id: getV2Stores
    intent: List stores a user can access (v2)
    question: Which stores can I access with the v2 read:stores scope?
  - id: getV2StoresByStoreId
    intent: Get a store's loyalty details
    question: What rewards and earn rules apply at a store?
  phrasing_ops: 4
  slug: marsello-stores-api
artifact_total: 29
common:
- group: other
  href: https://artifacts.apis.io/marsello/capabilities/marsello-capability-edges.yml
  title: Marsello Business Capability Map
  type: CapabilityMap
  url: capabilities/marsello-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/marsello/plans/marsello-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/marsello-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.marsello.com/
- group: design
  href: https://artifacts.apis.io/marsello/conformance/marsello-conformance.yml
  title: ''
  type: Conformance
  url: conformance/marsello-conformance.yml
- group: other
  href: https://artifacts.apis.io/marsello/hosts/marsello-hosts.yml
  title: ''
  type: Hosts
  url: hosts/marsello-hosts.yml
- group: other
  href: https://artifacts.apis.io/marsello/vendors/marsello-vendors.yml
  title: ''
  type: Vendors
  url: vendors/marsello-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://help.marsello.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.marsello.com/
- group: start
  title: ''
  type: Login
  url: https://dashboard.marsello.com/account/login
- group: auth
  href: https://artifacts.apis.io/marsello/security/marsello-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/marsello-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/marsello/security/marsello-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/marsello-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://marsello.com/
- group: docs
  title: ''
  type: Documentation
  url: https://marsello.readme.io/
- group: docs
  title: ''
  type: APIReference
  url: https://marsello.readme.io/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://marsello.readme.io/reference/getting-started-with-marsello-api
- group: company
  title: ''
  type: Blog
  url: https://resources.marsello.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.marsello.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.marsello.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.marsello.com/privacy
- group: commercial
  href: https://artifacts.apis.io/marsello/terms/marsello-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/marsello-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/marsello/privacy/marsello-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/marsello-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/marsello/eligibility/marsello-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/marsello-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/marsello/ai-preferences/marsello-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/marsello-ai-preferences.yml
coverage:
  checked: '2026-10-28'
  detail: API reference pages are rendered via JavaScript and no machine‑readable spec was found.
  evidence:
  - status: 200
    url: https://marsello.readme.io/reference/getting-started-with-marsello-api
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-27'
description: Marsello provides a loyalty and marketing platform for retail and hospitality brands, offering tools for customer loyalty programs, email and SMS campaigns, marketing automation, analytics, and digital wallet passes. The solution helps merchants attract, retain, and grow loyal customers through integrated loyalty, referral, and personalized marketing features.
json_schemas:
- name: AccountModel
  property_count: 9
  slug: marsello-account-model
- name: CustomerCreateModel
  property_count: 12
  slug: marsello-customer-create-model
- name: CustomerModel
  property_count: 24
  slug: marsello-customer-model
- name: DeviceCreateModel
  property_count: 13
  slug: marsello-device-create-model
- name: OrderCreateModel
  property_count: 6
  slug: marsello-order-create-model
- name: RewardModel
  property_count: 15
  slug: marsello-reward-model
jsonld:
- class_count: 35
  name: Marsello Context
  property_count: 245
  slug: marsello-context
layout: provider
modified: '2026-10-27'
name: Marsello
nav: Providers
network: true
overview: 'Marsello publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Account API, Activities API, Apps API, and 10 more. Tagged areas include Company, Loyalty, Marketing, Retail, and Hospitality.


  The Marsello catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Marsello''s developer surface includes support, documentation, API reference, getting-started guide, engineering blog, pricing, and 17 more developer resources.'
plans:
- name: Marsello Plans Pricing
  plan_count: 3
  slug: marsello-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 0
  name: Marsello Rate Limits
  slug: marsello-rate-limits
rules:
- authorship: generated
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: Marsello API Rules
  rule_count: 12
  severity_counts:
    error: 9
    hint: 0
    info: 1
    warn: 2
  slug: marsello-rules
scopes:
- name: Marsello Scopes
  scope_count: 2
  slug: marsello-scopes
  summary_line: 2 scopes
score:
  band: developing
  composite: 50.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.95
      facet: regulatory
      mean: 15.1
      score: 28.1
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 47.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.87
  coverage:
    artifact_dirs: 38
    catalog_earned: 60.5
    catalog_earned_first_party: 12.0
    catalog_gap: 54.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 87.2
    contract_governance: 31.8
    contract_quality: 56.9
    developer_ergonomics: 20.9
    discoverability: 58.9
    operational_transparency: 14.3
  previous_composite: 50.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 12
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/marsello/marsello-2026-11-03T135341.png
security:
- kind: authentication
  name: Marsello Authentication
  slug: marsello-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Marsello Domain Security
  slug: marsello-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Marsello Trust Center
  slug: marsello-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, HIPAA, GDPR
skill_count: 1
skills:
- name: getting-started
  slug: marsello-getting-started
  url: https://artifacts.apis.io/marsello/skills/marsello-getting-started.md
slug: marsello
tags:
- Company
- Loyalty
- Marketing
- Retail
- Hospitality
website: https://marsello.com/
---
