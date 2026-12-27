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
  - rate-limits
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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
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
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 35
  human_in_the_loop: 3
  name: Starlink Agentic Access
  operation_count: 63
  slug: starlink-agentic-access
  summary_line: 63 operations · 35 acting · 3 human-in-the-loop
api_count: 1
apis:
- baseURL: https://starlink.com/api/public/v2
  baseurl_source: declared
  description: A low-latency JSON over HTTP streaming API for device telemetry, consumed by repeated small-batch POST requests with batchSize and maxLingerMs parameters. POST /public/v2/telemetry/stream returns comp
  name: Starlink Telemetry Stream API
  slug: starlink-telemetry-stream-api
- description: SpaceX's officially supported local gRPC API on Starlink hardware, defined in protobuf and published verbatim on GitHub as device.proto. The SpaceX.API.Device service exposes a single Handle RPC carry
  name: Starlink Local Device API
  slug: starlink-local-device-api
- description: 'An optional HTTPS server hosted on the Starlink WiFi router itself, enabled through a router config in the Starlink dashboard with an enterprise-managed TLS certificate, key, and CORS allowed-origins '
  name: Starlink Router Local HTTPS API
  slug: starlink-router-local-https-api
- description: 'The API behind space-safety.starlink.com, SpaceX''s free conjunction screening and maneuver coordination platform for satellite operators. Version 0.1 of the reference documents five resource groups - '
  name: Starlink Space Traffic Coordination API
  slug: starlink-space-traffic-coordination-api
- baseURL: https://starlink.com/api/public/v2
  baseurl_source: declared
  description: The Account API from Starlink — 3 operation(s) for account.
  name: Starlink Account API
  phrasing_intents:
  - id: getPublicV2Account
    intent: Get my account and service lines
    question: Which service lines are on my account?
  - id: postPublicV2DataUsageQuery
    intent: Get data usage for service lines
    question: How much data has each service line used?
  - id: getPublicV2Products
    intent: List products available to service lines
    question: What products can I assign to my service lines?
  phrasing_ops: 3
  slug: starlink-account-api
- baseURL: https://starlink.com/api/public/v2
  baseurl_source: declared
  description: The Addresses API from Starlink — 2 operation(s) for addresses.
  name: Starlink Addresses API
  phrasing_intents:
  - id: getPublicV2Addresses
    intent: List addresses on the account
    question: Which addresses are on my Starlink account?
  - id: postPublicV2Addresses
    intent: Add an address to the account
    question: How do I add a new address to my account?
  - id: getPublicV2AddressesByAddressReferenceId
    intent: Get one address
    question: What are the details of a specific address?
  - id: putPublicV2AddressesByAddressReferenceId
    intent: Update an address
    question: How do I correct the coordinates of an address?
  phrasing_ops: 4
  slug: starlink-addresses-api
- baseURL: https://starlink.com/api/public/v2
  baseurl_source: declared
  description: The Billing API from Starlink — 3 operation(s) for billing.
  name: Starlink Billing API
  phrasing_intents:
  - id: getPublicV2BillingInvoices
    intent: List billing invoices
    question: What invoices have I been billed for?
  - id: getPublicV2BillingInvoicesByInvoiceId
    intent: Get a billing invoice
    question: What are the line items on a specific invoice?
  - id: getPublicV2BillingBalance
    intent: Check my account balance
    question: How much do I owe on my account?
  phrasing_ops: 3
  slug: starlink-billing-api
- baseURL: https://starlink.com/api/public/v2
  baseurl_source: declared
  description: The Contacts API from Starlink — 2 operation(s) for contacts.
  name: Starlink Contacts API
  phrasing_intents:
  - id: getPublicV2Contacts
    intent: List contacts on my account
    question: Who are the contacts on my Starlink account?
  - id: postPublicV2Contacts
    intent: Add a contact to my account
    question: How do I add a new contact to my account?
  - id: deletePublicV2ContactsBySubjectId
    intent: Delete a contact from my account
    question: How do I remove a contact from my account?
  - id: putPublicV2ContactsBySubjectId
    intent: Update a contact on my account
    question: How do I change a contact's phone number?
  phrasing_ops: 4
  slug: starlink-contacts-api
