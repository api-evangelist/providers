---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 70
  human_in_the_loop: 0
  name: Neon One Agentic Access
  operation_count: 137
  slug: neonone-agentic-access
  summary_line: 137 operations · 70 acting
api_count: 1
apis:
- baseURL: https://api.neoncrm.com/v2
  baseurl_source: declared
  description: Individual and organization constituent records, contacts, and addresses.
  name: Neon One Accounts API
  phrasing_intents:
  - id: listAccounts
    intent: List accounts
    question: How do I get every account in the CRM?
  - id: createAccount
    intent: Create an individual or company account
    question: How do I add a new company account?
  - id: getAccount
    intent: Retrieve an account
    question: How do I look up one account by ID?
  - id: updateAccount
    intent: Replace an account's details
    question: How do I overwrite an existing account's information?
  - id: searchAccounts
    intent: Search accounts with search and output fields
    question: How do I search accounts by field and choose which fields come back?
  - id: listAccountSearchFields
    intent: List fields I can search accounts by
    question: Which fields can I use to search accounts?
  - id: listAccountOutputFields
    intent: List fields returned by account search
    question: Which fields come back when I search accounts?
  - id: linkAccounts
    intent: Link two accounts together
    question: How do I link two accounts?
  phrasing_ops: 22
  slug: neonone-accounts-api
- baseURL: https://api.neoncrm.com/v2
  baseurl_source: declared
  description: Fundraising campaigns that transactions are attributed to.
  name: Neon One Campaigns API
  phrasing_intents:
  - id: listCampaigns
    intent: List fundraising campaigns
    question: What campaigns are set up for fundraising?
  - id: createCampaign
    intent: Create a fundraising campaign
    question: How do I set up a new campaign for a fundraiser?
  - id: getCampaign
    intent: Get a fundraising campaign
    question: What are the details of one campaign?
  - id: updateCampaign
    intent: Replace a fundraising campaign's settings
    question: How do I overwrite a campaign's settings entirely?
  - id: patchCampaign
    intent: Partially update a campaign
    question: How do I change a campaign's subject line without resending it?
  - id: deleteCampaign
    intent: Delete a fundraising campaign
    question: How do I delete a campaign?
  phrasing_ops: 6
  slug: neonone-campaigns-api
- baseURL: https://api.neoncrm.com/v2
  baseurl_source: declared
  description: Standard custom fields and the Custom Objects framework.
  name: Neon One Custom Fields API
  phrasing_intents:
  - id: listCustomFields
    intent: List standard custom fields
    question: What custom fields are available for events?
  - id: createCustomField
    intent: Create a standard custom field
    question: How do I add a new custom field to a form?
  - id: getCustomField
    intent: Get a standard custom field
    question: What type and options does a custom field have?
  - id: updateCustomField
    intent: Update a standard custom field
    question: How do I change the options on an existing custom field?
  - id: listCustomObjects
    intent: List custom objects
    question: What custom object types have been defined in my account?
  - id: createCustomObject
    intent: Create a custom object
    question: How do I define a new custom object for storing records?
  - id: getCustomObject
    intent: Get a custom object
    question: What type is a given custom object?
  - id: updateCustomObject
    intent: Update a custom object
    question: How do I rename a custom object?
  phrasing_ops: 18
  slug: neonone-custom-fields-api
- baseURL: https://api.neoncrm.com/v2
  baseurl_source: declared
  description: Donations, pledges, pledge payments, recurring donations, and soft credits.
  name: Neon One Donations API
  phrasing_intents:
  - id: createDonation
    intent: Record a one-time donation
    question: How do I record a single donation from a supporter?
  - id: getDonation
    intent: Retrieve a donation
    question: What amount and status does a particular donation have?
  - id: updateDonation
    intent: Replace a donation's amount and account
    question: Can I overwrite a donation's amount and account in full?
  - id: patchDonation
    intent: Partially update an existing donation
    question: Can I correct the amount on a donation that's already recorded?
  - id: deleteDonation
    intent: Delete a donation
    question: Can I delete a donation I recorded by mistake?
  - id: searchDonations
    intent: Search donations
    question: Can I search donations by amount or account?
  - id: createPledge
    intent: Record a pledge
    question: How do I record a pledge a supporter made?
  - id: getPledge
    intent: Retrieve a pledge
    question: What amount and expected date does a pledge have?
  phrasing_ops: 27
  slug: neonone-donations-api
