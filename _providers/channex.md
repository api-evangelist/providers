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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 41.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 77
  human_in_the_loop: 0
  name: Channex Agentic Access
  operation_count: 142
  slug: channex-agentic-access
  summary_line: 142 operations · 77 acting
api_count: 1
apis:
- baseURL: https://secure.channex.io/api/v1
  baseurl_source: declared
  description: Availability, Rates, and Inventory (restrictions).
  name: Channex ARI API
  slug: channex-ari-api
- baseURL: https://secure.channex.io/api/v1
  baseurl_source: declared
  description: Retrieve and manage bookings and booking revisions.
  name: Channex Bookings API
  slug: channex-bookings-api
- baseURL: https://secure.channex.io/api/v1
  baseurl_source: declared
  description: Manage properties (hotels, apartments, vacation rentals).
  name: Channex Properties API
  slug: channex-properties-api
- baseURL: https://secure.channex.io/api/v1
  baseurl_source: declared
  description: Manage pricing plans for room types.
  name: Channex Rate Plans API
  slug: channex-rate-plans-api
- baseURL: https://secure.channex.io/api/v1
  baseurl_source: declared
  description: Manage room types under a property.
  name: Channex Room Types API
  slug: channex-room-types-api
- baseURL: https://secure.channex.io/api/v1
  baseurl_source: declared
  description: Manage event notification callbacks.
  name: Channex Webhooks API
  slug: channex-webhooks-api
- baseURL: https://secure.channex.io/api/v1
  baseurl_source: declared
  description: 'Applications extending Channex (PCI, Messages, payment and PMS integrations): the available catalog and per-property installations.'
  name: Channex Applications API
  slug: channex-applications-api
- baseURL: https://secure.channex.io/api/v1
  baseurl_source: declared
  description: 'User accounts and sessions: sign-up and confirmation, sign-in with multi-factor verification, OAuth session exchange, token refresh, sign-out, and password recovery.'
  name: Channex Authentication API
  slug: channex-authentication-api
- baseURL: https://secure.channex.io/api/v1
  baseurl_source: declared
  description: 'Authorize.net Application actions: tokenize a booking''s card into an Authorize.net customer profile.'
  name: Channex Authorize.net App API
  slug: channex-authorize-net-app-api
- baseURL: https://secure.channex.io/api/v1
  baseurl_source: declared
  description: Creating and updating bookings from your own system rather than receiving them from a channel, including bookings that originated at an OTA. Requires the Booking CRS application installed on the Prope
  name: Channex Booking CRS API
  slug: channex-booking-crs-api
- baseURL: https://secure.channex.io/api/v1
  baseurl_source: declared
  description: 'Chat with guests at the booking level: read and send the messages of a booking, and fetch them from the channel on demand. Requires the Messages & Reviews application installed on the Property.'
  name: Channex Booking Messages API
  slug: channex-booking-messages-api
- baseURL: https://secure.channex.io/api/v1
  baseurl_source: declared
  description: 'Payments of a booking: list them and process charges, pre-authorizations, settlements, voids, and refunds. Requires the Payments application installed on the Property; without it every operation here '
  name: Channex Booking Payments API
  slug: channex-booking-payments-api
- baseURL: https://secure.channex.io/api/v1
  baseurl_source: declared
  description: 'What Booking.com pays out for a booking: the payout details, the price breakdown behind them, and the bank transfer payout. Available for bookings that came through a Booking.com channel.'
  name: Channex Booking Payouts API
  slug: channex-booking-payouts-api
- baseURL: https://secure.channex.io/api/v1
  baseurl_source: declared
  description: 'Reports sent back to the OTA about what happened with a booking: a guest no-show, invalid credit card details, a cancellation caused by them, a change of stay, and guest misconduct. Supported for Book'
  name: Channex Booking Reporting API
  slug: channex-booking-reporting-api
- baseURL: https://secure.channex.io/api/v1
  baseurl_source: declared
  description: Availability overrides (stop-sales, offsets, caps) for specific Room Types and Channels over a date range — closing out a channel for a holiday week, or capping what one Room Type publishes to one Cha
  name: Channex Channel Availability Rules API
  slug: channex-channel-availability-rules-api
- baseURL: https://secure.channex.io/api/v1
  baseurl_source: declared
  description: Read-only dictionary of property- and room-type-level facilities (amenities). Channex maintains both dictionaries; they cannot be added to through the API. Contact Channex to have a missing facility a
  name: Channex Facilities API
  slug: channex-facilities-api
