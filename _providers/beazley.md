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
  score: 31.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 0
  name: Beazley Agentic Access
  operation_count: 39
  slug: beazley-agentic-access
  summary_line: 39 operations · 13 acting
api_count: 14
apis:
- baseURL: https://api.beazley.com/riskcapture/v2
  baseurl_source: declared
  description: The Audit API from Beazley — 2 operation(s) for audit.
  name: Beazley Audit API
  phrasing_intents:
  - id: 5893134739845516588448cb
    intent: Get unique audit lookup values for a column
    question: What action values have compliance checks been run for?
  - id: 5893134739845516588448cd
    intent: Get a compliance audit entry
    question: What happened in a specific compliance audit?
  phrasing_ops: 2
  slug: beazley-audit-api
- baseURL: https://api.beazley.com/riskcapture/v2
  baseurl_source: declared
  description: The Check API from Beazley — 1 operation(s) for check.
  name: Beazley Check API
  phrasing_intents:
  - id: 5893134739845516588448c8
    intent: Run a compliance check
    question: Is a broker's license valid for a new business quote?
  phrasing_ops: 1
  slug: beazley-check-api
- baseURL: https://api.beazley.com/riskcapture/v2
  baseurl_source: declared
  description: The Contacts API from Beazley — 4 operation(s) for contacts.
  name: Beazley Contacts API
  phrasing_intents:
  - id: 561e208f8097920ed881e636
    intent: Create a contact
    question: How do I add a new contact for a provider?
  - id: 561e208f8097920ed881e637
    intent: Update a contact
    question: How do I edit an existing contact?
  - id: 561e208f8097920ed881e638
    intent: Get a contact
    question: How do I look up one contact by ID?
  - id: 561e208f8097920ed881e639
    intent: List contacts
    question: Which contacts do I have for a provider?
  phrasing_ops: 4
  slug: beazley-contacts-api
- baseURL: https://api.beazley.com/riskcapture/v2
  baseurl_source: declared
  description: The Currencies API from Beazley — 1 operation(s) for currencies.
  name: Beazley Currencies API
  phrasing_intents:
  - id: 56d088f797fe1e081ca252ec
    intent: List supported currencies
    question: Which currencies can I exchange between?
  phrasing_ops: 1
  slug: beazley-currencies-api
- baseURL: https://api.beazley.com/riskcapture/v2
  baseurl_source: declared
  description: The Cyber API from Beazley — 1 operation(s) for cyber.
  name: Beazley Cyber API
  phrasing_intents:
  - id: 5804a8ff8097920fbc0ae7ea
    intent: Get a cyber risk rating
    question: How do I get a cyber risk rating for a company?
  phrasing_ops: 1
  slug: beazley-cyber-api
- baseURL: https://api.beazley.com/riskcapture/v2
  baseurl_source: declared
  description: The Definitions API from Beazley — 2 operation(s) for definitions.
  name: Beazley Definitions API
  phrasing_intents:
  - id: 596757de398455123cd32ae7
    intent: Look up an insurance term's definition
    question: What does a specific insurance term mean?
  - id: 596872adc8b9bbc2a3352428
    intent: Submit terms for definitions
    question: Can I send a list of terms to get definitions for?
  - id: 5971dd5476b7b3f0e01a426f
    intent: List all definitions
    question: What definitions are in the policy dictionary?
  phrasing_ops: 3
  slug: beazley-definitions-api
- baseURL: https://api.beazley.com/riskcapture/v2
  baseurl_source: declared
  description: The Health API from Beazley — 1 operation(s) for health.
  name: Beazley Health API
  phrasing_intents:
  - id: 5893134739845516588448cc
    intent: Run a system health check
    question: Is the validation engine and database up?
  phrasing_ops: 1
  slug: beazley-health-api
