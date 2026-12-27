---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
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
    event_surface_described: verified
    idempotency: false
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
  score: 35.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Overflow Agentic Access
  operation_count: 38
  slug: overflow-agentic-access
  summary_line: 38 operations · 8 acting
api_count: 1
apis:
- baseURL: https://server.overflow.co
  baseurl_source: declared
  description: The Campaigns API from Overflow — 2 operation(s) for campaigns.
  name: Overflow Campaigns API
  phrasing_intents:
  - id: OpenApiCampaignsController_getCampaigns
    intent: List a nonprofit's campaigns
    question: Which fundraising campaigns does a nonprofit have?
  - id: OpenApiCampaignsController_getCampaignById
    intent: Get a campaign or subcampaign
    question: What are the details of one campaign?
  phrasing_ops: 2
  slug: overflow-campaigns-api
- baseURL: https://server.overflow.co
  baseurl_source: declared
  description: The Chargebacks API from Overflow — 2 operation(s) for chargebacks.
  name: Overflow Chargebacks API
  phrasing_intents:
  - id: OpenApiChargebacksController_getChargebacks
    intent: List chargebacks
    question: Which of my nonprofit's chargebacks have been lost?
  - id: OpenApiChargebacksController_getChargebackById
    intent: Get a chargeback
    question: How do I see the details of one chargeback?
  phrasing_ops: 2
  slug: overflow-chargebacks-api
- baseURL: https://server.overflow.co
  baseurl_source: declared
  description: The Contributions API from Overflow — 3 operation(s) for contributions.
  name: Overflow Contributions API
  phrasing_intents:
  - id: OpenApiContributionsController_getContributions
    intent: List contributions
    question: How do I see all contributions made to my nonprofit?
  - id: OpenApiContributionsController_chargeCashPaymentMethod
    intent: Charge a donor's payment method
    question: How do I charge a donor's card or bank account for a contribution?
  - id: OpenApiContributionsController_getContributionById
    intent: Get a contribution
    question: How do I look up one contribution by its ID?
  - id: OpenApiContributionsController_initiateRefund
    intent: Refund a contribution
    question: How do I refund a contribution?
  phrasing_ops: 4
  slug: overflow-contributions-api
- baseURL: https://server.overflow.co
  baseurl_source: declared
  description: The Deposits API from Overflow — 3 operation(s) for deposits.
  name: Overflow Deposits API
  phrasing_intents:
  - id: OpenApiDepositsController_getDeposits
    intent: List a nonprofit's deposits
    question: Is a particular settlement from Overflow into my bank account still pending?
  - id: OpenApiDepositsController_getDepositById
    intent: Get one deposit
    question: What line items make up a particular deposit?
  - id: OpenApiDepositsController_getDepositSummary
    intent: Summarize a deposit's totals
    question: How much in contributions, refunds and chargebacks did a deposit contain?
  phrasing_ops: 3
  slug: overflow-deposits-api
- baseURL: https://server.overflow.co
  baseurl_source: declared
  description: The Donors API from Overflow — 2 operation(s) for donors.
  name: Overflow Donors API
  phrasing_intents:
  - id: OpenApiDonorProfilesController_getDonorProfiles
    intent: List donors
    question: Which donors have given to my nonprofit?
  - id: OpenApiDonorProfilesController_createDonorProfile
    intent: Create a donor profile
    question: How do I add a new donor to my donor list?
  - id: OpenApiDonorProfilesController_getDonorProfile
    intent: Get a donor profile
    question: What contact details are on file for a specific donor?
  - id: OpenApiDonorProfilesController_updateDonorProfile
    intent: Update a donor profile
    question: Can I change a donor's phone number?
  phrasing_ops: 4
  slug: overflow-donors-api
- baseURL: https://server.overflow.co
  baseurl_source: declared
  description: The Locations API from Overflow — 2 operation(s) for locations.
  name: Overflow Locations API
  phrasing_intents:
  - id: OpenApiLocationsController_getLocations
    intent: List nonprofit locations
    question: Which nonprofit locations are open?
  - id: OpenApiLocationsController_getLocationById
    intent: Get a nonprofit location
    question: What are the details of one nonprofit location?
  phrasing_ops: 2
  slug: overflow-locations-api
