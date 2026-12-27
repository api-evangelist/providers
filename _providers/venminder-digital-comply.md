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
  - security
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
    cli: na
    consent_identity: false
    delegated_identity: served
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
    openapi_examples: false
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'SCIM 2.0 surface for provisioning Venminder platform users — list, get, search, create and patch Users using urn:ietf:params:scim:schemas:core:2.0:User plus the urn:ietf:params:scim:schemas:extension:'
  name: Venminder SCIM 2.0 User Provisioning API
  slug: venminder-scim-api
- baseURL: https://rsd.venminder.com
  baseurl_source: declared
  description: The Contact API from Venminder (Digital Comply) — 1 operation(s) for contact.
  name: Venminder (Digital Comply) Contact API
  phrasing_intents:
  - id: getApiV1ContactGetContactList
    intent: List internal and external contacts
    question: Which employees and vendors are in our contact list?
  phrasing_ops: 1
  slug: venminder-digital-comply-contact-api
- baseURL: https://rsd.venminder.com
  baseurl_source: declared
  description: The Contracts API from Venminder (Digital Comply) — 9 operation(s) for contracts.
  name: Venminder (Digital Comply) Contracts API
  phrasing_intents:
  - id: getApiV1ContractsGetDetails
    intent: Get a contract's details
    question: What are the details of a specific contract, including its modifications?
  - id: getApiV1ContractsGetHierarchy
    intent: Get a vendor's contract hierarchy
    question: Which contracts are parent and child contracts for a vendor?
  - id: getApiV1ContractsGetContracts
    intent: List a vendor's contracts
    question: Which contracts does a vendor have that are ongoing or offboarding?
  - id: getApiV1ContractsGetDrafts
    intent: List a vendor's contract drafts
    question: What contract drafts exist for a vendor?
  - id: getApiV1ContractsGetDraftDetails
    intent: Get a contract draft's details
    question: Who are the approvers on a contract draft?
  - id: postApiV1ContractsAddNoteToContractDraft
    intent: Add a note to a contract draft
    question: How do I add a note to an existing contract draft?
  - id: postApiV1ContractsEditContract
    intent: Edit a contract's basic details
    question: Can I change the term or expiration date of an existing contract?
  - id: postApiV1ContractsCreateContract
    intent: Create a self-processed contract
    question: How do I create a new contract for a vendor's product?
  phrasing_ops: 9
  slug: venminder-digital-comply-contracts-api
- baseURL: https://rsd.venminder.com
  baseurl_source: declared
  description: The Data API from Venminder (Digital Comply) — 1 operation(s) for data.
  name: Venminder (Digital Comply) Data API
  phrasing_intents:
  - id: getApiV1DataCountries
    intent: List countries with dialing codes
    question: Which countries and country codes does the API accept?
  phrasing_ops: 1
  slug: venminder-digital-comply-data-api
- baseURL: https://rsd.venminder.com
  baseurl_source: declared
  description: The Documents API from Venminder (Digital Comply) — 2 operation(s) for documents.
  name: Venminder (Digital Comply) Documents API
  phrasing_intents:
  - id: getApiV1DocumentsByDocumentKey
    intent: Download a stored document
    question: How do I download a document I uploaded to Venminder?
  - id: getApiV1DocumentsGetDocumentsList
    intent: List stored documents
    question: Which documents are stored in Venminder?
  phrasing_ops: 2
  slug: venminder-digital-comply-documents-api
- baseURL: https://rsd.venminder.com
  baseurl_source: declared
  description: The Issues API from Venminder (Digital Comply) — 2 operation(s) for issues.
  name: Venminder (Digital Comply) Issues API
  phrasing_intents:
  - id: getApiV1IssuesGetAllIssues
    intent: List all issues in the system
    question: What issues are open across the whole Venminder system?
  - id: getApiV1IssuesGetIssueDetails
    intent: Get details of one issue
    question: How do I see the full details of a single issue?
  phrasing_ops: 2
  slug: venminder-digital-comply-issues-api
- baseURL: https://rsd.venminder.com
  baseurl_source: declared
  description: The OversightRequirement API from Venminder (Digital Comply) — 2 operation(s) for oversightrequirement.
  name: Venminder (Digital Comply) OversightRequirement API
  phrasing_intents:
  - id: getApiV1OversightRequirementGetOversightRequirement
    intent: Get one oversight requirement
    question: How do I look up a single oversight requirement by its key?
  - id: postApiV1OversightRequirementGetOversightRequirementList
    intent: List oversight requirements
    question: Which oversight requirements are one-time or SOC?
  phrasing_ops: 2
  slug: venminder-digital-comply-oversightrequirement-api