- baseURL: https://starlink.com/api/public/v2
  baseurl_source: declared
  description: The Data Pools API from Starlink — 3 operation(s) for data pools.
  name: Starlink Data Pools API
  phrasing_intents:
  - id: getPublicV2DataPools
    intent: List multi-service data pools
    question: Which Starlink data pools have multi-service lines enabled?
  - id: getPublicV2DataPoolsUsage
    intent: Get data pool usage with monthly breakdown
    question: How much data has each of my data pools used this month?
  - id: postPublicV2DataPoolsByDataPoolIdSetAutomaticTopUp
    intent: Turn automatic top-up on or off
    question: How do I stop a data pool from auto-recharging?
  phrasing_ops: 3
  slug: starlink-data-pools-api
- baseURL: https://starlink.com/api/public/v2
  baseurl_source: declared
  description: The Flights API from Starlink — 1 operation(s) for flights.
  name: Starlink Flights API
  phrasing_intents:
  - id: postPublicV2FlightsStatus
    intent: Report a flight event
    question: How do I report a gate departure or arrival for a Starlink-equipped plane?
  phrasing_ops: 1
  slug: starlink-flights-api
- baseURL: https://starlink.com/api/public/v2
  baseurl_source: declared
  description: The Managed Accounts API from Starlink — 2 operation(s) for managed accounts.
  name: Starlink Managed Accounts API
  phrasing_intents:
  - id: getPublicV2ManagedAccountsTree
    intent: Get the managed account hierarchy
    question: How do I see every managed account under my account?
  - id: getPublicV2ManagedAccounts
    intent: Query managed accounts
    question: Which managed accounts sit under my account?
  phrasing_ops: 2
  slug: starlink-managed-accounts-api
- baseURL: https://starlink.com/api/public/v2
  baseurl_source: declared
  description: The Managed API from Starlink — 1 operation(s) for managed.
  name: Starlink Managed API
  phrasing_intents:
  - id: postPublicV2ManagedCustomers
    intent: Create a managed customer account
    question: How do I onboard a new managed customer account?
  phrasing_ops: 1
  slug: starlink-managed-api
- baseURL: https://starlink.com/api/public/v2
  baseurl_source: declared
  description: The Mobile API from Starlink — 3 operation(s) for mobile.
  name: Starlink Mobile API
  phrasing_intents:
  - id: getPublicV2MobileRadioAccessNetworkByTimestamp
    intent: Get Starlink Mobile radio access network data
    question: How strong is the radio access network signal for my Starlink Mobile device at a given hour?
  - id: getPublicV2MobileTimeseriesByTimestamp
    intent: Get Starlink Mobile usage and beam reliability
    question: How much Starlink Mobile data did I use in a given hour?
  - id: getPublicV2MobileMapByTimestamp
    intent: Get Starlink Mobile map data
    question: Where was my Starlink Mobile terminal located at a given hour?
  phrasing_ops: 3
  slug: starlink-mobile-api
- baseURL: https://starlink.com/api/public/v2
  baseurl_source: declared
  description: The Routers API from Starlink — 10 operation(s) for routers.
  name: Starlink Routers API
  phrasing_intents:
  - id: getPublicV2RoutersByRouterId
    intent: Get a Starlink router
    question: How do I look up one Starlink router by its ID?
  - id: getPublicV2RoutersConfigs
    intent: List all router configs
    question: Which router configurations exist on my account?
  - id: postPublicV2RoutersConfigs
    intent: Create a router config
    question: How do I create a new router configuration?
  - id: getPublicV2RoutersConfigsByConfigId
    intent: Get a router config
    question: How do I fetch one router config by its ID?
  - id: putPublicV2RoutersConfigsByConfigId
    intent: Update a router config
    question: How do I change the settings of an existing router config?
  - id: putPublicV2RoutersConfigsAssign
    intent: Assign a config to routers
    question: How do I push a router config to several routers at once?
  - id: getPublicV2RoutersConfigsDefault
    intent: Get the default router config
    question: Which config is assigned to new routers on my account?
  - id: putPublicV2RoutersConfigsDefault
    intent: Set the default router config
    question: How do I make a new router config the default for my account?
  phrasing_ops: 17
  slug: starlink-routers-api
