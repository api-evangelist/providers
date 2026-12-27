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
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 61.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 153
  human_in_the_loop: 2
  name: Troop Agentic Access
  operation_count: 286
  slug: trooptravel-agentic-access
  summary_line: 286 operations · 153 acting · 2 human-in-the-loop
api_count: 14
apis:
- baseURL: https://api-ext-sboxmeta.partners.spotnana.com
  baseurl_source: declared
  description: APIs to perform search, checkout and book an air pnr
  name: Troop Air API
  slug: trooptravel-air-api
- baseURL: https://api-ext-sboxmeta.partners.spotnana.com
  baseurl_source: declared
  description: Manage airline credits including company credit pools, credit transfers, and credit redemptions.
  name: Troop Air Credits API
  slug: trooptravel-air-credits-api
- baseURL: https://api-ext-sboxmeta.partners.spotnana.com
  baseurl_source: declared
  description: The API User API from Troop, for api user.
  name: Troop API User API
  slug: trooptravel-api-user-api
- baseURL: https://api-ext-sboxmeta.partners.spotnana.com
  baseurl_source: declared
  description: APIs to manage approvals.
  name: Troop Approval API
  slug: trooptravel-approval-api
- baseURL: https://api-ext-sboxmeta.partners.spotnana.com
  baseurl_source: declared
  description: Authentication APIs for user login, logout, and token management
  name: Troop Authentication API
  slug: trooptravel-authentication-api
- baseURL: https://api-ext-sboxmeta.partners.spotnana.com
  baseurl_source: declared
  description: 'These endpoints provide comprehensive functionality for managing car bookings. They enable users to search for cars, check rates and availability, create and modify bookings, and handle cancellations '
  name: Troop Car API
  slug: trooptravel-car-api
- baseURL: https://api-ext-sboxmeta.partners.spotnana.com
  baseurl_source: declared
  description: The Central Payment Sources API from Troop, for central payment sources.
  name: Troop Central Payment Sources API
  slug: trooptravel-central-payment-sources-api
- baseURL: https://api-ext-sboxmeta.partners.spotnana.com
  baseurl_source: declared
  description: APIs to onboard and manage company.
  name: Troop Companies API
  slug: trooptravel-companies-api
- baseURL: https://api-ext-sboxmeta.partners.spotnana.com
  baseurl_source: declared
  description: The Company Enrollment API from Troop, for company enrollment.
  name: Troop Company Enrollment API
  slug: trooptravel-company-enrollment-api
- baseURL: https://api-ext-sboxmeta.partners.spotnana.com
  baseurl_source: declared
  description: APIs to configure company travel policies.
  name: Troop Company Policies API
  slug: trooptravel-company-policies-api
- baseURL: https://api-ext-sboxmeta.partners.spotnana.com
  baseurl_source: declared
  description: The Company Tier API from Troop, for company tier.
  name: Troop Company Tier API
  slug: trooptravel-company-tier-api
- baseURL: https://api-ext-sboxmeta.partners.spotnana.com
  baseurl_source: declared
  description: APIs to create and manage company cost centers.
  name: Troop Cost Centers API
  slug: trooptravel-cost-centers-api
- baseURL: https://api-ext-sboxmeta.partners.spotnana.com
  baseurl_source: declared
  description: APIs to manage company custom fields.
  name: Troop Custom Field V3 API
  slug: trooptravel-custom-field-v3-api
- baseURL: https://api-ext-sboxmeta.partners.spotnana.com
  baseurl_source: declared
  description: APIs to manage company custom fields.
  name: Troop Custom Fields API
  slug: trooptravel-custom-fields-api
- baseURL: https://api-ext-sboxmeta.partners.spotnana.com
  baseurl_source: declared
  description: APIs to create and manage departments.
  name: Troop Departments API
  slug: trooptravel-departments-api
- baseURL: https://api-ext-sboxmeta.partners.spotnana.com
  baseurl_source: declared
  description: The Documents API from Troop, for documents.
  name: Troop Documents API
  slug: trooptravel-documents-api
- baseURL: https://api-ext-sboxmeta.partners.spotnana.com
  baseurl_source: declared
  description: APIs to create and manage event templates.
  name: Troop Event Templates API
  slug: trooptravel-event-templates-api
