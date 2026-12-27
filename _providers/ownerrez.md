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
  - scopes
  - security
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
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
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
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 52.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 34
  human_in_the_loop: 0
  name: OwnerRez Agentic Access
  operation_count: 79
  slug: ownerrez-agentic-access
  summary_line: 79 operations · 34 acting
api_count: 2
apis:
- baseURL: https://api.ownerrez.com/v2
  baseurl_source: declared
  description: Security and damage deposits.
  name: OwnerRez Deposits API
  slug: ownerrez-deposits-api
- baseURL: https://api.ownerrez.com/v2
  baseurl_source: declared
  description: Discount rules.
  name: OwnerRez Discounts API
  slug: ownerrez-discounts-api
- baseURL: https://api.ownerrez.com/v2
  baseurl_source: declared
  description: Fees applied to bookings and quotes.
  name: OwnerRez Fees API
  slug: ownerrez-fees-api
- baseURL: https://api.ownerrez.com/v2
  baseurl_source: declared
  description: Custom field values attached to records.
  name: OwnerRez Fields API
  slug: ownerrez-fields-api
- baseURL: https://api.ownerrez.com/v2
  baseurl_source: declared
  description: Guest contact records and their addresses, emails, and phones.
  name: OwnerRez Guests API
  slug: ownerrez-guests-api
- baseURL: https://api.ownerrez.com/v2
  baseurl_source: declared
  description: Inbound guest inquiries and leads.
  name: OwnerRez Inquiries API
  slug: ownerrez-inquiries-api
- baseURL: https://api.ownerrez.com/v2
  baseurl_source: declared
  description: Public listing content and channel listing sites for properties.
  name: OwnerRez Listings API
  slug: ownerrez-listings-api
- baseURL: https://api.ownerrez.com/v2
  baseurl_source: declared
  description: Guest messaging threads and outbound messages.
  name: OwnerRez Messages API
  slug: ownerrez-messages-api
- baseURL: https://api.ownerrez.com/v2
  baseurl_source: declared
  description: Property owners.
  name: OwnerRez Owners API
  slug: ownerrez-owners-api
- baseURL: https://api.ownerrez.com/v2
  baseurl_source: declared
  description: Payments recorded against bookings.
  name: OwnerRez Payments API
  slug: ownerrez-payments-api
- baseURL: https://api.ownerrez.com/v2
  baseurl_source: declared
  description: Rental properties managed in OwnerRez.
  name: OwnerRez Properties API
  slug: ownerrez-properties-api
- baseURL: https://api.ownerrez.com/v2
  baseurl_source: declared
  description: Price quotes generated for a stay.
  name: OwnerRez Quotes API
  slug: ownerrez-quotes-api
- baseURL: https://api.ownerrez.com/v2
  baseurl_source: declared
  description: Refunds issued against payments.
  name: OwnerRez Refunds API
  slug: ownerrez-refunds-api
- baseURL: https://api.ownerrez.com/v2
  baseurl_source: declared
  description: Guest reviews collected for stays and properties.
  name: OwnerRez Reviews API
  slug: ownerrez-reviews-api
- baseURL: https://api.ownerrez.com/v2
  baseurl_source: declared
  description: Ad hoc nightly spot-rate overrides.
  name: OwnerRez SpotRates API
  slug: ownerrez-spotrates-api
- baseURL: https://api.ownerrez.com/v2
  baseurl_source: declared
  description: Surcharge rules applied to bookings and quotes.
  name: OwnerRez Surcharges API
  slug: ownerrez-surcharges-api
- baseURL: https://api.ownerrez.com/v2
  baseurl_source: declared
  description: Definitions of tags.
  name: OwnerRez TagDefinitions API
  slug: ownerrez-tagdefinitions-api
- baseURL: https://api.ownerrez.com/v2
  baseurl_source: declared
  description: Tag values applied to records.
  name: OwnerRez Tags API
  slug: ownerrez-tags-api