- baseURL: https://rsd.venminder.com
  baseurl_source: declared
  description: The OversightTask API from Venminder (Digital Comply) — 4 operation(s) for oversighttask.
  name: Venminder (Digital Comply) OversightTask API
  phrasing_intents:
  - id: getApiV1OversightTaskGetOversightTask
    intent: Get an oversight task by key
    question: How do I look up one oversight task by its key?
  - id: postApiV1OversightTaskGetOversightTaskList
    intent: List oversight tasks
    question: Which oversight tasks are open or overdue?
  - id: postApiV1OversightTaskCreateOversightTask
    intent: Create an oversight task
    question: How do I create an oversight task for a vendor or product?
  - id: patchApiV1OversightTaskUpdateOversightTaskByKey
    intent: Update an oversight task
    question: How do I mark an oversight task as resolved?
  phrasing_ops: 4
  slug: venminder-digital-comply-oversighttask-api
- baseURL: https://rsd.venminder.com
  baseurl_source: declared
  description: The Questionnaire API from Venminder (Digital Comply) — 4 operation(s) for questionnaire.
  name: Venminder (Digital Comply) Questionnaire API
  phrasing_intents:
  - id: postApiV1QuestionnaireGetResponses
    intent: List questionnaire responses
    question: Which vendors have not yet responded to a questionnaire?
  - id: getApiV1QuestionnaireQuestionnaireLibrary
    intent: List questionnaires in the library
    question: What questionnaires are available to send?
  - id: getApiV1QuestionnaireDownload
    intent: Download a questionnaire and its documents
    question: How do I download a questionnaire with its attached documents as a zip?
  - id: getApiV1QuestionnaireGetResponse
    intent: Get a questionnaire response
    question: What did a vendor answer on a specific questionnaire response?
  phrasing_ops: 4
  slug: venminder-digital-comply-questionnaire-api
- baseURL: https://rsd.venminder.com
  baseurl_source: declared
  description: The Services API from Venminder (Digital Comply) — 2 operation(s) for services.
  name: Venminder (Digital Comply) Services API
  phrasing_intents:
  - id: postApiV1ServicesListServices
    intent: List purchased services
    question: Which digital compliance services have I purchased?
  - id: getApiV1ServicesGetDetails
    intent: Get details of a service
    question: What are the details of one purchased service?
  phrasing_ops: 2
  slug: venminder-digital-comply-services-api
- baseURL: https://rsd.venminder.com
  baseurl_source: declared
  description: The VendorOnboarding API from Venminder (Digital Comply) — 8 operation(s) for vendoronboarding.
  name: Venminder (Digital Comply) VendorOnboarding API
  phrasing_intents:
  - id: getApiV1VendorOnboardingRequests
    intent: List vendor onboarding requests
    question: Which vendors are waiting on onboarding approval?
  - id: getApiV1VendorOnboardingRequestDetails
    intent: Get details of a vendor onboarding request
    question: Who is the requestor and VMO manager for a vendor onboarding request?
  - id: getApiV1VendorOnboardingInformation
    intent: Get vendor onboarding configuration
    question: What forms and request reasons are configured for vendor onboarding?
  - id: getApiV1VendorOnboardingFormDetails
    intent: Get the questions of an onboarding form
    question: What risk questions does a vendor onboarding form ask?
  - id: postApiV1VendorOnboardingRequest
    intent: Submit or update a vendor onboarding request
    question: How do I submit a new vendor onboarding request?
  - id: getApiV1VendorOnboardingFormAnswers
    intent: Get expected answers for an onboarding form
    question: What answers are expected for a vendor onboarding form?
  - id: getApiV1VendorOnboardingRequestAnswers
    intent: Get a vendor's onboarding answers
    question: What did a vendor answer on their onboarding request?
  - id: postApiV1VendorOnboardingEditRequestAnswers
    intent: Edit answers on a draft onboarding request
    question: How do I correct answers on an onboarding request that is still a draft?
  phrasing_ops: 8
  slug: venminder-digital-comply-vendoronboarding-api