- baseURL: https://secure.channex.io/api/v1
  baseurl_source: declared
  description: Manage Group Users — a user's membership of a Group, which grants them access to every Property in it. A membership carries a role and, optionally, access policy overrides on top of it.
  name: Channex Group Users API
  slug: channex-group-users-api
- baseURL: https://secure.channex.io/api/v1
  baseurl_source: declared
  description: Manage Groups — sets of Properties you manage together, and the users who may reach them. Every Property belongs to at least one Group and may belong to several; a Group that still holds a Property ca
  name: Channex Groups API
  slug: channex-groups-api
- baseURL: https://secure.channex.io/api/v1
  baseurl_source: declared
  description: 'Manage Hotel Policies — general property rules: check-in/out windows, guest limits, internet, parking, pets, and smoking. A policy belongs to one property, and the property points at it through `hotel'
  name: Channex Hotel Policies API
  slug: channex-hotel-policies-api
- baseURL: https://secure.channex.io/api/v1
  baseurl_source: declared
  description: 'Feed of notable account events (new bookings, synchronization errors, guest requests): list and read them, and resolve actionable guest requests.'
  name: Channex Live Feed API
  slug: channex-live-feed-api
- baseURL: https://secure.channex.io/api/v1
  baseurl_source: declared
  description: 'Payment Application actions: connect and manage payment providers, report on transactions, and export them to CSV.'
  name: Channex Payment App API
  slug: channex-payment-app-api
- baseURL: https://secure.channex.io/api/v1
  baseurl_source: declared
  description: Upload and manage Property and RoomType photos.
  name: Channex Photos API
  slug: channex-photos-api
- baseURL: https://secure.channex.io/api/v1
  baseurl_source: declared
  description: Manage Property Users — a user's access to a single Property. An access carries a role and, optionally, access policy overrides on top of it, and ownership can be handed to another user.
  name: Channex Property Users API
  slug: channex-property-users-api
- baseURL: https://secure.channex.io/api/v1
  baseurl_source: declared
  conformant_ops: 2
  description: 'Static reference lists: time zones and supported currencies.'
  name: Channex Reference Data API
  slug: channex-reference-data-api
- baseURL: https://secure.channex.io/api/v1
  baseurl_source: declared
  description: 'Stripe Tokenization Application actions: tokenize a booking''s card into a Stripe token or payment method.'
  name: Channex Stripe Tokenization App API
  slug: channex-stripe-tokenization-app-api
- baseURL: https://secure.channex.io/api/v1
  baseurl_source: declared
  description: Read-only log of asynchronous tasks processed for a Property (channel syncs, scheduled updates), with timing and outcome.
  name: Channex Tasks API
  slug: channex-tasks-api
- baseURL: https://secure.channex.io/api/v1
  baseurl_source: declared
  description: 'Manage Tax Sets — named groups of Taxes applied to Rate Plans, with the order the taxes are calculated in. The first set of a Property becomes its default and is applied to every new Rate Plan of the '
  name: Channex Tax Sets API
  slug: channex-tax-sets-api
- baseURL: https://secure.channex.io/api/v1
  baseurl_source: declared
  description: Manage Taxes — individual charges (VAT, city tax, fees) applicable to a Rate Plan or Property. Taxes reach a Rate Plan grouped in a Tax Set.
  name: Channex Taxes API
  slug: channex-taxes-api
- baseURL: https://secure.channex.io/api/v1
  baseurl_source: declared
  description: 'HMAC keys that sign webhook deliveries, so that a receiving endpoint can tell that a callback came from Channex and that its body was not altered on the way. A key is a shared secret: Channex holds it'
  name: Channex Webhook Signing Keys API
  slug: channex-webhook-signing-keys-api
artifact_total: 148
asyncapis:
- description: ''
  name: Channex Webhooks
  slug: channex-webhooks
collections:
- collection_type: open
  name: Channex ARI API
  slug: open-channex-ari-api
- collection_type: open
  name: Channex ARI Bookings API
  slug: open-channex-bookings-api
- collection_type: open
  name: Channex ARI Channels API
  slug: open-channex-channels-api
- collection_type: open
  name: Channex ARI Properties API
  slug: open-channex-properties-api
- collection_type: open
  name: Channex ARI Rate Plans API
  slug: open-channex-rate-plans-api
- collection_type: open
  name: Channex ARI Room Types API
  slug: open-channex-room-types-api
- collection_type: open
  name: Channex ARI Webhooks API
  slug: open-channex-webhooks-api
