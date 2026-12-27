---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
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
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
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
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 37.0
  scored_at: '2026-12-26'
api_count: 6
apis:
- baseURL: https://api.cdr.gov.au/cdr-register/v1
  baseurl_source: declared
  description: Data Holder Admin endpoints
  name: Consumer Data Right (Energy) Data Holder Admin API
  phrasing_intents:
  - id: metadataUpdate
    intent: Notify of a critical metadata update
    question: How do I tell the ACCC that critical data recipient metadata has changed?
  - id: getMetrics
    intent: Get operational metrics for a brand
    question: What operational metrics does the ACCC need to see for a data holder brand?
  phrasing_ops: 2
  slug: cdr-energy-data-holder-admin-api
- baseURL: https://api.cdr.gov.au/cdr-register/v1
  baseurl_source: declared
  description: Data Holder Client Registration endpoints
  name: Consumer Data Right (Energy) Data Holder Client Registration API
  phrasing_intents:
  - id: postClientRegistration
    intent: Register a data recipient client
    question: How do I register a data recipient's OAuth client with a holder?
  - id: deleteClientRegistration
    intent: Delete a data recipient client registration
    question: How do I unregister a data recipient client?
  - id: getClientRegistration
    intent: Get a data recipient client registration
    question: What client ID and redirect URIs are registered for a data recipient?
  - id: putClientRegistration
    intent: Update a data recipient client registration
    question: How do I change the redirect URIs of an existing client registration?
  phrasing_ops: 4
  slug: cdr-energy-data-holder-client-registration-api
- baseURL: https://api.cdr.gov.au/cdr-register/v1
  baseurl_source: declared
  description: Data Holder Customer endpoints
  name: Consumer Data Right (Energy) Data Holder Customers API
  phrasing_intents:
  - id: getCustomer
    intent: Get basic authorised customer info
    question: Which customer is the energy recipient currently connected as?
  - id: getCustomerDetail
    intent: Get detailed authorised customer info
    question: Can I get full details of the customer who authorised my session?
  phrasing_ops: 2
  slug: cdr-energy-data-holder-customers-api
- baseURL: https://api.cdr.gov.au/cdr-register/v1
  baseurl_source: declared
  description: Data Holder Operations endpoints
  name: Consumer Data Right (Energy) Data Holder Operations API
  phrasing_intents:
  - id: getStatus
    intent: Check the data holder's health
    question: Is the data holder up and responding?
  - id: getOutages
    intent: List scheduled outages
    question: When are the data holder's scheduled outages?
  phrasing_ops: 2
  slug: cdr-energy-data-holder-operations-api
- baseURL: https://api.cdr.gov.au/cdr-register/v1
  baseurl_source: declared
  description: Distributed Energy Resource endpoints
  name: Consumer Data Right (Energy) Distributed Energy Resources API
  phrasing_intents:
  - id: getElectricityDERForServicePoint
    intent: Get distributed energy data for one service point
    question: How do I see the distributed energy resources attached to a single meter service point?
  - id: listElectricityDERBulk
    intent: Get distributed energy data for all service points
    question: How do I get distributed energy generation and consumption data for every service point a customer holds?
  - id: listElectricityDERForSpecificServicePoints
    intent: Get DER data for a list of service points
    question: How do I fetch distributed energy data for several specific service points in one request?
  phrasing_ops: 3
  slug: cdr-energy-distributed-energy-resources-api
- baseURL: https://api.cdr.gov.au/cdr-register/v1
  baseurl_source: declared
  description: Distributed Energy Resource (SR) endpoints
  name: Consumer Data Right (Energy) Distributed Energy Resources (SR) API
  phrasing_intents:
  - id: getElectricityDERForServicePointSR
    intent: Get distributed energy data for a service point
    question: What distributed energy generation is recorded for a single NMI?
  - id: listElectricityDERForSpecificServicePointsSR
    intent: Get DER data for several service points
    question: How do I pull distributed energy data for a batch of service points at once?
  phrasing_ops: 2
  slug: cdr-energy-distributed-energy-resources-sr-api
