---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - scopes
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
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: documented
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
    pagination_ratio: partial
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
  score: 41.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 18
  human_in_the_loop: 0
  name: EDF Energy Agentic Access
  operation_count: 43
  slug: edf-energy-agentic-access
  summary_line: 43 operations · 18 acting
api_count: 2
apis:
- description: EDF Energy's primary developer API, and the surface EDF markets as its "open tariff APIs". It is the Kraken GraphQL API, licensed from Octopus Energy Group and hosted for EDF GB. Introspection is enab
  name: EDF Kraken GraphQL API
  slug: edf-kraken-graphql-api
- baseURL: https://api.edfgb-kraken.energy/v1/graphql/
  baseurl_source: declared
  description: APIs for importing accounts.
  name: EDF Energy Account Import API
  phrasing_intents:
  - id: V1CreateOrUpdateAccountImportProcess
    intent: Stage account data before creating an account
    question: How do I store customer account data in Kraken before creating the account?
  - id: V1ProcessAccountImportProcess
    intent: Create an account from staged data
    question: How do I turn staged account data into a real account in Kraken?
  - id: V1GetAccountTransferStatus
    intent: Check an account import's status
    question: Has the import of a particular account finished yet?
  - id: V1ValidateAccount
    intent: Validate account data before staging
    question: Can I check account data for errors before staging it?
  - id: V2ScheduleAccountCreation
    intent: Schedule an account to be created
    question: How do I schedule an account to be created in Kraken asynchronously?
  - id: V2AccountImportStatus
    intent: Check an account import process status
    question: Has the account import process finished?
  - id: V2ValidateAccount
    intent: Validate an account creation payload
    question: Can I validate account creation data without creating the account?
  phrasing_ops: 7
  slug: edf-energy-account-import-api
- baseURL: https://api.edfgb-kraken.energy/v1/graphql/
  baseurl_source: declared
  description: The data-import API from EDF Energy — 1 operation(s) for data-import.
  name: EDF Energy Data Import API
  phrasing_intents:
  - id: DataImportOpenApiSchema
    intent: Get the data import OpenAPI schema
    question: Where is the OpenAPI schema for the data import API?
  phrasing_ops: 1
  slug: edf-energy-data-import-api
- baseURL: https://api.edfgb-kraken.energy/v1/graphql/
  baseurl_source: declared
  description: The external-client-healthcheck API from EDF Energy — 1 operation(s) for external-client-healthcheck.
  name: EDF Energy External Client Healthcheck API
  phrasing_intents:
  - id: ExternalClientHealthCheck
    intent: Check the health of the external client endpoint
    question: Is the external client health check endpoint up?
  phrasing_ops: 1
  slug: edf-energy-external-client-healthcheck-api
- baseURL: https://api.edfgb-kraken.energy/v1/graphql/
  baseurl_source: declared
  description: The external-events API from EDF Energy — 1 operation(s) for external-events.
  name: EDF Energy External Events API
  phrasing_intents:
  - id: OpenApiSchema
    intent: Get the external events API schema
    question: Where can I get the OpenAPI schema for the external events API?
  phrasing_ops: 1
  slug: edf-energy-external-events-api
- baseURL: https://api.edfgb-kraken.energy/v1/graphql/
  baseurl_source: declared
  description: APIs for importing additional data after an account has been imported.
  name: EDF Energy Post Account Import API
  phrasing_intents:
  - id: V1CreateHistoricalStatements
    intent: Import historical PDF statements onto an account
    question: How do I import old PDF bills onto a customer's account?
  - id: V1CreateAccountNotes
    intent: Add notes to an account
    question: How do I attach notes or documents to an existing account?
  - id: V1CreatePaymentInstruction
    intent: Create a payment instruction
    question: How do I set up a new direct debit or standing order instruction for an account?
  - id: V1SendRegistrationFlows
    intent: Submit meter point registration flows
    question: How do I register a customer's meter points after the account is imported?
  - id: V1CreateTransactions
    intent: Import financial transactions onto an account
    question: How do I import past financial transactions onto an account?
  phrasing_ops: 5
  slug: edf-energy-post-account-import-api