- collection_type: open
  name: Channex API
  slug: open-channex
common:
- group: design
  href: https://artifacts.apis.io/channex/rules/channex-rules.yml
  title: ''
  type: Spectral
  url: rules/channex-rules.yml
- group: design
  href: https://artifacts.apis.io/channex/json-ld/channex-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/channex-context.jsonld
- group: design
  href: https://artifacts.apis.io/channex/vocabulary/channex-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/channex-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/channex/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/channex/asyncapi/channex-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/channex-webhooks.yml
- group: design
  href: https://artifacts.apis.io/channex/data-model/channex-data-model.yml
  title: ''
  type: DataModel
  url: data-model/channex-data-model.yml
- group: operate
  href: https://artifacts.apis.io/channex/changelog/channex-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/channex-changelog.yml
- group: design
  href: https://artifacts.apis.io/channex/conventions/channex-conventions.yml
  title: ''
  type: Conventions
  url: conventions/channex-conventions.yml
- group: design
  href: https://artifacts.apis.io/channex/errors/channex-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/channex-problem-types.yml
- group: design
  href: https://artifacts.apis.io/channex/conformance/channex-conformance.yml
  title: ''
  type: Conformance
  url: conformance/channex-conformance.yml
- group: agent
  href: https://artifacts.apis.io/channex/llms/channex-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/channex-llms.txt
- group: auth
  href: https://artifacts.apis.io/channex/well-known/channex-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/channex-help-security.txt
- group: agent
  href: https://artifacts.apis.io/channex/well-known/channex-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/channex-well-known.yml
- group: other
  href: https://artifacts.apis.io/channex/hosts/channex-hosts.yml
  title: ''
  type: Hosts
  url: hosts/channex-hosts.yml
- group: build
  href: https://artifacts.apis.io/channex/integrations/channex-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/channex-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/channex/vendors/channex-vendors.yml
  title: ''
  type: Vendors
  url: vendors/channex-vendors.yml
- group: build
  href: https://artifacts.apis.io/channex/packages/channex-packages.yml
  title: ''
  type: SDKs
  url: packages/channex-packages.yml
- group: build
  href: https://artifacts.apis.io/channex/packages/channex-packages.yml
  title: ''
  type: Packages
  url: packages/channex-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://help.channex.io/en/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://channex.io/privacy
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.channex.io/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.channex.io/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://help.channex.io/en/collections/6458415-setup-and-onboarding
- group: docs
  title: ''
  type: APIReference
  url: https://docs.channex.io/api-v.1-documentation/api-reference
- group: company
  title: ''
  type: Blog
  url: https://channex.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://channex.io/pricing
- group: other
  href: https://artifacts.apis.io/channex/capabilities/channex-capability-edges.yml
  title: Channex Business Capability Map
  type: CapabilityMap
  url: capabilities/channex-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/channex/agentic-access/channex-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/channex-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/channex/security/channex-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/channex-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/channex/authentication/channex-authentication.yml
  title: ''
  type: Authentication
  url: authentication/channex-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ChannexIO
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/channex-io
- group: company
  title: ''
  type: Website
  url: https://channex.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.channex.io/
- group: commercial
  href: https://artifacts.apis.io/channex/plans/channex-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/channex-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/channex/rate-limits/channex-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/channex-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/channex/finops/channex-finops.yml
  title: ''
  type: FinOps
  url: finops/channex-finops.yml
created: '2026-06-25'
description: Channex is a white-label hotel channel manager API that gives Property Management Systems and booking engines a single JSON-based REST integration to distribute availability, rates, and restrictions (ARI) to Booking.com, Airbnb, Expedia, and 50+ other OTAs, and to receive bookings back in real time via webhooks.
finops:
- has_sources: true
  method: generated
  name: Channex Finops
  primary_unit: ''
  service_category: Hospitality and Travel
  slug: channex-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/channex.png
json_schemas:
- name: Applications.ApplicationInstallationCreateRequest
  property_count: 1
  slug: channex-applications-application-installation-create-request
- name: Applications.ApplicationInstallationResource
  property_count: 4
  slug: channex-applications-application-installation-resource
- name: Applications.ApplicationResource
  property_count: 3
  slug: channex-applications-application-resource
- name: Applications.InstalledApplicationResource
  property_count: 3
  slug: channex-applications-installed-application-resource
- name: Authentication.CurrentUserResource
  property_count: 3
  slug: channex-authentication-current-user-resource