- baseURL: https://api-ext-sboxmeta.partners.spotnana.com
  baseurl_source: declared
  description: APIs to create and manage events.
  name: Troop Events API
  slug: trooptravel-events-api
- baseURL: https://api-ext-sboxmeta.partners.spotnana.com
  baseurl_source: declared
  description: APIs to create and manage grades.
  name: Troop Grades API
  slug: trooptravel-grades-api
- baseURL: https://api-ext-sboxmeta.partners.spotnana.com
  baseurl_source: declared
  description: These endpoints provide comprehensive functionality for managing hotel bookings. They enable users to search for hotels, check room rates and availability, create and modify bookings, and handle cance
  name: Troop Hotel API
  slug: trooptravel-hotel-api
- baseURL: https://api-ext-sboxmeta.partners.spotnana.com
  baseurl_source: declared
  description: APIs to manage invoicing.
  name: Troop Invoicing API
  slug: trooptravel-invoicing-api
- baseURL: https://api-ext-sboxmeta.partners.spotnana.com
  baseurl_source: declared
  description: APIs to create and manage company legal entities.
  name: Troop Legal Entities API
  slug: trooptravel-legal-entities-api
- baseURL: https://api-ext-sboxmeta.partners.spotnana.com
  baseurl_source: declared
  description: The Loyalty Programs API from Troop, for loyalty programs.
  name: Troop Loyalty Programs API
  slug: trooptravel-loyalty-programs-api
- baseURL: https://api-ext-sboxmeta.partners.spotnana.com
  baseurl_source: declared
  description: APIs to create and manage company offices.
  name: Troop Offices API
  slug: trooptravel-offices-api
- baseURL: https://api-ext-sboxmeta.partners.spotnana.com
  baseurl_source: declared
  description: APIs to manage partner public keys for token exchange authentication.
  name: Troop Partner Public Keys API
  slug: trooptravel-partner-public-keys-api
- baseURL: https://api-ext-sboxmeta.partners.spotnana.com
  baseurl_source: declared
  description: The Personal Payment Sources API from Troop, for personal payment sources.
  name: Troop Personal Payment Sources API
  slug: trooptravel-personal-payment-sources-api
- baseURL: https://api-ext-sboxmeta.partners.spotnana.com
  baseurl_source: declared
  description: APIs to manage service charge plans.
  name: Troop Service Charge Plan API
  slug: trooptravel-service-charge-plan-api
- baseURL: https://api-ext-sboxmeta.partners.spotnana.com
  baseurl_source: declared
  description: The Stealth Config API from Troop, for stealth config.
  name: Troop Stealth Config API
  slug: trooptravel-stealth-config-api
- baseURL: https://api-ext-sboxmeta.partners.spotnana.com
  baseurl_source: declared
  description: APIs to enable per-tenant encryption (PTE) for a company.
  name: Troop Tenant Encryption API
  slug: trooptravel-tenant-encryption-api
- baseURL: https://api-ext-sboxmeta.partners.spotnana.com
  baseurl_source: declared
  description: The Trip Notes API from Troop, for trip notes.
  name: Troop Trip Notes API
  slug: trooptravel-trip-notes-api
- baseURL: https://api-ext-sboxmeta.partners.spotnana.com
  baseurl_source: declared
  description: APIs to manage PNRs within trips.
  name: Troop Trip PNRs API
  slug: trooptravel-trip-pnrs-api
- baseURL: https://api-ext-sboxmeta.partners.spotnana.com
  baseurl_source: declared
  description: APIs to manage trips.
  name: Troop Trips API
  slug: trooptravel-trips-api
- baseURL: https://api-ext-sboxmeta.partners.spotnana.com
  baseurl_source: declared
  description: APIs to manage use groups.
  name: Troop User Groups API
  slug: trooptravel-user-groups-api
- baseURL: https://api-ext-sboxmeta.partners.spotnana.com
  baseurl_source: declared
  description: APIs to onboard and manage users.
  name: Troop Users API
  slug: trooptravel-users-api
- baseURL: https://api-ext-sboxmeta.partners.spotnana.com
  baseurl_source: declared
  description: The Autocomplete API from Troop, for autocomplete.
  name: Troop Autocomplete API
  slug: trooptravel-autocomplete-api