- baseURL: https://starlink.com/api/public/v2
  baseurl_source: declared
  description: The Service Lines API from Starlink — 13 operation(s) for service lines.
  name: Starlink Service Lines API
  phrasing_intents:
  - id: getPublicV2ServiceLinesByServiceLineNumber
    intent: Get a service line
    question: What are the details of one Starlink service line?
  - id: deletePublicV2ServiceLinesByServiceLineNumber
    intent: Deactivate a service line
    question: How do I turn off a Starlink service line?
  - id: getPublicV2ServiceLines
    intent: List service lines
    question: Which service lines belong to my account?
  - id: postPublicV2ServiceLines
    intent: Create a service line
    question: How do I add a new service line to an address?
  - id: putPublicV2ServiceLinesByServiceLineNumberNickname
    intent: Rename a service line
    question: Can I change the nickname of a service line?
  - id: putPublicV2ServiceLinesByServiceLineNumberProduct
    intent: Change a service line's product
    question: Can I switch a service line to a different product?
  - id: putPublicV2ServiceLinesByServiceLineNumberPublicIp
    intent: Turn public IP on or off for a service line
    question: Can I enable a public IP for a service line?
  - id: postPublicV2ServiceLinesByServiceLineNumberDataOptIn
    intent: Opt a service line into priority data
    question: How do I keep a service line on priority data after it hits its plan limit?
  phrasing_ops: 15
  slug: starlink-service-lines-api
- baseURL: https://starlink.com/api/public/v2
  baseurl_source: declared
  description: The User Terminals API from Starlink — 6 operation(s) for user terminals.
  name: Starlink User Terminals API
  phrasing_intents:
  - id: getPublicV2UserTerminals
    intent: List user terminals on the account
    question: Which Starlink user terminals are on my account?
  - id: postPublicV2UserTerminals
    intent: Add a user terminal to the account
    question: How do I add a new Starlink dish to my account without starting service?
  - id: deletePublicV2UserTerminalsByDeviceId
    intent: Remove a user terminal from the account
    question: How do I remove a terminal from my account?
  - id: postPublicV2UserTerminalsByDeviceIdReboot
    intent: Reboot a user terminal
    question: Can I reboot a Starlink dish remotely?
  - id: putPublicV2UserTerminalsConfigsAssign
    intent: Assign a config to user terminals
    question: How do I push a config to several terminals at once?
  - id: getPublicV2UserTerminalsL2vpn
    intent: List L2VPN circuits available
    question: Which L2VPN circuits can I assign to my terminals?
  - id: putPublicV2UserTerminalsByDeviceIdL2vpn
    intent: Set L2VPN VLANs on a terminal
    question: How do I set VLAN circuits on a Starlink terminal?
  phrasing_ops: 7
  slug: starlink-user-terminals-api
artifact_total: 77
asyncapis:
- description: 'Event surface for Starlink enterprise device telemetry. Starlink exposes it as a poll-based JSON-over-HTTP stream rather than a broker: the consumer makes continuous small-batch POST requests to /publ'
  name: Starlink Telemetry Stream and Device Alerts
  slug: starlink-telemetry-asyncapi
collections:
- collection_type: open
  name: Starlink Public API
  slug: open-starlink-public-api-v2
common:
- group: commercial
  href: https://artifacts.apis.io/starlink/finops/starlink-finops.yml
  title: ''
  type: FinOps
  url: finops/starlink-finops.yml