- baseURL: https://api.cdr.gov.au/cdr-register/v1
  baseurl_source: declared
  description: Electricity Service Point endpoints
  name: Consumer Data Right (Energy) Electricity Service Points API
  phrasing_intents:
  - id: listElectricityServicePoints
    intent: List electricity service points
    question: Which electricity service points does the logged-in customer own?
  - id: getElectricityServicePointDetail
    intent: Get an electricity service point's details
    question: What standing information is held for a specific electricity service point?
  phrasing_ops: 2
  slug: cdr-energy-electricity-service-points-api
- baseURL: https://api.cdr.gov.au/cdr-register/v1
  baseurl_source: declared
  description: Electricity Service Point (SR) endpoints
  name: Consumer Data Right (Energy) Electricity Service Points (SR) API
  phrasing_intents:
  - id: listElectricityServicePointsSR
    intent: List electricity service points
    question: Which electricity service points does my customer own?
  - id: getElectricityServicePointDetailSR
    intent: Get an electricity service point's details
    question: What standing data is held for a specific electricity service point?
  phrasing_ops: 2
  slug: cdr-energy-electricity-service-points-sr-api
- baseURL: https://api.cdr.gov.au/cdr-register/v1
  baseurl_source: declared
  description: Electricity Usage endpoints
  name: Consumer Data Right (Energy) Electricity Usage API
  phrasing_intents:
  - id: getElectricityServicePointUsage
    intent: Get electricity usage for one service point
    question: How much electricity did a single service point use over a date range?
  - id: listElectricityUsageBulk
    intent: Get electricity usage for all service points
    question: What is my total electricity usage across every service point?
  - id: listElectricityUsageForServicePoints
    intent: Get electricity usage for specific meters
    question: Can I request usage for a specific list of service points rather than all of them?
  phrasing_ops: 3
  slug: cdr-energy-electricity-usage-api
- baseURL: https://api.cdr.gov.au/cdr-register/v1
  baseurl_source: declared
  description: Electricity Usage (SR) endpoints
  name: Consumer Data Right (Energy) Electricity Usage (SR) API
  phrasing_intents:
  - id: getElectricityServicePointUsageSR
    intent: Get electricity usage for one service point
    question: How do I pull electricity usage for a single NMI?
  - id: listElectricityUsageForServicePointsSR
    intent: Get electricity usage for several service points
    question: How do I fetch usage for a batch of service points at once?
  phrasing_ops: 2
  slug: cdr-energy-electricity-usage-sr-api
- baseURL: https://api.cdr.gov.au/cdr-register/v1
  baseurl_source: declared
  description: Energy Account Balance endpoints
  name: Consumer Data Right (Energy) Energy Account Balances API
  phrasing_intents:
  - id: getEnergyAccountBalance
    intent: Get one energy account's balance
    question: What is the current balance on a specific energy account?
  - id: listEnergyAccountBalancesBulk
    intent: Get the balances of all energy accounts
    question: What is the current balance of every energy account in my portfolio?
  - id: listEnergyAccountBalancesSpecificAccounts
    intent: Get balances for selected energy accounts
    question: Can I request the balances of several specific energy accounts at once?
  phrasing_ops: 3
  slug: cdr-energy-energy-account-balances-api