- baseURL: https://api-ext-sboxmeta.partners.spotnana.com
  baseurl_source: declared
  description: APIs to manage roles.
  name: Troop Roles API
  slug: trooptravel-roles-api
- baseURL: https://api-ext-sboxmeta.partners.spotnana.com
  baseurl_source: declared
  description: The Service Charge API from Troop, for service charge.
  name: Troop Service Charge API
  slug: trooptravel-service-charge-api
artifact_total: 135
common:
- group: agent
  href: https://artifacts.apis.io/trooptravel/agentic-access/trooptravel-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/trooptravel-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/trooptravel/rate-limits/trooptravel-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/trooptravel-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/trooptravel/plans/trooptravel-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/trooptravel-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/trooptravel/rules/trooptravel-rules.yml
  title: ''
  type: Spectral
  url: rules/trooptravel-rules.yml
- group: design
  href: https://artifacts.apis.io/trooptravel/json-ld/trooptravel-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/trooptravel-context.jsonld
- group: design
  href: https://artifacts.apis.io/trooptravel/vocabulary/trooptravel-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/trooptravel-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/trooptravel/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/trooptravel/data-model/trooptravel-data-model.yml
  title: ''
  type: DataModel
  url: data-model/trooptravel-data-model.yml
- group: design
  href: https://artifacts.apis.io/trooptravel/components/trooptravel-components.yml
  title: ''
  type: Components
  url: components/trooptravel-components.yml
- group: operate
  href: https://artifacts.apis.io/trooptravel/changelog/trooptravel-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/trooptravel-changelog.yml
- group: design
  href: https://artifacts.apis.io/trooptravel/conventions/trooptravel-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/trooptravel-conventions.yml
- group: design
  href: https://artifacts.apis.io/trooptravel/conventions/trooptravel-conventions.yml
  title: ''
  type: Conventions
  url: conventions/trooptravel-conventions.yml
- group: start
  href: https://artifacts.apis.io/trooptravel/sandbox/trooptravel-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/trooptravel-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/trooptravel/authentication/trooptravel-authentication.yml
  title: ''
  type: Authentication
  url: authentication/trooptravel-authentication.yml
- group: operate
  href: https://artifacts.apis.io/trooptravel/lifecycle/trooptravel-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/trooptravel-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/trooptravel/lifecycle/trooptravel-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/trooptravel-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/trooptravel/errors/trooptravel-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/trooptravel-problem-types.yml
- group: design
  href: https://artifacts.apis.io/trooptravel/conformance/trooptravel-conformance.yml
  title: ''
  type: Conformance
  url: conformance/trooptravel-conformance.yml
- group: other
  href: https://artifacts.apis.io/trooptravel/overlays/trooptravel-air-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/trooptravel-air-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/trooptravel/llms/trooptravel-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/trooptravel-llms.txt
- group: other
  href: https://artifacts.apis.io/trooptravel/a2a/trooptravel-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/trooptravel-a2a.yml
- group: build
  href: https://artifacts.apis.io/trooptravel/mcp/trooptravel-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/trooptravel-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/trooptravel/mcp/trooptravel-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/trooptravel-mcp.yml
- group: agent
  href: https://artifacts.apis.io/trooptravel/well-known/trooptravel-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/trooptravel-well-known.yml
- group: other
  href: https://artifacts.apis.io/trooptravel/hosts/trooptravel-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/trooptravel-hosts.yml
- group: other
  href: https://artifacts.apis.io/trooptravel/vendors/trooptravel-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/trooptravel-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.spotnana.com/products/travel-buyers/cloud-for-corporations/pricing/
- group: company
  title: ''
  type: Newsroom
  url: https://www.spotnana.com/newsroom/
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.spotnana.com/changelog/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.spotnana.com/integration/iframe/iframe-backend-setup
- group: auth
  href: https://artifacts.apis.io/trooptravel/security/trooptravel-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trooptravel-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.spotnana.com/products/travel-buyers/troop/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.spotnana.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.spotnana.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.spotnana.com/spotnana/api_reference_intro.md
- group: company
  title: ''
  type: Blog
  url: https://www.spotnana.com/blog/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.trooptravel.com/
- group: operate
  title: ''
  type: Support
  url: https://www.spotnana.com/contact/
- group: start
  title: ''
  type: SignUp
  url: https://app.spotnana.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.spotnana.com/legal/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.spotnana.com/privacy-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/trooptravel