- baseURL: https://api.ownerrez.com/v2
  baseurl_source: declared
  description: The authenticated user context.
  name: OwnerRez Users API
  slug: ownerrez-users-api
- baseURL: https://api.ownerrez.com
  baseurl_source: declared
  description: Fetch rental agreements. Read-only. Each property's rules name the agreement its bookings from each source sign.
  name: OwnerRez Agreements API
  slug: ownerrez-agreements-api
- baseURL: https://api.ownerrez.com
  baseurl_source: declared
  description: Fetch per-night rates, rules, and availability for properties.
  name: OwnerRez Calendar API
  slug: ownerrez-calendar-api
- baseURL: https://api.ownerrez.com
  baseurl_source: declared
  description: Fetch and manage contacts, including guests, owners, vendors and linked channel identities.
  name: OwnerRez Contacts API
  slug: ownerrez-contacts-api
- baseURL: https://api.ownerrez.com
  baseurl_source: declared
  description: Fetch listing sites (system and user-defined). Read-only.
  name: OwnerRez Listing Sites API
  slug: ownerrez-listingsites-api
- baseURL: https://api.ownerrez.com
  baseurl_source: declared
  description: Issue, refresh and revoke access tokens for an OAuth app. These endpoints authenticate the app with its client credentials, not a user account.
  name: OwnerRez OAuth API
  slug: ownerrez-oauth-api
- baseURL: https://api.ownerrez.com
  baseurl_source: declared
  description: Fetch conversation threads.
  name: OwnerRez Threads API
  slug: ownerrez-threads-api
- baseURL: https://api.ownerrez.com/v2
  baseurl_source: declared
  description: Reservations against a property, including dates, guest, and charges.
  name: OwnerRez Bookings API
  slug: ownerrez-bookings-api
- baseURL: https://api.ownerrez.com/v2
  baseurl_source: declared
  description: Definitions of custom fields.
  name: OwnerRez Field Definitions API
  slug: ownerrez-field-definitions-api
- baseURL: https://api.ownerrez.com/v2
  baseurl_source: declared
  description: Availability and criteria search across properties.
  name: OwnerRez Property Search API
  slug: ownerrez-property-search-api
- baseURL: https://api.ownerrez.com/v2
  baseurl_source: declared
  description: Outbound webhook subscriptions and their event categories.
  name: OwnerRez Webhook Subscriptions API
  slug: ownerrez-webhook-subscriptions-api
artifact_total: 98
collections:
- collection_type: open
  name: OwnerRez API v2 Bookings API
  slug: open-ownerrez-bookings-api
- collection_type: open
  name: OwnerRez API v2 Bookings Deposits API
  slug: open-ownerrez-deposits-api
- collection_type: open
  name: OwnerRez API v2 Bookings Discounts API
  slug: open-ownerrez-discounts-api
- collection_type: open
  name: OwnerRez API v2 Bookings Fees API
  slug: open-ownerrez-fees-api
- collection_type: open
  name: OwnerRez API v2 Bookings FieldDefinitions API
  slug: open-ownerrez-fielddefinitions-api
- collection_type: open
  name: OwnerRez API v2 Bookings Fields API
  slug: open-ownerrez-fields-api
- collection_type: open
  name: OwnerRez API v2 Bookings Guests API
  slug: open-ownerrez-guests-api
- collection_type: open
  name: OwnerRez API v2 Bookings Inquiries API
  slug: open-ownerrez-inquiries-api
- collection_type: open
  name: OwnerRez API v2 Bookings Listings API
  slug: open-ownerrez-listings-api
- collection_type: open
  name: OwnerRez API v2 Bookings Messages API
  slug: open-ownerrez-messages-api
- collection_type: open
  name: OwnerRez API v2 Bookings Owners API
  slug: open-ownerrez-owners-api
- collection_type: open
  name: OwnerRez API v2 Bookings Payments API
  slug: open-ownerrez-payments-api