- name: AuthorizeNet.AuthorizeNetCustomerDocument
  property_count: 2
  slug: channex-authorize-net-authorize-net-customer-document
- name: AuthorizeNet.AuthorizeNetCustomerRequest
  property_count: 1
  slug: channex-authorize-net-authorize-net-customer-request
- name: BookingPayments.PaymentAmountRequest
  property_count: 3
  slug: channex-booking-payments-payment-amount-request
- name: BookingPayments.PaymentDocument
  property_count: 3
  slug: channex-booking-payments-payment-document
- name: BookingPayments.PaymentIdRequest
  property_count: 2
  slug: channex-booking-payments-payment-id-request
- name: BookingPayments.PaymentListDocument
  property_count: 3
  slug: channex-booking-payments-payment-list-document
- name: BookingPayments.RefundPaymentRequest
  property_count: 3
  slug: channex-booking-payments-refund-payment-request
- name: BookingRevisions.BookingRevisionRelationships
  property_count: 1
  slug: channex-booking-revisions-booking-revision-relationships
- name: BookingRevisions.BookingRevision
  property_count: 31
  slug: channex-booking-revisions-booking-revision
- name: Bookings.BookingComBankTransferPayout
  property_count: 4
  slug: channex-bookings-booking-com-bank-transfer-payout
- name: Bookings.BookingComPayoutDetails
  property_count: 9
  slug: channex-bookings-booking-com-payout-details
- name: Bookings.BookingComPriceBreakdown
  property_count: 7
  slug: channex-bookings-booking-com-price-breakdown
- name: Bookings.BookingCreateRequest
  property_count: 1
  slug: channex-bookings-booking-create-request
- name: Bookings.BookingResource
  property_count: 3
  slug: channex-bookings-booking-resource
- name: Bookings.BookingShortResource
  property_count: 3
  slug: channex-bookings-booking-short-resource
- name: Bookings.BookingUpdateRequest
  property_count: 1
  slug: channex-bookings-booking-update-request
- name: Bookings.GuestMisconductRequest
  property_count: 1
  slug: channex-bookings-guest-misconduct-request
- name: Bookings.MisconductCategories
  property_count: 1
  slug: channex-bookings-misconduct-categories
- name: Bookings.NoShowReportRequest
  property_count: 1
  slug: channex-bookings-no-show-report-request
- name: Bookings.StayChangeRequest
  property_count: 1
  slug: channex-bookings-stay-change-request
- name: ChannelAvailabilityRules.ChannelAvailabilityRuleCreateRequest
  property_count: 1
  slug: channex-channel-availability-rules-channel-availability-rule-create-request
- name: ChannelAvailabilityRules.ChannelAvailabilityRuleOption
  property_count: 3
  slug: channex-channel-availability-rules-channel-availability-rule-option
- name: ChannelAvailabilityRules.ChannelAvailabilityRuleResource
  property_count: 4
  slug: channex-channel-availability-rules-channel-availability-rule-resource
- name: ChannelAvailabilityRules.ChannelAvailabilityRuleUpdateRequest
  property_count: 1
  slug: channex-channel-availability-rules-channel-availability-rule-update-request
- name: Common.JsonApi.OptionAttributes
  property_count: 2
  slug: channex-common-json-api-option-attributes
- name: Common.JsonApi.SuccessMessage
  property_count: 1
  slug: channex-common-json-api-success-message
- name: Common.Pagination.PaginationMeta
  property_count: 5
  slug: channex-common-pagination-pagination-meta
- name: Common.Scalars.id
  property_count: 0
  slug: channex-common-scalars-id
- name: Facilities.FacilityResource
  property_count: 3
  slug: channex-facilities-facility-resource
- name: GroupUsers.GroupUserCreateRequest
  property_count: 1
  slug: channex-group-users-group-user-create-request
- name: GroupUsers.GroupUserResource
  property_count: 4
  slug: channex-group-users-group-user-resource
- name: GroupUsers.GroupUserUpdateRequest
  property_count: 1
  slug: channex-group-users-group-user-update-request
- name: Groups.GroupResource
  property_count: 4
  slug: channex-groups-group-resource
- name: HotelPolicies.HotelPolicyCreateRequest
  property_count: 1
  slug: channex-hotel-policies-hotel-policy-create-request
- name: HotelPolicies.HotelPolicyResource
  property_count: 3
  slug: channex-hotel-policies-hotel-policy-resource
- name: HotelPolicies.HotelPolicyUpdateRequest
  property_count: 1
  slug: channex-hotel-policies-hotel-policy-update-request