- group: design
  href: https://artifacts.apis.io/starlink/rules/starlink-rules.yml
  title: ''
  type: Spectral
  url: rules/starlink-rules.yml
- group: design
  href: https://artifacts.apis.io/starlink/json-ld/starlink-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/starlink-context.jsonld
- group: design
  href: https://artifacts.apis.io/starlink/vocabulary/starlink-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/starlink-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/starlink/hosts/starlink-hosts.yml
  title: ''
  type: Hosts
  url: hosts/starlink-hosts.yml
- group: other
  href: https://artifacts.apis.io/starlink/vendors/starlink-vendors.yml
  title: ''
  type: Vendors
  url: vendors/starlink-vendors.yml
- group: commercial
  href: https://artifacts.apis.io/starlink/plans/starlink-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/starlink-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/starlink/capabilities/starlink-capability-edges.yml
  title: Starlink Business Capability Map
  type: CapabilityMap
  url: capabilities/starlink-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/SpaceExplorationTechnologies/enterprise-api/issues
- group: company
  title: ''
  type: Website
  url: https://www.starlink.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://starlink.readme.io/
- group: docs
  title: ''
  type: Documentation
  url: https://starlink.readme.io/
- group: start
  title: ''
  type: GettingStarted
  url: https://starlink.readme.io/docs/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://starlink.readme.io/reference
- group: docs
  title: ''
  type: SwaggerUI
  url: https://starlink.com/api/public/swagger/index.html?urls.primaryName=V2
- group: docs
  title: ''
  type: OpenAPI Source
  url: https://starlink.com/api/public/swagger/v2/swagger.json
- group: auth
  title: ''
  type: Authentication
  url: https://starlink.readme.io/docs/authentication
- group: auth
  href: https://artifacts.apis.io/starlink/authentication/starlink-authentication.yml
  title: ''
  type: Authentication
  url: authentication/starlink-authentication.yml
- group: auth
  href: https://artifacts.apis.io/starlink/scopes/starlink-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/starlink-scopes.yml
- group: other
  title: ''
  type: OpenIDConfiguration
  url: https://starlink.com/api/auth/.well-known/openid-configuration
- group: operate
  title: ''
  type: RateLimits
  url: https://starlink.readme.io/docs/rate-limits-1
- group: operate
  href: https://artifacts.apis.io/starlink/rate-limits/starlink-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/starlink-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/starlink/conventions/starlink-conventions.yml
  title: ''
  type: Conventions
  url: conventions/starlink-conventions.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://starlink.readme.io/changelog
- group: operate
  href: https://artifacts.apis.io/starlink/changelog/starlink-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/starlink-changelog.yml
- group: design
  href: https://artifacts.apis.io/starlink/lifecycle/starlink-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/starlink-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://starlink.readme.io/docs/starlink-api-status
- group: operate
  title: ''
  type: Deprecation
  url: https://starlink.readme.io/docs/60-day-deprecation-policy
- group: design
  href: https://artifacts.apis.io/starlink/conformance/starlink-conformance.yml
  title: ''
  type: Conformance
  url: conformance/starlink-conformance.yml
- group: design
  href: https://artifacts.apis.io/starlink/errors/starlink-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/starlink-problem-types.yml
- group: design
  href: https://artifacts.apis.io/starlink/data-model/starlink-data-model.yml
  title: ''
  type: DataModel
  url: data-model/starlink-data-model.yml
- group: start
  href: https://artifacts.apis.io/starlink/sandbox/starlink-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/starlink-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/starlink/mcp/starlink-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/starlink-mcp.yml
- group: agent
  href: https://artifacts.apis.io/starlink/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/starlink/agentic-access/starlink-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/starlink-agentic-access.yml
- group: docs
  href: https://artifacts.apis.io/starlink/asyncapi/starlink-telemetry-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/starlink-telemetry-asyncapi.yml
- group: other
  href: https://artifacts.apis.io/starlink/overlays/starlink-public-api-v2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/starlink-public-api-v2-overlay.yaml