- baseURL: https://rsd.venminder.com
  baseurl_source: declared
  description: The Vendors API from Venminder (Digital Comply) — 10 operation(s) for vendors.
  name: Venminder (Digital Comply) Vendors API
  phrasing_intents:
  - id: getApiV1VendorsGetVendorProfile
    intent: Get a vendor's profile and oversight
    question: What oversight requirements and products does a vendor have?
  - id: postApiV1VendorsVendorProduct
    intent: Create a vendor or add a product to one
    question: How do I add a new product to an existing vendor?
  - id: postApiV1VendorsVendorProfile
    intent: Update a vendor's profile
    question: How do I update a vendor's profile answers?
  - id: postApiV1VendorsRelationships
    intent: Add third or fourth party relationships
    question: How do I mark a vendor as a third party?
  - id: deleteApiV1VendorsRelationships
    intent: Remove third or fourth party relationships
    question: How do I remove a third party from a vendor?
  - id: postApiV1VendorsRisk
    intent: Set a product's risk level
    question: How do I set the inherent and residual risk for a product?
  - id: postApiV1VendorsSetVendorRisk
    intent: Set a vendor's risk level
    question: How do I set the inherent and residual risk for a vendor?
  - id: postApiV1VendorsProductProfile
    intent: Update a product's profile
    question: How do I update a product's profile answers?
  phrasing_ops: 11
  slug: venminder-digital-comply-vendors-api
- baseURL: https://rsd.venminder.com
  baseurl_source: declared
  description: The VendorSpend API from Venminder (Digital Comply) — 8 operation(s) for vendorspend.
  name: Venminder (Digital Comply) VendorSpend API
  phrasing_intents:
  - id: postApiV1SpendAnalysisCreateBudget
    intent: Create a vendor spend budget
    question: How do I set a yearly spend budget for a vendor?
  - id: postApiV1SpendAnalysisCreateSpendItem
    intent: Record a vendor spend item
    question: How do I log an invoice a vendor sent?
  - id: deleteApiV1SpendAnalysisDeleteBudget
    intent: Delete a vendor spend budget and its items
    question: How do I delete a vendor budget and unlink all its spend items?
  - id: deleteApiV1SpendAnalysisDeleteSpend
    intent: Delete a vendor spend item
    question: How do I remove a single vendor invoice from spend analysis?
  - id: getApiV1SpendAnalysisGetBudgets
    intent: List a vendor's active budgets
    question: What budgets exist for a vendor?
  - id: getApiV1SpendAnalysisGetSpends
    intent: List a vendor's active spend items
    question: Which invoices have been recorded for a vendor?
  - id: postApiV1SpendAnalysisUpdateSpendItem
    intent: Update a vendor spend item
    question: How do I correct the amount on a recorded vendor invoice?
  - id: postApiV1SpendAnalysisUpdateBudget
    intent: Update a vendor spend budget
    question: How do I raise an existing vendor budget?
  phrasing_ops: 8
  slug: venminder-digital-comply-vendorspend-api
- baseURL: https://rsd.venminder.com
  baseurl_source: declared
  description: The Venmonitor API from Venminder (Digital Comply) — 1 operation(s) for venmonitor.
  name: Venminder (Digital Comply) Venmonitor API
  phrasing_intents:
  - id: getApiV1VenmonitorGetVendorScore
    intent: Get a vendor's compliance score
    question: What is a vendor's compliance score?
  phrasing_ops: 1
  slug: venminder-digital-comply-venmonitor-api
- baseURL: https://rsd.venminder.com/scim/v2
  baseurl_source: declared
  description: The Business Unit API from Venminder (Digital Comply) — 1 operation(s) for business unit.
  name: Venminder (Digital Comply) Business Unit API
  phrasing_intents:
  - id: getApiV1BusinessUnitInformationGetBusinessUnits
    intent: List business units and assigned users and products
    question: Which business units do we have, and which users and products belong to each one?
  phrasing_ops: 1
  slug: venminder-digital-comply-business-unit-api
- baseURL: https://rsd.venminder.com/scim/v2
  baseurl_source: declared
  description: The Client information API from Venminder (Digital Comply) — 1 operation(s) for client information.
  name: Venminder (Digital Comply) Client information API
  phrasing_intents:
  - id: getApiV1ClientInformationGetClientInformation
    intent: Get vendor and product information
    question: What vendors and products are configured for digital compliance?
  phrasing_ops: 1
  slug: venminder-digital-comply-client-information-api
artifact_total: 40
collections:
- collection_type: open
  name: Venminder OpenApi BusinessUnit API
  slug: open-venminder-digital-comply-businessunit-api
- collection_type: open
  name: Venminder OpenApi BusinessUnit ClientInformation API
  slug: open-venminder-digital-comply-clientinformation-api
- collection_type: open
  name: Venminder OpenApi BusinessUnit Contact API
  slug: open-venminder-digital-comply-contact-api
- collection_type: open
  name: Venminder OpenApi BusinessUnit Contracts API
  slug: open-venminder-digital-comply-contracts-api
- collection_type: open
  name: Venminder OpenApi BusinessUnit Data API
  slug: open-venminder-digital-comply-data-api