- name: LiveFeed.LiveFeedEventResource
  property_count: 3
  slug: channex-live-feed-live-feed-event-resource
- name: LiveFeed.LiveFeedResolutionRequest
  property_count: 1
  slug: channex-live-feed-live-feed-resolution-request
- name: MessageThreads.MessageCreateRequest
  property_count: 1
  slug: channex-message-threads-message-create-request
- name: MessageThreads.MessageResource
  property_count: 4
  slug: channex-message-threads-message-resource
- name: PaymentApp.ConnectLinkDocument
  property_count: 2
  slug: channex-payment-app-connect-link-document
- name: PaymentApp.ConnectRequest
  property_count: 3
  slug: channex-payment-app-connect-request
- name: PaymentApp.DisconnectRequest
  property_count: 1
  slug: channex-payment-app-disconnect-request
- name: PaymentApp.ExportTokenDocument
  property_count: 2
  slug: channex-payment-app-export-token-document
- name: PaymentApp.TransactionListDocument
  property_count: 3
  slug: channex-payment-app-transaction-list-document
- name: PaymentApp.UpdateProviderRequest
  property_count: 2
  slug: channex-payment-app-update-provider-request
- name: Photos.PhotoCreateRequest
  property_count: 1
  slug: channex-photos-photo-create-request
- name: Photos.PhotoResource
  property_count: 3
  slug: channex-photos-photo-resource
- name: Photos.PhotoUpdateRequest
  property_count: 1
  slug: channex-photos-photo-update-request
- name: Photos.UploadResponse
  property_count: 1
  slug: channex-photos-upload-response
- name: Properties.PropertyCreateRequest
  property_count: 1
  slug: channex-properties-property-create-request
- name: Properties.PropertyListResource
  property_count: 4
  slug: channex-properties-property-list-resource
- name: Properties.PropertyOption
  property_count: 3
  slug: channex-properties-property-option
- name: Properties.PropertyResource
  property_count: 4
  slug: channex-properties-property-resource
- name: PropertyUsers.PropertyUserCreateRequest
  property_count: 1
  slug: channex-property-users-property-user-create-request
- name: PropertyUsers.PropertyUserResource
  property_count: 4
  slug: channex-property-users-property-user-resource
- name: PropertyUsers.PropertyUserUpdateRequest
  property_count: 1
  slug: channex-property-users-property-user-update-request
- name: RatePlans.RatePlanCreateRequest
  property_count: 1
  slug: channex-rate-plans-rate-plan-create-request
- name: RatePlans.RatePlanOptionResource
  property_count: 3
  slug: channex-rate-plans-rate-plan-option-resource
- name: RatePlans.RatePlanResource
  property_count: 4
  slug: channex-rate-plans-rate-plan-resource
- name: RatePlans.RatePlanUpdateRequest
  property_count: 1
  slug: channex-rate-plans-rate-plan-update-request
- name: ReferenceData.Currency
  property_count: 2
  slug: channex-reference-data-currency
- name: ReferenceData.Timezone
  property_count: 3
  slug: channex-reference-data-timezone
- name: Restrictions.AvailabilityDocument
  property_count: 1
  slug: channex-restrictions-availability-document
- name: Restrictions.AvailabilityUpdateRequest
  property_count: 1
  slug: channex-restrictions-availability-update-request
- name: Restrictions.RestrictionsDocument
  property_count: 1
  slug: channex-restrictions-restrictions-document
- name: Restrictions.RestrictionsUpdateRequest
  property_count: 1
  slug: channex-restrictions-restrictions-update-request
- name: Restrictions.UpdateAcknowledgement
  property_count: 2
  slug: channex-restrictions-update-acknowledgement
- name: RoomTypes.RoomTypeCreateRequest
  property_count: 1
  slug: channex-room-types-room-type-create-request
- name: RoomTypes.RoomTypeOption
  property_count: 3
  slug: channex-room-types-room-type-option
- name: RoomTypes.RoomTypeResource
  property_count: 4
  slug: channex-room-types-room-type-resource
- name: RoomTypes.RoomTypeUpdateRequest
  property_count: 1
  slug: channex-room-types-room-type-update-request
- name: SigningKeys.SigningKeyCreateRequest
  property_count: 1
  slug: channex-signing-keys-signing-key-create-request
- name: SigningKeys.SigningKeyOption
  property_count: 3
  slug: channex-signing-keys-signing-key-option
- name: SigningKeys.SigningKeyResource
  property_count: 4
  slug: channex-signing-keys-signing-key-resource