- baseURL: https://api.edfgb-kraken.energy/v1/graphql/
  baseurl_source: declared
  description: APIs for querying import status and retrieving data
  name: EDF Energy Query API
  phrasing_intents:
  - id: V1GetAllAccountImportProcesses
    intent: List all accounts for import
    question: Which accounts are waiting to be imported for a supplier?
  - id: V1GetImportedAccounts
    intent: List accounts already imported
    question: Which accounts have already been imported for a supplier?
  - id: V1GetMeterPointStatusesForAccount
    intent: List meter point statuses for an account
    question: What is the status of each meter point for an account?
  - id: V1GetPendingAccountImportProcesses
    intent: List accounts pending import
    question: Which accounts are still pending import?
  phrasing_ops: 4
  slug: edf-energy-query-api
- baseURL: https://api.edfgb-kraken.energy/v1/graphql/
  baseurl_source: declared
  description: The Accounts API from EDF Energy — 2 operation(s) for accounts.
  name: EDF Energy Accounts API
  phrasing_intents:
  - id: CreateAnAccount
    intent: Create a new customer account
    question: How do I create a new domestic or business customer account?
  - id: RenewABusinessTariff
    intent: Renew a business tariff
    question: How do I renew the tariff on an existing business account?
  phrasing_ops: 2
  slug: edf-energy-accounts-api
- baseURL: https://api.edfgb-kraken.energy/v1/graphql/
  baseurl_source: declared
  description: The Electricity Meter Points API from EDF Energy — 2 operation(s) for electricity meter points.
  name: EDF Energy Electricity Meter Points API
  phrasing_intents:
  - id: GetElectricityMeterPoint
    intent: Get an electricity meter point
    question: What is the GSP for a given electricity meter point?
  - id: ListConsumptionForAnElectricityMeter
    intent: List half-hourly consumption for an electricity meter
    question: How much electricity did a smart meter use over a period?
  phrasing_ops: 2
  slug: edf-energy-electricity-meter-points-api
- baseURL: https://api.edfgb-kraken.energy/v1/graphql/
  baseurl_source: declared
  description: The Gas Meter Points API from EDF Energy — 1 operation(s) for gas meter points.
  name: EDF Energy Gas Meter Points API
  phrasing_intents:
  - id: ListConsumptionForAGasMeter
    intent: Get half-hourly gas consumption for a meter
    question: How much gas did my smart meter use in half-hour blocks?
  phrasing_ops: 1
  slug: edf-energy-gas-meter-points-api
- baseURL: https://api.edfgb-kraken.energy/v1/graphql/
  baseurl_source: declared
  description: The Industry API from EDF Energy — 1 operation(s) for industry.
  name: EDF Energy Industry API
  phrasing_intents:
  - id: ListIndustryGridSupplyPoints
    intent: List industry grid supply points
    question: Which grid supply points serve industrial sites in a given postcode?
  phrasing_ops: 1
  slug: edf-energy-industry-api
- baseURL: https://api.edfgb-kraken.energy/v1/graphql/
  baseurl_source: declared
  description: The Orders API from EDF Energy — 1 operation(s) for orders.
  name: EDF Energy Orders API
  phrasing_intents:
  - id: OrderManagementOpenApiSchema
    intent: Get the order management schema
    question: What URL patterns does the order management API expose?
  phrasing_ops: 1
  slug: edf-energy-orders-api
- baseURL: https://api.edfgb-kraken.energy/v1/graphql/
  baseurl_source: declared
  description: The Payment Intents API from EDF Energy — 3 operation(s) for payment intents.
  name: EDF Energy Payment Intents API
  phrasing_intents:
  - id: ConfirmAStripePaymentIntent
    intent: Confirm a payment intent
    question: How do I confirm a payment intent and charge the card?
  - id: CreateAStripePaymentIntent
    intent: Create a payment intent
    question: How do I create a payment intent for a card payment?
  - id: MarkAStripePaymentIntentAsFailed
    intent: Mark a payment intent as failed
    question: How do I mark a payment intent as failed?
  phrasing_ops: 3
  slug: edf-energy-payment-intents-api
