---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 52.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 14
  human_in_the_loop: 1
  name: SAP Agentic Access
  operation_count: 33
  slug: sap-agentic-access
  summary_line: 33 operations · 14 acting · 1 human-in-the-loop
api_count: 3
apis:
- description: Human Capital Management APIs for employee central, recruiting, and talent management.
  name: SAP SuccessFactors API
  slug: sap-successfactors-api
- description: Procurement and supply chain APIs for sourcing, contracts, and supplier management.
  name: SAP Ariba APIs
  slug: sap-ariba-apis
- description: Integration APIs for connecting applications, data, and processes.
  name: SAP Cloud Platform Integration Suite
  slug: sap-cloud-platform-integration-suite
- description: E-commerce APIs for product catalog, cart, checkout, and order management.
  name: SAP Commerce Cloud API
  slug: sap-commerce-cloud-api
- description: APIs for business intelligence, planning, and predictive analytics.
  name: SAP Analytics Cloud API
  slug: sap-analytics-cloud-api
- description: APIs for travel and expense management including expense reporting, travel booking, and invoice processing.
  name: SAP Concur API
  slug: sap-concur-api
- description: Vendor management system APIs for managing external workers, contractors, and service providers.
  name: SAP Fieldglass API
  slug: sap-fieldglass-api
- description: Core platform APIs for managing accounts, entitlements, and services on SAP Business Technology Platform.
  name: SAP BTP Core Services API
  slug: sap-btp-core-services-api
- description: APIs for data warehousing, catalog access, and consumption of analytical and relational models.
  name: SAP Datasphere API
  slug: sap-datasphere-api
- description: Messaging APIs for event-driven architecture supporting AMQP, MQTT, and REST protocols.
  name: SAP Event Mesh API
  slug: sap-event-mesh-api
- description: APIs for centralizing and harmonizing master data across SAP and third-party applications.
  name: SAP Master Data Integration API
  slug: sap-master-data-integration-api
- description: APIs for process modeling, BPMN diagram management, and process governance automation.
  name: SAP Signavio Process Manager API
  slug: sap-signavio-process-manager-api
- description: CMIS-based APIs for document management including versioning, access control, and content storage on BTP.
  name: SAP Document Management Service API
  slug: sap-document-management-service-api
- description: APIs for building, managing, publishing, and monitoring API proxies within SAP Integration Suite.
  name: SAP Integration Suite API Management
  slug: sap-integration-suite-api-management
- description: REST APIs for marketing automation, customer engagement, and personalized campaign management across email, web, SMS, and mobile channels.
  name: SAP Emarsys Customer Engagement API
  slug: sap-emarsys-customer-engagement-api
- description: APIs for managing digital workplace experiences, integrating business applications into unified workpages, and administering work zone sites and content.
  name: SAP Build Work Zone API
  slug: sap-build-work-zone-api
- baseURL_template: https://{host}/sap/opu/odata/sap/API_BUSINESS_PARTNER
  baseurl_source: spec_template
  description: Business partner address management
  name: SAP Addresses API
  phrasing_intents:
  - id: listBusinessPartnerAddresses
    intent: List addresses for business partners
    question: Which addresses are stored for a business partner?
  phrasing_ops: 1
  slug: sap-addresses-api
- baseURL_template: https://api.ai.{region}.cfapps.{landscape}.hana.ondemand.com/v2
  baseurl_source: spec_template
  description: Model artifacts and dataset management
  name: SAP Artifacts API
  phrasing_intents:
  - id: listArtifacts
    intent: List AI artifacts in a resource group
    question: Which models and datasets are registered in my AI resource group?
  - id: createArtifact
    intent: Register a model or dataset artifact
    question: How do I register a new model so it can be deployed?
  phrasing_ops: 2
  slug: sap-artifacts-api
- baseURL_template: https://{server}:50000/b1s/v1
  baseurl_source: spec_template
  description: Login and session management
  name: SAP Authentication API
  phrasing_intents:
  - id: login
    intent: Log in to SAP Business One and get a session
    question: How do I authenticate against SAP Business One and get a session cookie?
  - id: logout
    intent: End the current SAP Business One session
    question: How do I log out of SAP Business One and invalidate my session cookie?
  phrasing_ops: 2
  slug: sap-authentication-api
- baseURL_template: https://{host}/sap/opu/odata/sap/API_BUSINESS_PARTNER
  baseurl_source: spec_template
  description: Business partner bank account details
  name: SAP Bank Accounts API
  phrasing_intents:
  - id: listBusinessPartnerBankAccounts
    intent: List bank accounts for business partners
    question: Which bank accounts are set up for a business partner?
  phrasing_ops: 1
  slug: sap-bank-accounts-api