- baseURL: https://api.beazley.com/riskcapture/v2
  baseurl_source: declared
  description: The Lockstate API from Beazley — 1 operation(s) for lockstate.
  name: Beazley Lockstate API
  phrasing_intents:
  - id: 554a0e3f8097920d90ff4e34
    intent: Get a lock state
    question: What is the current lock state of a record?
  - id: 554a108d8097920d90ff4e36
    intent: Update a lock state
    question: How do I change the lock state of a record?
  phrasing_ops: 2
  slug: beazley-lockstate-api
- baseURL: https://api.beazley.com/riskcapture/v2
  baseurl_source: declared
  description: The Microsites API from Beazley — 3 operation(s) for microsites.
  name: Beazley Microsites API
  phrasing_intents:
  - id: 561e208f8097920ed881e63a
    intent: List contacts for a microsite
    question: Who are the contacts listed on a broker's microsite?
  - id: 561e208f8097920ed881e63c
    intent: List microsites
    question: How do I find the microsites for a broker or insured provider?
  - id: 561e208f8097920ed881e640
    intent: List organisations on a microsite
    question: Which organisations are listed on a microsite?
  phrasing_ops: 3
  slug: beazley-microsites-api
- baseURL: https://api.beazley.com/riskcapture/v2
  baseurl_source: declared
  description: The Organisations API from Beazley — 4 operation(s) for organisations.
  name: Beazley Organisations API
  phrasing_intents:
  - id: 561e208f8097920ed881e63b
    intent: List contacts of an organisation
    question: Who are the contacts for a broker organisation?
  - id: 561e208f8097920ed881e63d
    intent: Update an organisation
    question: Can I update a broker organisation's details?
  - id: 561e208f8097920ed881e63e
    intent: Get an organisation
    question: What are the details of a broker organisation?
  - id: 561e208f8097920ed881e63f
    intent: Search broker organisations
    question: Which broker organisations match a domain?
  - id: 57236b6697fe1e136834c547
    intent: Add a sub-organisation
    question: How do I add a sub-organisation under a broker?
  phrasing_ops: 5
  slug: beazley-organisations-api
- baseURL: https://api.beazley.com/riskcapture/v2
  baseurl_source: declared
  description: The People API from Beazley — 5 operation(s) for people.
  name: Beazley People API
  phrasing_intents:
  - id: 54e21d5297fe1e08786b4f2d
    intent: List people profiles
    question: Who works in a particular division?
  - id: 54e21d5297fe1e08786b4f2e
    intent: Get a people profile
    question: What are the details of one employee?
  - id: 54e21d5297fe1e08786b4f2f
    intent: Get a people profile picture
    question: Can I fetch an employee's profile photo by ID?
  - id: 5502bd2980979213687779a2
    intent: List recently deleted people
    question: Who was deleted from the people directory recently?
  - id: 5720682580979201c899e68d
    intent: Get a people profile picture by email
    question: Can I get an employee's profile photo using their email?
  phrasing_ops: 5
  slug: beazley-people-api
- baseURL: https://api.beazley.com/riskcapture/v2
  baseurl_source: declared
  description: The Ping API from Beazley — 1 operation(s) for ping.
  name: Beazley Ping API
  phrasing_intents:
  - id: 561e208f8097920ed881e641
    intent: Ping the API to confirm connectivity
    question: How do I check that I can reach the Beazley API?
  phrasing_ops: 1
  slug: beazley-ping-api
- baseURL: https://api.beazley.com/riskcapture/v2
  baseurl_source: declared
  description: The Products API from Beazley — 1 operation(s) for products.
  name: Beazley Products API
  phrasing_intents:
  - id: 59675c4259efa7b3b8c0fa3b
    intent: Look up products by keyword
    question: What products are available for a given keyword?
  phrasing_ops: 1
  slug: beazley-products-api
- baseURL: https://api.beazley.com/riskcapture/v2
  baseurl_source: declared
  description: The Providers API from Beazley — 1 operation(s) for providers.
  name: Beazley Providers API
  phrasing_intents:
  - id: 56d088f797fe1e081ca252eb
    intent: List currency exchange providers
    question: Which providers are available for currency exchange rates?
  phrasing_ops: 1
  slug: beazley-providers-api