- collection_type: open
  name: OwnerRez API v2 Bookings Properties API
  slug: open-ownerrez-properties-api
- collection_type: open
  name: OwnerRez API v2 Bookings PropertySearch API
  slug: open-ownerrez-propertysearch-api
- collection_type: open
  name: OwnerRez API v2 Bookings Quotes API
  slug: open-ownerrez-quotes-api
- collection_type: open
  name: OwnerRez API v2 Bookings Refunds API
  slug: open-ownerrez-refunds-api
- collection_type: open
  name: OwnerRez API v2 Bookings SpotRates API
  slug: open-ownerrez-spotrates-api
- collection_type: open
  name: OwnerRez API v2 Bookings Surcharges API
  slug: open-ownerrez-surcharges-api
- collection_type: open
  name: OwnerRez API v2 Bookings TagDefinitions API
  slug: open-ownerrez-tagdefinitions-api
- collection_type: open
  name: OwnerRez API v2 Bookings Tags API
  slug: open-ownerrez-tags-api
- collection_type: open
  name: OwnerRez API v2 Bookings Users API
  slug: open-ownerrez-users-api
- collection_type: open
  name: OwnerRez API v2 Bookings WebhookSubscriptions API
  slug: open-ownerrez-webhooksubscriptions-api
- collection_type: open
  name: OwnerRez API v2
  slug: open-ownerrez
common:
- group: other
  href: https://artifacts.apis.io/ownerrez/vendors/ownerrez-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ownerrez-vendors.yml
- group: design
  href: https://artifacts.apis.io/ownerrez/rules/ownerrez-rules.yml
  title: ''
  type: Spectral
  url: rules/ownerrez-rules.yml
- group: design
  href: https://artifacts.apis.io/ownerrez/json-ld/ownerrez-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ownerrez-context.jsonld
- group: design
  href: https://artifacts.apis.io/ownerrez/vocabulary/ownerrez-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ownerrez-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/ownerrez/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/ownerrez/data-model/ownerrez-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ownerrez-data-model.yml
- group: design
  href: https://artifacts.apis.io/ownerrez/errors/ownerrez-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ownerrez-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ownerrez/conformance/ownerrez-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ownerrez-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ownerrez/llms/ownerrez-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ownerrez-llms.txt
- group: agent
  href: https://artifacts.apis.io/ownerrez/well-known/ownerrez-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ownerrez-well-known.yml
- group: other
  href: https://artifacts.apis.io/ownerrez/hosts/ownerrez-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ownerrez-hosts.yml
- group: build
  href: https://artifacts.apis.io/ownerrez/integrations/ownerrez-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/ownerrez-integration-edges.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ownerrez.com/forums/general-help/terms-and-conditions
- group: operate
  title: ''
  type: Support
  url: https://www.ownerrez.com/support
- group: operate
  title: ''
  type: StatusPage
  url: https://status.ownerrez.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ownerrez.com/support/articles/privacy-security-privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.ownerrez.com/pricing
- group: start
  title: ''
  type: Login
  url: https://www.ownerrez.com/forums/general-help/sign-in
- group: other
  title: ''
  type: Leadership
  url: https://www.ownerrez.com/team
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.ownerrez.com</code
- group: other
  href: https://artifacts.apis.io/ownerrez/capabilities/ownerrez-capability-edges.yml
  title: OwnerRez Business Capability Map
  type: CapabilityMap
  url: capabilities/ownerrez-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/ownerrez/agentic-access/ownerrez-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ownerrez-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/ownerrez/security/ownerrez-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ownerrez-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/ownerrez/authentication/ownerrez-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ownerrez-authentication.yml
- group: auth
  href: https://artifacts.apis.io/ownerrez/scopes/ownerrez-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/ownerrez-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ownerrez
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ownerrez
- group: company
  title: ''
  type: Website
  url: https://www.ownerrez.com