- group: other
  href: https://artifacts.apis.io/starlink/proto/starlink-device.proto
  title: ''
  type: Protobuf
  url: proto/starlink-device.proto
- group: agent
  title: ''
  type: LlmsText
  url: https://starlink.readme.io/llms.txt
- group: agent
  href: https://artifacts.apis.io/starlink/well-known/starlink-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/starlink-well-known.yml
- group: start
  title: ''
  type: Portal
  url: https://www.starlink.com/account/settings
- group: start
  title: ''
  type: Login
  url: https://www.starlink.com/account
- group: start
  title: ''
  type: SignUp
  url: https://www.starlink.com/account
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SpaceExplorationTechnologies
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/SpaceExplorationTechnologies/enterprise-api
- group: auth
  href: https://artifacts.apis.io/starlink/well-known/starlink-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/starlink-security.txt
- group: auth
  title: ''
  type: Security
  url: https://starlink.com/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/starlink/security/starlink-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/starlink-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/starlink/security/starlink-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/starlink-domain-security.yml
- group: operate
  title: ''
  type: Support
  url: https://starlink.com/support
- group: company
  title: ''
  type: Blog
  url: https://www.starlink.com/updates
- group: commercial
  title: ''
  type: Pricing
  url: https://www.starlink.com/business
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.starlink.com/legal
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.starlink.com/legal
- group: operate
  href: https://artifacts.apis.io/starlink/deprecation/starlink-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/starlink-deprecation-policy.yml
coverage:
  checked: '2026-12-11'
  detail: Readme.io developer portal returns HTTP 429 rate limit, preventing access to OpenAPI spec; direct openapi.json URLs also 404.
  evidence:
  - status: 429
    url: https://starlink.readme.io/
  - status: 404
    url: https://starlink.com/api/public/v2/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-07-25'
description: Starlink is the low-Earth-orbit satellite internet constellation operated by SpaceX from Hawthorne, California, delivering broadband and non-terrestrial connectivity to residential, business, maritime, aviation, and government customers in the United States and roughly a hundred other markets. In the telecom value chain Starlink is an access-network operator that sells connectivity directly to end customers and wholesales capacity to airlines, shipping lines, and mobile network operators, rather than a CPaaS aggregator or a GSMA-affiliated mobile network operator. Its API posture is unusually open for an access provider and unusually narrow in scope. The Starlink Public API V2 is fully documented in public at starlink.readme.io, its OpenAPI 3.0.4 description is downloadable anonymously from starlink.com with no login, and SpaceX publishes an official gRPC protobuf for the local device API on GitHub. But the API is operational rather than developer-product, covering account,
  service line, user terminal, router, billing, and telemetry management, and credentials are gated behind an enterprise or business Starlink account whose admin must mint a V2 service account. No CAMARA implementation, no GSMA Open Gateway participation, and no TM Forum Open API conformance was found anywhere in Starlink's published material.
finops:
- has_sources: true
  method: derived
  name: Starlink Finops
  primary_unit: subscription
  service_category: ''
  slug: starlink-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
json_schemas:
- name: AccountBalanceResponseServiceResponse
  property_count: 5
  slug: starlink-account-balance-response-service-response
- name: AccountQueryResponseV2KeyPaginatedStringServiceResponse
  property_count: 5
  slug: starlink-account-query-response-v2-key-paginated-string-service-response
- name: AccountResponseV2ServiceResponse
  property_count: 5
  slug: starlink-account-response-v2-service-response
- name: AddRouterLocalContentResponseV2ServiceResponse
  property_count: 5
  slug: starlink-add-router-local-content-response-v2-service-response
- name: AddressCreateRequest
  property_count: 11
  slug: starlink-address-create-request
- name: AddressResponsePaginatedServiceResponse
  property_count: 5
  slug: starlink-address-response-paginated-service-response
- name: AddressResponseServiceResponse
  property_count: 5
  slug: starlink-address-response-service-response