- baseURL: https://api.cdr.gov.au/cdr-register/v1
  baseurl_source: declared
  description: Energy Account Billing endpoints
  name: Consumer Data Right (Energy) Energy Account Billing API
  phrasing_intents:
  - id: getEnergyAccountInvoices
    intent: List invoices for one energy account
    question: What invoices have been issued to a single energy account?
  - id: listEnergyAccountInvoicesBulk
    intent: List invoices for all energy accounts
    question: Can I get invoices for every energy account at once?
  - id: listEnergyInvoicesForSpecificAccounts
    intent: List invoices for a set of energy accounts
    question: Can I fetch invoices for several energy accounts in one request?
  - id: getBillingForEnergyAccount
    intent: List billing transactions for one energy account
    question: What billing transactions have been recorded for a single energy account?
  - id: listEnergyAccountBillingBulk
    intent: List billing transactions for all energy accounts
    question: Can I get billing transactions for every energy account in one call?
  - id: listEnergyAccountBillingForSpecificAccounts
    intent: List billing transactions for a set of energy accounts
    question: Can I fetch billing transactions for several energy accounts in one request?
  phrasing_ops: 6
  slug: cdr-energy-energy-account-billing-api
- baseURL: https://api.cdr.gov.au/cdr-register/v1
  baseurl_source: declared
  description: Energy Account endpoints
  name: Consumer Data Right (Energy) Energy Accounts API
  phrasing_intents:
  - id: listEnergyAccounts
    intent: List energy accounts
    question: Which energy accounts does the customer have open?
  - id: getEnergyAccountDetail
    intent: Get an energy account's details
    question: What are the details of one energy account?
  - id: getEnergyAccountPaymentSchedule
    intent: Get an energy account's payment schedule
    question: What payment schedule is agreed for this energy account?
  - id: getEnergyAccountConcessions
    intent: Get concessions on an energy account
    question: What concessions or arrangements apply to this energy account?
  phrasing_ops: 4
  slug: cdr-energy-energy-accounts-api
- baseURL: https://api.cdr.gov.au/cdr-register/v1
  baseurl_source: declared
  description: Energy Plan endpoints
  name: Consumer Data Right (Energy) Energy Plans API
  phrasing_intents:
  - id: listEnergyPlans
    intent: List energy plans offered to the market
    question: What energy plans are currently on offer?
  - id: getEnergyPlanDetail
    intent: Get details of one energy plan
    question: What does a specific energy plan include?
  phrasing_ops: 2
  slug: cdr-energy-energy-plans-api
- baseURL: https://api.cdr.gov.au/cdr-register/v1
  baseurl_source: declared
  description: Register Data Holder discovery endpoints
  name: Consumer Data Right (Energy) Register Data Holder discovery API
  phrasing_intents:
  - id: getDataHolderBrands
    intent: List Data Holder brands in an industry
    question: Which Data Holder brands are available for my industry?
  - id: getDataHolderBrandsSummary
    intent: Summarize Data Holder brands
    question: What public details are available for Data Holder brands?
  - id: getDataHolderStatuses
    intent: Check Data Holder statuses
    question: Which Data Holders are currently active in my industry?
  phrasing_ops: 3
  slug: cdr-energy-register-data-holder-discovery-api
- baseURL: https://api.cdr.gov.au/cdr-register/v1
  baseurl_source: declared
  description: Register Data Recipient discovery endpoints
  name: Consumer Data Right (Energy) Register Data Recipient discovery API
  phrasing_intents:
  - id: getSoftwareProductsStatuses
    intent: Get software product statuses for an industry
    question: Which software products are active for a given industry?
  - id: getDataRecipientsStatuses
    intent: Get data recipient statuses for an industry
    question: What is the status of data recipients in an industry?
  - id: getDataRecipients
    intent: List data recipients and software products in an industry
    question: Which data recipients and software products are available in an industry?
  phrasing_ops: 3
  slug: cdr-energy-register-data-recipient-discovery-api
- baseURL: https://api.cdr.gov.au/cdr-register/v1
  baseurl_source: declared
  conformant_ops: 2
  description: Register Operations endpoints
  name: Consumer Data Right (Energy) Register Operations API
  phrasing_intents:
  - id: getRegisterOpenIdProviderConfig
    intent: Get the CDR Register OpenID configuration
    question: Where are the CDR Register OAuth 2.0 endpoint locations?
  - id: getRegisterJwks
    intent: Get the CDR Register JWKS
    question: Which public keys does the CDR Register use to validate SSA signatures?
  - id: getSoftwareStatementAssertion
    intent: Get a software product's SSA for Dynamic Client Registration
    question: How do I get a Software Statement Assertion for a software product to register with a data holder?
  phrasing_ops: 3
  slug: cdr-energy-register-operations-api