- baseURL_template: https://api.ai.{region}.cfapps.{landscape}.hana.ondemand.com/v2
  baseurl_source: spec_template
  description: Execution and deployment configurations
  name: SAP Configurations API
  phrasing_intents:
  - id: listConfigurations
    intent: List execution and deployment configurations
    question: Which configurations exist for a scenario in my resource group?
  - id: createConfiguration
    intent: Create an execution or deployment configuration
    question: How do I create a configuration to run a scenario?
  phrasing_ops: 2
  slug: sap-configurations-api
- baseURL_template: https://api.ai.{region}.cfapps.{landscape}.hana.ondemand.com/v2
  baseurl_source: spec_template
  description: Model deployment and serving management
  name: SAP Deployments API
  phrasing_intents:
  - id: listDeployments
    intent: List model deployments
    question: Which models are deployed for serving in my resource group?
  - id: createDeployment
    intent: Deploy a model for serving
    question: How do I deploy a model so it can serve predictions?
  phrasing_ops: 2
  slug: sap-deployments-api
- baseURL_template: https://api.ai.{region}.cfapps.{landscape}.hana.ondemand.com/v2
  baseurl_source: spec_template
  description: Training execution lifecycle management
  name: SAP Executions API
  phrasing_intents:
  - id: listExecutions
    intent: List training executions
    question: Which training executions are running in my resource group?
  - id: createExecution
    intent: Start a training execution
    question: How do I kick off a new training run?
  - id: getExecution
    intent: Get a training execution
    question: What are the details of one training execution?
  - id: deleteExecution
    intent: Stop or delete a training execution
    question: How do I stop a training run that is still running?
  phrasing_ops: 4
  slug: sap-executions-api
- baseURL_template: https://{server}:50000/b1s/v1
  baseurl_source: spec_template
  description: AR and AP invoice management
  name: SAP Invoices API
  phrasing_intents:
  - id: listInvoices
    intent: List accounts receivable invoices
    question: Which customer invoices are outstanding?
  - id: createInvoice
    intent: Create an accounts receivable invoice
    question: How do I create a new customer invoice with line items?
  phrasing_ops: 2
  slug: sap-invoices-api
- baseURL_template: https://{server}:50000/b1s/v1
  baseurl_source: spec_template
  description: Product and item master data management
  name: SAP Items API
  phrasing_intents:
  - id: listItems
    intent: List items in the item master data
    question: What items are in our item master data?
  phrasing_ops: 1
  slug: sap-items-api
- baseURL_template: https://{server}:50000/b1s/v1
  baseurl_source: spec_template
  description: Financial journal entries and postings
  name: SAP Journal Entries API
  phrasing_intents:
  - id: listJournalEntries
    intent: List financial journal entries
    question: How do I pull journal entries from SAP Business One?
  - id: createJournalEntry
    intent: Post a financial journal entry
    question: How do I post a journal entry with debits and credits?
  phrasing_ops: 2
  slug: sap-journal-entries-api
- baseURL_template: https://{server}:50000/b1s/v1
  baseurl_source: spec_template
  description: Sales orders, purchase orders, and delivery management
  name: SAP Orders API
  phrasing_intents:
  - id: listOrders
    intent: List sales orders
    question: Which sales orders have I created?
  - id: createOrder
    intent: Create a sales order
    question: How do I create a new sales order for a customer?
  phrasing_ops: 2
  slug: sap-orders-api
- baseURL_template: https://{host}/sap/opu/odata/sap/API_BUSINESS_PARTNER
  baseurl_source: spec_template
  description: Business partner role assignments (customer, supplier)
  name: SAP Roles API
  phrasing_intents:
  - id: listBusinessPartnerRoles
    intent: List business partner role assignments
    question: Which business partners are set up as customers or suppliers?
  phrasing_ops: 1
  slug: sap-roles-api
- baseURL_template: https://api.ai.{region}.cfapps.{landscape}.hana.ondemand.com/v2
  baseurl_source: spec_template
  description: AI scenario definitions and metadata
  name: SAP Scenarios API
  phrasing_intents:
  - id: listScenarios
    intent: List AI scenarios in a resource group
    question: Which AI scenarios are available in my resource group?
  - id: listScenarioVersions
    intent: List versions of an AI scenario
    question: What versions exist for a given AI scenario?
  phrasing_ops: 2
  slug: sap-scenarios-api
- baseURL_template: https://{host}/sap/opu/odata/sap/API_BUSINESS_PARTNER
  baseurl_source: spec_template
  description: Business partner tax identification numbers
  name: SAP Tax Numbers API
  phrasing_intents:
  - id: listBusinessPartnerTaxNumbers
    intent: List tax numbers for business partners
    question: Which tax numbers are registered for a business partner?
  phrasing_ops: 1
  slug: sap-tax-numbers-api