- name: AddressUpdateRequestV2
  property_count: 11
  slug: starlink-address-update-request-v2
- name: AssignUserTerminalsConfigRequest
  property_count: 2
  slug: starlink-assign-user-terminals-config-request
- name: CreateContactOnAccountRequest
  property_count: 6
  slug: starlink-create-contact-on-account-request
- name: CreateManagedCustomerRequest
  property_count: 6
  slug: starlink-create-managed-customer-request
- name: CreateManagedCustomerResponseServiceResponse
  property_count: 5
  slug: starlink-create-managed-customer-response-service-response
- name: DataPoolResponseV2PaginatedServiceResponse
  property_count: 5
  slug: starlink-data-pool-response-v2-paginated-service-response
- name: DataPoolUsageResponseV2PaginatedServiceResponse
  property_count: 5
  slug: starlink-data-pool-usage-response-v2-paginated-service-response
- name: DeviceIdRequest
  property_count: 1
  slug: starlink-device-id-request
- name: InvoiceDetailResponseServiceResponse
  property_count: 5
  slug: starlink-invoice-detail-response-service-response
- name: InvoiceSummaryResponsePaginatedServiceResponse
  property_count: 5
  slug: starlink-invoice-summary-response-paginated-service-response
- name: L2VpnCircuitResponseListServiceResponse
  property_count: 5
  slug: starlink-l2-vpn-circuit-response-list-service-response
- name: L2VpnSetCircuitRequest
  property_count: 5
  slug: starlink-l2-vpn-set-circuit-request
- name: ManagedAccountTreeResponseV2ServiceResponse
  property_count: 5
  slug: starlink-managed-account-tree-response-v2-service-response
- name: MobileMapResponseListServiceResponse
  property_count: 5
  slug: starlink-mobile-map-response-list-service-response
- name: MobileRanResponseListServiceResponse
  property_count: 5
  slug: starlink-mobile-ran-response-list-service-response
- name: MobileTimeSeriesResponseListServiceResponse
  property_count: 5
  slug: starlink-mobile-time-series-response-list-service-response
- name: PartialPeriodResponseListServiceResponse
  property_count: 5
  slug: starlink-partial-period-response-list-service-response
- name: QueryDataUsageRequest
  property_count: 4
  slug: starlink-query-data-usage-request
- name: RecurringDataBlocksRequest
  property_count: 3
  slug: starlink-recurring-data-blocks-request
- name: RouterConfigResponseV2PaginatedServiceResponse
  property_count: 5
  slug: starlink-router-config-response-v2-paginated-service-response
- name: RouterLocalContentResponseListServiceResponse
  property_count: 5
  slug: starlink-router-local-content-response-list-service-response
- name: SandboxClientResponsePaginatedServiceResponse
  property_count: 5
  slug: starlink-sandbox-client-response-paginated-service-response
- name: ServiceLineCreateRequestV2
  property_count: 3
  slug: starlink-service-line-create-request-v2
- name: ServiceLineDataUsageForBillingCyclesPaginatedServiceResponse
  property_count: 5
  slug: starlink-service-line-data-usage-for-billing-cycles-paginated-service-response
- name: ServiceLineResponsePaginatedServiceResponse
  property_count: 5
  slug: starlink-service-line-response-paginated-service-response
- name: ServiceLineResponseServiceResponse
  property_count: 5
  slug: starlink-service-line-response-service-response
- name: ServiceResponse
  property_count: 4
  slug: starlink-service-response
- name: StarlinkFlightRequest
  property_count: 9
  slug: starlink-starlink-flight-request
- name: SubscriptionProductResponsePaginatedServiceResponse
  property_count: 5
  slug: starlink-subscription-product-response-paginated-service-response
- name: TlsConfigResponseV2PaginatedServiceResponse
  property_count: 5
  slug: starlink-tls-config-response-v2-paginated-service-response