created: '2026-12-23'
description: Troop is a meeting planning and travel product within the Spotnana corporate travel platform. It brings small and midsize business meetings into a managed travel program, giving travel managers and finance teams visibility into expected meeting spend before attendees book travel, letting planners compare destinations by estimated cost, travel time, and CO2 emissions, and bringing budgets, approvals, attendee information, and bookings together in one place. Spotnana acquired TROOP and now offers it alongside its managed travel cloud, with trooptravel.com redirecting to the Troop product page on spotnana.com and all developer, legal, and support resources served from the Spotnana platform.
image: https://www.spotnana.com/wp-content/uploads/2022/07/spot-ogp-global-e1658513745220.png
json_schemas:
- name: AirCancelPnrRequest
  property_count: 10
  slug: trooptravel-air-cancel-pnr-request
- name: AirCreatePnrRequest
  property_count: 15
  slug: trooptravel-air-create-pnr-request
- name: AirEditPnrRequest
  property_count: 10
  slug: trooptravel-air-edit-pnr-request
- name: AirRevalidateItineraryRequest
  property_count: 15
  slug: trooptravel-air-revalidate-itinerary-request
- name: AirRevalidateItineraryResponse
  property_count: 18
  slug: trooptravel-air-revalidate-itinerary-response
- name: AirSearchRequest
  property_count: 12
  slug: trooptravel-air-search-request
- name: ArrayOfReference
  property_count: 3
  slug: trooptravel-array-of-reference
- name: AsyncJobDetailResponse
  property_count: 10
  slug: trooptravel-async-job-detail-response
- name: BasicTripInfo
  property_count: 14
  slug: trooptravel-basic-trip-info
- name: BusinessInfo
  property_count: 17
  slug: trooptravel-business-info
- name: CarCreatePnrRequest
  property_count: 16
  slug: trooptravel-car-create-pnr-request
- name: CarModifyBookingRequest
  property_count: 13
  slug: trooptravel-car-modify-booking-request
- name: CarPriceCheckRequest
  property_count: 5
  slug: trooptravel-car-price-check-request
- name: CarPriceCheckResponse
  property_count: 7
  slug: trooptravel-car-price-check-response
- name: CarRateDetailsResponse
  property_count: 10
  slug: trooptravel-car-rate-details-response
- name: CarSearchRequest
  property_count: 11
  slug: trooptravel-car-search-request
- name: CentralPaymentSourceInfo
  property_count: 5
  slug: trooptravel-central-payment-source-info
- name: Company
  property_count: 40
  slug: trooptravel-company
- name: CreateApiUsersRequest
  property_count: 5
  slug: trooptravel-create-api-users-request
- name: CreateApiUsersResponse
  property_count: 4
  slug: trooptravel-create-api-users-response
- name: CreateCentralPaymentSourceRequest
  property_count: 3
  slug: trooptravel-create-central-payment-source-request
- name: CreateCompanyRequest
  property_count: 35
  slug: trooptravel-create-company-request
- name: CreateCustomFieldRequestV3
  property_count: 6
  slug: trooptravel-create-custom-field-request-v3
- name: CreateEventRequest
  property_count: 32
  slug: trooptravel-create-event-request
- name: CreateEventTemplateRequest
  property_count: 22
  slug: trooptravel-create-event-template-request
- name: CreatePaymentSourceResponseV2
  property_count: 3
  slug: trooptravel-create-payment-source-response-v2
- name: Create Policy Request.
  property_count: 22
  slug: trooptravel-create-policy-request
- name: CreateQuestionRequest
  property_count: 8
  slug: trooptravel-create-question-request
- name: CreateRoleRequest
  property_count: 5
  slug: trooptravel-create-role-request
- name: CustomFieldV3
  property_count: 7
  slug: trooptravel-custom-field-v3
- name: EntityId
  property_count: 1
  slug: trooptravel-entity-id
- name: EventUserRsvp
  property_count: 9
  slug: trooptravel-event-user-rsvp
- name: GetApiUsersResponse
  property_count: 2
  slug: trooptravel-get-api-users-response
- name: GetApplicableCustomFieldsResponse
  property_count: 2
  slug: trooptravel-get-applicable-custom-fields-response