- baseURL: https://server.overflow.co
  baseurl_source: declared
  description: The Payment Methods API from Overflow — 1 operation(s) for payment methods.
  name: Overflow Payment Methods API
  phrasing_intents:
  - id: OpenApiPaymentMethodsController_getPaymentMethods
    intent: List a donor's saved payment methods
    question: Which credit cards or bank accounts has a donor saved?
  phrasing_ops: 1
  slug: overflow-payment-methods-api
- baseURL: https://server.overflow.co
  baseurl_source: declared
  description: The Payments API from Overflow — 1 operation(s) for payments.
  name: Overflow Payments API
  phrasing_intents:
  - id: OpenApiPaymentsController_authorizePayment
    intent: Authorize a donation payment
    question: How do I take a one-time donation from a donor without charging yet?
  phrasing_ops: 1
  slug: overflow-payments-api
- baseURL: https://server.overflow.co
  baseurl_source: declared
  description: The Refunds API from Overflow — 2 operation(s) for refunds.
  name: Overflow Refunds API
  phrasing_intents:
  - id: OpenApiRefundsController_getRefunds
    intent: List refunds for my nonprofit
    question: Which refunds has my nonprofit issued?
  - id: OpenApiRefundsController_getRefundById
    intent: Get one refund
    question: How do I look up a single refund by id?
  phrasing_ops: 2
  slug: overflow-refunds-api
- baseURL: https://server.overflow.co
  baseurl_source: declared
  description: The Status API from Overflow — 1 operation(s) for status.
  name: Overflow Status API
  phrasing_intents:
  - id: OpenApiController_health
    intent: Check server health
    question: Is the server up and responding?
  phrasing_ops: 1
  slug: overflow-status-api
- baseURL: https://server.overflow.co
  baseurl_source: declared
  description: The Subscriptions API from Overflow — 3 operation(s) for subscriptions.
  name: Overflow Subscriptions API
  phrasing_intents:
  - id: OpenApiSubscriptionsController_createSubscription
    intent: Start a recurring donation
    question: How do I set up a monthly donation from a donor?
  - id: OpenApiSubscriptionsController_getSubscriptionsByDonorProfile
    intent: List a donor's subscriptions
    question: Which recurring donations has a particular donor given?
  - id: OpenApiSubscriptionsController_getSubscriptions
    intent: List all subscriptions
    question: What recurring donations has my nonprofit received overall?
  - id: OpenApiSubscriptionsController_getSubscriptionById
    intent: Get one subscription
    question: How do I look up a single recurring donation by its ID?
  - id: OpenApiSubscriptionsController_updateSubscriptionById
    intent: Update a subscription
    question: Can I change the amount or frequency of an existing donation?
  - id: OpenApiSubscriptionsController_cancelSubscription
    intent: Cancel a subscription
    question: How do I stop a donor's recurring donation?
  phrasing_ops: 6
  slug: overflow-subscriptions-api
- baseURL: https://server.overflow.co
  baseurl_source: declared
  description: The Tap API from Overflow — 7 operation(s) for tap.
  name: Overflow Tap API
  phrasing_intents:
  - id: OpenApiTapDestinationsController_getDestinations
    intent: List Tap destinations
    question: Which Tap destinations are set up for my nonprofit?
  - id: OpenApiTapDestinationsController_getDestinationById
    intent: Get a Tap destination
    question: What are the details of one Tap destination?
  - id: OpenApiTapDevicesController_getDevices
    intent: List Tap devices
    question: Which Tap devices are registered for my nonprofit?
  - id: OpenApiTapDevicesController_getDeviceById
    intent: Get a Tap device
    question: What are the details of one Tap device?
  - id: OpenApiTapEventsController_getEvents
    intent: List Tap events
    question: Which Tap interactions have been recorded?
  - id: OpenApiTapGroupsController_getGroups
    intent: List Tap Groups
    question: Which Tap Groups exist for my nonprofit?
  - id: OpenApiTapGroupsController_getGroupById
    intent: Get a Tap group
    question: What are the details of one Tap group?
  phrasing_ops: 7
  slug: overflow-tap-api