- collection_type: open
  name: Venminder OpenApi BusinessUnit Documents API
  slug: open-venminder-digital-comply-documents-api
- collection_type: open
  name: Venminder OpenApi BusinessUnit Issues API
  slug: open-venminder-digital-comply-issues-api
- collection_type: open
  name: Venminder OpenApi BusinessUnit OversightRequirement API
  slug: open-venminder-digital-comply-oversightrequirement-api
- collection_type: open
  name: Venminder OpenApi BusinessUnit OversightTask API
  slug: open-venminder-digital-comply-oversighttask-api
- collection_type: open
  name: Venminder OpenApi BusinessUnit Questionnaire API
  slug: open-venminder-digital-comply-questionnaire-api
- collection_type: open
  name: Venminder OpenApi BusinessUnit Services API
  slug: open-venminder-digital-comply-services-api
- collection_type: open
  name: Venminder OpenApi BusinessUnit VendorOnboarding API
  slug: open-venminder-digital-comply-vendoronboarding-api
- collection_type: open
  name: Venminder OpenApi BusinessUnit Vendors API
  slug: open-venminder-digital-comply-vendors-api
- collection_type: open
  name: Venminder OpenApi BusinessUnit VendorSpend API
  slug: open-venminder-digital-comply-vendorspend-api
- collection_type: open
  name: Venminder OpenApi BusinessUnit Venmonitor API
  slug: open-venminder-digital-comply-venmonitor-api
common:
- group: commercial
  href: https://artifacts.apis.io/venminder-digital-comply/plans/venminder-digital-comply-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/venminder-digital-comply-plans-pricing.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://www.venminder.com/blog/rss.xml
- group: other
  href: https://artifacts.apis.io/venminder-digital-comply/capabilities/venminder-digital-comply-capability-edges.yml
  title: Venminder (Digital Comply) Business Capability Map
  type: CapabilityMap
  url: capabilities/venminder-digital-comply-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.venminder.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.venminder.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.venminder.com/318218fb2/p/325101-getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://developers.venminder.com/318218fb2/p/9845ac-the-venminder-apis/b/30923a
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.venminder.com/318218fb2/p/325101-getting-started
- group: operate
  title: ''
  type: Support
  url: https://www.venminder.com/contact/customer-support
- group: company
  title: ''
  type: Blog
  url: https://www.venminder.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/venminder
- group: start
  title: ''
  type: Login
  url: https://app.venminder.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.venminder.com/about/legal
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.venminder.com/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.venminder.com/
- group: build
  href: https://artifacts.apis.io/venminder-digital-comply/postman/venminder-digital-comply-postman-collection.json
  title: ''
  type: Postman
  url: postman/venminder-digital-comply-postman-collection.json
- group: auth
  href: https://artifacts.apis.io/venminder-digital-comply/authentication/venminder-digital-comply-authentication.yml
  title: ''
  type: Authentication
  url: authentication/venminder-digital-comply-authentication.yml
- group: auth
  href: https://artifacts.apis.io/venminder-digital-comply/scopes/venminder-digital-comply-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/venminder-digital-comply-scopes.yml
- group: other
  href: https://artifacts.apis.io/venminder-digital-comply/well-known/venminder-digital-comply-openid-configuration.json
  title: ''
  type: OpenIDConnect
  url: well-known/venminder-digital-comply-openid-configuration.json
- group: agent
  href: https://artifacts.apis.io/venminder-digital-comply/well-known/venminder-digital-comply-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/venminder-digital-comply-well-known.yml
- group: agent
  href: https://artifacts.apis.io/venminder-digital-comply/mcp/venminder-digital-comply-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/venminder-digital-comply-mcp.yml
- group: agent
  href: https://artifacts.apis.io/venminder-digital-comply/llms/venminder-digital-comply-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/venminder-digital-comply-llms.txt
- group: other
  href: https://artifacts.apis.io/venminder-digital-comply/overlays/venminder-digital-comply-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/venminder-digital-comply-openapi-overlay.yaml
- group: design
  href: https://artifacts.apis.io/venminder-digital-comply/conformance/venminder-digital-comply-conformance.yml
  title: ''
  type: Conformance
  url: conformance/venminder-digital-comply-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.venminder.com/about/legal
- group: design
  href: https://artifacts.apis.io/venminder-digital-comply/errors/venminder-digital-comply-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/venminder-digital-comply-problem-types.yml
- group: design
  href: https://artifacts.apis.io/venminder-digital-comply/lifecycle/venminder-digital-comply-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/venminder-digital-comply-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/venminder-digital-comply/conventions/venminder-digital-comply-conventions.yml
  title: ''
  type: Conventions
  url: conventions/venminder-digital-comply-conventions.yml