- baseURL: https://api.neoncrm.com/v2
  baseurl_source: declared
  description: Events, tickets, and event registrations.
  name: Neon One Events API
  phrasing_intents:
  - id: createEvent
    intent: Create an event
    question: How do I create a new event with a name and date?
  - id: getEvent
    intent: Retrieve an event
    question: What are the details of a particular event?
  - id: updateEvent
    intent: Update an event
    question: How do I rename an existing event?
  - id: deleteEvent
    intent: Delete an event
    question: How do I delete an event?
  - id: searchEvents
    intent: Search events
    question: How do I find events matching certain fields?
  - id: listEventTickets
    intent: List an event's ticket types
    question: What ticket types are available for an event?
  - id: createEventTicket
    intent: Create a ticket type for an event
    question: How do I add a new ticket type to an event?
  - id: getEventTicket
    intent: Retrieve an event ticket type
    question: What are the details of one ticket type on an event?
  phrasing_ops: 18
  slug: neonone-events-api
- baseURL: https://api.neoncrm.com/v2
  baseurl_source: declared
  description: Grouping of individual accounts into households with relation types.
  name: Neon One Households API
  phrasing_intents:
  - id: createHousehold
    intent: Create a household
    question: How do I create a household from a list of members?
  - id: updateHousehold
    intent: Update a household
    question: How do I rename an existing household?
  - id: deleteHousehold
    intent: Delete a household
    question: How do I delete a household?
  - id: listHouseholds
    intent: List households
    question: Which households exist in the CRM?
  - id: listHouseholdRelationTypes
    intent: List household relation types
    question: What relation types can I use for household members?
  phrasing_ops: 5
  slug: neonone-households-api
- baseURL: https://api.neoncrm.com/v2
  baseurl_source: declared
  description: Membership levels and terms held by an account.
  name: Neon One Memberships API
  phrasing_intents:
  - id: listAccountMemberships
    intent: List an account's memberships
    question: Which memberships does a given account hold?
  - id: listMembershipSubMembers
    intent: List sub-members on a membership
    question: Who are the sub-members on a membership?
  phrasing_ops: 2
  slug: neonone-memberships-api
- baseURL: https://api.neoncrm.com/v2
  baseurl_source: declared
  description: Orders grouping donations, memberships, and store purchases.
  name: Neon One Orders API
  phrasing_intents:
  - id: createOrder
    intent: Group donations, memberships and purchases in one order
    question: How do I bundle several donations into a single order?
  - id: getOrder
    intent: Retrieve an order
    question: What are the details of a specific order?
  - id: deleteOrder
    intent: Delete an order
    question: How do I delete an order?
  - id: calculateOrder
    intent: Calculate the total of a prospective order
    question: What would an order cost before I create it?
  - id: searchOrders
    intent: Search orders
    question: Which orders match a search?
  - id: listShippingMethods
    intent: List shipping methods for an order
    question: What shipping methods are available for an order?
  - id: createOrderPayment
    intent: Add a payment to an order
    question: How do I take a payment on an order?
  phrasing_ops: 7
  slug: neonone-orders-api
- baseURL: https://api.neoncrm.com/v2
  baseurl_source: declared
  description: Reference and lookup data used across other resources.
  name: Neon One Properties API
  phrasing_intents:
  - id: listCreditCardTypes
    intent: List credit card types accepted for payments
    question: Which credit card types can I accept payments with?
  - id: listPaymentTenders
    intent: List payment tender types
    question: What tender types can I record payments as?
  - id: getPaymentProcessorSettings
    intent: Get payment processor settings
    question: What settings are configured for my payment processor?
  - id: listFunds
    intent: List funds for property transactions
    question: What funds are available for property transactions?
  - id: listPurposes
    intent: List purposes for property transactions
    question: What purposes can I set on a property transaction?
  - id: listSolicitationMethods
    intent: List solicitation methods for properties
    question: Which solicitation methods can I use for a property?
  - id: listCountries
    intent: List countries for properties
    question: Which countries can I select for a property?
  - id: listStates
    intent: List states or provinces for properties
    question: Which states or provinces can I select for a property?
  phrasing_ops: 8
  slug: neonone-properties-api