artifact_total: 37
asyncapis:
- description: ''
  name: Cdr Energy Webhooks
  slug: cdr-energy-webhooks
collections:
- collection_type: open
  name: CDR Admin API
  slug: open-cdr-admin
- collection_type: open
  name: CDR Common API
  slug: open-cdr-common
- collection_type: open
  name: CDR Dynamic Client Registration API
  slug: open-cdr-dcr
- collection_type: open
  name: CDR Energy Secondary Data Holder API
  slug: open-cdr-energy-sdh
- collection_type: open
  name: CDR Energy API
  slug: open-cdr-energy
- collection_type: open
  name: CDR Register API
  slug: open-cdr-register
common:
- group: other
  href: https://artifacts.apis.io/cdr-energy/capabilities/cdr-energy-capability-edges.yml
  title: Consumer Data Right (Energy) Business Capability Map
  type: CapabilityMap
  url: capabilities/cdr-energy-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/cdr-energy/overlays/cdr-energy-register-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cdr-energy-register-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cdr-energy/overlays/cdr-energy-energy-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cdr-energy-energy-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cdr-energy/overlays/cdr-energy-energy-sdh-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cdr-energy-energy-sdh-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cdr-energy/overlays/cdr-energy-common-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cdr-energy-common-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cdr-energy/overlays/cdr-energy-dcr-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cdr-energy-dcr-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cdr-energy/overlays/cdr-energy-admin-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cdr-energy-admin-overlay.yaml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/ConsumerDataStandardsAustralia/register/issues
- group: auth
  href: https://artifacts.apis.io/cdr-energy/security/cdr-energy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cdr-energy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.cdr.gov.au/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://consumerdatastandardsaustralia.github.io/standards/
- group: docs
  title: ''
  type: Documentation
  url: https://dsb.gov.au/consumer-data-right/data-standards
- group: docs
  title: ''
  type: APIReference
  url: https://consumerdatastandardsaustralia.github.io/standards/#cdr-energy-api-schemas
- group: auth
  title: ''
  type: Authentication
  url: https://api.cdr.gov.au/idp/.well-known/openid-configuration
- group: auth
  title: ''
  type: Security
  url: https://consumerdatastandardsaustralia.github.io/infosec/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ConsumerDataStandardsAustralia
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/ConsumerDataStandardsAustralia/standards
- group: start
  title: ''
  type: Sandbox
  url: https://github.com/ConsumerDataStandardsAustralia/mock-register
- group: design
  title: ''
  type: Conformance
  url: https://github.com/ConsumerDataStandardsAustralia/standards-testing
- group: operate
  title: ''
  type: Support
  url: https://github.com/ConsumerDataStandardsAustralia/standards-maintenance
- group: company
  title: ''
  type: Blog
  url: https://dsb.gov.au/news-and-announcements
- group: auth
  href: https://artifacts.apis.io/cdr-energy/authentication/cdr-energy-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cdr-energy-authentication.yml
- group: auth
  href: https://artifacts.apis.io/cdr-energy/scopes/cdr-energy-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/cdr-energy-scopes.yml
- group: design
  href: https://artifacts.apis.io/cdr-energy/conventions/cdr-energy-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cdr-energy-conventions.yml
- group: design
  href: https://artifacts.apis.io/cdr-energy/errors/cdr-energy-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cdr-energy-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cdr-energy/lifecycle/cdr-energy-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cdr-energy-lifecycle.yml
- group: operate
  title: Mandated per-data-holder /discovery/status and /discovery/outages endpoints
  type: StatusPage
  url: https://consumerdatastandardsaustralia.github.io/standards/#cdr-common-api-schemas
- group: operate
  title: ''
  type: Deprecation
  url: https://consumerdatastandardsaustralia.github.io/standards/#future-dated-obligations