- baseURL_template: https://{server}:50000/b1s/v1
  baseurl_source: spec_template
  description: Manage customers, vendors, and leads
  name: SAP Business Partners API
  phrasing_intents:
  - id: listBusinessPartners
    intent: List business partners in Business One
    question: Which customers, vendors and leads are in my SAP Business One system?
  - id: createBusinessPartner
    intent: Create a business partner in Business One
    question: How do I add a new customer or vendor to SAP Business One?
  - id: getBusinessPartner
    intent: Get a business partner in Business One
    question: What are the details of one business partner in SAP Business One?
  - id: updateBusinessPartner
    intent: Update a business partner in Business One
    question: How do I change a customer's phone number in SAP Business One?
  - id: listBusinessPartners
    intent: List business partners in S/4HANA Cloud
    question: Which business partner master records exist in S/4HANA Cloud?
  - id: createBusinessPartner
    intent: Create a business partner in S/4HANA Cloud
    question: How do I create a person or organization business partner in S/4HANA Cloud?
  - id: getBusinessPartner
    intent: Get a business partner in S/4HANA Cloud
    question: What are the details of one business partner in S/4HANA Cloud?
  - id: updateBusinessPartner
    intent: Update a business partner in S/4HANA Cloud
    question: How do I change a person's last name in S/4HANA Cloud?
  phrasing_ops: 8
  slug: sap-business-partners-api
artifact_total: 200
asyncapis:
- description: Event-driven messaging API for SAP Business Technology Platform supporting AMQP, MQTT, and REST protocols. Enables publish/subscribe patterns for business events across SAP and third-party application
  name: SAP Event Mesh Events
  slug: sap-event-mesh-asyncapi
collections:
- collection_type: postman
  name: SAP AI Core Addresses API
  slug: postman-sap-addresses-api
- collection_type: postman
  name: SAP AI Core Addresses Artifacts API
  slug: postman-sap-artifacts-api
- collection_type: postman
  name: SAP AI Core Addresses Authentication API
  slug: postman-sap-authentication-api
- collection_type: postman
  name: SAP AI Core Addresses Bank Accounts API
  slug: postman-sap-bank-accounts-api
- collection_type: postman
  name: SAP AI Core Addresses Business Partners API
  slug: postman-sap-business-partners-api
- collection_type: postman
  name: SAP AI Core Addresses Configurations API
  slug: postman-sap-configurations-api
- collection_type: postman
  name: SAP AI Core Addresses Deployments API
  slug: postman-sap-deployments-api
- collection_type: postman
  name: SAP AI Core Addresses Executions API
  slug: postman-sap-executions-api
- collection_type: postman
  name: SAP AI Core Addresses Invoices API
  slug: postman-sap-invoices-api
- collection_type: postman
  name: SAP AI Core Addresses Items API
  slug: postman-sap-items-api
- collection_type: postman
  name: SAP AI Core Addresses Journal Entries API
  slug: postman-sap-journal-entries-api
- collection_type: postman
  name: SAP AI Core Addresses Orders API
  slug: postman-sap-orders-api
- collection_type: postman
  name: SAP AI Core Addresses Roles API
  slug: postman-sap-roles-api
- collection_type: postman
  name: SAP AI Core Addresses Scenarios API
  slug: postman-sap-scenarios-api
- collection_type: postman
  name: SAP AI Core Addresses Tax Numbers API
  slug: postman-sap-tax-numbers-api
- collection_type: open
  name: SAP AI Core Addresses API
  slug: open-sap-addresses-api
- collection_type: open
  name: SAP AI Core API
  slug: open-sap-ai-core
- collection_type: open
  name: SAP AI Core Addresses Artifacts API
  slug: open-sap-artifacts-api
- collection_type: open
  name: SAP AI Core Addresses Authentication API
  slug: open-sap-authentication-api
- collection_type: open
  name: SAP AI Core Addresses Bank Accounts API
  slug: open-sap-bank-accounts-api
- collection_type: open
  name: SAP Business One Service Layer API
  slug: open-sap-business-one-service-layer
- collection_type: open
  name: SAP AI Core Addresses Business Partners API
  slug: open-sap-business-partners-api
- collection_type: open
  name: SAP AI Core Addresses Configurations API
  slug: open-sap-configurations-api
- collection_type: open
  name: SAP AI Core Addresses Deployments API
  slug: open-sap-deployments-api
- collection_type: open
  name: SAP AI Core Addresses Executions API
  slug: open-sap-executions-api
- collection_type: open
  name: SAP AI Core Addresses Invoices API
  slug: open-sap-invoices-api
- collection_type: open
  name: SAP AI Core Addresses Items API
  slug: open-sap-items-api
- collection_type: open
  name: SAP AI Core Addresses Journal Entries API
  slug: open-sap-journal-entries-api
- collection_type: open
  name: SAP AI Core Addresses Orders API
  slug: open-sap-orders-api
- collection_type: open
  name: SAP AI Core Addresses Roles API
  slug: open-sap-roles-api
- collection_type: open
  name: SAP S/4HANA Cloud Business Partner API
  slug: open-sap-s4hana-cloud-business-partner
