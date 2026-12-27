---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-native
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
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 65.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 74
  human_in_the_loop: 0
  name: Apaleo Agentic Access
  operation_count: 124
  slug: apaleo-agentic-access
  summary_line: 124 operations · 74 acting
api_count: 1
apis:
- baseURL: https://api.apaleo.com/booking/v1
  baseurl_source: declared
  description: Bookings, reservations, blocks, groups, and offers.
  name: apaleo Booking API
  slug: apaleo-booking-api
- baseURL: https://api.apaleo.com/booking/v1
  baseurl_source: declared
  description: The Authorization API from apaleo — 6 operation(s) for authorization.
  name: apaleo Authorization API
  slug: apaleo-authorization-api
- baseURL: https://api.apaleo.com/booking/v1
  baseurl_source: declared
  description: The AuthorizationActions API from apaleo — 5 operation(s) for authorizationactions.
  name: apaleo Authorization Actions API
  slug: apaleo-authorizationactions-api
- baseURL: https://api.apaleo.com/booking/v1
  baseurl_source: declared
  description: The Block API from apaleo — 4 operation(s) for block.
  name: apaleo Block API
  slug: apaleo-block-api
- baseURL: https://api.apaleo.com/booking/v1
  baseurl_source: declared
  description: The BlockActions API from apaleo — 8 operation(s) for blockactions.
  name: apaleo Block Actions API
  slug: apaleo-blockactions-api
- baseURL: https://api.apaleo.com/booking/v1
  baseurl_source: declared
  description: The Group API from apaleo — 4 operation(s) for group.
  name: apaleo Group API
  slug: apaleo-group-api
- baseURL: https://api.apaleo.com/booking/v1
  baseurl_source: declared
  description: The GroupActions API from apaleo — 1 operation(s) for groupactions.
  name: apaleo Group Actions API
  slug: apaleo-groupactions-api
- baseURL: https://api.apaleo.com/booking/v1
  baseurl_source: declared
  description: The Offer API from apaleo — 5 operation(s) for offer.
  name: apaleo Offer API
  slug: apaleo-offer-api
- baseURL: https://api.apaleo.com/booking/v1
  baseurl_source: declared
  description: The PaymentAccountActions API from apaleo — 5 operation(s) for paymentaccountactions.
  name: apaleo Payment Account Actions API
  slug: apaleo-paymentaccountactions-api
- baseURL: https://api.apaleo.com/booking/v1
  baseurl_source: declared
  description: The Reservation API from apaleo — 6 operation(s) for reservation.
  name: apaleo Reservation API
  slug: apaleo-reservation-api
- baseURL: https://api.apaleo.com/booking/v1
  baseurl_source: declared
  description: The ReservationActions API from apaleo — 19 operation(s) for reservationactions.
  name: apaleo Reservation Actions API
  slug: apaleo-reservationactions-api
- baseURL: https://api.apaleo.com/booking/v1
  baseurl_source: declared
  description: The Types API from apaleo — 2 operation(s) for types.
  name: apaleo Types API
  slug: apaleo-types-api
- baseURL: https://api.apaleo.com/booking/v1
  baseurl_source: declared
  description: The Payment Account API from Apaleo — 8 operation(s) for payment account.
  name: Apaleo Payment Account API
  slug: apaleo-payment-account-api
artifact_total: 93
asyncapis:
- description: ''
  name: Apaleo Webhooks
  slug: apaleo-webhooks
collections:
- collection_type: open
  name: apaleo Platform Availability API
  slug: open-apaleo-availability-api
- collection_type: open
  name: apaleo Platform Availability Booking API
  slug: open-apaleo-booking-api
- collection_type: open
  name: apaleo Platform Availability Finance API
  slug: open-apaleo-finance-api
- collection_type: open
  name: apaleo Platform Availability Inventory API
  slug: open-apaleo-inventory-api
- collection_type: open
  name: apaleo Platform Availability Rate Plan API
  slug: open-apaleo-rate-plan-api
- collection_type: open
  name: apaleo Platform Availability Settings API
  slug: open-apaleo-settings-api
- collection_type: open
  name: apaleo Platform API
  slug: open-apaleo
common:
- group: agent
  href: https://artifacts.apis.io/apaleo/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/apaleo/asyncapi/apaleo-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/apaleo-webhooks.yml
- group: build
  href: https://artifacts.apis.io/apaleo/packages/apaleo-packages.yml
  title: ''
  type: SDKs
  url: packages/apaleo-packages.yml