- name: UpdateBatchSandboxClientRequest
  property_count: 3
  slug: starlink-update-batch-sandbox-client-request
- name: UpdateContactOnAccountRequest
  property_count: 2
  slug: starlink-update-contact-on-account-request
- name: UpdateServiceLineProductRequest
  property_count: 4
  slug: starlink-update-service-line-product-request
- name: UserResponsePaginatedServiceResponse
  property_count: 5
  slug: starlink-user-response-paginated-service-response
- name: UserResponseServiceResponse
  property_count: 5
  slug: starlink-user-response-service-response
- name: UserTerminalResponseV2PaginatedServiceResponse
  property_count: 5
  slug: starlink-user-terminal-response-v2-paginated-service-response
jsonld:
- class_count: 120
  name: Starlink Context
  property_count: 242
  slug: starlink-context
layout: provider
modified: '2026-07-25'
name: Starlink
nav: Providers
network: true
overview: 'Starlink publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Telemetry Stream API, Account API, Addresses API, and 13 more. Tagged areas include Non-Terrestrial Network, Starlink, Telecommunications, United States, and Satellite.


  The Starlink catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Starlink''s developer surface includes documentation, getting-started guide, API reference, authentication, changelog, sandbox, developer portal, and 48 more developer resources.'
plans:
- name: Starlink Plans Pricing
  plan_count: 1
  slug: starlink-plans-pricing
- name: Starlink Price Estimates
  plan_count: 0
  slug: starlink-price-estimates
random_paper: 32
rate_limits:
- limit_count: 4
  name: Starlink Rate Limits
  slug: starlink-rate-limits
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Starlink API Rules
  rule_count: 48
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 7
  slug: starlink-rules
scopes:
- name: Starlink Scopes
  scope_count: 5
  slug: starlink-scopes
  summary_line: 5 scopes · clientCredentials
score:
  band: developing
  composite: 52.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.59
      facet: regulatory
      mean: 20.4
      score: 31.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.8
  coverage:
    artifact_dirs: 43
    catalog_earned: 80.8
    catalog_earned_first_party: 20.0
    catalog_gap: 34.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.2
  facets:
    access_clarity: 23.4
    contract_governance: 22.0
    contract_quality: 71.3
    developer_ergonomics: 50.6
    discoverability: 64.3
    operational_transparency: 78.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 52.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 12
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 31.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/starlink/starlink-2026-08-17T082120.png
security:
- kind: authentication
  name: Starlink Authentication
  slug: starlink-authentication
  summary_line: oauth2/http/mutualTLS · 4 schemes
- kind: domain-security
  name: Starlink Domain Security
  slug: starlink-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Starlink Vulnerability Disclosure
  slug: starlink-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 5
skills:
- name: activate-starlink-service-for-a-new-site
  slug: starlink-activate-service-line
  url: https://artifacts.apis.io/starlink/skills/starlink-activate-service-line.md
- name: authenticate-to-the-starlink-api-and-inventory-an-account
  slug: starlink-authenticate-and-inventory
  url: https://artifacts.apis.io/starlink/skills/starlink-authenticate-and-inventory.md
- name: reconcile-starlink-billing-and-data-usage
  slug: starlink-billing-and-data-usage
  url: https://artifacts.apis.io/starlink/skills/starlink-billing-and-data-usage.md
- name: Consume the Starlink telemetry stream and device alerts
  slug: starlink-consume-telemetry-and-alerts
  url: https://artifacts.apis.io/starlink/skills/starlink-consume-telemetry-and-alerts.md
- name: manage-a-starlink-wifi-router-fleet
  slug: starlink-manage-router-fleet
  url: https://artifacts.apis.io/starlink/skills/starlink-manage-router-fleet.md
slug: starlink
tags:
- Non-Terrestrial Network
- Starlink
- Telecommunications
- United States
- Satellite
- Broadband
- Connectivity
- Device Management
- Telemetry
- Aviation
- Maritime
- Enterprise
website: https://www.starlink.com/
---