- baseURL: https://api.neoncrm.com/v2
  baseurl_source: declared
  description: Online store products, catalogs, and categories.
  name: Neon One Store API
  phrasing_intents:
  - id: listStoreProducts
    intent: List online store products
    question: What products are available to sell in my online store?
  - id: getStoreProduct
    intent: Get an online store product
    question: How do I look up one product by its ID?
  - id: listStoreCatalogs
    intent: List online store catalogs
    question: Which store catalogs exist?
  - id: listStoreCategories
    intent: List online store categories
    question: What categories are used to group store products?
  phrasing_ops: 4
  slug: neonone-store-api
- baseURL: https://api.neoncrm.com/v2
  baseurl_source: declared
  description: Volunteers, groups, opportunities, roles, shifts, and time sheets.
  name: Neon One Volunteers API
  phrasing_intents:
  - id: listVolunteers
    intent: List volunteer opportunities
    question: Which volunteer opportunities are available to sign up for?
  - id: listVolunteerOpportunities
    intent: List volunteer opportunities
    question: What volunteer opportunities are available?
  - id: createVolunteerOpportunity
    intent: Create a volunteer opportunity
    question: How do I create a new volunteer opportunity?
  - id: getVolunteerOpportunity
    intent: Get a volunteer opportunity
    question: What are the details of a specific volunteer opportunity?
  - id: updateVolunteerOpportunity
    intent: Replace a volunteer opportunity
    question: How do I replace a volunteer opportunity's name and description?
  - id: patchVolunteerOpportunity
    intent: Partially update a volunteer opportunity
    question: Can I change just the name of a volunteer opportunity?
  - id: deleteVolunteerOpportunity
    intent: Delete a volunteer opportunity
    question: How do I delete a volunteer opportunity?
  - id: addVolunteersToOpportunity
    intent: Add volunteers to an opportunity
    question: How do I sign volunteers up for a volunteer opportunity?
  phrasing_ops: 14
  slug: neonone-volunteers-api
- baseURL: https://api.neoncrm.com/v2
  baseurl_source: declared
  description: Outbound webhook subscriptions.
  name: Neon One Webhooks API
  phrasing_intents:
  - id: listWebhooks
    intent: List webhook subscriptions
    question: Which webhooks have I subscribed to?
  - id: createWebhook
    intent: Subscribe a URL to an event
    question: How do I get a webhook sent to my server when a donation is updated?
  - id: getWebhook
    intent: Retrieve a webhook subscription
    question: What URL and event does a particular webhook use?
  - id: updateWebhook
    intent: Replace a webhook's URL and event
    question: How do I point an existing webhook at a new URL?
  - id: patchWebhook
    intent: Partially update a webhook
    question: Can I change just the URL of a webhook without resending the event trigger?
  - id: deleteWebhook
    intent: Delete a webhook subscription
    question: How do I stop a webhook from firing?
  phrasing_ops: 6
  slug: neonone-webhooks-api
artifact_total: 33
collections:
- collection_type: open
  name: Neon CRM API v2 Accounts API
  slug: open-neonone-accounts-api
- collection_type: open
  name: Neon CRM API v2 Accounts Campaigns API
  slug: open-neonone-campaigns-api
- collection_type: open
  name: Neon CRM API v2 Accounts Custom Fields API
  slug: open-neonone-custom-fields-api
- collection_type: open
  name: Neon CRM API v2 Accounts Donations API
  slug: open-neonone-donations-api
- collection_type: open
  name: Neon CRM API v2 Accounts Events API
  slug: open-neonone-events-api