- baseURL: https://api.edfgb-kraken.energy/v1/graphql/
  baseurl_source: declared
  description: The Products API from EDF Energy — 10 operation(s) for products.
  name: EDF Energy Products API
  phrasing_intents:
  - id: ListProducts
    intent: List energy products
    question: What energy products are available to my organisation?
  - id: Product
    intent: Get an energy product
    question: What are the details of a specific energy product?
  - id: ElectricityTariffDayUnitRates
    intent: Get day unit rates for an electricity tariff
    question: What is the day unit rate for an electricity tariff?
  - id: ElectricityTariffEvDeviceOffPeakUnitRates
    intent: Get EV off-peak unit rates
    question: What are the off-peak unit rates for an electric vehicle tariff?
  - id: ElectricityTariffEvDevicePeakUnitRates
    intent: Get ev device peak rates for an electricity tariff
    question: What does an EV tariff charge per unit when I'm charging at home?
  - id: ElectricityTariffNightUnitRates
    intent: Get night unit rates for an electricity tariff
    question: What are the night unit rates for an electricity tariff?
  - id: ElectricityTariffStandardUnitRates
    intent: Get standard unit rates for an electricity tariff
    question: What are the standard unit rates for an electricity tariff?
  - id: ElectricityTariffStandingCharges
    intent: Get standing charges for an electricity tariff
    question: What standing charges apply to an electricity tariff?
  phrasing_ops: 10
  slug: edf-energy-products-api
- baseURL: https://api.edfgb-kraken.energy/v1/graphql/
  baseurl_source: declared
  description: The Quotes API from EDF Energy — 2 operation(s) for quotes.
  name: EDF Energy Quotes API
  phrasing_intents:
  - id: CreateAQuote
    intent: Create a quote for a new account
    question: How do I create a quote for a new customer switching energy supplier?
  - id: ShareAQuoteViaEmail
    intent: Email a quote to recipients
    question: How do I email a quote to someone who wants to act on it later?
  phrasing_ops: 2
  slug: edf-energy-quotes-api
- baseURL: https://api.edfgb-kraken.energy/v1/graphql/
  baseurl_source: declared
  description: The Voice API from EDF Energy — 2 operation(s) for voice.
  name: EDF Energy Voice API
  phrasing_intents:
  - id: TwilioEnqueueAudio
    intent: Queue audio for a voice call
    question: How do I queue an audio file for a caller to hear during a Twilio voice call?
  - id: VoiceAnnouncement
    intent: Speak a translated message to a caller
    question: How do I make a caller hear a spoken announcement on a voice call?
  phrasing_ops: 2
  slug: edf-energy-voice-api
artifact_total: 62
collections:
- collection_type: open
  name: Kraken
  slug: open-edf-energy-kraken-data-import
- collection_type: open
  name: Kraken
  slug: open-edf-energy-kraken
common:
- group: design
  href: https://artifacts.apis.io/edf-energy/rules/edf-energy-rules.yml
  title: ''
  type: Spectral
  url: rules/edf-energy-rules.yml
- group: design
  href: https://artifacts.apis.io/edf-energy/json-ld/edf-energy-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/edf-energy-context.jsonld
- group: design
  href: https://artifacts.apis.io/edf-energy/vocabulary/edf-energy-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/edf-energy-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/edf-energy/hosts/edf-energy-hosts.yml
  title: ''
  type: Hosts
  url: hosts/edf-energy-hosts.yml
- group: build
  href: https://artifacts.apis.io/edf-energy/integrations/edf-energy-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/edf-energy-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/edf-energy/vendors/edf-energy-vendors.yml
  title: ''
  type: Vendors
  url: vendors/edf-energy-vendors.yml