- group: build
  href: https://artifacts.apis.io/apaleo/packages/apaleo-packages.yml
  title: ''
  type: Packages
  url: packages/apaleo-packages.yml
- group: design
  href: https://artifacts.apis.io/apaleo/rules/apaleo-rules.yml
  title: ''
  type: Spectral
  url: rules/apaleo-rules.yml
- group: design
  href: https://artifacts.apis.io/apaleo/json-ld/apaleo-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/apaleo-context.jsonld
- group: design
  href: https://artifacts.apis.io/apaleo/vocabulary/apaleo-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/apaleo-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/apaleo/data-model/apaleo-data-model.yml
  title: ''
  type: DataModel
  url: data-model/apaleo-data-model.yml
- group: operate
  href: https://artifacts.apis.io/apaleo/changelog/apaleo-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/apaleo-changelog.yml
- group: design
  href: https://artifacts.apis.io/apaleo/conventions/apaleo-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/apaleo-conventions.yml
- group: design
  href: https://artifacts.apis.io/apaleo/conventions/apaleo-conventions.yml
  title: ''
  type: Conventions
  url: conventions/apaleo-conventions.yml
- group: design
  href: https://artifacts.apis.io/apaleo/lifecycle/apaleo-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/apaleo-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/apaleo/errors/apaleo-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/apaleo-problem-types.yml
- group: design
  href: https://artifacts.apis.io/apaleo/conformance/apaleo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/apaleo-conformance.yml
- group: agent
  href: https://artifacts.apis.io/apaleo/mcp/apaleo-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/apaleo-mcp.yml
- group: agent
  href: https://artifacts.apis.io/apaleo/well-known/apaleo-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/apaleo-well-known.yml
- group: other
  href: https://artifacts.apis.io/apaleo/hosts/apaleo-hosts.yml
  title: ''
  type: Hosts
  url: hosts/apaleo-hosts.yml
- group: build
  href: https://artifacts.apis.io/apaleo/integrations/apaleo-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/apaleo-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/apaleo/vendors/apaleo-vendors.yml
  title: ''
  type: Vendors
  url: vendors/apaleo-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://apaleo.com/terms-conditions
- group: operate
  title: ''
  type: StatusPage
  url: https://status.apaleo.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://apaleo.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.apaleo.com/pricing
- group: start
  title: ''
  type: Login
  url: https://identity.apaleo.com/account/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.apaleo.com/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://apaleo.dev/guides/pay-integration/setup
- group: company
  title: ''
  type: Website
  url: https://apaleo.com
- group: other
  href: https://artifacts.apis.io/apaleo/capabilities/apaleo-capability-edges.yml
  title: apaleo Business Capability Map
  type: CapabilityMap
  url: capabilities/apaleo-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/apaleo/agentic-access/apaleo-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/apaleo-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/apaleo/security/apaleo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apaleo-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/apaleo/authentication/apaleo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/apaleo-authentication.yml
- group: auth
  href: https://artifacts.apis.io/apaleo/scopes/apaleo-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/apaleo-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/apaleo
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/apaleo
- group: company
  title: ''
  type: Website
  url: https://www.apaleo.com
- group: docs
  title: ''
  type: Documentation
  url: https://apaleo.dev
- group: commercial
  href: https://artifacts.apis.io/apaleo/plans/apaleo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/apaleo-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/apaleo/rate-limits/apaleo-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/apaleo-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/apaleo/finops/apaleo-finops.yml
  title: ''
  type: FinOps
  url: finops/apaleo-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://apaleo.com/blog/home
coverage:
  checked: '2026-12-07'
  detail: API reference pages are Swagger UI HTML without a machine‑readable OpenAPI document.
  evidence:
  - status: 200
    url: https://api.apaleo.com/swagger/index.html?urls.primaryName=Booking+V1
  reason: js-rendered-docs
  state: unreadable
created: '2026-06-25'
description: apaleo is an API-first cloud hotel property-management system (PMS) and platform. Every capability - reservations, bookings, blocks, inventory, rate plans, availability, and finance - is exposed through documented REST APIs secured with OAuth 2.0, published as OpenAPI, with webhooks for real-time events, enabling an open marketplace of integrations.
finops:
- has_sources: true
  method: generated
  name: Apaleo Finops
  primary_unit: ''
  service_category: Hospitality and Property Management
  slug: apaleo-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/apaleo.png