- name: SigningKeys.SigningKeyWithSecretResource
  property_count: 4
  slug: channex-signing-keys-signing-key-with-secret-resource
- name: StripeTokenizationApp.StripePaymentMethodDocument
  property_count: 2
  slug: channex-stripe-tokenization-app-stripe-payment-method-document
- name: StripeTokenizationApp.StripeTokenDocument
  property_count: 2
  slug: channex-stripe-tokenization-app-stripe-token-document
- name: StripeTokenizationApp.TokenizeCardRequest
  property_count: 1
  slug: channex-stripe-tokenization-app-tokenize-card-request
- name: Tasks.TaskDetailResource
  property_count: 3
  slug: channex-tasks-task-detail-resource
- name: Tasks.TaskResource
  property_count: 3
  slug: channex-tasks-task-resource
- name: TaxSets.TaxSetOption
  property_count: 3
  slug: channex-tax-sets-tax-set-option
- name: TaxSets.TaxSetResource
  property_count: 4
  slug: channex-tax-sets-tax-set-resource
- name: TaxSets.TaxSetTestRequest
  property_count: 1
  slug: channex-tax-sets-tax-set-test-request
- name: TaxSets.TaxSetTestResultsResource
  property_count: 2
  slug: channex-tax-sets-tax-set-test-results-resource
- name: Taxes.TaxCreateRequest
  property_count: 1
  slug: channex-taxes-tax-create-request
- name: Taxes.TaxResource
  property_count: 4
  slug: channex-taxes-tax-resource
- name: Taxes.TaxUpdateRequest
  property_count: 1
  slug: channex-taxes-tax-update-request
- name: Webhooks.WebhookEvents
  property_count: 1
  slug: channex-webhooks-webhook-events
- name: Webhooks.WebhookResource
  property_count: 4
  slug: channex-webhooks-webhook-resource
- name: Webhooks.WebhookTestResult
  property_count: 7
  slug: channex-webhooks-webhook-test-result
- name: Webhooks.WebhookUpdateRequest
  property_count: 1
  slug: channex-webhooks-webhook-update-request
jsonld:
- class_count: 120
  name: Channex Context
  property_count: 171
  slug: channex-context
layout: provider
modified: '2026-10-06'
name: Channex
nav: Providers
network: true
overview: 'Channex publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 29 APIs, including ARI API, Bookings API, Properties API, and 26 more. Tagged areas include Hospitality, Channel Manager, Hotel Distribution, OTA, and Booking.


  The Channex catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Channex''s developer surface includes changelog, support, getting-started guide, API reference, engineering blog, pricing, authentication, and 30 more developer resources.'
plans:
- name: Channex Plans Pricing
  plan_count: 15
  slug: channex-plans-pricing
- name: Channex Price Estimates
  plan_count: 0
  slug: channex-price-estimates
random_paper: 21
rate_limits:
- limit_count: 3
  name: Channex Rate Limits
  slug: channex-rate-limits
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Channex API Rules
  rule_count: 63
  severity_counts:
    error: 49
    hint: 0
    info: 2
    warn: 12
  slug: channex-rules
score:
  band: strong
  composite: 62.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.83
      facet: regulatory
      mean: 15.1
      score: 20.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 62.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.44
  coverage:
    artifact_dirs: 33
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 85.1
    developer_ergonomics: 65.7
    discoverability: 83.9
    operational_transparency: 64.3
  previous_composite: 62.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 29
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/channex/channex-2026-07-25T205054.png
security:
- kind: authentication
  name: Channex Authentication
  slug: channex-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Channex Domain Security
  slug: channex-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: channex-booking-messages-workflow
  slug: channex-booking-messages-workflow
  url: https://artifacts.apis.io/channex/skills/channex-booking-messages-workflow.md
- name: channex-booking-reporting-workflow
  slug: channex-booking-reporting-workflow
  url: https://artifacts.apis.io/channex/skills/channex-booking-reporting-workflow.md
- name: channex-list-and-retrieve-bookings
  slug: channex-list-and-retrieve-bookings
  url: https://artifacts.apis.io/channex/skills/channex-list-and-retrieve-bookings.md
- name: channex-process-booking-payment
  slug: channex-process-booking-payment
  url: https://artifacts.apis.io/channex/skills/channex-process-booking-payment.md
slug: channex
tags:
- Hospitality
- Channel Manager
- Hotel Distribution
- OTA
- Booking
website: https://channex.io/
---