- group: other
  href: https://artifacts.apis.io/edf-energy/capabilities/edf-energy-capability-edges.yml
  title: EDF Energy Business Capability Map
  type: CapabilityMap
  url: capabilities/edf-energy-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/edf-energy/skills/edf-energy-compare-tariffs.md
  title: ''
  type: AgentSkill
  url: skills/edf-energy-compare-tariffs.md
- group: agent
  href: https://artifacts.apis.io/edf-energy/skills/edf-energy-read-consumption.md
  title: ''
  type: AgentSkill
  url: skills/edf-energy-read-consumption.md
- group: agent
  href: https://artifacts.apis.io/edf-energy/skills/edf-energy-quote-and-enrol.md
  title: ''
  type: AgentSkill
  url: skills/edf-energy-quote-and-enrol.md
- group: agent
  href: https://artifacts.apis.io/edf-energy/skills/edf-energy-migrate-customer-book.md
  title: ''
  type: AgentSkill
  url: skills/edf-energy-migrate-customer-book.md
- group: agent
  href: https://artifacts.apis.io/edf-energy/agentic-access/edf-energy-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/edf-energy-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/edf-energy/security/edf-energy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/edf-energy-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/edf-energy/authentication/edf-energy-authentication.yml
  title: ''
  type: Authentication
  url: authentication/edf-energy-authentication.yml
- group: auth
  href: https://artifacts.apis.io/edf-energy/scopes/edf-energy-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/edf-energy-scopes.yml
- group: design
  href: https://artifacts.apis.io/edf-energy/conventions/edf-energy-conventions.yml
  title: ''
  type: Conventions
  url: conventions/edf-energy-conventions.yml
- group: design
  href: https://artifacts.apis.io/edf-energy/conventions/edf-energy-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/edf-energy-conventions.yml
- group: operate
  href: https://artifacts.apis.io/edf-energy/rate-limits/edf-energy-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/edf-energy-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/edf-energy/errors/edf-energy-error-codes.yml
  title: Kraken KT-CT-* error code registry (1,370 codes)
  type: ErrorCatalog
  url: errors/edf-energy-error-codes.yml
- group: design
  href: https://artifacts.apis.io/edf-energy/errors/edf-energy-problem-types.yml
  title: REST problem types derived from the OpenAPI
  type: ErrorCatalog
  url: errors/edf-energy-problem-types.yml
- group: design
  href: https://artifacts.apis.io/edf-energy/lifecycle/edf-energy-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/edf-energy-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://developer.edfgb-kraken.energy/announcements/
- group: operate
  href: https://artifacts.apis.io/edf-energy/changelog/edf-energy-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/edf-energy-changelog.yml
- group: operate
  title: GraphQL schema changelog
  type: ChangeLog
  url: https://developer.edfgb-kraken.energy/graphql/changelog/
- group: design
  href: https://artifacts.apis.io/edf-energy/conformance/edf-energy-conformance.yml
  title: ''
  type: Conformance
  url: conformance/edf-energy-conformance.yml
- group: design
  href: https://artifacts.apis.io/edf-energy/data-model/edf-energy-data-model.yml
  title: ''
  type: DataModel
  url: data-model/edf-energy-data-model.yml
- group: start
  href: https://artifacts.apis.io/edf-energy/sandbox/edf-energy-sandbox.yml
  title: Public GraphiQL IDE
  type: Sandbox
  url: sandbox/edf-energy-sandbox.yml
- group: start
  title: ''
  type: Console
  url: https://api.edfgb-kraken.energy/v1/graphql/
- group: agent
  href: https://artifacts.apis.io/edf-energy/well-known/edf-energy-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/edf-energy-well-known.yml
- group: agent
  href: https://artifacts.apis.io/edf-energy/mcp/edf-energy-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/edf-energy-mcp.yml
- group: agent
  href: https://artifacts.apis.io/edf-energy/llms/edf-energy-llms.txt
  title: EDF Energy llms.txt (published, verbatim)
  type: LLMsTxt
  url: llms/edf-energy-llms.txt
- group: agent
  href: https://artifacts.apis.io/edf-energy/llms/edf-energy-api-llms.txt
  title: API-surface llms.txt (generated)
  type: LLMsTxt
  url: llms/edf-energy-api-llms.txt
