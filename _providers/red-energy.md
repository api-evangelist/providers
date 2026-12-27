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
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Red Energy Agentic Access
  operation_count: 27
  slug: red-energy-agentic-access
  summary_line: 27 operations
api_count: 2
apis:
- baseURL: https://mtls.dh.example.com/cds-au/v1
  baseurl_source: spec
  description: Data Holder Customer endpoints. Contract is the Consumer Data Standards (Data Standards Body, dsb.gov.au) specification that Red Energy implements as a CDR energy data holder (CDR Register brand 39230
  name: Red Energy Data Holder Customers API
  phrasing_intents:
  - id: getCustomer
    intent: Get basic customer information
    question: What basic information is available about the customer who authorised my session?
  - id: getCustomerDetail
    intent: Get detailed customer information
    question: Can I get the full personal details of the customer who authorised my session?
  phrasing_ops: 2
  slug: red-energy-data-holder-customers-api
- baseURL: https://public.cdr.redenergy.com.au/cds-au/v1
  baseurl_source: declared
  description: Data Holder Operations endpoints. Contract is the Consumer Data Standards (Data Standards Body, dsb.gov.au) specification that Red Energy implements as a CDR energy data holder (CDR Register brand 392
  name: Red Energy Data Holder Operations API
  phrasing_intents:
  - id: getOutages
    intent: List scheduled outages
    question: When are the scheduled outages for the data holder?
  - id: getStatus
    intent: Check the data holder's health status
    question: Is the data holder up and running?
  phrasing_ops: 2
  slug: red-energy-data-holder-operations-api
- baseURL: https://mtls.dh.example.com/cds-au/v1
  baseurl_source: spec
  description: Distributed Energy Resource endpoints. Contract is the Consumer Data Standards (Data Standards Body, dsb.gov.au) specification that Red Energy implements as a CDR energy data holder (CDR Register bran
  name: Red Energy Distributed Energy Resources API
  phrasing_intents:
  - id: listElectricityDERBulk
    intent: Get DER data for all my service points
    question: How do I pull distributed energy resource data for every service point I own?
  - id: listElectricityDERForSpecificServicePoints
    intent: Get DER data for selected service points
    question: Can I request DER data for a specific set of service points by ID?
  - id: getElectricityDERForServicePoint
    intent: Get DER data for one service point
    question: How do I get distributed energy data for a single service point?
  phrasing_ops: 3
  slug: red-energy-distributed-energy-resources-api
- baseURL: https://mtls.dh.example.com/cds-au/v1
  baseurl_source: spec
  description: 'Electricity Service Point endpoints. Contract is the Consumer Data Standards (Data Standards Body, dsb.gov.au) specification that Red Energy implements as a CDR energy data holder (CDR Register brand '
  name: Red Energy Electricity Service Points API
  phrasing_intents:
  - id: listElectricityServicePoints
    intent: List electricity service points
    question: Which electricity service points does the logged-in customer own?
  - id: getElectricityServicePointDetail
    intent: Get an electricity service point's details
    question: What standing information is held for one electricity service point?
  phrasing_ops: 2
  slug: red-energy-electricity-service-points-api
- baseURL: https://mtls.dh.example.com/cds-au/v1
  baseurl_source: spec
  description: Electricity Usage endpoints. Contract is the Consumer Data Standards (Data Standards Body, dsb.gov.au) specification that Red Energy implements as a CDR energy data holder (CDR Register brand 39230258
  name: Red Energy Electricity Usage API
  phrasing_intents:
  - id: listElectricityUsageBulk
    intent: Get electricity usage for all service points
    question: How do I pull electricity usage data for every service point on my account?
  - id: listElectricityUsageForServicePoints
    intent: Get electricity usage for specific service points
    question: How do I request usage for a list of service points I name?
  - id: getElectricityServicePointUsage
    intent: Get electricity usage for one service point
    question: How do I get electricity usage for a single service point?
  phrasing_ops: 3
  slug: red-energy-electricity-usage-api
- baseURL: https://mtls.dh.example.com/cds-au/v1
  baseurl_source: spec
  description: Energy Account Balance endpoints. Contract is the Consumer Data Standards (Data Standards Body, dsb.gov.au) specification that Red Energy implements as a CDR energy data holder (CDR Register brand 392
  name: Red Energy Account Balances API
  phrasing_intents:
  - id: listEnergyAccountBalancesBulk
    intent: Get balances for all energy accounts
    question: What is the current balance across every energy account?
  - id: listEnergyAccountBalancesSpecificAccounts
    intent: Get balances for selected energy accounts
    question: How do I get the current balance for a specific set of energy accounts?
  - id: getEnergyAccountBalance
    intent: Get the balance of one energy account
    question: What is the current balance of a single energy account?
  phrasing_ops: 3
  slug: red-energy-energy-account-balances-api
- baseURL: https://mtls.dh.example.com/cds-au/v1
  baseurl_source: spec
  description: Energy Account Billing endpoints. Contract is the Consumer Data Standards (Data Standards Body, dsb.gov.au) specification that Red Energy implements as a CDR energy data holder (CDR Register brand 392
  name: Red Energy Account Billing API
  phrasing_intents:
  - id: listEnergyAccountBillingBulk
    intent: Get billing transactions for all energy accounts
    question: How do I pull billing transactions for every energy account at once?
  - id: listEnergyAccountBillingForSpecificAccounts
    intent: Get billing for a list of energy accounts
    question: How do I fetch billing transactions for just a few energy accounts?
  - id: listEnergyAccountInvoicesBulk
    intent: Get invoices for all energy accounts
    question: How do I get the invoices for every energy account?
  - id: listEnergyInvoicesForSpecificAccounts
    intent: Get invoices for a list of energy accounts
    question: How do I fetch invoices for a specific set of energy accounts?
  - id: getBillingForEnergyAccount
    intent: Get billing transactions for one energy account
    question: How do I see the billing history for a single energy account?
  - id: getEnergyAccountInvoices
    intent: Get invoices for one energy account
    question: How do I see the invoices for a single energy account?
  phrasing_ops: 6
  slug: red-energy-energy-account-billing-api
- baseURL: https://mtls.dh.example.com/cds-au/v1
  baseurl_source: spec
  description: Energy Account endpoints. Contract is the Consumer Data Standards (Data Standards Body, dsb.gov.au) specification that Red Energy implements as a CDR energy data holder (CDR Register brand 39230258-a5
  name: Red Energy Accounts API
  phrasing_intents:
  - id: listEnergyAccounts
    intent: List energy accounts
    question: Which energy accounts does the customer hold?
  - id: getEnergyAccountDetail
    intent: Get an energy account's details
    question: What are the details of a specific energy account?
  - id: getEnergyAccountConcessions
    intent: Get concessions on an energy account
    question: What concessions or arrangements apply to an energy account?
  - id: getEnergyAccountPaymentSchedule
    intent: Get an energy account's payment schedule
    question: What is the agreed payment schedule for an energy account?
  phrasing_ops: 4
  slug: red-energy-energy-accounts-api
- baseURL: https://cdr.energymadeeasy.gov.au/red-energy/cds-au/v1
  baseurl_source: declared
  description: Energy Plan endpoints. Contract is the Consumer Data Standards (Data Standards Body, dsb.gov.au) specification that Red Energy implements as a CDR energy data holder (CDR Register brand 39230258-a56c-
  name: Red Energy Plans API
  phrasing_intents:
  - id: listEnergyPlans
    intent: List energy plans on offer
    question: What energy plans are currently available to customers?
  - id: getEnergyPlanDetail
    intent: Get details of one energy plan
    question: What does a specific energy plan include?
  phrasing_ops: 2
  slug: red-energy-energy-plans-api
arazzos:
- description: Check that Red Energy's CDR implementation is available, then list its published electricity plans and pull the full tariff detail for one of them. Every step is unauthenticated — no API key, no signu
  name: Compare Red Energy tariff plans
  slug: red-energy-compare-plans-workflow
artifact_total: 49
collections:
- collection_type: open
  name: CDR Common API
  slug: open-red-energy-cds-common
- collection_type: open
  name: CDR Energy API
  slug: open-red-energy-cds-energy
common:
- group: design
  href: https://artifacts.apis.io/red-energy/rules/red-energy-rules.yml
  title: ''
  type: Spectral
  url: rules/red-energy-rules.yml
- group: design
  href: https://artifacts.apis.io/red-energy/json-ld/red-energy-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/red-energy-context.jsonld
- group: design
  href: https://artifacts.apis.io/red-energy/vocabulary/red-energy-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/red-energy-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/red-energy/overlays/red-energy-data-holder-customers-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/red-energy-data-holder-customers-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/red-energy/hosts/red-energy-hosts.yml
  title: ''
  type: Hosts
  url: hosts/red-energy-hosts.yml
- group: build
  href: https://artifacts.apis.io/red-energy/integrations/red-energy-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/red-energy-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/red-energy/vendors/red-energy-vendors.yml
  title: ''
  type: Vendors
  url: vendors/red-energy-vendors.yml
- group: other
  href: https://artifacts.apis.io/red-energy/capabilities/red-energy-capability-edges.yml
  title: Red Energy Business Capability Map
  type: CapabilityMap
  url: capabilities/red-energy-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/red-energy/skills/red-energy-compare-energy-plans.md
  title: ''
  type: AgentSkill
  url: skills/red-energy-compare-energy-plans.md
- group: agent
  href: https://artifacts.apis.io/red-energy/skills/red-energy-check-cdr-availability.md
  title: ''
  type: AgentSkill
  url: skills/red-energy-check-cdr-availability.md
- group: agent
  href: https://artifacts.apis.io/red-energy/skills/red-energy-share-consumer-energy-data.md
  title: ''
  type: AgentSkill
  url: skills/red-energy-share-consumer-energy-data.md
- group: agent
  href: https://artifacts.apis.io/red-energy/agentic-access/red-energy-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/red-energy-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/red-energy/security/red-energy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/red-energy-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/red-energy/authentication/red-energy-authentication.yml
  title: Red Energy CDR authentication profile
  type: Authentication
  url: authentication/red-energy-authentication.yml
- group: auth
  href: https://artifacts.apis.io/red-energy/scopes/red-energy-scopes.yml
  title: CDR energy authorisation scopes
  type: OAuthScopes
  url: scopes/red-energy-scopes.yml
- group: design
  href: https://artifacts.apis.io/red-energy/conventions/red-energy-conventions.yml
  title: Red Energy CDR API conventions
  type: Conventions
  url: conventions/red-energy-conventions.yml
- group: design
  href: https://artifacts.apis.io/red-energy/errors/red-energy-problem-types.yml
  title: CDS error code catalogue
  type: ErrorCatalog
  url: errors/red-energy-problem-types.yml
- group: design
  href: https://artifacts.apis.io/red-energy/lifecycle/red-energy-lifecycle.yml
  title: Red Energy CDR lifecycle, versioning and service levels
  type: Lifecycle
  url: lifecycle/red-energy-lifecycle.yml
- group: operate
  title: CDR Get Status endpoint (machine-readable status surface)
  type: StatusPage
  url: https://public.cdr.redenergy.com.au/cds-au/v1/discovery/status
- group: operate
  title: CDS Endpoint Version Schedule (deprecation and retirement policy)
  type: Deprecation
  url: https://consumerdatastandardsaustralia.github.io/standards/#endpoint-version-schedule
- group: operate
  title: CDS Future Dated Obligations
  type: Roadmap
  url: https://consumerdatastandardsaustralia.github.io/standards/#future-dated-obligations
- group: operate
  href: https://artifacts.apis.io/red-energy/changelog/red-energy-changelog.yml
  title: Consumer Data Standards changelog
  type: ChangeLog
  url: changelog/red-energy-changelog.yml
- group: operate
  href: https://artifacts.apis.io/red-energy/rate-limits/red-energy-rate-limits.yml
  title: CDS traffic thresholds and velocity limits
  type: RateLimits
  url: rate-limits/red-energy-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/red-energy/conformance/red-energy-conformance.yml
  title: Standards conformance, verified and asserted
  type: Conformance
  url: conformance/red-energy-conformance.yml
- group: auth
  title: Red Energy Consumer Data Right Policy
  type: Compliance
  url: https://www.redenergy.com.au/docs/Red-Energy-Consumer-Data-Right-Policy.pdf
- group: design
  href: https://artifacts.apis.io/red-energy/data-model/red-energy-data-model.yml
  title: CDR energy entity graph
  type: DataModel
  url: data-model/red-energy-data-model.yml
- group: build
  href: https://artifacts.apis.io/red-energy/packages/red-energy-packages.yml
  title: Package registry search results and CDR ecosystem tooling
  type: Packages
  url: packages/red-energy-packages.yml
- group: agent
  href: https://artifacts.apis.io/red-energy/mcp/red-energy-mcp.yml
  title: Candidate MCP tool set derived from the CDR specs
  type: X-MCPServerCandidate
  url: mcp/red-energy-mcp.yml
- group: build
  href: https://artifacts.apis.io/red-energy/mcp/red-energy-tool-crosswalk.yml
  title: MCP tool to OpenAPI operation crosswalk
  type: ToolCrosswalk
  url: mcp/red-energy-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/red-energy/skills/_index.yml
  title: Packaged agent skills for the Red Energy CDR surface
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/red-energy/examples/
  title: Live request/response captures, 2026-07-27
  type: Examples
  url: examples/
- group: agent
  href: https://artifacts.apis.io/red-energy/llms/red-energy-llms.txt
  title: Generated llms.txt
  type: LLMsTxt
  url: llms/red-energy-llms.txt
- group: design
  href: https://artifacts.apis.io/red-energy/arazzo/red-energy-compare-plans-workflow.yml
  title: Compare Red Energy tariff plans
  type: Arazzo
  url: arazzo/red-energy-compare-plans-workflow.yml
- group: company
  title: ''
  type: Website
  url: https://www.redenergy.com.au/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/red-energy
- group: operate
  title: ''
  type: Status
  url: https://public.cdr.redenergy.com.au/cds-au/v1/discovery/status
- group: start
  title: ''
  type: Registry
  url: https://api.cdr.gov.au/cdr-register/v1/energy/data-holders/brands/summary
- group: docs
  title: ''
  type: Documentation
  url: https://consumerdatastandardsaustralia.github.io/standards/
- group: docs
  title: ''
  type: APIReference
  url: https://consumerdatastandardsaustralia.github.io/standards/#energy-apis
- group: operate
  title: Red Energy Contact Us
  type: Support
  url: https://www.redenergy.com.au/contactus/
- group: operate
  title: Red Energy Help Centre
  type: HelpCenter
  url: https://www.redenergy.com.au/help-centre/
- group: commercial
  title: Red Energy energy plans
  type: Pricing
  url: https://www.redenergy.com.au/products/
- group: start
  title: Red Energy MyAccount registration
  type: SignUp
  url: https://myaccount.redenergy.com.au/registration
- group: start
  title: Red Energy MyAccount
  type: Login
  url: https://myaccount.redenergy.com.au/
- group: commercial
  title: Red Energy Terms and Conditions
  type: TermsOfService
  url: https://www.redenergy.com.au/terms-and-conditions/
- group: commercial
  title: Red Energy Privacy Policy
  type: PrivacyPolicy
  url: https://www.redenergy.com.au/privacy-policy/index.html
- group: other
  title: Snowy Hydro Ltd
  type: Owner
  url: https://www.snowyhydro.com.au/retail/
created: '2026-07-27'
description: 'Red Energy Pty Ltd (ABN 60 107 479 372) is an Australian electricity and gas retailer, wholly owned by Snowy Hydro Ltd, that supplies more than a million residential and business customers across New South Wales, Victoria, Queensland, South Australia and the ACT from a Richmond, Victoria base. It sits on the retail end of the National Electricity Market value chain: Snowy Hydro generates, the distribution network businesses own the poles and wires, AEMO operates the market and holds metering data, and Red Energy owns the customer, the tariff and the bill. Its API posture is entirely a product of statute rather than product strategy. Red Energy publishes no developer portal, no self-serve API programme and no proprietary specification - developer., api., docs. and data. subdomains do not resolve, and redenergy.com.au itself sits behind a Cloudflare bot challenge that returns HTTP 403 to any non-browser client. What it does have is a real, verified Consumer Data Right implementation:
  it is a designated CDR energy data holder listed on the CDR Register with the public base URI https://public.cdr.redenergy.com.au, which serves the Consumer Data Standards discovery endpoints live with correct x-v version negotiation, while 1,705 Red Energy branded plans are published anonymously through the Australian Energy Regulator''s Energy Made Easy CDR host. The split is the story - open, standardised, anonymous product reference data on one side, and consumer usage, billing and account data available only to accredited CDR data recipients with the customer''s consent on the other, with nothing at all in between.'
examples:
- key_count: 7
  name: Red Energy Error Missing X V Example
  slug: red-energy-error-missing-x-v-example
- key_count: 7
  name: Red Energy Error Plan Not Found Example
  slug: red-energy-error-plan-not-found-example
- key_count: 7
  name: Red Energy Error Unsupported Version Example
  slug: red-energy-error-unsupported-version-example
- key_count: 7
  name: Red Energy Get Energy Plan Detail Example
  slug: red-energy-get-energy-plan-detail-example
- key_count: 7
  name: Red Energy Get Outages Example
  slug: red-energy-get-outages-example
- key_count: 7
  name: Red Energy Get Status Example
  slug: red-energy-get-status-example
- key_count: 7
  name: Red Energy List Energy Plans Example
  slug: red-energy-list-energy-plans-example
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/red-energy.png
json_schemas:
- name: EnergyAccountDetailResponseV4
  property_count: 3
  slug: red-energy-energy-account-detail-response-v4
- name: EnergyAccountListResponseV2
  property_count: 3
  slug: red-energy-energy-account-list-response-v2
- name: EnergyBalanceListResponse
  property_count: 3
  slug: red-energy-energy-balance-list-response
- name: EnergyBalanceResponse
  property_count: 3
  slug: red-energy-energy-balance-response
- name: EnergyBillingListResponseV3
  property_count: 3
  slug: red-energy-energy-billing-list-response-v3
- name: EnergyConcessionsResponse
  property_count: 3
  slug: red-energy-energy-concessions-response
- name: EnergyDerDetailResponse
  property_count: 3
  slug: red-energy-energy-der-detail-response
- name: EnergyDerListResponse
  property_count: 3
  slug: red-energy-energy-der-list-response
- name: EnergyInvoiceListResponse
  property_count: 3
  slug: red-energy-energy-invoice-list-response
- name: EnergyPaymentScheduleResponse
  property_count: 3
  slug: red-energy-energy-payment-schedule-response
- name: EnergyPlanListResponse
  property_count: 3
  slug: red-energy-energy-plan-list-response
- name: EnergyPlanResponseV3
  property_count: 3
  slug: red-energy-energy-plan-response-v3
- name: EnergyServicePointDetailResponseV2
  property_count: 3
  slug: red-energy-energy-service-point-detail-response-v2
- name: EnergyServicePointListResponseV2
  property_count: 3
  slug: red-energy-energy-service-point-list-response-v2
- name: EnergyUsageListResponse
  property_count: 3
  slug: red-energy-energy-usage-list-response
- name: ResponseCommonCustomerDetailV2
  property_count: 3
  slug: red-energy-response-common-customer-detail-v2
- name: ResponseCommonCustomer
  property_count: 3
  slug: red-energy-response-common-customer
- name: ResponseCommonDiscoveryStatus
  property_count: 3
  slug: red-energy-response-common-discovery-status
- name: ResponseDiscoveryOutagesList
  property_count: 3
  slug: red-energy-response-discovery-outages-list
jsonld:
- class_count: 120
  name: Red Energy Context
  property_count: 299
  slug: red-energy-context
layout: provider
modified: '2026-10-21'
name: Red Energy
nav: Providers
network: true
overview: 'Red Energy publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Data Holder Customers API, Data Holder Operations API, Distributed Energy Resources API, and 6 more. Tagged areas include Energy, Australia, Utilities, Electricity, and Gas.


  The Red Energy catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Red Energy''s developer surface includes authentication, changelog, code examples, status page, documentation, API reference, support, and 40 more developer resources.'
plans:
- name: Red Energy Plans Pricing
  plan_count: 0
  slug: red-energy-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 15
  name: Red Energy Rate Limits
  slug: red-energy-rate-limits
rules:
- authorship: generated
  effective_rule_count: 57
  extends:
  - spectral:oas
  name: Red Energy API Rules
  rule_count: 16
  severity_counts:
    error: 15
    hint: 0
    info: 1
    warn: 0
  slug: red-energy-rules
scopes:
- name: Red Energy Scopes
  scope_count: 11
  slug: red-energy-scopes
  summary_line: 11 scopes · authorizationCode
score:
  band: developing
  composite: 53.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.28
      facet: regulatory
      mean: 13.2
      score: 28.4
      weight: 0.15
    base: 51.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.86
  coverage:
    artifact_dirs: 37
    catalog_earned: 69.0
    catalog_earned_first_party: 12.0
    catalog_gap: 46.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 33.3
    contract_quality: 73.8
    developer_ergonomics: 34.3
    discoverability: 57.1
    operational_transparency: 61.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 53.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 28.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/red-energy/red-energy-2026-10-11T193404.png
security:
- kind: authentication
  name: Red Energy Authentication
  slug: red-energy-authentication
  summary_line: none/oauth2/openIdConnect/mutualTLS · 4 schemes
- kind: domain-security
  name: Red Energy Domain Security
  slug: red-energy-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
skill_count: 3
skills:
- name: red-energy-check-cdr-availability
  slug: red-energy-check-cdr-availability
  url: https://artifacts.apis.io/red-energy/skills/red-energy-check-cdr-availability.md
- name: red-energy-compare-energy-plans
  slug: red-energy-compare-energy-plans
  url: https://artifacts.apis.io/red-energy/skills/red-energy-compare-energy-plans.md
- name: red-energy-share-consumer-energy-data
  slug: red-energy-share-consumer-energy-data
  url: https://artifacts.apis.io/red-energy/skills/red-energy-share-consumer-energy-data.md
slug: red-energy
tags:
- Energy
- Australia
- Utilities
- Electricity
- Gas
- Energy Retail
- Consumer Data Right
- CDR
- Product Reference Data
- Smart Metering
- Open Data
website: https://www.redenergy.com.au/
---