- name: GetCustomFieldOptionListRequestV3
  property_count: 3
  slug: trooptravel-get-custom-field-option-list-request-v3
- name: GetDocumentResponse
  property_count: 1
  slug: trooptravel-get-document-response
- name: GetDocumentsResponse
  property_count: 1
  slug: trooptravel-get-documents-response
- name: GetHiddenTemplateStatusResponse
  property_count: 2
  slug: trooptravel-get-hidden-template-status-response
- name: GetMarriottBonvoyMemberDataResponse
  property_count: 8
  slug: trooptravel-get-marriott-bonvoy-member-data-response
- name: HotelCreatePnrRequest
  property_count: 15
  slug: trooptravel-hotel-create-pnr-request
- name: Hotel Details Response
  property_count: 12
  slug: trooptravel-hotel-details-response
- name: HotelModifyBookingRequest
  property_count: 11
  slug: trooptravel-hotel-modify-booking-request
- name: Hotel Price Check Response
  property_count: 6
  slug: trooptravel-hotel-price-check-response
- name: Hotel Search Request
  property_count: 10
  slug: trooptravel-hotel-search-request
- name: Hotel Search Response
  property_count: 5
  slug: trooptravel-hotel-search-response
- name: InvoiceDataRequest
  property_count: 3
  slug: trooptravel-invoice-data-request
- name: LegalEntityCreateRequest
  property_count: 15
  slug: trooptravel-legal-entity-create-request
- name: LegalEntity
  property_count: 18
  slug: trooptravel-legal-entity
- name: LegalEntityUpdateRequest
  property_count: 18
  slug: trooptravel-legal-entity-update-request
- name: ListCentralPaymentSourcesRequest
  property_count: 2
  slug: trooptravel-list-central-payment-sources-request
- name: ListCentralPaymentSourcesResponse
  property_count: 2
  slug: trooptravel-list-central-payment-sources-response
- name: ListEventTemplatesRequest
  property_count: 4
  slug: trooptravel-list-event-templates-request
- name: ListEventsRequest
  property_count: 7
  slug: trooptravel-list-events-request
- name: ListUserGroupRolesRequest
  property_count: 4
  slug: trooptravel-list-user-group-roles-request
- name: ListUserGroupsRequest
  property_count: 4
  slug: trooptravel-list-user-groups-request
- name: ListUserRolesRequest
  property_count: 4
  slug: trooptravel-list-user-roles-request
- name: ListUsersV3Request
  property_count: 7
  slug: trooptravel-list-users-v3-request
- name: OAuthTokenRequest
  property_count: 7
  slug: trooptravel-oauth-token-request
- name: OAuthTokenResponse
  property_count: 5
  slug: trooptravel-oauth-token-response
- name: PnrCancelRequest
  property_count: 3
  slug: trooptravel-pnr-cancel-request
- name: PnrData
  property_count: 55
  slug: trooptravel-pnr-data
- name: Policy details.
  property_count: 27
  slug: trooptravel-policy
- name: Question
  property_count: 10
  slug: trooptravel-question
- name: ReorderCustomFieldsRequest
  property_count: 3
  slug: trooptravel-reorder-custom-fields-request
- name: RoleUserGroup
  property_count: 10
  slug: trooptravel-role-user-group
- name: RoleV3
  property_count: 10
  slug: trooptravel-role-v3
- name: RotateClientSecretResponse
  property_count: 2
  slug: trooptravel-rotate-client-secret-response
- name: SearchTripsRequest
  property_count: 5
  slug: trooptravel-search-trips-request
- name: SupportConfig
  property_count: 10
  slug: trooptravel-support-config
- name: TemplateCustomFieldResponsesRequest
  property_count: 2
  slug: trooptravel-template-custom-field-responses-request
- name: TripDetailsResponse
  property_count: 11
  slug: trooptravel-trip-v3-details-response
- name: UpdateCentralPaymentSourceRequest
  property_count: 2
  slug: trooptravel-update-central-payment-source-request
- name: UpdateCustomFieldOptionGroupRequestV3
  property_count: 2
  slug: trooptravel-update-custom-field-option-group-request-v3
- name: UpdateEventBasicInfoRequest
  property_count: 24
  slug: trooptravel-update-event-basic-info-request
- name: UpdateEventBookingGuidelinesRequest
  property_count: 5
  slug: trooptravel-update-event-booking-guidelines-request
