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
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 43
  human_in_the_loop: 0
  name: Clevergy Agentic Access
  operation_count: 83
  slug: clevergy-agentic-access
  summary_line: 83 operations · 43 acting
api_count: 1
apis:
- description: Outbound HTTP callbacks that notify an integrator in real time when a Clevergy lifecycle entity changes. Three event surfaces are documented — User, SalesOpportunity and Ticket — with CREATE, UPDATE a
  name: Clevergy Webhooks
  slug: clevergy-webhooks
- description: 'Roughly thirty embeddable UI components — custom elements (web components) rendering a React tree in an isolated container — that bring Clevergy''s end-user energy experiences into an integrator''s own '
  name: Clevergy Microfrontends
  slug: clevergy-microfrontends
- baseURL: https://connect.clever.gy
  baseurl_source: declared
  description: The Access control API from Clevergy — 1 operation(s) for access control.
  name: Clevergy Access control API
  phrasing_intents:
  - id: retrieveUserAccessToken
    intent: Get a user's JWT access token
    question: How do I get a JWT to read a user's energy data?
  phrasing_ops: 1
  slug: clevergy-access-control-api
- baseURL: https://connect.clever.gy
  baseurl_source: declared
  description: The Connections API from Clevergy — 1 operation(s) for connections.
  name: Clevergy Connections API
  phrasing_intents:
  - id: getConnection
    intent: List connections
    question: Which connections have I set up?
  phrasing_ops: 1
  slug: clevergy-connections-api
- baseURL: https://connect.clever.gy
  baseurl_source: declared
  description: The Contracts API from Clevergy — 1 operation(s) for contracts.
  name: Clevergy Contracts API
  phrasing_intents:
  - id: getContractEnergyPrices
    intent: Get energy prices for a contract
    question: What electricity prices are set on my contract for a date range?
  - id: addContractEnergyPrices
    intent: Set energy prices on a contract
    question: How do I set the electricity prices on a contract?
  phrasing_ops: 2
  slug: clevergy-contracts-api
- baseURL: https://connect.clever.gy
  baseurl_source: declared
  description: The Contracts - Deprecated API from Clevergy — 6 operation(s) for contracts - deprecated.
  name: Clevergy Contracts - Deprecated API
  phrasing_intents:
  - id: createHouseContract
    intent: Create a contract for a house
    question: How do I sign up a house for a new electricity contract?
  - id: getHouseContractById
    intent: Get a house contract
    question: What are the details of a specific contract on a house?
  - id: getHouseContractEnergyPrices
    intent: Get a contract's energy prices for dates
    question: What energy price did a contract charge on a given day?
  - id: addHouseContractEnergyPrices
    intent: Set a contract's energy prices for dates
    question: How do I load a contract's energy prices for specific dates?
  - id: assignExternalContractIdToContract
    intent: Link a contract to an external id
    question: How do I tie a contract to an external contract id?
  - id: getHouseContractIdByExternalId
    intent: Find a contract's id from an external id
    question: Which contract id corresponds to an external contract id?
  - id: getLastHouseContract
    intent: Get a house's most recent contract
    question: What is the latest contract on a house?
  phrasing_ops: 7
  slug: clevergy-contracts-deprecated-api
- baseURL: https://connect.clever.gy
  baseurl_source: declared
  description: The Contracts|Electricity API from Clevergy — 2 operation(s) for contracts|electricity.
  name: Clevergy Contracts|Electricity API
  phrasing_intents:
  - id: createElectricityContract
    intent: Create an electricity contract
    question: How do I sign a customer up for a new electricity contract?
  - id: getUserElectricityContracts
    intent: List a user's electricity contracts
    question: Which electricity contracts does a customer have signed up for?
  - id: updateElectricityContract
    intent: Update an electricity contract
    question: Can I change the end date or tariff of an existing electricity contract?
  - id: deleteElectricityContract
    intent: Delete an electricity contract
    question: Can I remove an electricity contract a customer no longer uses?
  - id: getElectricityContract
    intent: Get an electricity contract
    question: What are the details of one electricity contract?
  phrasing_ops: 5
  slug: clevergy-contracts-electricity-api