- baseURL: https://api.beazley.com/riskcapture/v2
  baseurl_source: declared
  description: The Rates API from Beazley — 1 operation(s) for rates.
  name: Beazley Rates API
  phrasing_intents:
  - id: 56d088f797fe1e081ca252ea
    intent: Get exchange rates between currencies
    question: What is the exchange rate from USD to EUR?
  phrasing_ops: 1
  slug: beazley-rates-api
- baseURL: https://api.beazley.com/riskcapture/v2
  baseurl_source: declared
  description: The Report API from Beazley — 1 operation(s) for report.
  name: Beazley Report API
  phrasing_intents:
  - id: 5893134739845516588448ca
    intent: Run a compliance audit report
    question: Which compliance checks have been run on a product line?
  phrasing_ops: 1
  slug: beazley-report-api
- baseURL: https://api.beazley.com/riskcapture/v2
  baseurl_source: declared
  description: The Risks API from Beazley — 2 operation(s) for risks.
  name: Beazley Risks API
  phrasing_intents:
  - id: 5538d88d97fe1e0ff06f4248
    intent: Get a risk record
    question: How do I look up a risk record by its id?
  - id: 5538d88d97fe1e0ff06f424a
    intent: Update a risk record
    question: How do I update an existing risk record?
  - id: 5538d88d97fe1e0ff06f4249
    intent: Create a risk record
    question: How do I add a new risk record to the Record of Risk?
  phrasing_ops: 3
  slug: beazley-risks-api
- baseURL: https://api.beazley.com/riskcapture/v2
  baseurl_source: declared
  description: The Search API from Beazley — 1 operation(s) for search.
  name: Beazley Search API
  phrasing_intents:
  - id: 5893134739845516588448c9
    intent: Search compliance entities
    question: How do I find broker agencies or contacts for compliance checks?
  phrasing_ops: 1
  slug: beazley-search-api
- baseURL: https://api.beazley.com/riskcapture/v2
  baseurl_source: declared
  description: The Faqs API from Beazley — 2 operation(s) for faqs.
  name: Beazley Faqs API
  phrasing_intents:
  - id: 59675bb966f3f16555c931b0
    intent: List frequently asked questions
    question: What are the most common questions about Beazley insurance?
  - id: 5972212f109c6c8fce68fc40
    intent: Get an FAQ by intent
    question: Can I find one FAQ by its intent name?
  phrasing_ops: 2
  slug: beazley-faqs-api
artifact_total: 62
collections:
- collection_type: open
  name: About Beazley (Sandbox)
  slug: open-beazley-about-beazley-sandbox
- collection_type: open
  name: About Beazley
  slug: open-beazley-about-beazley
- collection_type: open
  name: Broker and Insured Marketing Data v2 (Sandbox)
  slug: open-beazley-broker-and-insured-marketing-data-v2-sandbox
- collection_type: open
  name: Broker and Insured Marketing Data v2
  slug: open-beazley-broker-and-insured-marketing-data-v2
- collection_type: open
  name: Compliance Web API
  slug: open-beazley-compliance-web-api
- collection_type: open
  name: Currency Exchange (Sandbox)
  slug: open-beazley-currency-exchange-sandbox
- collection_type: open
  name: Currency Exchange
  slug: open-beazley-currency-exchange
- collection_type: open
  name: 'Data Capture: Quote and Risk Data (Sandbox)'
  slug: open-beazley-data-capture-quote-and-risk-data-sandbox
- collection_type: open
  name: 'Data Capture: Quote and Risk Data v2 (Sandbox)'
  slug: open-beazley-data-capture-quote-and-risk-data-v2-sandbox
- collection_type: open
  name: 'Data Capture: Quote and Risk Data v2'
  slug: open-beazley-data-capture-quote-and-risk-data-v2