- collection_type: open
  name: Neon CRM API v2 Accounts Households API
  slug: open-neonone-households-api
- collection_type: open
  name: Neon CRM API v2 Accounts Memberships API
  slug: open-neonone-memberships-api
- collection_type: open
  name: Neon CRM API v2 Accounts Orders API
  slug: open-neonone-orders-api
- collection_type: open
  name: Neon CRM API v2 Accounts Properties API
  slug: open-neonone-properties-api
- collection_type: open
  name: Neon CRM API v2 Accounts Store API
  slug: open-neonone-store-api
- collection_type: open
  name: Neon CRM API v2 Accounts Volunteers API
  slug: open-neonone-volunteers-api
- collection_type: open
  name: Neon CRM API v2 Accounts Webhooks API
  slug: open-neonone-webhooks-api
- collection_type: open
  name: Neon CRM API v2
  slug: open-neonone
common:
- group: company
  title: ''
  type: Blog
  url: https://neonone.com/resources/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://neonone.com/feed/
- group: other
  href: https://artifacts.apis.io/neonone/capabilities/neonone-capability-edges.yml
  title: Neon One Business Capability Map
  type: CapabilityMap
  url: capabilities/neonone-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/neonone/agentic-access/neonone-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/neonone-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/neonone/security/neonone-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/neonone-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/neonone/security/neonone-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/neonone-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/neonone/authentication/neonone-authentication.yml
  title: ''
  type: Authentication
  url: authentication/neonone-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/neoncrm
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/neonone
- group: company
  title: ''
  type: Website
  url: https://neonone.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.neoncrm.com/
- group: commercial
  href: https://artifacts.apis.io/neonone/plans/neonone-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/neonone-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/neonone/rate-limits/neonone-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/neonone-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/neonone/finops/neonone-finops.yml
  title: ''
  type: FinOps
  url: finops/neonone-finops.yml
created: '2026-07-03'
description: Neon One is a nonprofit technology company whose flagship product, Neon CRM, is a donor management and fundraising platform used by nonprofits and membership associations to manage constituents, donations, memberships, events, campaigns, and volunteers. Neon CRM API v2 is a RESTful, JSON-based rebuild of the legacy v1 API, authenticated with HTTP Basic Auth (org ID + API key) against a base URL of https://api.neoncrm.com/v2. Neon has scheduled the retirement of API v1 and its legacy webhook structure for July 11, 2026.
finops:
- has_sources: true
  method: generated
  name: Neon One Finops
  primary_unit: ''
  service_category: SaaS - Nonprofit CRM and Fundraising
  slug: neonone-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/neonone.png
layout: provider
modified: '2026-10-06'
name: Neon One
nav: Providers
network: true
overview: 'Neon One publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Accounts API, Campaigns API, Custom Fields API, and 9 more. Tagged areas include Non-Profit, CRM, Fundraising, Donor Management, and Membership Management.


  The Neon One catalog on APIs.io includes 1 Spectral governance ruleset.


  Neon One''s developer surface includes engineering blog, authentication, documentation, and 11 more developer resources.'
plans:
- name: Neon One Plans Pricing
  plan_count: 4
  slug: neonone-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 3
  name: Neon One Rate Limits
  slug: neonone-rate-limits
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Neon One API Rules
  rule_count: 63
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 4
  slug: neonone-rules
score:
  band: thin
  composite: 31.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.74
  coverage:
    artifact_dirs: 18
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 13.6
    contract_quality: 55.0
    developer_ergonomics: 30.2
    discoverability: 73.2
    operational_transparency: 11.9
  previous_composite: 31.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 12
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/neonone/neonone-2026-08-07T184850.png
security:
- kind: authentication
  name: Neon One Authentication
  slug: neonone-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Neon One Domain Security
  slug: neonone-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Neon One Trust Center
  slug: neonone-trust-center
  summary_line: PCI DSS
slug: neonone
tags:
- Non-Profit
- CRM
- Fundraising
- Donor Management
- Membership Management
- Event
website: https://neonone.com/
---