- baseURL: https://connect.clever.gy
  baseurl_source: declared
  description: The Contracts|Gas API from Clevergy — 2 operation(s) for contracts|gas.
  name: Clevergy Contracts|Gas API
  phrasing_intents:
  - id: createGasContract
    intent: Create a gas contract
    question: How do I add a new gas contract for a customer?
  - id: getUserGasContracts
    intent: List a user's gas contracts
    question: Which gas contracts does a customer have?
  - id: updateGasContract
    intent: Update a gas contract
    question: How do I change the end date of an existing gas contract?
  - id: deleteGasContract
    intent: Delete a gas contract
    question: How do I remove a gas contract?
  - id: getGasContract
    intent: Retrieve a gas contract
    question: What are the details of one gas contract?
  phrasing_ops: 5
  slug: clevergy-contracts-gas-api
- baseURL: https://connect.clever.gy
  baseurl_source: declared
  description: The Disaggregation API from Clevergy — 1 operation(s) for disaggregation.
  name: Clevergy Disaggregation API
  phrasing_intents:
  - id: getDisaggregationByHouse
    intent: Get a house's disaggregated consumption
    question: How do I see how a house used energy broken down by device?
  phrasing_ops: 1
  slug: clevergy-disaggregation-api
- baseURL: https://connect.clever.gy
  baseurl_source: declared
  description: The Energy API from Clevergy — 3 operation(s) for energy.
  name: Clevergy Energy API
  phrasing_intents:
  - id: getEnergyComparison
    intent: Compare a house's energy to profiles
    question: How does my house's energy use compare with different profiles?
  - id: getEnergyByHouseId
    intent: Get a house's energy use for a period
    question: How much energy has my house used each day this month?
  - id: storeHouseEnergies
    intent: Store smart meter energy readings
    question: Can I push smart meter energy readings into a house?
  phrasing_ops: 3
  slug: clevergy-energy-api
- baseURL: https://connect.clever.gy
  baseurl_source: declared
  description: The Energy communities API from Clevergy — 3 operation(s) for energy communities.
  name: Clevergy Energy communities API
  phrasing_intents:
  - id: removeEnergyCommunityHouseFromInstallation
    intent: Remove a house from an energy community
    question: How do I take a house out of an energy community?
  - id: assignHouseToEnergyCommunity
    intent: Assign a house to an energy community
    question: How do I add a house to an energy community?
  - id: updateEnergyCommunityHouseShare
    intent: Change a house's share in an energy community
    question: How do I change a house's share in an energy community?
  phrasing_ops: 3
  slug: clevergy-energy-communities-api
- baseURL: https://connect.clever.gy
  baseurl_source: declared
  description: The Equipments API from Clevergy — 5 operation(s) for equipments.
  name: Clevergy Equipments API
  phrasing_intents:
  - id: getTenantEquipments
    intent: List a tenant's equipment of one type
    question: Which equipment does my tenant have connected to a given integration type?
  - id: getStorageEquipment
    intent: Get a storage equipment's details
    question: What are the details of a specific storage equipment?
  - id: scheduleStorageEquipmentAction
    intent: Schedule a charge or discharge for a storage equipment
    question: How do I charge or discharge a battery at a future time?
  - id: getStorageEquipmentSoc
    intent: Get a storage equipment's state of charge over time
    question: What was my battery's state of charge over a date range?
  - id: getHouseEquipments
    intent: List the equipment in a house
    question: Which equipment is installed in a particular house?
  phrasing_ops: 5
  slug: clevergy-equipments-api
- baseURL: https://connect.clever.gy
  baseurl_source: declared
  description: The Houses API from Clevergy — 6 operation(s) for houses.
  name: Clevergy Houses API
  phrasing_intents:
  - id: getTenantHouses
    intent: List the houses I own
    question: Which houses do I own?
  - id: deleteHouse
    intent: Delete a house
    question: How do I delete a house?
  - id: getHouseDetail
    intent: Get details of a house
    question: What are the details of a house?
  - id: updateHouse
    intent: Update a house's address
    question: How do I change a house's address?
  - id: createHouse
    intent: Create a house for a user
    question: How do I add a new house for a user?
  - id: getUserSupplies
    intent: List a user's houses
    question: Which houses does a user have?
  phrasing_ops: 6
  slug: clevergy-houses-api