json_schemas:
- name: AddChannelReservationsModel
  property_count: 2
  slug: apaleo-add-channel-reservations-model
- name: AddReservationValidationMessagesRequest
  property_count: 1
  slug: apaleo-add-reservation-validation-messages-request
- name: AddReservationsModel
  property_count: 2
  slug: apaleo-add-reservations-model
- name: AllowedValueListModel
  property_count: 2
  slug: apaleo-allowed-value-list-model
- name: AuthorizationListModel
  property_count: 2
  slug: apaleo-authorization-list-model
- name: AuthorizationModel
  property_count: 13
  slug: apaleo-authorization-model
- name: AuthorizationRefreshRequest
  property_count: 1
  slug: apaleo-authorization-refresh-request
- name: AutoAssignedUnitListModel
  property_count: 1
  slug: apaleo-auto-assigned-unit-list-model
- name: BlockCreatedModel
  property_count: 1
  slug: apaleo-block-created-model
- name: BlockListModel
  property_count: 2
  slug: apaleo-block-list-model
- name: BlockModel
  property_count: 20
  slug: apaleo-block-model
- name: BlockOffersModel
  property_count: 1
  slug: apaleo-block-offers-model
- name: BookReservationServiceModel
  property_count: 4
  slug: apaleo-book-reservation-service-model
- name: BookingListModel
  property_count: 2
  slug: apaleo-booking-list-model
- name: BookingModel
  property_count: 12
  slug: apaleo-booking-model
- name: BulkTimeSliceListModel
  property_count: 1
  slug: apaleo-bulk-time-slice-list-model
- name: CommitAuthorizationModel
  property_count: 3
  slug: apaleo-commit-authorization-model
- name: CommitPaymentAccountRequest
  property_count: 4
  slug: apaleo-commit-payment-account-request
- name: CreateAuthorizationRequest
  property_count: 3
  slug: apaleo-create-authorization-request
- name: CreateBlockModel
  property_count: 10
  slug: apaleo-create-block-model
- name: CreateBookingModel
  property_count: 7
  slug: apaleo-create-booking-model
- name: CreateChannelBookingModel
  property_count: 7
  slug: apaleo-create-channel-booking-model
- name: CreateGroupModel
  property_count: 7
  slug: apaleo-create-group-model
- name: CreatePaymentAccountAuthorizationRequest
  property_count: 4
  slug: apaleo-create-payment-account-authorization-request
- name: CreatePaymentLinkAuthorizationRequest
  property_count: 7
  slug: apaleo-create-payment-link-authorization-request
- name: CreatePaymentLinkPaymentAccountRequest
  property_count: 7
  slug: apaleo-create-payment-link-payment-account-request
- name: CreatePciCreditCardTokenPaymentAccountRequest
  property_count: 11
  slug: apaleo-create-pci-credit-card-token-payment-account-request
- name: CreatePciTransactionIdPaymentAccountRequest
  property_count: 7
  slug: apaleo-create-pci-transaction-id-payment-account-request
- name: CreateStoredPaymentMethodAuthorizationPaymentAccountRequest
  property_count: 5
  slug: apaleo-create-stored-payment-method-authorization-payment-account-request
- name: CreateTerminalAuthorizationRequest
  property_count: 3
  slug: apaleo-create-terminal-authorization-request
- name: CutoffOptionalBlockModel
  property_count: 1
  slug: apaleo-cutoff-optional-block-model
- name: DeleteReservationValidationMessagesRequest
  property_count: 1
  slug: apaleo-delete-reservation-validation-messages-request
- name: DesiredStayDetailsChannelModel
  property_count: 8
  slug: apaleo-desired-stay-details-channel-model
- name: DesiredStayDetailsModel
  property_count: 6
  slug: apaleo-desired-stay-details-model
- name: FailAuthorizationRequest
  property_count: 4
  slug: apaleo-fail-authorization-request
- name: FailPaymentAccountRequest
  property_count: 3
  slug: apaleo-fail-payment-account-request
- name: GroupCreatedModel
  property_count: 1
  slug: apaleo-group-created-model
- name: GroupListModel
  property_count: 2
  slug: apaleo-group-list-model
- name: GroupModel
  property_count: 17
  slug: apaleo-group-model
- name: Operation
  property_count: 4
  slug: apaleo-operation
- name: PaymentAccountV2ListModel
  property_count: 2
  slug: apaleo-payment-account-v2-list-model