- collection_type: open
  name: 'Data Capture: Quote and Risk Data v3 (pre-release)'
  slug: open-beazley-data-capture-quote-and-risk-data-v3-pre-release
- collection_type: open
  name: 'Data Capture: Quote and Risk Data'
  slug: open-beazley-data-capture-quote-and-risk-data
- collection_type: open
  name: Fast Reader
  slug: open-beazley-fast-reader
- collection_type: open
  name: Simple Raters
  slug: open-beazley-simple-raters
common:
- group: other
  href: https://artifacts.apis.io/beazley/capabilities/beazley-capability-edges.yml
  title: Beazley Business Capability Map
  type: CapabilityMap
  url: capabilities/beazley-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/beazley/overlays/beazley-data-capture-v2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/beazley-data-capture-v2-overlay.yaml
- group: other
  href: https://artifacts.apis.io/beazley/overlays/beazley-data-capture-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/beazley-data-capture-v1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/beazley/overlays/beazley-data-capture-v3-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/beazley-data-capture-v3-overlay.yaml
- group: other
  href: https://artifacts.apis.io/beazley/overlays/beazley-compliance-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/beazley-compliance-overlay.yaml
- group: other
  href: https://artifacts.apis.io/beazley/overlays/beazley-marketing-v2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/beazley-marketing-v2-overlay.yaml
- group: other
  href: https://artifacts.apis.io/beazley/overlays/beazley-currency-exchange-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/beazley-currency-exchange-overlay.yaml
- group: other
  href: https://artifacts.apis.io/beazley/overlays/beazley-about-beazley-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/beazley-about-beazley-overlay.yaml
- group: other
  href: https://artifacts.apis.io/beazley/overlays/beazley-fast-reader-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/beazley-fast-reader-overlay.yaml
- group: other
  href: https://artifacts.apis.io/beazley/overlays/beazley-simple-raters-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/beazley-simple-raters-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/beazley/agentic-access/beazley-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/beazley-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/beazley/security/beazley-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/beazley-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/beazley/authentication/beazley-authentication.yml
  title: ''
  type: Authentication
  url: authentication/beazley-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.beazley.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.beazley.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.beazley.com/apis
- group: docs
  title: API catalog
  type: APIReference
  url: https://developer.beazley.com/apis
- group: start
  title: ''
  type: SignUp
  url: https://developer.beazley.com/signup
- group: other
  title: ''
  type: SignIn
  url: https://developer.beazley.com/signin
- group: commercial
  title: ''
  type: Plans
  url: https://developer.beazley.com/products
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developer.beazley.com/products
- group: start
  title: Broker Centre
  type: BrokerPortal
  url: https://www.beazley.com/en-us/broker-centre
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/beazley
- group: other
  title: API Contact
  type: Email
  url: mailto:ITArchitecture@Beazley.com
- group: agent
  href: https://artifacts.apis.io/beazley/mcp/beazley-mcp.yml
  title: Beazley candidate MCP tool manifest
  type: X-MCPServerCandidate
  url: mcp/beazley-mcp.yml
- group: build
  href: https://artifacts.apis.io/beazley/mcp/beazley-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/beazley-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/beazley/llms/beazley-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/beazley-llms.txt
- group: agent
  href: https://artifacts.apis.io/beazley/skills/_index.yml
  title: Beazley Agent Skills
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/beazley/conventions/beazley-conventions.yml
  title: ''
  type: Conventions
  url: conventions/beazley-conventions.yml
- group: design
  href: https://artifacts.apis.io/beazley/errors/beazley-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/beazley-problem-types.yml
- group: design
  href: https://artifacts.apis.io/beazley/lifecycle/beazley-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/beazley-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/beazley/conformance/beazley-conformance.yml
  title: ''
  type: Conformance
  url: conformance/beazley-conformance.yml