- group: docs
  title: ''
  type: Documentation
  url: https://api.ownerrez.com/help/v2
- group: commercial
  href: https://artifacts.apis.io/ownerrez/plans/ownerrez-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ownerrez-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/ownerrez/rate-limits/ownerrez-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ownerrez-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ownerrez/finops/ownerrez-finops.yml
  title: ''
  type: FinOps
  url: finops/ownerrez-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.ownerrez.com/blog
created: '2026-07-03'
description: OwnerRez is vacation-rental and short-term-rental property management software for hosts, owners, and property managers, covering channel management, bookings, guest CRM, quoting, payments, messaging, reviews, and a hosted booking website. The OwnerRez API v2 is a REST/JSON API served under https://api.ownerrez.com/v2 that exposes bookings, properties, listings, guests, inquiries, quotes, reviews, guest messaging, payments and financials, custom fields and tags, owners, and outbound webhook subscriptions. Requests are authenticated with an OAuth 2.0 access token (Authorization Code Grant) or with an API key / Personal Access Token via HTTP Basic auth, and server-to-app events are delivered through outbound webhooks.
finops:
- has_sources: true
  method: generated
  name: OwnerRez Finops
  primary_unit: ''
  service_category: Property Management Software
  slug: ownerrez-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ownerrez.png
json_schemas:
- name: BookingEditModelPatch
  property_count: 18
  slug: ownerrez-booking-edit-model-patch
- name: CalendarPropertyModel
  property_count: 3
  slug: ownerrez-calendar-property-model
- name: ContactPatch
  property_count: 20
  slug: ownerrez-contact-patch
- name: Contact
  property_count: 20
  slug: ownerrez-contact
- name: ContactThreadViewModel
  property_count: 19
  slug: ownerrez-contact-thread-view-model
- name: DiscountViewModelPatch
  property_count: 37
  slug: ownerrez-discount-view-model-patch
- name: FieldDefinitionInput
  property_count: 4
  slug: ownerrez-field-definition-input
- name: ListingSiteViewModel
  property_count: 4
  slug: ownerrez-listing-site-view-model
- name: PageableEnumerableOfContact
  property_count: 4
  slug: ownerrez-pageable-enumerable-of-contact
- name: PageableEnumerableOfContactThreadViewModel
  property_count: 4
  slug: ownerrez-pageable-enumerable-of-contact-thread-view-model
- name: PageableEnumerableOfRefundViewModel
  property_count: 4
  slug: ownerrez-pageable-enumerable-of-refund-view-model
- name: PageableEnumerableOfReviewViewModel
  property_count: 4
  slug: ownerrez-pageable-enumerable-of-review-view-model
- name: PageableListOfAgreementViewModel
  property_count: 5
  slug: ownerrez-pageable-list-of-agreement-view-model
- name: PageableListOfCalendarPropertyModel
  property_count: 5
  slug: ownerrez-pageable-list-of-calendar-property-model
- name: PageableListOfListingSiteViewModel
  property_count: 5
  slug: ownerrez-pageable-list-of-listing-site-view-model
- name: PageableListOfPropertySearchViewModel
  property_count: 5
  slug: ownerrez-pageable-list-of-property-search-view-model
- name: PageableListOfPropertyViewModel
  property_count: 5
  slug: ownerrez-pageable-list-of-property-view-model
- name: PageableListOfTeamUserModel
  property_count: 5
  slug: ownerrez-pageable-list-of-team-user-model
- name: PropertyViewModel
  property_count: 41
  slug: ownerrez-property-view-model
- name: QuoteEditModelPatch
  property_count: 20
  slug: ownerrez-quote-edit-model-patch
- name: QuoteInput
  property_count: 5
  slug: ownerrez-quote-input
- name: RefundViewModel
  property_count: 10
  slug: ownerrez-refund-view-model
- name: ReviewViewModel
  property_count: 24
  slug: ownerrez-review-view-model