- group: operate
  href: https://artifacts.apis.io/cdr-energy/changelog/cdr-energy-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/cdr-energy-changelog.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/ConsumerDataStandardsAustralia/standards/releases
- group: operate
  href: https://artifacts.apis.io/cdr-energy/rate-limits/cdr-energy-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cdr-energy-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/cdr-energy/conformance/cdr-energy-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cdr-energy-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://consumerdatastandardsaustralia.github.io/standards-testing/
- group: build
  href: https://artifacts.apis.io/cdr-energy/packages/cdr-energy-packages.yml
  title: ''
  type: Packages
  url: packages/cdr-energy-packages.yml
- group: build
  href: https://artifacts.apis.io/cdr-energy/packages/cdr-energy-packages.yml
  title: ''
  type: SDKs
  url: packages/cdr-energy-packages.yml
- group: build
  href: https://artifacts.apis.io/cdr-energy/cli/cdr-energy-cli.yml
  title: ''
  type: CLI
  url: cli/cdr-energy-cli.yml
- group: start
  href: https://artifacts.apis.io/cdr-energy/sandbox/cdr-energy-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/cdr-energy-sandbox.yml
- group: start
  title: ''
  type: Sandbox
  url: https://cdrsandbox.gov.au/
- group: agent
  href: https://artifacts.apis.io/cdr-energy/well-known/cdr-energy-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cdr-energy-well-known.yml
- group: agent
  href: https://artifacts.apis.io/cdr-energy/mcp/cdr-energy-mcp.yml
  title: Candidate MCP tool surface derived from OpenAPI (no published server)
  type: X-MCPServerCandidate
  url: mcp/cdr-energy-mcp.yml
- group: agent
  href: https://artifacts.apis.io/cdr-energy/llms/cdr-energy-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cdr-energy-llms.txt
- group: design
  href: https://artifacts.apis.io/cdr-energy/data-model/cdr-energy-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cdr-energy-data-model.yml
- group: build
  href: https://artifacts.apis.io/cdr-energy/examples/_index.yml
  title: ''
  type: Examples
  url: examples/_index.yml
- group: design
  href: https://artifacts.apis.io/cdr-energy/asyncapi/cdr-energy-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/cdr-energy-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/cdr-energy/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/winter-shadow-541400/workspace/dsb-schema-tests
- group: start
  title: ''
  type: GettingStarted
  url: https://consumerdatastandardsaustralia.github.io/standards/#introduction
- group: operate
  title: ''
  type: Roadmap
  url: https://github.com/ConsumerDataStandardsAustralia/standards-maintenance
- group: company
  title: ''
  type: BlogRSS
  url: https://dsb.gov.au/news-and-announcements
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ConsumerDataRight
created: '2026-07-27'
description: 'The Consumer Data Right (CDR) is Australia''s statutory consumer data-sharing regime, created under Part IVD of the Competition and Consumer Act 2010 and extended from banking into electricity by the Consumer Data Right (Energy Sector) Designation 2020. It is run by three bodies: the ACCC as lead regulator and operator of the CDR Register, the OAIC as privacy regulator, and the Treasury Data Standards Body, which writes the binding Consumer Data Standards. In energy the regime obliges electricity retailers to expose plans, accounts, billing, invoices, payment schedules, concessions, service points, interval usage and DER data through one identical, versioned API contract, with AEMO acting as the Secondary Data Holder gateway for NMI standing data, metering data and the DER register. Unlike almost every other energy-sector data mandate, this one is verifiably implemented rather than merely announced: the public CDR Register listed 84 energy data holder brands with live public
  base URIs when probed on 2026-07-27, and 53 of those base URIs returned standards-conformant product data anonymously on the first request. Its API posture is a clean two-speed split — genuinely open, unauthenticated market data (retail plan and tariff reference data, plus the participant register itself) sitting alongside consumer data that is closed behind ACCC accreditation, mutual TLS, FAPI-grade OAuth 2.0 / OpenID Connect and explicit, revocable consumer consent. Home market Australia.'