- group: other
  href: https://artifacts.apis.io/edf-energy/overlays/edf-energy-kraken-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/edf-energy-kraken-overlay.yaml
- group: other
  href: https://artifacts.apis.io/edf-energy/overlays/edf-energy-kraken-data-import-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/edf-energy-kraken-data-import-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.edfenergy.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.edfgb-kraken.energy/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.edfgb-kraken.energy/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.edfgb-kraken.energy/rest/reference/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.edfgb-kraken.energy/rest/guides/api-basics/
- group: operate
  title: ''
  type: Changelog
  url: https://developer.edfgb-kraken.energy/announcements/
- group: auth
  href: https://artifacts.apis.io/edf-energy/authentication/edf-energy-kraken-openid-configuration.json
  title: ''
  type: Authentication
  url: authentication/edf-energy-kraken-openid-configuration.json
- group: docs
  title: ''
  type: Documentation
  url: https://www.edfenergy.com/energywise/edfs-open-tariff-apis
- group: docs
  title: ''
  type: Documentation
  url: https://www.edfenergy.com/energy/remit-summary
- group: company
  title: ''
  type: About
  url: https://www.edfenergy.com/about
- group: company
  title: ''
  type: News
  url: https://www.edfenergy.com/media-centre
- group: company
  title: ''
  type: Blog
  url: https://www.edfenergy.com/energywise
- group: operate
  title: ''
  type: Support
  url: https://www.edfenergy.com/help-support
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.edfenergy.com/for-home/help-centre
- group: commercial
  title: ''
  type: Pricing
  url: https://www.edfenergy.com/deemed-tariff-prices
- group: start
  title: ''
  type: SignUp
  url: https://www.edfenergy.com/gas-and-electricity/switch-energy-supplier
- group: start
  title: ''
  type: Login
  url: https://www.edfenergy.com/customer-information/activate-myaccount
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.edfenergy.com/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.edfenergy.com/terms-conditions/privacy-cookie-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/edfenergy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/edf-energy
- group: commercial
  href: https://artifacts.apis.io/edf-energy/terms/edf-energy-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/edf-energy-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/edf-energy/privacy/edf-energy-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/edf-energy-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/edf-energy/deprecation/edf-energy-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/edf-energy-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/edf-energy/eligibility/edf-energy-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/edf-energy-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/edf-energy/data-license/edf-energy-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/edf-energy-data-license.yml
created: '2026-07-27'
description: 'EDF Energy Ltd is the British integrated energy business wholly owned by Electricite de France (EDF), the French state-owned utility. Formed in 2002 from London Electricity, SWEB and SEEBOARD and enlarged by the 2009 acquisition of British Energy, it is one of the largest suppliers of electricity and gas in Great Britain with roughly five million customer accounts, and it is also Britain''s largest generator of zero-carbon electricity — it operates the country''s fleet of operating nuclear power stations (the advanced gas-cooled reactors at Hartlepool, Heysham 1, Heysham 2 and Torness, and the Sizewell B pressurised water reactor), is building Hinkley Point C, and owns wind, solar, battery (Pivot Power) and EV charging (Pod Point) businesses. It therefore sits at both ends of the GB value chain: a licensed generator and wholesale market participant, and the retailer of record holding the customer relationship, the billing account and the meter data. Its API posture is the opposite
  of the mandated-utility pattern. The United Kingdom has no consumer energy data-portability right — no Consumer Data Right, no Green Button obligation. Britain mandated infrastructure instead: the licensed Smart DCC monopoly carries smart-meter traffic under the Smart Energy Code, and EDF is bound by that as a licensed supplier, but it confers no third-party consumer data API. And yet EDF publishes one of the more substantial public API programmes of any European utility, because it does not run its own retail platform: in 2023 EDF licensed Kraken from Octopus Energy Group and completed the migration of 5.8 million customer accounts in fifteen months, so EDF''s API is Kraken''s API, branded for EDF GB at developer.edfgb-kraken.energy. That portal is fully public and was confirmed live at HTTP 200 on 2026-07-27. It publishes a first-party OpenAPI 3.0.3 document for a 27-path REST API, a second OpenAPI 3.0.3 document for a 16-path customer-migration API, and a GraphQL API whose schema —
  2,492 types, 246 queries, 417 mutations — was harvested by anonymous introspection with no key and no account. EDF''s retail tariff and product data is genuinely open: GET https://api.edfgb-kraken.energy/v1/products/ returned 21 live products at HTTP 200 anonymously, and the GraphQL energyProducts query returns real EDF tariffs with brand "EDF". Consumer usage and billing data is documented in the same contracts but requires an Authorization token issued to the account holder, or an OAuth application authorised against the OpenID Connect server at auth.edfgb-kraken.energy, whose anonymously served discovery document advertises 111 scopes including request:consumption-data and view:smartflex-data. Open market data is the gap: EDF discloses its REMIT generation unavailability on its own website as an HTML table, but the XML and CSV export links it publishes on that very page both return HTTP 404, and the machine-readable channel for those disclosures is Elexon''s BMRS platform, which EDF
  does not operate — 27 EDF REMIT messages under registration code 48X000000000022A were confirmed there in a single week. Open on tariffs, gated on consumer data, broken on its own market-data exports, and none of it compelled.'