- baseURL: https://connect.clever.gy
  baseurl_source: declared
  description: The Integrations API from Clevergy — 4 operation(s) for integrations.
  name: Clevergy Integrations API
  phrasing_intents:
  - id: connectInstallation
    intent: Link an installation to a house
    question: How do I link an installation to a house?
  - id: getInstallations
    intent: List installations
    question: Which solar installations are registered in Connect?
  - id: updateInstallation
    intent: Update an installation
    question: Can I change the capacity or address of an installation?
  - id: assignExternalUserIdToUser
    intent: Assign an external user ID to a user
    question: How do I link a user's external ID to their account?
  - id: getAssignedUsersOfIntegration
    intent: Find users assigned to an integration
    question: Which users are assigned to an integration for a given vendor?
  phrasing_ops: 5
  slug: clevergy-integrations-api
- baseURL: https://connect.clever.gy
  baseurl_source: declared
  description: The Invoices API from Clevergy — 5 operation(s) for invoices.
  name: Clevergy Invoices API
  phrasing_intents:
  - id: analyzeInvoice
    intent: Analyze an invoice from a URL
    question: How do I get Clevergy to analyze an invoice I already have a link to?
  - id: getInvoiceAnalysisById
    intent: Get an invoice analysis
    question: What did Clevergy extract from an invoice I analyzed?
  - id: getInvoiceById
    intent: Get one invoice by ID
    question: How do I look up a single invoice by its ID?
  - id: deleteInvoice
    intent: Delete an invoice
    question: How do I remove an invoice from a contract?
  - id: updateInvoice
    intent: Update an invoice
    question: How do I correct the issue date or cost on an invoice?
  - id: getInvoicesByUser
    intent: List a user's invoices
    question: Which invoices belong to a particular user?
  - id: getInvoicesByContract
    intent: List a contract's invoices
    question: What invoices are on a specific contract?
  - id: createInvoice
    intent: Create an invoice
    question: How do I create a new invoice for a contract?
  phrasing_ops: 8
  slug: clevergy-invoices-api
- baseURL: https://connect.clever.gy
  baseurl_source: declared
  description: The Invoices - Deprecated API from Clevergy — 2 operation(s) for invoices - deprecated.
  name: Clevergy Invoices - Deprecated API
  phrasing_intents:
  - id: createHouseInvoice
    intent: Upload an electricity invoice for a house
    question: How do I upload an electricity bill for a house?
  - id: deleteHouseInvoice
    intent: Delete an electricity invoice
    question: Can I delete an electricity invoice I uploaded by mistake?
  phrasing_ops: 2
  slug: clevergy-invoices-deprecated-api
- baseURL: https://connect.clever.gy
  baseurl_source: declared
  description: The Power API from Clevergy — 1 operation(s) for power.
  name: Clevergy Power API
  phrasing_intents:
  - id: getPowerByHouseId
    intent: Get a house's power for a period
    question: How much power did a house use between two dates?
  phrasing_ops: 1
  slug: clevergy-power-api
- baseURL: https://connect.clever.gy
  baseurl_source: declared
  description: The Sales Opportunities API from Clevergy — 3 operation(s) for sales opportunities.
  name: Clevergy Sales Opportunities API
  phrasing_intents:
  - id: getSalesOpportunities
    intent: List sales opportunities
    question: Which sales opportunities exist for my tenant?
  - id: getContractSalesOpportunity
    intent: Get a contract sales opportunity
    question: What contact and CUPS details are on a contract opportunity?
  - id: patchContractSalesOpportunity
    intent: Update a contract opportunity's status
    question: How do I mark a contract opportunity as won or lost?
  - id: deleteSalesOpportunity
    intent: Delete a sales opportunity
    question: Can I delete a contract opportunity?
  phrasing_ops: 4
  slug: clevergy-sales-opportunities-api