- group: design
  href: https://artifacts.apis.io/beazley/data-model/beazley-data-model.yml
  title: ''
  type: DataModel
  url: data-model/beazley-data-model.yml
- group: start
  href: https://artifacts.apis.io/beazley/sandbox/beazley-sandbox.yml
  title: Beazley sandbox environments
  type: Sandbox
  url: sandbox/beazley-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/beazley/rate-limits/beazley-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/beazley-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/beazley/plans/beazley-plans.yml
  title: Beazley APIM products
  type: Plans
  url: plans/beazley-plans.yml
- group: auth
  href: https://artifacts.apis.io/beazley/security/beazley-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/beazley-trust-center.yml
- group: auth
  title: Beazley Security trust centre
  type: Compliance
  url: https://trust.beazley.security/
- group: build
  title: Beazley Group on GitHub
  type: GitHubOrganization
  url: https://github.com/beazley
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.beazley.com/en-us/privacy-and-cookies-statements/
- group: commercial
  title: ''
  type: LegalInformation
  url: https://www.beazley.com/en-us/legal-information-en/
- group: operate
  title: API support
  type: Support
  url: mailto:ITArchitecture@Beazley.com
- group: operate
  title: ''
  type: Contact
  url: https://www.beazley.com/en-us/contact-us/
- group: company
  title: ''
  type: News
  url: https://www.beazley.com/en-us/news-and-events/
- group: commercial
  href: https://artifacts.apis.io/beazley/terms/beazley-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/beazley-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/beazley/privacy/beazley-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/beazley-privacy-policy.yml
created: '2026-07-25'
description: Beazley plc is a London-headquartered specialty insurer and one of the largest managing agents at Lloyd's of London, underwriting through Lloyd's syndicates alongside US admitted and surplus lines carriers and a European company platform. Its book is specialty property and casualty — cyber and technology risks (where it is a global market leader), professional indemnity, management liability and directors and officers, marine, political risk, contingency, environmental, healthcare and property. Its home market is the United Kingdom, where there is no open-insurance mandate; the only market-wide data and API modernization effort is the Lloyd's Blueprint Two programme, and Beazley sat on the closed beta group that tested Lloyd's ACORD-based Core Data Record. Unusually for a carrier, Beazley operates a real first-party developer portal at developer.beazley.com — an Azure API Management portal with self-serve account signup, a publicly browsable catalog of 14 published APIs across
  nine families, sandbox environments, and machine-readable OpenAPI 3.0.1 for every one of them. The APIs are partner-and-broker oriented rather than consumer facing — risk and quote data capture into Beazley's core Record of Risk systems, broker and insured marketing data, compliance validation, currency exchange, a cyber rater, and insurance-terms reference data. Every API is behind an Azure APIM subscription key and every product carries approvalRequired, so browsing and spec download are open but actually calling the gateway requires Beazley to approve the subscription. There is no ACORD, AL3 or IVANS reference anywhere in the portal or the specs, no webhook or event catalog, no GraphQL, and no bind, issue or FNOL endpoint — bind is done by brokers through the gated myBeazley quote-and-bind portal, not through the public API surface. Beazley is subject to a recommended all-cash offer from Zurich Insurance Group announced 2 March 2026.
finops:
- has_sources: true
  method: derived
  name: Beazley Finops
  primary_unit: ''
  service_category: ''
  slug: beazley-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
json_schemas:
- name: AuditEntry
  property_count: 7
  slug: beazley-audit-entry
- name: AuditLookupQuery
  property_count: 1
  slug: beazley-audit-lookup-query
- name: AuditLookupsPost200ApplicationJsonResponse
  property_count: 0
  slug: beazley-audit-lookups-post200-application-json-response
- name: AuditLookupsPost200ApplicationXmlResponse
  property_count: 0
  slug: beazley-audit-lookups-post200-application-xml-response
- name: AuditLookupsPost200TextJsonResponse
  property_count: 0
  slug: beazley-audit-lookups-post200-text-json-response