- baseURL: https://server.overflow.co
  baseurl_source: declared
  description: The Webhooks API from Overflow — 3 operation(s) for webhooks.
  name: Overflow Webhooks API
  phrasing_intents:
  - id: OpenApiWebhooksController_getWebhooks
    intent: List webhook subscriptions
    question: Which webhook subscriptions has my nonprofit subscribed to?
  - id: OpenApiWebhooksController_getWebhookById
    intent: Get a webhook subscription
    question: What URL and events does a specific webhook subscription send to?
  - id: OpenApiWebhooksController_getWebhookEventLogs
    intent: List a webhook's delivery logs
    question: Did my webhook successfully deliver events?
  phrasing_ops: 3
  slug: overflow-webhooks-api
artifact_total: 37
asyncapis:
- description: ''
  name: Overflow Webhooks
  slug: overflow-webhooks
collections:
- collection_type: open
  name: Overflow Open Campaigns API
  slug: open-overflow-campaigns-api
- collection_type: open
  name: Overflow Open Campaigns Chargebacks API
  slug: open-overflow-chargebacks-api
- collection_type: open
  name: Overflow Open Campaigns Contributions API
  slug: open-overflow-contributions-api
- collection_type: open
  name: Overflow Open Campaigns Deposits API
  slug: open-overflow-deposits-api
- collection_type: open
  name: Overflow Open Campaigns Donors API
  slug: open-overflow-donors-api
- collection_type: open
  name: Overflow Open Campaigns Locations API
  slug: open-overflow-locations-api
- collection_type: open
  name: Overflow Open Campaigns Payment Methods API
  slug: open-overflow-payment-methods-api
- collection_type: open
  name: Overflow Open Campaigns Payments API
  slug: open-overflow-payments-api
- collection_type: open
  name: Overflow Open Campaigns Refunds API
  slug: open-overflow-refunds-api
- collection_type: open
  name: Overflow Open Campaigns Status API
  slug: open-overflow-status-api
- collection_type: open
  name: Overflow Open Campaigns Subscriptions API
  slug: open-overflow-subscriptions-api
- collection_type: open
  name: Overflow Open Campaigns Tap API
  slug: open-overflow-tap-api
- collection_type: open
  name: Overflow Open Campaigns Webhooks API
  slug: open-overflow-webhooks-api
common:
- group: commercial
  href: https://artifacts.apis.io/overflow/plans/overflow-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/overflow-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/overflow/capabilities/overflow-capability-edges.yml
  title: Overflow Business Capability Map
  type: CapabilityMap
  url: capabilities/overflow-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.overflow.co/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.overflow.co
- group: docs
  title: ''
  type: Documentation
  url: https://docs.overflow.co
- group: docs
  title: ''
  type: APIReference
  url: https://docs.overflow.co/api-reference/welcome
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.overflow.co/api-reference/quickstart
- group: auth
  href: https://artifacts.apis.io/overflow/authentication/overflow-authentication.yml
  title: ''
  type: Authentication
  url: authentication/overflow-authentication.yml
- group: operate
  title: ''
  type: RateLimits
  url: https://docs.overflow.co/api-reference/rate-limiting
- group: design
  href: https://artifacts.apis.io/overflow/asyncapi/overflow-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/overflow-webhooks.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.overflow.co
- group: company
  title: ''
  type: Blog
  url: https://www.overflow.co/learn
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/overflow-co
- group: start
  title: ''
  type: SignUp
  url: https://dashboard.overflow.co/login
- group: start
  title: ''
  type: Login
  url: https://dashboard.overflow.co/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.overflow.co/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.overflow.co/privacy
- group: agent
  href: https://artifacts.apis.io/overflow/llms/overflow-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/overflow-llms.txt
- group: agent
  href: https://artifacts.apis.io/overflow/mcp/overflow-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/overflow-mcp.yml
- group: other
  href: https://artifacts.apis.io/overflow/overlays/overflow-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/overflow-openapi-overlay.yaml
- group: design
  href: https://artifacts.apis.io/overflow/conformance/overflow-conformance.yml
  title: ''
  type: Conformance
  url: conformance/overflow-conformance.yml
- group: design
  href: https://artifacts.apis.io/overflow/errors/overflow-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/overflow-problem-types.yml