- baseURL: https://connect.clever.gy
  baseurl_source: declared
  description: The Settings API from Clevergy — 1 operation(s) for settings.
  name: Clevergy Settings API
  phrasing_intents:
  - id: getHouseSettings
    intent: Get a house's settings
    question: What settings are configured for a house?
  - id: updateHouseSettings
    intent: Update a house's settings
    question: How do I change the number of people living in a house?
  phrasing_ops: 2
  slug: clevergy-settings-api
- baseURL: https://connect.clever.gy
  baseurl_source: declared
  description: The Tariffs API from Clevergy — 4 operation(s) for tariffs.
  name: Clevergy Tariffs API
  phrasing_intents:
  - id: getInvoiceTariffs
    intent: List tariffs and savings for an invoice
    question: Which tariffs would save me money on a given invoice?
  - id: createTariff
    intent: Create a new tariff
    question: How do I add a new electricity tariff with its prices?
  - id: getTariffs
    intent: List all tariffs
    question: What tariffs are available to offer customers?
  - id: getTariff
    intent: Get a tariff's details
    question: What are the prices and details of one tariff?
  - id: updateTariff
    intent: Update a tariff
    question: How do I change the energy prices of an existing tariff?
  - id: deleteTariff
    intent: Delete a tariff
    question: How do I remove a tariff from the catalog?
  - id: setTariffEnergyPrices
    intent: Set a tariff's energy prices
    question: How do I set the energy price for a tariff by hour?
  phrasing_ops: 7
  slug: clevergy-tariffs-api
- baseURL: https://connect.clever.gy
  baseurl_source: declared
  description: The Tickets API from Clevergy — 3 operation(s) for tickets.
  name: Clevergy Tickets API
  phrasing_intents:
  - id: getTicketDetails
    intent: Get a support ticket
    question: What are the details of a support ticket?
  - id: updateTicket
    intent: Change a support ticket's status
    question: How do I close a support ticket?
  - id: addCommentToTicket
    intent: Comment on a support ticket
    question: How do I reply to a support ticket?
  - id: createCommentAttachmentSignedUrl
    intent: Get a signed URL to upload a comment attachment
    question: How do I attach a file to a comment?
  phrasing_ops: 4
  slug: clevergy-tickets-api
- baseURL: https://connect.clever.gy
  baseurl_source: declared
  conformant_ops: 1
  description: The Tips API from Clevergy — 1 operation(s) for tips.
  name: Clevergy Tips API
  phrasing_intents:
  - id: getPublicSavingTips
    intent: Get public energy-saving tips
    question: What energy-saving tips are available to everyone?
  phrasing_ops: 1
  slug: clevergy-tips-api
- baseURL: https://connect.clever.gy
  baseurl_source: declared
  description: The Users API from Clevergy — 6 operation(s) for users.
  name: Clevergy Users API
  phrasing_intents:
  - id: getUsers
    intent: List users
    question: How do I find users by NIF or email?
  - id: createUser
    intent: Create a user
    question: How do I add a new user to Clevergy?
  - id: updateUser
    intent: Update a user
    question: How do I change an existing user's phone number?
  - id: deleteUserAccount
    intent: Delete a user account
    question: How do I permanently delete a user and all their meters and energy data?
  - id: getUserAppDevices
    intent: List a user's app devices
    question: Which mobile devices has a user registered?
  - id: authorizeUser
    intent: Authorize a user to a house
    question: How do I let one user access another user's house?
  - id: getUserHouses
    intent: List a user's houses
    question: Which houses does a user own?
  - id: getUser
    intent: Get a user's details
    question: What is the full profile of a specific user?
  phrasing_ops: 8
  slug: clevergy-users-api
- baseURL: https://connect.clever.gy
  baseurl_source: declared
  description: The Virtual battery API from Clevergy — 1 operation(s) for virtual battery.
  name: Clevergy Virtual battery API
  phrasing_intents:
  - id: createVirtualBatteryTransaction
    intent: Record a virtual battery transaction
    question: How do I add a charge or discharge to a user's virtual battery?
  phrasing_ops: 1
  slug: clevergy-virtual-battery-api