- collection_type: open
  name: SAP AI Core Addresses Scenarios API
  slug: open-sap-scenarios-api
- collection_type: open
  name: SAP AI Core Addresses Tax Numbers API
  slug: open-sap-tax-numbers-api
common:
- group: build
  href: https://artifacts.apis.io/sap/cli/sap-cli.yml
  title: ''
  type: CLI
  url: cli/sap-cli.yml
- group: other
  href: https://artifacts.apis.io/sap/overlays/sap-addresses-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/sap-addresses-api-phrasing-overlay.yaml
- group: build
  href: https://artifacts.apis.io/sap/packages/sap-packages.yml
  title: ''
  type: Packages
  url: packages/sap-packages.yml
- group: design
  href: https://artifacts.apis.io/sap/rules/sap-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/sap-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/sap/rules/sap-rules.yml
  title: ''
  type: Spectral
  url: rules/sap-rules.yml
- group: design
  href: https://artifacts.apis.io/sap/rules/sap-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/sap-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/sap/rules/sap-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/sap-asyncapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/sap/json-ld/sap-s4hana-cloud-business-partner-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sap-s4hana-cloud-business-partner-context.jsonld
- group: design
  href: https://artifacts.apis.io/sap/json-ld/sap-business-one-service-layer-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sap-business-one-service-layer-context.jsonld
- group: design
  href: https://artifacts.apis.io/sap/json-ld/sap-ai-core-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sap-ai-core-context.jsonld
- group: design
  href: https://artifacts.apis.io/sap/vocabulary/sap-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sap-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/sap/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/sap/data-model/sap-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sap-data-model.yml
- group: auth
  href: https://artifacts.apis.io/sap/security/sap-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/sap-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/sap/errors/sap-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sap-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sap/conformance/sap-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sap-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sap/llms/sap-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sap-llms.txt
- group: other
  href: https://artifacts.apis.io/sap/a2a/sap-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/sap-a2a.yml
- group: auth
  href: https://artifacts.apis.io/sap/well-known/sap-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sap-support-security.txt
- group: auth
  href: https://artifacts.apis.io/sap/well-known/sap-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sap-security.txt
- group: auth
  href: https://artifacts.apis.io/sap/well-known/sap-sap-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sap-sap-security.txt
- group: auth
  href: https://artifacts.apis.io/sap/well-known/sap-partners-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sap-partners-security.txt
- group: auth
  href: https://artifacts.apis.io/sap/well-known/sap-partner-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sap-partner-security.txt
- group: auth
  href: https://artifacts.apis.io/sap/well-known/sap-learning-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sap-learning-security.txt
- group: auth
  href: https://artifacts.apis.io/sap/well-known/sap-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sap-help-security.txt
- group: auth
  href: https://artifacts.apis.io/sap/well-known/sap-developers-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sap-developers-security.txt
- group: auth
  href: https://artifacts.apis.io/sap/well-known/sap-community-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sap-community-security.txt
- group: auth
  href: https://artifacts.apis.io/sap/well-known/sap-accounts-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sap-accounts-security.txt
- group: agent
  href: https://artifacts.apis.io/sap/well-known/sap-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sap-well-known.yml
- group: other
  href: https://artifacts.apis.io/sap/hosts/sap-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sap-hosts.yml
- group: build
  href: https://artifacts.apis.io/sap/integrations/sap-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/sap-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/sap/vendors/sap-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sap-vendors.yml
- group: commercial
  href: https://artifacts.apis.io/sap/plans/sap-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sap-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/sap/rate-limits/sap-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sap-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/sap/finops/sap-finops.yml
  title: ''
  type: FinOps
  url: finops/sap-finops.yml
- group: company
  title: ''
  type: Website
  url: https://sap.com
- group: other
  href: https://artifacts.apis.io/sap/capabilities/sap-capability-edges.yml
  title: SAP Business Capability Map
  type: CapabilityMap
  url: capabilities/sap-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/sap/overview
- group: agent
  href: https://artifacts.apis.io/sap/agentic-access/sap-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sap-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/sap/security/sap-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/sap-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sap/security/sap-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sap-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/sap/authentication/sap-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sap-authentication.yml
- group: auth
  href: https://artifacts.apis.io/sap/scopes/sap-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/sap-scopes.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sap
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.sap.com/
- group: other
  title: ''
  type: Hub
  url: https://api.sap.com
- group: company
  title: ''
  type: Blog
  url: https://community.sap.com/t5/all-sap-community-blogs/ct-p/all-blogs
- group: operate
  title: ''
  type: Support
  url: https://community.sap.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SAP
- group: operate
  title: ''
  type: StatusPage
  url: https://www.sap.com/about/trust-center/cloud-service-status.html
- group: operate
  title: ''
  type: Support
  url: https://support.sap.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sap.com/about/legal/privacy.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sap.com/about/legal/terms-of-use.html
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.sap.com/tutorial-navigator.html
- group: learn
  title: ''
  type: Training
  url: https://learning.sap.com/