- group: design
  href: https://artifacts.apis.io/overflow/lifecycle/overflow-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/overflow-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/overflow/security/overflow-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/overflow-domain-security.yml
- group: design
  href: https://artifacts.apis.io/overflow/conventions/overflow-conventions.yml
  title: ''
  type: Conventions
  url: conventions/overflow-conventions.yml
- group: start
  href: https://artifacts.apis.io/overflow/sandbox/overflow-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/overflow-sandbox.yml
- group: design
  href: https://artifacts.apis.io/overflow/data-model/overflow-data-model.yml
  title: ''
  type: DataModel
  url: data-model/overflow-data-model.yml
- group: agent
  href: https://artifacts.apis.io/overflow/agentic-access/overflow-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/overflow-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/overflow/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/overflow/terms/overflow-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/overflow-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/overflow/privacy/overflow-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/overflow-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/overflow/eligibility/overflow-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/overflow-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/overflow/ai-preferences/overflow-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/overflow-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/overflow/data-license/overflow-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/overflow-data-license.yml
created: '2026-07-17'
description: Overflow is a fintech giving platform for churches and nonprofits that lets organizations accept and reconcile donations across many asset types — card and ACH, Apple Pay and Google Pay, stock, cryptocurrency, RoundUps, and Donor Advised Funds (DAFs) — through a single unified platform. Overflow also offers Overflow Tap (NFC tap-to-give hardware) and Generosity University donor education. Its public Overflow Open API (v3) is a REST interface over contributions, donors, subscriptions (recurring gifts), payments, campaigns, deposits, refunds, chargebacks, locations, tap devices/events, and webhooks, authenticated with header API keys and used to sync giving data into CRMs and accounting/reconciliation workflows. Overflow is backed by Uncork Capital.
finops:
- has_sources: true
  method: derived
  name: Overflow Finops
  primary_unit: organization
  service_category: ''
  slug: overflow-finops
  template: false
image: https://cdn.prod.website-files.com/661982b7ce6b433411c6e0c8/661986ff805671631abc51f8_Open%20Graph%20Image.webp
layout: provider
modified: '2026-07-20'
name: Overflow
nav: Providers
network: true
overview: 'Overflow publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Campaigns API, Chargebacks API, Contributions API, and 10 more. Tagged areas include Company, Fintech, Payments, Donations, and Fundraising.


  The Overflow catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Overflow''s developer surface includes documentation, API reference, getting-started guide, authentication, engineering blog, signup flow, sandbox, and 27 more developer resources.'
plans:
- name: Overflow Plans Pricing
  plan_count: 3
  slug: overflow-plans-pricing
- name: Overflow Price Estimates
  plan_count: 0
  slug: overflow-price-estimates
random_paper: 4
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Overflow API Rules
  rule_count: 60
  severity_counts:
    error: 52
    hint: 0
    info: 2
    warn: 6
  slug: overflow-rules
score:
  band: developing
  composite: 52.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.21
      facet: regulatory
      mean: 19.5
      score: 18.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.46
  coverage:
    artifact_dirs: 36
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 18.2
    contract_quality: 62.9
    developer_ergonomics: 59.9
    discoverability: 73.2
    operational_transparency: 26.2
  previous_composite: 52.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 13
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 18.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/overflow/overflow-2026-08-07T191125.png
security:
- kind: authentication
  name: Overflow Authentication
  slug: overflow-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Overflow Domain Security
  slug: overflow-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Reconcile Overflow deposits
  slug: overflow-reconcile-deposits
  url: https://artifacts.apis.io/overflow/skills/overflow-reconcile-deposits.md
- name: Record a donation with Overflow
  slug: overflow-record-contribution
  url: https://artifacts.apis.io/overflow/skills/overflow-record-contribution.md
- name: Set up a recurring gift with Overflow
  slug: overflow-recurring-gift
  url: https://artifacts.apis.io/overflow/skills/overflow-recurring-gift.md
slug: overflow
tags:
- Company
- Fintech
- Payments
- Donations
- Fundraising
- Non-Profit
- Giving
- Recurring Payments
- Webhook
- Cryptocurrency
website: https://www.overflow.co/
---