- baseURL: https://connect.clever.gy
  baseurl_source: declared
  description: The Virtual wallet API from Clevergy — 1 operation(s) for virtual wallet.
  name: Clevergy Virtual wallet API
  phrasing_intents:
  - id: createVirtualWalletTransaction
    intent: Record a virtual wallet transaction
    question: How do I add a transaction to a user's virtual wallet?
  phrasing_ops: 1
  slug: clevergy-virtual-wallet-api
artifact_total: 40
asyncapis:
- description: ''
  name: Clevergy Webhooks
  slug: clevergy-webhooks
common:
- group: other
  href: https://artifacts.apis.io/clevergy/capabilities/clevergy-capability-edges.yml
  title: Clevergy Business Capability Map
  type: CapabilityMap
  url: capabilities/clevergy-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/clevergy/overlays/clevergy-connect-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/clevergy-connect-api-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://clever.gy/en/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.clever.gy/developer
- group: docs
  title: ''
  type: Documentation
  url: https://docs.clever.gy/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.clever.gy/connect-api/clevergy-connect-api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.clever.gy/developer/getting-started/authentication
- group: operate
  title: ''
  type: Support
  url: https://clever.gy/en/contacto/
- group: operate
  title: ''
  type: HelpCenter
  url: https://docs.clever.gy/helpdesk
- group: company
  title: ''
  type: Blog
  url: https://clever.gy/en/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Clevergy
- group: start
  title: ''
  type: Login
  url: https://portal.clever.gy/
- group: start
  title: ''
  type: SignUp
  url: https://clever.gy/en/demo/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://clever.gy/en/terms-conditions-web/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://clever.gy/en/politica-de-privacidad/
- group: commercial
  title: ''
  type: LegalNotice
  url: https://clever.gy/en/aviso-legal/
- group: operate
  title: ''
  type: FAQ
  url: https://clever.gy/en/faq/
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/clevergy/clevergy-public-workspace
- group: agent
  title: ''
  type: LLMsTxt
  url: https://docs.clever.gy/llms.txt
- group: agent
  href: https://artifacts.apis.io/clevergy/llms/clevergy-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/clevergy-llms.txt
- group: auth
  href: https://artifacts.apis.io/clevergy/authentication/clevergy-authentication.yml
  title: ''
  type: Authentication
  url: authentication/clevergy-authentication.yml
- group: design
  href: https://artifacts.apis.io/clevergy/conventions/clevergy-conventions.yml
  title: ''
  type: Conventions
  url: conventions/clevergy-conventions.yml
- group: design
  href: https://artifacts.apis.io/clevergy/errors/clevergy-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/clevergy-problem-types.yml
- group: design
  href: https://artifacts.apis.io/clevergy/data-model/clevergy-data-model.yml
  title: ''
  type: DataModel
  url: data-model/clevergy-data-model.yml
- group: design
  href: https://artifacts.apis.io/clevergy/lifecycle/clevergy-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/clevergy-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/clevergy/rate-limits/clevergy-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/clevergy-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/clevergy/plans/clevergy-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/clevergy-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/clevergy/conformance/clevergy-conformance.yml
  title: ''
  type: Conformance
  url: conformance/clevergy-conformance.yml
- group: design
  href: https://artifacts.apis.io/clevergy/components/clevergy-components.yml
  title: ''
  type: Components
  url: components/clevergy-components.yml
- group: build
  href: https://artifacts.apis.io/clevergy/packages/clevergy-packages.yml
  title: ''
  type: Packages
  url: packages/clevergy-packages.yml
- group: design
  href: https://artifacts.apis.io/clevergy/asyncapi/clevergy-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/clevergy-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/clevergy/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/clevergy/agentic-access/clevergy-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/clevergy-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/clevergy/security/clevergy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clevergy-domain-security.yml