- name: UpdateTemplateBasicInfoRequest
  property_count: 17
  slug: trooptravel-update-template-basic-info-request
- name: UpdateTemplateBookingGuidelinesRequest
  property_count: 4
  slug: trooptravel-update-template-booking-guidelines-request
- name: UploadDocumentRequest
  property_count: 3
  slug: trooptravel-upload-document-request
- name: UploadDocumentResponse
  property_count: 2
  slug: trooptravel-upload-document-response
- name: UserCreateRequest
  property_count: 14
  slug: trooptravel-user-create-request
- name: UserPersonalInfo
  property_count: 15
  slug: trooptravel-user-personal-info
- name: UserProfile
  property_count: 18
  slug: trooptravel-user-profile
jsonld:
- class_count: 120
  name: Trooptravel Context
  property_count: 325
  slug: trooptravel-context
layout: provider
mcp_servers:
- description: Remote MCP server at developer.spotnana.com over streamable HTTP; 2 tools listed.
  name: Docs MCP server
  slug: docs-mcp-server
modified: '2026-12-25'
name: Troop
nav: Providers
network: true
overview: 'Troop publishes 14 API contracts, indexed on the [APIs.io](https://apis.io/) network as 37 APIs, including Air API, Air Credits API, API User API, and 34 more. Tagged areas include Travel, Meetings, Meeting Planning, Corporate Travel, and Travel Management.


  The Troop catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Troop''s developer surface includes changelog, sandbox, authentication, pricing, getting-started guide, documentation, API reference, and 35 more developer resources.'
plans:
- name: Troop Plans Pricing
  plan_count: 2
  slug: trooptravel-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 2
  name: Troop Rate Limits
  slug: trooptravel-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Troop API Rules
  rule_count: 56
  severity_counts:
    error: 40
    hint: 0
    info: 4
    warn: 12
  slug: trooptravel-rules
score:
  band: strong
  composite: 66.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.04
      facet: regulatory
      mean: 15.1
      score: 22.0
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 62.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.49
  coverage:
    artifact_dirs: 30
    catalog_earned: 81.8
    catalog_earned_first_party: 16.0
    catalog_gap: 33.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 35.6
    contract_quality: 74.2
    developer_ergonomics: 64.5
    discoverability: 81.7
    operational_transparency: 59.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 37
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 38.9
security:
- kind: authentication
  name: Troop Authentication
  slug: trooptravel-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Troop Domain Security
  slug: trooptravel-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 8
skills:
- name: book-a-hotel
  slug: trooptravel-book-a-hotel
  url: https://artifacts.apis.io/trooptravel/skills/trooptravel-book-a-hotel.md
- name: book-a-rental-car
  slug: trooptravel-book-a-rental-car
  url: https://artifacts.apis.io/trooptravel/skills/trooptravel-book-a-rental-car.md
- name: cancel-an-air-booking
  slug: trooptravel-cancel-an-air-booking
  url: https://artifacts.apis.io/trooptravel/skills/trooptravel-cancel-an-air-booking.md
- name: exchange-an-air-booking
  slug: trooptravel-exchange-an-air-booking
  url: https://artifacts.apis.io/trooptravel/skills/trooptravel-exchange-an-air-booking.md
- name: generate-oauth2-token
  slug: trooptravel-generate-oauth2-token
  url: https://artifacts.apis.io/trooptravel/skills/trooptravel-generate-oauth2-token.md
- name: launch-a-specialty-desk-event
  slug: trooptravel-launch-a-specialty-desk-event
  url: https://artifacts.apis.io/trooptravel/skills/trooptravel-launch-a-specialty-desk-event.md
- name: make-an-air-booking
  slug: trooptravel-make-an-air-booking
  url: https://artifacts.apis.io/trooptravel/skills/trooptravel-make-an-air-booking.md
- name: provision-a-traveler
  slug: trooptravel-provision-a-traveler
  url: https://artifacts.apis.io/trooptravel/skills/trooptravel-provision-a-traveler.md
slug: trooptravel
tags:
- Travel
- Meetings
- Meeting Planning
- Corporate Travel
- Travel Management
- Business Travel
- MICE
- Spotnana
website: https://www.spotnana.com/products/travel-buyers/troop/
---