- name: SpotRateInput
  property_count: 4
  slug: ownerrez-spot-rate-input
- name: SurchargeInput
  property_count: 4
  slug: ownerrez-surcharge-input
- name: SurchargeViewModelPatch
  property_count: 35
  slug: ownerrez-surcharge-view-model-patch
- name: SurchargeViewModel
  property_count: 35
  slug: ownerrez-surcharge-view-model
- name: TagDefinitionInput
  property_count: 3
  slug: ownerrez-tag-definition-input
- name: TagInput
  property_count: 3
  slug: ownerrez-tag-input
- name: TeamUserModel
  property_count: 5
  slug: ownerrez-team-user-model
- name: UserModel
  property_count: 7
  slug: ownerrez-user-model
- name: WebhookSubscriptionInput
  property_count: 2
  slug: ownerrez-webhook-subscription-input
jsonld:
- class_count: 120
  name: Ownerrez Context
  property_count: 257
  slug: ownerrez-context
layout: provider
modified: '2026-07-03'
name: OwnerRez
nav: Providers
network: true
overview: 'OwnerRez publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 29 APIs, including Deposits API, Discounts API, Fees API, and 26 more. Tagged areas include Vacation Rentals, Short-Term Rental, Property Management, Hospitality, and Booking.


  The OwnerRez catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  OwnerRez''s developer surface includes support, pricing, authentication, documentation, engineering blog, and 28 more developer resources.'
plans:
- name: OwnerRez Plans Pricing
  plan_count: 1
  slug: ownerrez-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 1
  name: OwnerRez Rate Limits
  slug: ownerrez-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: OwnerRez API Rules
  rule_count: 58
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 12
  slug: ownerrez-rules
scopes:
- name: OwnerRez Scopes
  scope_count: 2
  slug: ownerrez-scopes
  summary_line: 2 scopes · authorizationCode
score:
  band: developing
  composite: 52.8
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
    base: 51.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.85
  coverage:
    artifact_dirs: 32
    catalog_earned: 72.8
    catalog_earned_first_party: 8.0
    catalog_gap: 42.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 73.6
    developer_ergonomics: 45.9
    discoverability: 75.0
    operational_transparency: 23.8
  previous_composite: 52.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 20.7
      total: 29
    mcp: unknown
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
screenshot: https://apis.io/screenshots/ownerrez/ownerrez-2026-08-07T191158.png
security:
- kind: authentication
  name: OwnerRez Authentication
  slug: ownerrez-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: OwnerRez Domain Security
  slug: ownerrez-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 5
skills:
- name: ownerrez-create-and-retrieve-booking
  slug: ownerrez-create-and-retrieve-booking
  url: https://artifacts.apis.io/ownerrez/skills/ownerrez-create-and-retrieve-booking.md
- name: ownerrez-create-and-retrieve-contact
  slug: ownerrez-create-and-retrieve-contact
  url: https://artifacts.apis.io/ownerrez/skills/ownerrez-create-and-retrieve-contact.md
- name: ownerrez-create-and-retrieve-quote
  slug: ownerrez-create-and-retrieve-quote
  url: https://artifacts.apis.io/ownerrez/skills/ownerrez-create-and-retrieve-quote.md
- name: ownerrez-create-and-retrieve-webhooksubscription
  slug: ownerrez-create-and-retrieve-webhooksubscription
  url: https://artifacts.apis.io/ownerrez/skills/ownerrez-create-and-retrieve-webhooksubscription.md
- name: ownerrez-create-or-update-guest
  slug: ownerrez-create-or-update-guest
  url: https://artifacts.apis.io/ownerrez/skills/ownerrez-create-or-update-guest.md
slug: ownerrez
tags:
- Vacation Rentals
- Short-Term Rental
- Property Management
- Hospitality
- Booking
- Channel Manager
website: https://www.ownerrez.com
---