- group: start
  title: ''
  type: Portal
  url: https://www.sap.com
- group: start
  title: ''
  type: Signup
  url: https://developers.sap.com/tutorials/hcp-create-trial-account.html
- group: start
  title: ''
  type: Login
  url: https://accounts.sap.com
- group: build
  title: ''
  type: SDKs
  url: https://developers.sap.com/topics/cloud-sdk.html
- group: operate
  title: ''
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/sap
- group: operate
  title: ''
  type: ChangeLog
  url: https://help.sap.com/whats-new/
- group: design
  href: https://artifacts.apis.io/sap/json-ld/sap-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sap-context.jsonld
- group: docs
  href: https://artifacts.apis.io/sap/json-schema/sap-business-partner-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/sap-business-partner-schema.json
- group: docs
  href: https://artifacts.apis.io/sap/json-schema/sap-sales-order-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/sap-sales-order-schema.json
- group: design
  href: https://artifacts.apis.io/sap/rules/sap-spectral-rules.yml
  title: ''
  type: Rules
  url: rules/sap-spectral-rules.yml
- group: agent
  title: MCP Server
  type: MCPServer
  url: https://github.com/SAP/mdk-mcp-server
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/SAP/ai-skills-library
- group: other
  title: Ariba Guided Buying
  type: Subsidiary
  url: https://apis.io/providers/ariba-guided-buying/
- group: other
  title: SAP America
  type: Subsidiary
  url: https://apis.io/providers/sap-america/
- group: other
  title: SAP API Management
  type: Subsidiary
  url: https://apis.io/providers/sap-api-management/
- group: other
  title: SAP BI Tools
  type: Subsidiary
  url: https://apis.io/providers/sap-bi-tools/
- group: other
  title: SAP BRIM (Billing and Revenue Innovation Management)
  type: Subsidiary
  url: https://apis.io/providers/sap-brim-billing-and-revenue-innovation-management/
- group: other
  title: SAP Business Technology Platform
  type: Subsidiary
  url: https://apis.io/providers/sap-btp/
- group: other
  title: SAP Business One
  type: Subsidiary
  url: https://apis.io/providers/sap-business-one/
- group: other
  title: SAP Business ByDesign
  type: Subsidiary
  url: https://apis.io/providers/sap-bydesign/
- group: other
  title: SAP Commerce Cloud
  type: Subsidiary
  url: https://apis.io/providers/sap-commerce/
- group: other
  title: SAP Fieldglass
  type: Subsidiary
  url: https://apis.io/providers/sap-fieldglass/
- group: other
  title: SAP Integration Suite
  type: Subsidiary
  url: https://apis.io/providers/sap-integration-suite/
- group: other
  title: SAP Sales and Distribution (SD)
  type: Subsidiary
  url: https://apis.io/providers/sap-sales-and-distribution-sd/
- group: other
  title: SAP SuccessFactors
  type: Subsidiary
  url: https://apis.io/providers/sap-successfactors/
- group: other
  title: Sybase
  type: Subsidiary
  url: https://apis.io/providers/sybase/
- group: commercial
  href: https://artifacts.apis.io/sap/terms/sap-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sap-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sap/privacy/sap-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sap-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/sap/eligibility/sap-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sap-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/sap/ai-preferences/sap-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/sap-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/sap/data-license/sap-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/sap-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/sap/automation-pilot-agent-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/sap/leanix-ai-plugins
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/sap/project-aegis
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/sap/ui-theme-designer-plugins-for-coding-agents
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/sap/custom-agentic-cookbook
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/sap/flake8-tergeo
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/sap/iac-spec-kit-for-sap-business-ai-platform
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/sap/ai-native-architecture-advisor
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/sap/ai-sdk-js
created: '2024-01-15'
description: Collection of SAP's enterprise APIs for business applications and cloud services.
examples:
- key_count: 2
  name: SAP Ai Core Artifact Binding Example
  slug: sap-ai-core-artifact-binding-example
- key_count: 5
  name: SAP Ai Core Artifact Create Example
  slug: sap-ai-core-artifact-create-example
- key_count: 8
  name: SAP Ai Core Artifact Example
  slug: sap-ai-core-artifact-example
- key_count: 5
  name: SAP Ai Core Configuration Create Example
  slug: sap-ai-core-configuration-create-example
- key_count: 7
  name: SAP Ai Core Configuration Example
  slug: sap-ai-core-configuration-example
- key_count: 1
  name: SAP Ai Core Deployment Create Example
  slug: sap-ai-core-deployment-create-example
- key_count: 7
  name: SAP Ai Core Deployment Example
  slug: sap-ai-core-deployment-example
- key_count: 1
  name: SAP Ai Core Execution Create Example
  slug: sap-ai-core-execution-create-example
- key_count: 8
  name: SAP Ai Core Execution Example
  slug: sap-ai-core-execution-example