graphqls:
- description: EDF Energy's primary API is a GraphQL API, because EDF Energy runs on Kraken — the energy
  name: EDF Energy (EDF GB) Kraken GraphQL API
  slug: edf-energy-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
json_schemas:
- name: AccountNote
  property_count: 4
  slug: edf-energy-account-note
- name: AccountTransferStatus
  property_count: 3
  slug: edf-energy-account-transfer-status
- name: AgreementsCreated
  property_count: 2
  slug: edf-energy-agreements-created
- name: BusinessTariffRenewal
  property_count: 1
  slug: edf-energy-business-tariff-renewal
- name: ConfirmStripePaymentIntent
  property_count: 5
  slug: edf-energy-confirm-stripe-payment-intent
- name: CreateAccountNotesResponse
  property_count: 8
  slug: edf-energy-create-account-notes-response
- name: CreateOrUpdateAccountImportProcess
  property_count: 2
  slug: edf-energy-create-or-update-account-import-process
- name: Create
  property_count: 28
  slug: edf-energy-create
- name: CreateStripePaymentIntent
  property_count: 6
  slug: edf-energy-create-stripe-payment-intent
- name: ElectricityMeterPoint
  property_count: 21
  slug: edf-energy-electricity-meter-point
- name: EmailQuote
  property_count: 3
  slug: edf-energy-email-quote
- name: EnergyAccount
  property_count: 68
  slug: edf-energy-energy-account
- name: ErrorResponse
  property_count: 1
  slug: edf-energy-error-response
- name: FailedStripePaymentIntent
  property_count: 4
  slug: edf-energy-failed-stripe-payment-intent
- name: GbrMeterPointRegistrationStatuses
  property_count: 3
  slug: edf-energy-gbr-meter-point-registration-statuses
- name: GbrMeterPointStatus
  property_count: 2
  slug: edf-energy-gbr-meter-point-status
- name: HistoricalStatements
  property_count: 3
  slug: edf-energy-historical-statements
- name: ImportProcess
  property_count: 3
  slug: edf-energy-import-process
- name: ImportStatusResponse
  property_count: 6
  slug: edf-energy-import-status-response
- name: LegacyPaymentInstruction
  property_count: 9
  slug: edf-energy-legacy-payment-instruction
- name: PaginatedConsumptionList
  property_count: 4
  slug: edf-energy-paginated-consumption-list
- name: PaginatedGridSupplyPointList
  property_count: 4
  slug: edf-energy-paginated-grid-supply-point-list
- name: PaginatedHistoricalChargeList
  property_count: 4
  slug: edf-energy-paginated-historical-charge-list