- name: PaymentAccountV2Model
  property_count: 12
  slug: apaleo-payment-account-v2-model
- name: PickUpReservationsModel
  property_count: 1
  slug: apaleo-pick-up-reservations-model
- name: ReplaceBlockModel
  property_count: 8
  slug: apaleo-replace-block-model
- name: ReservationListModel
  property_count: 2
  slug: apaleo-reservation-list-model
- name: ReservationModel
  property_count: 55
  slug: apaleo-reservation-model
- name: ReservationServiceListModel
  property_count: 2
  slug: apaleo-reservation-service-list-model
- name: ReservationStayOffersModel
  property_count: 2
  slug: apaleo-reservation-stay-offers-model
- name: ReservationsCreatedModel
  property_count: 1
  slug: apaleo-reservations-created-model
- name: ServiceOffersModel
  property_count: 1
  slug: apaleo-service-offers-model
- name: SetBlockToOptionalModel
  property_count: 3
  slug: apaleo-set-block-to-optional-model
- name: SetCommercialStatusModel
  property_count: 2
  slug: apaleo-set-commercial-status-model
- name: SetPaymentAccountDetailsRequest
  property_count: 4
  slug: apaleo-set-payment-account-details-request
- name: SourceListModel
  property_count: 1
  slug: apaleo-source-list-model
- name: StartOptionalBlockModel
  property_count: 1
  slug: apaleo-start-optional-block-model
- name: StayOffersModel
  property_count: 2
  slug: apaleo-stay-offers-model
- name: TimeSliceListModel
  property_count: 2
  slug: apaleo-time-slice-list-model
jsonld:
- class_count: 120
  name: Apaleo Context
  property_count: 234
  slug: apaleo-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.apaleo.com over HTTP.
  name: Apaleo MCP Server
  slug: apaleo
modified: '2026-06-25'
name: Apaleo
nav: Providers
network: true
overview: 'Apaleo publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Booking API, Authorization API, Authorization Actions API, and 10 more. Tagged areas include Hospitality, PMS, Property Management, Hotels, and API-First.


  The Apaleo catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Apaleo''s developer surface includes changelog, pricing, getting-started guide, authentication, documentation, engineering blog, and 34 more developer resources.'
plans:
- name: Apaleo Plans Pricing
  plan_count: 3
  slug: apaleo-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 2
  name: Apaleo Rate Limits
  slug: apaleo-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Apaleo API Rules
  rule_count: 59
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 13
  slug: apaleo-rules
scopes:
- name: Apaleo Scopes
  scope_count: 10
  slug: apaleo-scopes
  summary_line: 10 scopes · clientCredentials/authorizationCode
score:
  band: developing
  composite: 52.5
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
    base: 51.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.53
  coverage:
    artifact_dirs: 35
    catalog_earned: 67.8
    catalog_earned_first_party: 0.0
    catalog_gap: 47.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 68.6
    developer_ergonomics: 50.6
    discoverability: 68.3
    operational_transparency: 45.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 52.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 13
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
screenshot: https://apis.io/screenshots/apaleo/apaleo-2026-07-25T200530.png
security:
- kind: authentication
  name: Apaleo Authentication
  slug: apaleo-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Apaleo Domain Security
  slug: apaleo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: apaleo-authorization-create-and-retrieve
  slug: apaleo-authorization-create-and-retrieve
  url: https://artifacts.apis.io/apaleo/skills/apaleo-authorization-create-and-retrieve.md
- name: apaleo-block-create-and-retrieve
  slug: apaleo-block-create-and-retrieve
  url: https://artifacts.apis.io/apaleo/skills/apaleo-block-create-and-retrieve.md
- name: apaleo-create-and-retrieve-booking
  slug: apaleo-create-and-retrieve-booking
  url: https://artifacts.apis.io/apaleo/skills/apaleo-create-and-retrieve-booking.md
- name: apaleo-create-payment-account
  slug: apaleo-create-payment-account
  url: https://artifacts.apis.io/apaleo/skills/apaleo-create-payment-account.md
- name: apaleo-group-create-and-add-reservations
  slug: apaleo-group-create-and-add-reservations
  url: https://artifacts.apis.io/apaleo/skills/apaleo-group-create-and-add-reservations.md
slug: apaleo
tags:
- Hospitality
- PMS
- Property Management
- Hotels
- API-First
website: https://apaleo.com
---