- key_count: 2
  name: SAP Ai Core Parameter Binding Example
  slug: sap-ai-core-parameter-binding-example
- key_count: 5
  name: SAP Ai Core Scenario Example
  slug: sap-ai-core-scenario-example
- key_count: 9
  name: SAP Business One Service Layer Business Partner Example
  slug: sap-business-one-service-layer-business-partner-example
- key_count: 6
  name: SAP Business One Service Layer Document Line Example
  slug: sap-business-one-service-layer-document-line-example
- key_count: 7
  name: SAP Business One Service Layer Invoice Example
  slug: sap-business-one-service-layer-invoice-example
- key_count: 8
  name: SAP Business One Service Layer Item Example
  slug: sap-business-one-service-layer-item-example
- key_count: 4
  name: SAP Business One Service Layer Journal Entry Example
  slug: sap-business-one-service-layer-journal-entry-example
- key_count: 5
  name: SAP Business One Service Layer Journal Entry Line Example
  slug: sap-business-one-service-layer-journal-entry-line-example
- key_count: 3
  name: SAP Business One Service Layer Login Request Example
  slug: sap-business-one-service-layer-login-request-example
- key_count: 3
  name: SAP Business One Service Layer Login Response Example
  slug: sap-business-one-service-layer-login-response-example
- key_count: 8
  name: SAP Business One Service Layer Order Example
  slug: sap-business-one-service-layer-order-example
- key_count: 8
  name: SAP S4Hana Cloud Business Partner Business Partner Address Example
  slug: sap-s4hana-cloud-business-partner-business-partner-address-example
- key_count: 7
  name: SAP S4Hana Cloud Business Partner Business Partner Bank Example
  slug: sap-s4hana-cloud-business-partner-business-partner-bank-example
- key_count: 10
  name: SAP S4Hana Cloud Business Partner Business Partner Example
  slug: sap-s4hana-cloud-business-partner-business-partner-example
- key_count: 2
  name: SAP S4Hana Cloud Business Partner Business Partner Role Example
  slug: sap-s4hana-cloud-business-partner-business-partner-role-example
- key_count: 3
  name: SAP S4Hana Cloud Business Partner Business Partner Tax Number Example
  slug: sap-s4hana-cloud-business-partner-business-partner-tax-number-example
features:
- ERP and business suite APIs for finance, HR, procurement, and supply chain
- AI/ML model deployment and serving via AI Core on BTP
- Master data management and integration across SAP and third-party systems
- Event-driven architecture with AMQP, MQTT, and REST messaging
- OData-compatible endpoints for business object CRUD operations
finops:
- has_sources: true
  method: generated
  name: SAP Finops
  primary_unit: ''
  service_category: Enterprise Software / Cloud Platform
  slug: sap-finops
  template: false
integrations:
- SAP S/4HANA Cloud with CRM and e-commerce platforms
- SAP AI Core with machine learning frameworks and model registries
- SAP Integration Suite with middleware and iPaaS connectors
- SAP SuccessFactors with HR and talent management systems
- SAP Event Mesh with event-driven microservices architectures
json_schemas:
- name: ArtifactBinding
  property_count: 2
  slug: sap-ai-core-artifact-binding
- name: ArtifactCreate
  property_count: 5
  slug: sap-ai-core-artifact-create
- name: Artifact
  property_count: 8
  slug: sap-ai-core-artifact
- name: ConfigurationCreate
  property_count: 5
  slug: sap-ai-core-configuration-create
- name: Configuration
  property_count: 7
  slug: sap-ai-core-configuration
- name: DeploymentCreate
  property_count: 1
  slug: sap-ai-core-deployment-create
- name: Deployment
  property_count: 7
  slug: sap-ai-core-deployment
- name: ExecutionCreate
  property_count: 1
  slug: sap-ai-core-execution-create
- name: Execution
  property_count: 8
  slug: sap-ai-core-execution
- name: ParameterBinding
  property_count: 2
  slug: sap-ai-core-parameter-binding
- name: Scenario
  property_count: 5
  slug: sap-ai-core-scenario
- name: ArtifactCreate
  property_count: 5
  slug: sap-artifact-create
- name: Artifact
  property_count: 8
  slug: sap-artifact
- name: BusinessPartner
  property_count: 9
  slug: sap-business-one-service-layer-business-partner
- name: DocumentLine
  property_count: 6
  slug: sap-business-one-service-layer-document-line
- name: Invoice
  property_count: 7
  slug: sap-business-one-service-layer-invoice
- name: Item
  property_count: 8
  slug: sap-business-one-service-layer-item
- name: JournalEntryLine
  property_count: 5
  slug: sap-business-one-service-layer-journal-entry-line
- name: JournalEntry
  property_count: 4
  slug: sap-business-one-service-layer-journal-entry
- name: LoginRequest
  property_count: 3
  slug: sap-business-one-service-layer-login-request