- group: design
  href: https://artifacts.apis.io/venminder-digital-comply/data-model/venminder-digital-comply-data-model.yml
  title: ''
  type: DataModel
  url: data-model/venminder-digital-comply-data-model.yml
- group: auth
  href: https://artifacts.apis.io/venminder-digital-comply/security/venminder-digital-comply-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/venminder-digital-comply-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/venminder-digital-comply/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/venminder-digital-comply/terms/venminder-digital-comply-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/venminder-digital-comply-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/venminder-digital-comply/privacy/venminder-digital-comply-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/venminder-digital-comply-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/venminder-digital-comply/compliance/venminder-digital-comply-compliance.yml
  title: ''
  type: Attestations
  url: compliance/venminder-digital-comply-compliance.yml
- group: other
  href: https://artifacts.apis.io/venminder-digital-comply/eligibility/venminder-digital-comply-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/venminder-digital-comply-eligibility.yml
created: '2026-07-17'
description: Venminder is a third-party risk management (TPRM) platform for financial institutions — vendor onboarding, due diligence, contract tracking, questionnaires, oversight tasks, issue tracking, spend analysis and Venmonitor continuous monitoring. Founded in Elizabethtown, Kentucky as Digital Comply and backed by Bain Capital Ventures, the company merged with Ncontracts in 2024. The Venminder API (OAuth 2.0 client-credentials, scope venminderApi, tokens from login.venminder.com) exposes a customer's vendors, products, contracts, documents, questionnaires, onboarding requests, oversight and spend data at rsd.venminder.com, alongside a SCIM 2.0 user-provisioning surface at /scim/v2.
finops:
- has_sources: true
  method: derived
  name: Venminder (Digital Comply) Finops
  primary_unit: ''
  service_category: ''
  slug: venminder-digital-comply-finops
  template: true
image: https://avatars.githubusercontent.com/u/116671086
layout: provider
modified: '2026-10-06'
name: Venminder (Digital Comply)
nav: Providers
network: true
overview: 'Venminder (Digital Comply) publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Contact API, Contracts API, Data API, and 13 more. Tagged areas include Company, Third-Party Risk Management, Vendor Management, Risk Management, and Compliance.


  The Venminder (Digital Comply) catalog on APIs.io includes 1 Spectral governance ruleset.


  Venminder (Digital Comply)''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, authentication, and 29 more developer resources.'
plans:
- name: Venminder (Digital Comply) Plans Pricing
  plan_count: 2
  slug: venminder-digital-comply-plans-pricing
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Venminder (Digital Comply) API Rules
  rule_count: 48
  severity_counts:
    error: 41
    hint: 0
    info: 4
    warn: 3
  slug: venminder-digital-comply-rules
scopes:
- name: Venminder (Digital Comply) Scopes
  scope_count: 1
  slug: venminder-digital-comply-scopes
  summary_line: 1 scope · clientCredentials
score:
  band: strong
  composite: 54.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.79
      facet: regulatory
      mean: 15.1
      score: 33.7
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 51.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.52
  coverage:
    artifact_dirs: 38
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 31.8
    contract_quality: 51.1
    developer_ergonomics: 58.7
    discoverability: 73.2
    operational_transparency: 19.0
  previous_composite: 54.5
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 15
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/venminder-digital-comply/venminder-digital-comply-2026-08-17T082723.png
security:
- kind: authentication
  name: Venminder (Digital Comply) Authentication
  slug: venminder-digital-comply-authentication
  summary_line: oauth2/apiKey · 2 schemes
- kind: domain-security
  name: Venminder (Digital Comply) Domain Security
  slug: venminder-digital-comply-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Onboard a new vendor
  slug: venminder-digital-comply-onboard-a-vendor
  url: https://artifacts.apis.io/venminder-digital-comply/skills/venminder-digital-comply-onboard-a-vendor.md
- name: Provision platform users via SCIM 2.0
  slug: venminder-digital-comply-provision-users-scim
  url: https://artifacts.apis.io/venminder-digital-comply/skills/venminder-digital-comply-provision-users-scim.md
- name: Review and set vendor risk
  slug: venminder-digital-comply-vendor-risk-review
  url: https://artifacts.apis.io/venminder-digital-comply/skills/venminder-digital-comply-vendor-risk-review.md
slug: venminder-digital-comply
tags:
- Company
- Third-Party Risk Management
- Vendor Management
- Risk Management
- Compliance
- Contracts
- Financial Services
- Due Diligence
- SCIM
website: https://www.venminder.com/
---