- name: AuditLookupsPost200TextXmlResponse
  property_count: 0
  slug: beazley-audit-lookups-post200-text-xml-response
- name: AuditQuery
  property_count: 3
  slug: beazley-audit-query
- name: AuditResult
  property_count: 4
  slug: beazley-audit-result
- name: ComplianceCheckQuery
  property_count: 2
  slug: beazley-compliance-check-query
- name: ComplianceCheckResult
  property_count: 7
  slug: beazley-compliance-check-result
- name: ComplianceSearchQuery
  property_count: 2
  slug: beazley-compliance-search-query
- name: ComplianceSearchResult
  property_count: 1
  slug: beazley-compliance-search-result
- name: HealthCheckQuery
  property_count: 1
  slug: beazley-health-check-query
- name: IHealthCheckResult
  property_count: 5
  slug: beazley-ihealth-check-result
- name: ManualPathsInvokeDefinitions_term_Get200ApplicationJsonResponse
  property_count: 0
  slug: beazley-manual-paths-invoke-definitions-term-get200-application-json-response
- name: request-manual
  property_count: 0
  slug: beazley-request-manual
jsonld:
- class_count: 15
  name: Beazley Context
  property_count: 41
  slug: beazley-context
layout: provider
modified: '2026-07-25'
name: Beazley
nav: Providers
network: true
overview: 'Beazley publishes 14 API contracts, indexed on the [APIs.io](https://apis.io/) network as 19 APIs, including Audit API, Check API, Contacts API, and 16 more. Tagged areas include Insurance, United Kingdom, Property and Casualty, Cyber Insurance, and Specialty Insurance.


  The Beazley catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Beazley''s developer surface includes authentication, documentation, API reference, signup flow, sandbox, support, product news, and 39 more developer resources.'
plans:
- name: Beazley Plans
  plan_count: 9
  slug: beazley-plans
random_paper: 28
rate_limits:
- limit_count: 9
  name: Beazley Rate Limits
  slug: beazley-rate-limits
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: Beazley API Rules
  rule_count: 40
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 2
  slug: beazley-rules
score:
  band: developing
  composite: 51.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.31
      facet: regulatory
      mean: 16.6
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.23
  coverage:
    artifact_dirs: 38
    catalog_earned: 79.5
    catalog_earned_first_party: 24.0
    catalog_gap: 35.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 2.0
  facets:
    access_clarity: 66.0
    contract_governance: 18.2
    contract_quality: 55.0
    developer_ergonomics: 50.6
    discoverability: 80.4
    operational_transparency: 33.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 49.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 19
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/beazley/beazley-2026-07-25T202607.png
security:
- kind: authentication
  name: Beazley Authentication
  slug: beazley-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Beazley Domain Security
  slug: beazley-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Beazley Trust Center
  slug: beazley-trust-center
  summary_line: ISO/IEC 27001, ISO/IEC 27701, SOC 2 Type 2
skill_count: 4
skills:
- name: Look up Beazley reference data (FX, people, insurance terms)
  slug: beazley-lookup-reference-data
  url: https://artifacts.apis.io/beazley/skills/beazley-lookup-reference-data.md
- name: Run a Beazley compliance check and pull its audit trail
  slug: beazley-run-compliance-check
  url: https://artifacts.apis.io/beazley/skills/beazley-run-compliance-check.md
- name: Submit quote and risk data to Beazley
  slug: beazley-submit-risk-capture
  url: https://artifacts.apis.io/beazley/skills/beazley-submit-risk-capture.md
- name: Sync broker and insured marketing data
  slug: beazley-sync-broker-marketing-data
  url: https://artifacts.apis.io/beazley/skills/beazley-sync-broker-marketing-data.md
slug: beazley
tags:
- Insurance
- United Kingdom
- Property and Casualty
- Cyber Insurance
- Specialty Insurance
- Lloyd's of London
- Underwriting
- Risk Data
- Carrier
website: https://www.beazley.com/
---