- name: LoginResponse
  property_count: 3
  slug: sap-business-one-service-layer-login-response
- name: Order
  property_count: 8
  slug: sap-business-one-service-layer-order
- name: BusinessPartner_2
  property_count: 10
  slug: sap-business-partner-2
- name: BusinessPartnerAddress
  property_count: 8
  slug: sap-business-partner-address
- name: BusinessPartnerBank
  property_count: 7
  slug: sap-business-partner-bank
- name: BusinessPartnerRole
  property_count: 2
  slug: sap-business-partner-role
- name: SAP Business Partner
  property_count: 19
  slug: sap-business-partner
- name: BusinessPartnerTaxNumber
  property_count: 3
  slug: sap-business-partner-tax-number
- name: ConfigurationCreate
  property_count: 5
  slug: sap-configuration-create
- name: Configuration
  property_count: 7
  slug: sap-configuration
- name: DeploymentCreate
  property_count: 1
  slug: sap-deployment-create
- name: Deployment
  property_count: 7
  slug: sap-deployment
- name: ExecutionCreate
  property_count: 1
  slug: sap-execution-create
- name: Execution
  property_count: 8
  slug: sap-execution
- name: Invoice
  property_count: 7
  slug: sap-invoice
- name: Item
  property_count: 8
  slug: sap-item
- name: JournalEntry
  property_count: 4
  slug: sap-journal-entry
- name: LoginRequest
  property_count: 3
  slug: sap-login-request
- name: LoginResponse
  property_count: 3
  slug: sap-login-response
- name: Order
  property_count: 8
  slug: sap-order
- name: BusinessPartnerAddress
  property_count: 8
  slug: sap-s4hana-cloud-business-partner-business-partner-address
- name: BusinessPartnerBank
  property_count: 7
  slug: sap-s4hana-cloud-business-partner-business-partner-bank
- name: BusinessPartnerRole
  property_count: 2
  slug: sap-s4hana-cloud-business-partner-business-partner-role
- name: BusinessPartner
  property_count: 10
  slug: sap-s4hana-cloud-business-partner-business-partner
- name: BusinessPartnerTaxNumber
  property_count: 3
  slug: sap-s4hana-cloud-business-partner-business-partner-tax-number
- name: SAP Sales Order
  property_count: 13
  slug: sap-sales-order
- name: Scenario
  property_count: 5
  slug: sap-scenario
json_structures:
- name: SAP Ai Core Artifact Binding Structure
  property_count: 2
  slug: sap-ai-core-artifact-binding-structure
- name: SAP Ai Core Artifact Create Structure
  property_count: 5
  slug: sap-ai-core-artifact-create-structure
- name: SAP Ai Core Artifact Structure
  property_count: 8
  slug: sap-ai-core-artifact-structure
- name: SAP Ai Core Configuration Create Structure
  property_count: 5
  slug: sap-ai-core-configuration-create-structure
- name: SAP Ai Core Configuration Structure
  property_count: 7
  slug: sap-ai-core-configuration-structure
- name: SAP Ai Core Deployment Create Structure
  property_count: 1
  slug: sap-ai-core-deployment-create-structure
- name: SAP Ai Core Deployment Structure
  property_count: 7
  slug: sap-ai-core-deployment-structure
- name: SAP Ai Core Execution Create Structure
  property_count: 1
  slug: sap-ai-core-execution-create-structure
- name: SAP Ai Core Execution Structure
  property_count: 8
  slug: sap-ai-core-execution-structure
- name: SAP Ai Core Parameter Binding Structure
  property_count: 2
  slug: sap-ai-core-parameter-binding-structure
- name: SAP Ai Core Scenario Structure
  property_count: 5
  slug: sap-ai-core-scenario-structure
- name: SAP Business One Service Layer Business Partner Structure
  property_count: 9
  slug: sap-business-one-service-layer-business-partner-structure
- name: SAP Business One Service Layer Document Line Structure
  property_count: 6
  slug: sap-business-one-service-layer-document-line-structure
- name: SAP Business One Service Layer Invoice Structure
  property_count: 7
  slug: sap-business-one-service-layer-invoice-structure
- name: SAP Business One Service Layer Item Structure
  property_count: 8
  slug: sap-business-one-service-layer-item-structure
- name: SAP Business One Service Layer Journal Entry Line Structure
  property_count: 5
  slug: sap-business-one-service-layer-journal-entry-line-structure
- name: SAP Business One Service Layer Journal Entry Structure
  property_count: 4
  slug: sap-business-one-service-layer-journal-entry-structure
- name: SAP Business One Service Layer Login Request Structure
  property_count: 3
  slug: sap-business-one-service-layer-login-request-structure
- name: SAP Business One Service Layer Login Response Structure
  property_count: 3
  slug: sap-business-one-service-layer-login-response-structure
- name: SAP Business One Service Layer Order Structure
  property_count: 8
  slug: sap-business-one-service-layer-order-structure