- name: PaginatedProductsList
  property_count: 4
  slug: edf-energy-paginated-products-list
- name: PaymentIntentConfirmed
  property_count: 1
  slug: edf-energy-payment-intent-confirmed
- name: PaymentIntentCreated
  property_count: 3
  slug: edf-energy-payment-intent-created
- name: ProcessAccountImportProcessCreation
  property_count: 3
  slug: edf-energy-process-account-import-process-creation
- name: ProcessAccountImportProcess
  property_count: 4
  slug: edf-energy-process-account-import-process
- name: Product
  property_count: 22
  slug: edf-energy-product
- name: QuoteCreated
  property_count: 3
  slug: edf-energy-quote-created
- name: SuccessResponse
  property_count: 1
  slug: edf-energy-success-response
- name: Transactions
  property_count: 5
  slug: edf-energy-transactions
jsonld:
- class_count: 120
  name: Edf Energy Context
  property_count: 454
  slug: edf-energy-context
layout: provider
modified: '2026-07-27'
name: EDF Energy
nav: Providers
network: true
overview: 'EDF Energy publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Account Import API, Data Import API, External Client Healthcheck API, and 13 more. Tagged areas include Energy, United Kingdom, Utilities, Electricity, and Gas.


  The EDF Energy catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  EDF Energy''s developer surface includes authentication, changelog, sandbox, developer console, documentation, API reference, getting-started guide, and 53 more developer resources.'
random_paper: 38
rate_limits:
- limit_count: 5
  name: EDF Energy Rate Limits
  slug: edf-energy-rate-limits
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: EDF Energy API Rules
  rule_count: 50
  severity_counts:
    error: 43
    hint: 0
    info: 2
    warn: 5
  slug: edf-energy-rules
scopes:
- name: EDF Energy Scopes
  scope_count: 111
  slug: edf-energy-scopes
  summary_line: 111 scopes · authorizationCode/clientCredentials/deviceCode/tokenExchange
score:
  band: exemplar
  composite: 69.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.53
      facet: regulatory
      mean: 13.2
      score: 43.4
      weight: 0.15
    - against: peer mean
      contribution: 4.29
      facet: upsert
      mean: 7.06
      score: 50.0
      weight: 0.1
    base: 61.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 69.84
  coverage:
    artifact_dirs: 44
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 35.6
    contract_quality: 75.3
    developer_ergonomics: 64.5
    discoverability: 75.0
    operational_transparency: 59.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 69.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 80.0
      total: 15
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: GB
      standard: smart-energy-code
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 43.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 50.0
screenshot: https://apis.io/screenshots/edf-energy/edf-energy-2026-08-07T164723.png
security:
- kind: authentication
  name: EDF Energy Authentication
  slug: edf-energy-authentication
  summary_line: apiKey/http/oauth2/openIdConnect · 8 schemes
- kind: domain-security
  name: EDF Energy Domain Security
  slug: edf-energy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: compare-edf-electricity-and-gas-tariffs-for-a-postcode
  slug: edf-energy-compare-tariffs
  url: https://artifacts.apis.io/edf-energy/skills/edf-energy-compare-tariffs.md
- name: migrate-a-customer-book-onto-kraken
  slug: edf-energy-migrate-customer-book
  url: https://artifacts.apis.io/edf-energy/skills/edf-energy-migrate-customer-book.md
- name: quote-a-supply-and-enrol-a-customer
  slug: edf-energy-quote-and-enrol
  url: https://artifacts.apis.io/edf-energy/skills/edf-energy-quote-and-enrol.md
- name: read-a-customer-s-electricity-and-gas-consumption
  slug: edf-energy-read-consumption
  url: https://artifacts.apis.io/edf-energy/skills/edf-energy-read-consumption.md
slug: edf-energy
tags:
- Energy
- United Kingdom
- Utilities
- Electricity
- Gas
- Energy Retailer
- Energy Supplier
- Smart Metering
- Nuclear
- Renewables
- EV Charging
- Demand Response
- Tariffs
- Energy Markets
website: https://www.edfenergy.com/
---