examples:
- key_count: 2
  name: Consumer Data Right (Energy) Discovery Outages Response Example
  slug: cdr-energy-discovery-outages-response-example
- key_count: 2
  name: Consumer Data Right (Energy) Discovery Status Response Example
  slug: cdr-energy-discovery-status-response-example
- key_count: 2
  name: Consumer Data Right (Energy) Plan Detail Response Example
  slug: cdr-energy-plan-detail-response-example
- key_count: 3
  name: Consumer Data Right (Energy) Plans Response Example
  slug: cdr-energy-plans-response-example
- key_count: 3
  name: Consumer Data Right (Energy) Register Data Holder Brands Summary Example
  slug: cdr-energy-register-data-holder-brands-summary-example
image: https://raw.githubusercontent.com/ConsumerDataRight/mock-data-holder/main/Assets/cdr-logo.png
layout: provider
modified: '2026-07-27'
name: Consumer Data Right (Energy)
nav: Providers
network: true
overview: 'Consumer Data Right (Energy) publishes 6 API contracts, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Data Holder Admin API, Data Holder Client Registration API, Data Holder Customers API, and 14 more. Tagged areas include Energy, Australia, Utilities, Electricity, and Consumer Data Right.


  The Consumer Data Right (Energy) catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Consumer Data Right (Energy)''s developer surface includes documentation, API reference, authentication, sandbox, support, engineering blog, changelog, and 43 more developer resources.'
random_paper: 8
rate_limits:
- limit_count: 6
  name: Consumer Data Right (Energy) Rate Limits
  slug: cdr-energy-rate-limits
rules:
- authorship: generated
  effective_rule_count: 112
  extends:
  - spectral:oas
  name: Consumer Data Right (Energy) API Rules
  rule_count: 71
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 13
  slug: cdr-energy-rules
scopes:
- name: Consumer Data Right (Energy) Scopes
  scope_count: 15
  slug: cdr-energy-scopes
  summary_line: 15 scopes · authorizationCode/clientCredentials
score:
  band: strong
  composite: 56.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.32
      facet: regulatory
      mean: 13.2
      score: 28.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.72
  coverage:
    artifact_dirs: 34
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 31.8
    contract_quality: 57.9
    developer_ergonomics: 83.1
    discoverability: 71.4
    operational_transparency: 90.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 56.7
  provenance:
    conformance: first-party
    contracts:
      callable: 17.6
      derived: 0
      marker_coverage: 23.5
      total: 17
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 28.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/cdr-energy/cdr-energy-2026-08-07T163251.png
security:
- kind: authentication
  name: Consumer Data Right (Energy) Authentication
  slug: cdr-energy-authentication
  summary_line: oauth2/openIdConnect/mutualTLS/http · 5 schemes
- kind: domain-security
  name: Consumer Data Right (Energy) Domain Security
  slug: cdr-energy-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
skill_count: 3
skills:
- name: cdr-energy-discover-energy-plans
  slug: cdr-energy-discover-energy-plans
  url: https://artifacts.apis.io/cdr-energy/skills/cdr-energy-discover-energy-plans.md
- name: cdr-energy-monitor-ecosystem-health
  slug: cdr-energy-monitor-ecosystem-health
  url: https://artifacts.apis.io/cdr-energy/skills/cdr-energy-monitor-ecosystem-health.md
- name: cdr-energy-onboard-as-data-recipient
  slug: cdr-energy-onboard-as-data-recipient
  url: https://artifacts.apis.io/cdr-energy/skills/cdr-energy-onboard-as-data-recipient.md
slug: cdr-energy
tags:
- Energy
- Australia
- Utilities
- Electricity
- Consumer Data Right
- Open Energy
- Smart Metering
- DER
- Energy Markets
- Regulations
- Government
- Open Data
website: https://www.cdr.gov.au/
---