- name: SAP S4Hana Cloud Business Partner Business Partner Address Structure
  property_count: 8
  slug: sap-s4hana-cloud-business-partner-business-partner-address-structure
- name: SAP S4Hana Cloud Business Partner Business Partner Bank Structure
  property_count: 7
  slug: sap-s4hana-cloud-business-partner-business-partner-bank-structure
- name: SAP S4Hana Cloud Business Partner Business Partner Role Structure
  property_count: 2
  slug: sap-s4hana-cloud-business-partner-business-partner-role-structure
- name: SAP S4Hana Cloud Business Partner Business Partner Structure
  property_count: 10
  slug: sap-s4hana-cloud-business-partner-business-partner-structure
- name: SAP S4Hana Cloud Business Partner Business Partner Tax Number Structure
  property_count: 3
  slug: sap-s4hana-cloud-business-partner-business-partner-tax-number-structure
jsonld:
- class_count: 0
  name: Sap Ai Core Context
  property_count: 0
  slug: sap-ai-core-context
- class_count: 0
  name: Sap Business One Service Layer Context
  property_count: 0
  slug: sap-business-one-service-layer-context
- class_count: 0
  name: Sap Context
  property_count: 8
  slug: sap-context
- class_count: 0
  name: Sap S4Hana Cloud Business Partner Context
  property_count: 0
  slug: sap-s4hana-cloud-business-partner-context
layout: provider
mcp_servers:
- description: ''
  name: MCP Server
  slug: mcp-server
- description: Remote MCP server at developers.sap.com over HTTP.
  name: SAP MCP Server
  slug: sap
- description: Remote MCP server at developers.sap.com over HTTP.
  name: SAP MCP Server
  slug: sap-2
- description: Remote MCP server at developers.sap.com over HTTP.
  name: SAP MCP Server
  slug: sap-3
- description: MCP server; 33 tools listed.
  name: SAP MCP Server
  slug: sap-mcp-yml
- description: Remote MCP server at developers.sap.com over HTTP.
  name: SAP MCP Server
  slug: sap-4
modified: '2026-09-16'
name: SAP
nav: Providers
network: true
overview: 'SAP publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 31 APIs, including Event Mesh API, Addresses API, Artifacts API, and 28 more. Tagged areas include SAP, Artificial Intelligence, BTP, Business Applications, and Cloud.


  The SAP catalog on APIs.io includes 1 event-driven AsyncAPI specification, 4 JSON-LD contexts, and 4 Spectral governance rulesets.


  SAP''s developer surface includes CLI, authentication, engineering blog, support, getting-started guide, training material, developer portal, and 88 more developer resources.'
plans:
- name: SAP Plans Pricing
  plan_count: 1
  slug: sap-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 1
  name: SAP Rate Limits
  slug: sap-rate-limits
rules:
- authorship: generated
  effective_rule_count: 36
  extends:
  - spectral:asyncapi
  name: SAP — asyncapi rules
  rule_count: 9
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 8
  slug: sap-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: SAP — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: sap-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: SAP API Rules
  rule_count: 64
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 7
  slug: sap-rules
- authorship: generated
  effective_rule_count: 55
  extends:
  - spectral:oas
  name: SAP API Rules
  rule_count: 14
  severity_counts:
    error: 8
    hint: 0
    info: 2
    warn: 4
  slug: sap-spectral-rules
scopes:
- name: SAP Scopes
  scope_count: 1
  slug: sap-scopes
  summary_line: 1 scope · clientCredentials
score:
  band: strong
  composite: 59.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.34
      facet: regulatory
      mean: 15.1
      score: 37.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.62
  coverage:
    artifact_dirs: 49
    catalog_earned: 50.0
    catalog_earned_first_party: 0.0
    catalog_gap: 65.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 31.8
    contract_quality: 68.9
    developer_ergonomics: 68.0
    discoverability: 61.7
    operational_transparency: 52.4
  previous_composite: 59.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 15
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 37.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/sap/sap-2026-06-20T193411.png
security:
- kind: authentication
  name: SAP Authentication
  slug: sap-authentication
  summary_line: apiKey/http/oauth2 · 3 schemes
- kind: domain-security
  name: SAP Domain Security
  slug: sap-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: SAP Vulnerability Disclosure
  slug: sap-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: sap-fiori-guidelines
  slug: sap-fiori-guidelines
slug: sap
tags:
- SAP
- Artificial Intelligence
- BTP
- Business Applications
- Cloud
- Data Management
- Enterprise
- ERP
- Integration
- Real-Time
- A2A
use_cases:
- Automating order-to-cash and procure-to-pay business processes
- Deploying and serving AI models for intelligent enterprise workflows
- Integrating SAP ERP with third-party CRM, e-commerce, and analytics platforms
- Managing business partner master data across multi-system landscapes
- Building digital workplace experiences with unified work zone portals
website: https://sap.com
---