created: '2026-08-17'
description: 'Clevergy (The Clevergy Solution, SL) is a Madrid-based climate-tech SaaS company, founded in 2022, that sells white-label energy-management software to electricity and gas retailers, solar installers and energy advisors. Its platform ingests household consumption data — pulled directly from Spanish distributors and the Datadis smart-meter hub via the CUPS supply-point code, or from connected solar inverters and smart devices — and turns it into consumption analytics, invoice breakdowns, savings recommendations, appliance-level disaggregation, virtual battery and wallet balances, energy-community shares, and sales leads the retailer can act on. Integrators consume it two ways: the Connect API, a Swagger 2.0 REST API on connect.clever.gy with 83 operations spanning users, houses, contracts, invoices, tariffs, equipment, energy telemetry, tickets and sales opportunities; and a catalog of roughly thirty embeddable "microfrontend" web components that drop Clevergy''s end-user experiences
  straight into the retailer''s own app or webview, authenticated with a short-lived per-user JWT. Clevergy raised a €3.2M round in October 2025 co-led by Racine² (Serena and Makesense) and Axon Partners Group, with Satgana, Wayra and Angels participating.'
finops:
- has_sources: true
  method: derived
  name: Clevergy Finops
  primary_unit: ''
  service_category: ''
  slug: clevergy-finops
  template: true
image: https://clever.gy/wp-content/uploads/2024/09/cropped-favicon-isotipo-clevergy.png
layout: provider
modified: '2026-08-17'
name: Clevergy
nav: Providers
network: true
overview: 'Clevergy publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 25 APIs, including Access control API, Connections API, Contracts API, and 22 more. Tagged areas include Company, Climate Tech, Energy, Energy Management, and Utilities.


  The Clevergy catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Clevergy''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, signup flow, FAQ, and 27 more developer resources.'
plans:
- name: Clevergy Plans Pricing
  plan_count: 2
  slug: clevergy-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 0
  name: Clevergy Rate Limits
  slug: clevergy-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Clevergy API Rules
  rule_count: 58
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 15
  slug: clevergy-rules
score:
  band: developing
  composite: 41.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.34
      facet: regulatory
      mean: 13.2
      score: 10.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.73
  coverage:
    artifact_dirs: 32
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 65.4
    developer_ergonomics: 59.9
    discoverability: 73.2
    operational_transparency: 11.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - spain
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 41.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 23
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 10.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/clevergy/clevergy-2026-09-02T145107.png
security:
- kind: authentication
  name: Clevergy Authentication
  slug: clevergy-authentication
  summary_line: apiKey/bearer-jwt · 3 schemes
- kind: domain-security
  name: Clevergy Domain Security
  slug: clevergy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 7
skills:
- name: Embed a Clevergy microfrontend with a user JWT
  slug: clevergy-embed-microfrontend
  url: https://artifacts.apis.io/clevergy/skills/clevergy-embed-microfrontend.md
- name: Integrate Clevergy support tickets with a helpdesk or CRM
  slug: clevergy-integrate-support-tickets
  url: https://artifacts.apis.io/clevergy/skills/clevergy-integrate-support-tickets.md
- name: Onboard a Clevergy client with contracts and invoices
  slug: clevergy-onboard-client
  url: https://artifacts.apis.io/clevergy/skills/clevergy-onboard-client.md
- name: Onboard a Clevergy client with a solar installation
  slug: clevergy-onboard-solar-client
  url: https://artifacts.apis.io/clevergy/skills/clevergy-onboard-solar-client.md
- name: Retrieve a Clevergy customer's energy data
  slug: clevergy-retrieve-energy-data
  url: https://artifacts.apis.io/clevergy/skills/clevergy-retrieve-energy-data.md
- name: Monitor and schedule a Clevergy-connected battery
  slug: clevergy-schedule-battery
  url: https://artifacts.apis.io/clevergy/skills/clevergy-schedule-battery.md
- name: Sync Clevergy sales opportunities into a CRM
  slug: clevergy-sync-sales-opportunities
  url: https://artifacts.apis.io/clevergy/skills/clevergy-sync-sales-opportunities.md
slug: clevergy
tags:
- Company
- Climate Tech
- Energy
- Energy Management
- Utilities
- Smart Meter
- Solar
- Home Energy
- Battery Storage
- EV Charging
- Smart Home
- Sustainability
- Spain
- White Label
- Embedded Components
- Webhook
website: https://clever.gy/en/
---
