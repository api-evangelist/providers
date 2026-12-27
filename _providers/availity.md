---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: half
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
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 18
  human_in_the_loop: 0
  name: Availity Agentic Access
  operation_count: 41
  slug: availity-agentic-access
  summary_line: 41 operations · 18 acting
api_count: 14
apis:
- description: The Availity Healthcare HIPAA Transactions API provides a unified interface for standard HIPAA EDI transactions. REST APIs enable healthcare providers and vendors to submit and receive X12 EDI transac
  name: Availity Healthcare HIPAA Transactions API
  slug: availity-hipaa-transactions-api
- description: The Availity Eligibility & Benefits Value-Add APIs provide supplementary data during eligibility transactions. The Care Reminders API retrieves real-time care gap information from multiple payers. The
  name: Availity Eligibility & Benefits Value-Add APIs
  slug: availity-eb-value-adds-api
- baseURL: https://api.availity.com
  baseurl_source: declared
  description: Attach documentation to authorization requests
  name: availity Auth Attachments API
  phrasing_intents:
  - id: submitAuthAttachment
    intent: Submit an authorization with supporting documents
    question: How do I attach medical records to an authorization request?
  - id: getAttachmentStatus
    intent: Check processing status of an auth attachment
    question: Has the payer finished processing the documents I attached to my authorization?
  phrasing_ops: 2
  slug: availity-auth-attachments-api
- baseURL: https://api.availity.com
  baseurl_source: declared
  description: Electronic claim attachment submission and retrieval
  name: availity Claim Attachments API
  phrasing_intents:
  - id: submitClaimAttachment
    intent: Submit supporting documentation for a claim
    question: How do I send supporting paperwork for a claim the payer asked about?
  - id: getClaimAttachmentStatus
    intent: Check processing status of a claim attachment
    question: Did the payer process the documents I attached to my claim?
  phrasing_ops: 2
  slug: availity-claim-attachments-api
- baseURL: https://api.availity.com
  baseurl_source: declared
  description: Claim status inquiries and tracking
  name: availity Claim Status API
  phrasing_intents:
  - id: createClaimStatusInquiry
    intent: Check the status of a submitted claim
    question: How do I find out whether a payer has adjudicated my claim?
  - id: listClaimStatusInquiries
    intent: List past claim status inquiries
    question: Can I review the claim status checks we ran this month?
  phrasing_ops: 2
  slug: availity-claim-status-api
- baseURL: https://api.availity.com
  baseurl_source: declared
  description: Real-time eligibility and benefits verification
  name: availity Eligibility API
  phrasing_intents:
  - id: checkEligibility
    intent: Check a patient's insurance eligibility and benefits
    question: How do I verify a patient's insurance coverage before their appointment?
  - id: listEligibilities
    intent: List past eligibility inquiries
    question: Can I see the eligibility checks my practice already ran last week?
  - id: getEligibility
    intent: Get one eligibility inquiry result
    question: How do I pull up the result of a specific eligibility check by its transaction ID?
  - id: listPayers
    intent: List health plan payers supported for eligibility
    question: Which health plans can I run eligibility checks against?
  phrasing_ops: 4
  slug: availity-eligibility-api
- baseURL: https://api.availity.com
  baseurl_source: declared
  description: Enhanced claim status with value-add data
  name: availity Enhanced Claim Status API
  phrasing_intents:
  - id: searchClaimBy276
    intent: Search claim status by patient using X12 276
    question: Can I look up a claim's status using the patient's name and birth date?
  - id: pollSearchBy276
    intent: Poll results of an X12 276 claim search
    question: How do I get the results of a 276 claim status search I already submitted?
  - id: summarySearchClaims
    intent: Run a summary search across claims
    question: Can I find all claims paid on a particular check number?
  - id: detailSearchClaim
    intent: Look up full detail for one claim
    question: How do I get detailed status for a single claim when I have the claim number?
  phrasing_ops: 4
  slug: availity-enhanced-claim-status-api
- baseURL: https://api.availity.com
  baseurl_source: declared
  description: Check if authorization is required before submission
  name: availity Is Auth Required API
  phrasing_intents:
  - id: checkIsAuthRequired
    intent: Check whether a payer requires prior authorization
    question: Does this procedure need prior authorization from the patient's health plan?
  - id: getIsAuthRequiredResult
    intent: Get the result of an auth-required check
    question: Is the answer back on whether my service needs prior authorization?
  phrasing_ops: 2
  slug: availity-is-auth-required-api
- baseURL: https://api.availity.com
  baseurl_source: declared
  description: Prior authorization and service review requests
  name: availity Service Reviews API
  phrasing_intents:
  - id: postAvailityIntelligentPayerNetworkV1ServiceReviews
    intent: Submit a prior authorization request
    question: How do I request prior authorization from a health plan through Availity?
  - id: listServiceReviews
    intent: List past service review submissions
    question: Can I see all the prior authorization requests our practice has submitted?
  - id: getServiceReview
    intent: Get a service review's status and details
    question: Has my prior authorization request been approved yet?
  phrasing_ops: 3
  slug: availity-service-reviews-api
- baseURL: https://api.availity.com
  baseurl_source: declared
  description: The Availity Payer List API from Availity — 1 operation(s) for availity payer list.
  name: Availity Availity Payer List API
  phrasing_intents:
  - id: getCustomPayerList
    intent: List payers and their transactions
    question: Which payers support a given transaction type like 270 eligibility inquiries?
  phrasing_ops: 1
  slug: availity-availity-payer-list-api
- baseURL: https://api.availity.com
  baseurl_source: declared
  description: The Claim Statuses API from Availity — 2 operation(s) for claim statuses.
  name: Availity Claim Statuses API
  phrasing_intents:
  - id: findClaimStatus
    intent: Check a claim's status with a status request
    question: How do I check the status of a claim submitted to a payer?
  - id: deleteClaimStatusesById
    intent: Delete a claim status record
    question: Can I delete a claim status record?
  - id: getClaimStatusById
    intent: Get a claim status by id
    question: What does a specific claim status record contain?
  phrasing_ops: 3
  slug: availity-claim-statuses-api
- baseURL: https://api.availity.com
  baseurl_source: declared
  description: The Configurations API from Availity — 1 operation(s) for configurations.
  name: Availity Configurations API
  phrasing_intents:
  - id: findConfigurations
    intent: Get configuration settings
    question: What payer settings are configured for a given type?
  phrasing_ops: 1
  slug: availity-configurations-api
- baseURL: https://api.availity.com
  baseurl_source: declared
  description: The Coverages API from Availity — 2 operation(s) for coverages.
  name: Availity Coverages API
  phrasing_intents:
  - id: createCoverage
    intent: Start or view a coverage request
    question: How do I check a patient's insurance coverage with a payer ID?
  - id: deleteCoverageById
    intent: Delete a coverage request
    question: How do I remove a coverage request?
  - id: getCoverageById
    intent: Get a coverage request
    question: What does a specific coverage request contain?
  phrasing_ops: 3
  slug: availity-coverages-api
- baseURL: https://api.availity.com
  baseurl_source: declared
  description: The Dental Claims API from Availity — 2 operation(s) for dental claims.
  name: Availity Dental Claims API
  phrasing_intents:
  - id: createDentalClaim
    intent: Submit a dental insurance claim
    question: How do I submit a dental claim for a patient?
  - id: getDentalClaim
    intent: Get a dental claim
    question: What does a submitted dental claim contain?
  phrasing_ops: 2
  slug: availity-dental-claims-api
- baseURL: https://api.availity.com
  baseurl_source: declared
  description: The Dfs API from Availity — 1 operation(s) for dfs.
  name: Availity Dfs API
  phrasing_intents:
  - id: download
    intent: Download a stored file by ID
    question: How do I download a file I stored in DFS?
  phrasing_ops: 1
  slug: availity-dfs-api
- baseURL: https://api.availity.com
  baseurl_source: declared
  description: The Institutional Claims API from Availity — 2 operation(s) for institutional claims.
  name: Availity Institutional Claims API
  phrasing_intents:
  - id: createInstitutionalClaim
    intent: Submit an institutional insurance claim
    question: How do I submit a hospital or institutional claim for a patient?
  - id: getInstitutionalClaim
    intent: Get an institutional claim
    question: What are the details of an institutional claim I submitted?
  phrasing_ops: 2
  slug: availity-institutional-claims-api
- baseURL: https://api.availity.com
  baseurl_source: declared
  description: The Patient Cost Estimator 2.0.0 Professional API from Availity — 2 operation(s) for patient cost estimator 2.0.0 professional.
  name: Availity Patient Cost Estimator 2.0.0 Professional API
  phrasing_intents:
  - id: submitProfPredetermination
    intent: Submit a professional predetermination request
    question: How do I get a professional claim estimated before billing a patient?
  - id: getProfessionalClaim
    intent: Check a professional predetermination result
    question: Has my professional predetermination request been processed?
  phrasing_ops: 2
  slug: availity-patient-cost-estimator-2-0-0-professional-api
- baseURL: https://api.availity.com
  baseurl_source: declared
  description: The Professional Claims API from Availity — 2 operation(s) for professional claims.
  name: Availity Professional Claims API
  phrasing_intents:
  - id: createProfessionalClaim
    intent: Submit a professional claim
    question: How do I submit a professional claim for a patient?
  - id: getProfessionalClaim
    intent: Get a professional claim
    question: What are the details of a professional claim?
  phrasing_ops: 2
  slug: availity-professional-claims-api
arazzos:
- description: Submit an X12 275 claim attachment, then poll for its processing status until the payer accepts it.
  name: Availity Claim Attachment (X12 275)
  slug: availity-claim-attachment-workflow
- description: Submit an X12 276 claim status request, then poll for the X12 277 claim status response until the payer finalizes it.
  name: Availity Claim Status Inquiry (X12 276/277)
  slug: availity-claim-status-inquiry-workflow
- description: Locate a payer that supports the 270 transaction, submit an X12 270 eligibility request, then retrieve the resulting 271 benefit response.
  name: Availity Eligibility and Benefits (X12 270/271)
  slug: availity-eligibility-benefits-workflow
- description: Determine whether authorization is required, create the X12 278 service review, attach supporting clinical documentation, then read back the authorization decision.
  name: Availity Prior Authorization (X12 278)
  slug: availity-prior-authorization-workflow
artifact_total: 206
collections:
- collection_type: open
  name: Availity Claim Attachments Auth Attachments API
  slug: open-availity-auth-attachments-api
- collection_type: open
  name: Availity Auth Attachments Claim Attachments API
  slug: open-availity-claim-attachments-api
- collection_type: open
  name: Availity Claim Attachments API
  slug: open-availity-claim-attachments
- collection_type: open
  name: Availity Claim Attachments Auth Attachments Claim Status API
  slug: open-availity-claim-status-api
- collection_type: open
  name: Availity Claim Status API
  slug: open-availity-claim-status
- collection_type: open
  name: Availity Claim Attachments Auth Attachments Eligibility API
  slug: open-availity-eligibility-api
- collection_type: open
  name: Availity Eligibility & Benefits API
  slug: open-availity-eligibility
- collection_type: open
  name: Availity Claim Attachments Auth Attachments Enhanced Claim Status API
  slug: open-availity-enhanced-claim-status-api
- collection_type: open
  name: Availity Claim Attachments Auth Attachments Is Auth Required API
  slug: open-availity-is-auth-required-api
common:
- group: design
  href: https://artifacts.apis.io/availity/rules/availity-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/availity-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/availity/rules/availity-rules.yml
  title: ''
  type: Spectral
  url: rules/availity-rules.yml
- group: design
  href: https://artifacts.apis.io/availity/rules/availity-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/availity-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/availity/json-ld/availity-service-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/availity-service-context.jsonld
- group: design
  href: https://artifacts.apis.io/availity/json-ld/availity-eligibility-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/availity-eligibility-context.jsonld
- group: design
  href: https://artifacts.apis.io/availity/json-ld/availity-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/availity-context.jsonld
- group: design
  href: https://artifacts.apis.io/availity/json-ld/availity-claim-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/availity-claim-context.jsonld
- group: design
  href: https://artifacts.apis.io/availity/json-ld/availity-availity-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/availity-availity-context.jsonld
- group: design
  href: https://artifacts.apis.io/availity/vocabulary/availity-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/availity-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/availity/lifecycle/availity-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/availity-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/availity/hosts/availity-hosts.yml
  title: ''
  type: Hosts
  url: hosts/availity-hosts.yml
- group: build
  href: https://artifacts.apis.io/availity/integrations/availity-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/availity-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/availity/vendors/availity-vendors.yml
  title: ''
  type: Vendors
  url: vendors/availity-vendors.yml
- group: other
  href: https://artifacts.apis.io/availity/capabilities/availity-capability-edges.yml
  title: Availity Business Capability Map
  type: CapabilityMap
  url: capabilities/availity-capability-edges.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/availity
- group: company
  title: ''
  type: Website
  url: https://www.availity.com
- group: start
  title: ''
  type: Portal
  url: https://developer.availity.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.availity.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.availity.com/partner/gettingstarted
- group: docs
  title: ''
  type: Documentation
  url: https://developer.availity.com/blog/2025/3/25/availity-api-guide
- group: operate
  title: ''
  type: Support
  url: https://developer.availity.com/partner/contact-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.availity.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.availity.com/Privacy-Policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/availity
- group: build
  title: ''
  type: SDKs
  url: https://availity.github.io/sdk-js/
- group: docs
  title: ''
  type: JSONSchema
  url: https://raw.githubusercontent.com/api-evangelist/availity/refs/heads/main/json-schema/availity-eligibility-schema.json
- group: design
  title: ''
  type: JSONLD
  url: https://raw.githubusercontent.com/api-evangelist/availity/refs/heads/main/json-ld/availity-eligibility-context.jsonld
- group: design
  title: ''
  type: JSONLD
  url: https://raw.githubusercontent.com/api-evangelist/availity/refs/heads/main/json-ld/availity-claim-context.jsonld
- group: design
  title: ''
  type: JSONLD
  url: https://raw.githubusercontent.com/api-evangelist/availity/refs/heads/main/json-ld/availity-service-context.jsonld
- group: design
  title: ''
  type: SpectralRules
  url: https://raw.githubusercontent.com/api-evangelist/availity/refs/heads/main/rules/availity-spectral-rules.yml
- group: design
  title: ''
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/availity/refs/heads/main/vocabulary/availity-vocabulary.yaml
- group: design
  title: ''
  type: ArazzoWorkflows
  url: ''
- group: agent
  href: https://artifacts.apis.io/availity/agentic-access/availity-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/availity-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/availity/security/availity-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/availity-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/availity/authentication/availity-authentication.yml
  title: ''
  type: Authentication
  url: authentication/availity-authentication.yml
- group: auth
  href: https://artifacts.apis.io/availity/scopes/availity-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/availity-scopes.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.availity.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.availity.com/portal/catalogue-products/healthcare-hipaa-transactions-1
- group: company
  title: ''
  type: Blog
  url: https://www.availity.com/blog/
- group: start
  title: ''
  type: SignUp
  url: https://developer.availity.com/portal/user/login
- group: auth
  title: ''
  type: Compliance
  url: https://www.availity.com/regulatory-compliance/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.availity.com
- group: build
  href: https://artifacts.apis.io/availity/packages/availity-packages.yml
  title: ''
  type: Packages
  url: packages/availity-packages.yml
- group: build
  href: https://artifacts.apis.io/availity/packages/availity-packages.yml
  title: ''
  type: SDKs
  url: packages/availity-packages.yml
- group: build
  href: https://artifacts.apis.io/availity/cli/availity-cli.yml
  title: ''
  type: CLI
  url: cli/availity-cli.yml
- group: design
  href: https://artifacts.apis.io/availity/components/availity-components.yml
  title: ''
  type: Components
  url: components/availity-components.yml
- group: start
  href: https://artifacts.apis.io/availity/sandbox/availity-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/availity-sandbox.yml
- group: design
  href: https://artifacts.apis.io/availity/conventions/availity-conventions.yml
  title: ''
  type: Conventions
  url: conventions/availity-conventions.yml
- group: design
  href: https://artifacts.apis.io/availity/errors/availity-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/availity-problem-types.yml
- group: design
  href: https://artifacts.apis.io/availity/lifecycle/availity-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/availity-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/availity/conformance/availity-conformance.yml
  title: ''
  type: Conformance
  url: conformance/availity-conformance.yml
- group: design
  href: https://artifacts.apis.io/availity/data-model/availity-data-model.yml
  title: ''
  type: DataModel
  url: data-model/availity-data-model.yml
- group: commercial
  href: https://artifacts.apis.io/availity/plans/availity-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/availity-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/availity/rate-limits/availity-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/availity-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/availity/finops/availity-finops.yml
  title: ''
  type: FinOps
  url: finops/availity-finops.yml
- group: agent
  href: https://artifacts.apis.io/availity/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/availity/llms/availity-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/availity-llms.txt
- group: docs
  href: https://artifacts.apis.io/availity/openapi/_harvested/availity-aws-payer-list-swagger.json
  title: Availity AWS Payer List (Swagger 2.0, first-party)
  type: OpenAPI
  url: openapi/_harvested/availity-aws-payer-list-swagger.json
- group: docs
  href: https://artifacts.apis.io/availity/openapi/_harvested/availity-care-cost-estimator-institutional-swagger.json
  title: Availity Patient Cost Estimator 1.0.0 - Institutional (Swagger 2.0, first-party)
  type: OpenAPI
  url: openapi/_harvested/availity-care-cost-estimator-institutional-swagger.json
- group: docs
  href: https://artifacts.apis.io/availity/openapi/_harvested/availity-care-cost-estimator-professional-swagger.json
  title: Availity Patient Cost Estimator 1.0.0 - Professional (Swagger 2.0, first-party)
  type: OpenAPI
  url: openapi/_harvested/availity-care-cost-estimator-professional-swagger.json
- group: docs
  href: https://artifacts.apis.io/availity/openapi/_harvested/availity-claim-statuses-swagger.json
  title: Availity Claim Statuses (Swagger 2.0, first-party)
  type: OpenAPI
  url: openapi/_harvested/availity-claim-statuses-swagger.json
- group: docs
  href: https://artifacts.apis.io/availity/openapi/_harvested/availity-configurations-swagger.json
  title: Availity Configurations (Swagger 2.0, first-party)
  type: OpenAPI
  url: openapi/_harvested/availity-configurations-swagger.json
- group: docs
  href: https://artifacts.apis.io/availity/openapi/_harvested/availity-coverages-swagger.json
  title: Availity Coverages (Swagger 2.0, first-party)
  type: OpenAPI
  url: openapi/_harvested/availity-coverages-swagger.json
- group: docs
  href: https://artifacts.apis.io/availity/openapi/_harvested/availity-dental-claims-swagger.json
  title: Availity Dental Claims (Swagger 2.0, first-party)
  type: OpenAPI
  url: openapi/_harvested/availity-dental-claims-swagger.json
- group: docs
  href: https://artifacts.apis.io/availity/openapi/_harvested/availity-dfs-swagger.json
  title: Availity Dfs (Swagger 2.0, first-party)
  type: OpenAPI
  url: openapi/_harvested/availity-dfs-swagger.json
- group: docs
  href: https://artifacts.apis.io/availity/openapi/_harvested/availity-patient-cost-estimator-professional-swagger.json
  title: Availity Patient Cost Estimator 2.0.0 - Professional (Swagger 2.0, first-party)
  type: OpenAPI
  url: openapi/_harvested/availity-patient-cost-estimator-professional-swagger.json
- group: docs
  href: https://artifacts.apis.io/availity/openapi/_harvested/availity-payer-list-swagger.json
  title: Availity Payer List (Swagger 2.0, first-party)
  type: OpenAPI
  url: openapi/_harvested/availity-payer-list-swagger.json
- group: docs
  href: https://artifacts.apis.io/availity/openapi/_harvested/availity-service-reviews-swagger.json
  title: Availity Service Reviews (Swagger 2.0, first-party)
  type: OpenAPI
  url: openapi/_harvested/availity-service-reviews-swagger.json
- group: other
  href: https://artifacts.apis.io/availity/overlays/availity-aws-payer-list-overlay.yaml
  title: API Evangelist enhancements for Availity AWS Payer List
  type: Overlay
  url: overlays/availity-aws-payer-list-overlay.yaml
- group: other
  href: https://artifacts.apis.io/availity/overlays/availity-care-cost-estimator-institutional-overlay.yaml
  title: API Evangelist enhancements for Availity Patient Cost Estimator 1.0.0 - Institutional
  type: Overlay
  url: overlays/availity-care-cost-estimator-institutional-overlay.yaml
- group: other
  href: https://artifacts.apis.io/availity/overlays/availity-care-cost-estimator-professional-overlay.yaml
  title: API Evangelist enhancements for Availity Patient Cost Estimator 1.0.0 - Professional
  type: Overlay
  url: overlays/availity-care-cost-estimator-professional-overlay.yaml
- group: other
  href: https://artifacts.apis.io/availity/overlays/availity-claim-statuses-overlay.yaml
  title: API Evangelist enhancements for Availity Claim Statuses
  type: Overlay
  url: overlays/availity-claim-statuses-overlay.yaml
- group: other
  href: https://artifacts.apis.io/availity/overlays/availity-configurations-overlay.yaml
  title: API Evangelist enhancements for Availity Configurations
  type: Overlay
  url: overlays/availity-configurations-overlay.yaml
- group: other
  href: https://artifacts.apis.io/availity/overlays/availity-coverages-overlay.yaml
  title: API Evangelist enhancements for Availity Coverages
  type: Overlay
  url: overlays/availity-coverages-overlay.yaml
- group: other
  href: https://artifacts.apis.io/availity/overlays/availity-dental-claims-overlay.yaml
  title: API Evangelist enhancements for Availity Dental Claims
  type: Overlay
  url: overlays/availity-dental-claims-overlay.yaml
- group: other
  href: https://artifacts.apis.io/availity/overlays/availity-dfs-overlay.yaml
  title: API Evangelist enhancements for Availity Dfs
  type: Overlay
  url: overlays/availity-dfs-overlay.yaml
- group: other
  href: https://artifacts.apis.io/availity/overlays/availity-patient-cost-estimator-professional-overlay.yaml
  title: API Evangelist enhancements for Availity Patient Cost Estimator 2.0.0 - Professional
  type: Overlay
  url: overlays/availity-patient-cost-estimator-professional-overlay.yaml
- group: other
  href: https://artifacts.apis.io/availity/overlays/availity-payer-list-overlay.yaml
  title: API Evangelist enhancements for Availity Payer List
  type: Overlay
  url: overlays/availity-payer-list-overlay.yaml
- group: other
  href: https://artifacts.apis.io/availity/overlays/availity-service-reviews-overlay.yaml
  title: API Evangelist enhancements for Availity Service Reviews
  type: Overlay
  url: overlays/availity-service-reviews-overlay.yaml
- group: commercial
  href: https://artifacts.apis.io/availity/terms/availity-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/availity-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/availity/privacy/availity-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/availity-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/availity/compliance/availity-compliance.yml
  title: ''
  type: Attestations
  url: compliance/availity-compliance.yml
- group: other
  href: https://artifacts.apis.io/availity/eligibility/availity-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/availity-eligibility.yml
created: '2026-04-20'
description: Availity is a healthcare information network and clearinghouse providing REST APIs for real-time HIPAA EDI transactions. The platform processes over 11 billion annual healthcare transactions connecting providers, health plans, and vendors nationwide. Create your application and subscribe to a plan to make use of Availity APIs for eligibility verification, claims management, prior authorization, and patient cost estimation.
examples:
- key_count: 6
  name: Availity Createclaimstatusinquiry Example
  slug: availity-createclaimstatusinquiry-example
- key_count: 6
  name: Availity Createservicereview Example
  slug: availity-createservicereview-example
- key_count: 5
  name: Availity Eligibility Example
  slug: availity-eligibility-example
- key_count: 6
  name: Availity Submitclaimattachment Example
  slug: availity-submitclaimattachment-example
- key_count: 5
  name: Claim Attachments Claim Attachment Request Example
  slug: claim-attachments-claim-attachment-request-example
- key_count: 3
  name: Claim Attachments Claim Attachment Response Example
  slug: claim-attachments-claim-attachment-response-example
- key_count: 2
  name: Claim Status Async Job Response Example
  slug: claim-status-async-job-response-example
- key_count: 3
  name: Claim Status Claim Status List Example
  slug: claim-status-claim-status-list-example
- key_count: 6
  name: Claim Status Claim Status Request Example
  slug: claim-status-claim-status-request-example
- key_count: 6
  name: Claim Status Claim Status Response Example
  slug: claim-status-claim-status-response-example
- key_count: 6
  name: Claim Status Detail Search Request Example
  slug: claim-status-detail-search-request-example
- key_count: 8
  name: Claim Status Search By276 Request Example
  slug: claim-status-search-by276-request-example
- key_count: 8
  name: Claim Status Summary Search Request Example
  slug: claim-status-summary-search-request-example
- key_count: 7
  name: Eligibility Benefit Example
  slug: eligibility-benefit-example
- key_count: 8
  name: Eligibility Coverage Example
  slug: eligibility-coverage-example
- key_count: 5
  name: Eligibility Dependent Example
  slug: eligibility-dependent-example
- key_count: 4
  name: Eligibility Eligibility Error Example
  slug: eligibility-eligibility-error-example
- key_count: 3
  name: Eligibility Eligibility List Example
  slug: eligibility-eligibility-list-example
- key_count: 2
  name: Eligibility Eligibility Request Example
  slug: eligibility-eligibility-request-example
- key_count: 5
  name: Eligibility Eligibility Response Example
  slug: eligibility-eligibility-response-example
- key_count: 2
  name: Eligibility Payer Example
  slug: eligibility-payer-example
- key_count: 3
  name: Eligibility Payer Info Example
  slug: eligibility-payer-info-example
- key_count: 1
  name: Eligibility Payer List Example
  slug: eligibility-payer-list-example
- key_count: 5
  name: Eligibility Plan Information Example
  slug: eligibility-plan-information-example
- key_count: 6
  name: Eligibility Provider Example
  slug: eligibility-provider-example
- key_count: 7
  name: Eligibility Subscriber Example
  slug: eligibility-subscriber-example
- key_count: 7
  name: Eligibility Subscriber Info Example
  slug: eligibility-subscriber-info-example
- key_count: 2
  name: Service Reviews Async Job Response Example
  slug: service-reviews-async-job-response-example
- key_count: 6
  name: Service Reviews Attachment Request Example
  slug: service-reviews-attachment-request-example
- key_count: 2
  name: Service Reviews Attachment Status Response Example
  slug: service-reviews-attachment-status-response-example
- key_count: 1
  name: Service Reviews Is Auth Required Request Example
  slug: service-reviews-is-auth-required-request-example
- key_count: 3
  name: Service Reviews Is Auth Required Response Example
  slug: service-reviews-is-auth-required-response-example
- key_count: 3
  name: Service Reviews Service Review List Example
  slug: service-reviews-service-review-list-example
- key_count: 5
  name: Service Reviews Service Review Request Example
  slug: service-reviews-service-review-request-example
- key_count: 5
  name: Service Reviews Service Review Response Example
  slug: service-reviews-service-review-response-example
features:
- description: Client credentials grant flow with 5-minute token expiration and HTTPS/TLS encryption for secure API access.
  name: OAuth 2.0 Authentication
- description: Processing over 8.8 million daily transactions and 11 billion annual healthcare transactions across all major health plans.
  name: Real-Time EDI Transactions
- description: Access to every major health plan nationwide and over 1 million providers through the Availity clearinghouse.
  name: Nationwide Payer Network
- description: Returns JSON and XML representations including errors using HTTP response codes. Supports CSV, PDF, PNG, and XLS for specific endpoints.
  name: Multi-Format Responses
- description: Collection resources support offset/limit pagination with limit range of 1-50 items per request with link relations.
  name: Cursor-Based Pagination
- description: Demo subscriptions support custom response selection via X-Api-Mock-Scenario-ID and X-Api-Mock-Response headers.
  name: Mock/Sandbox Testing
- description: Standard tier provides 100,000 calls per day and 100 calls per second for HIPAA transaction APIs.
  name: Rate Limiting
- description: Full support for HIPAA EDI version 005010 transactions including 270/271, 276/277, 278, and 835 transaction sets.
  name: ASC X12 EDI Standards
finops:
- has_sources: true
  method: derived
  name: Availity Finops
  primary_unit: ''
  service_category: ''
  slug: availity-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/availity.png
integrations:
- description: Integrates with electronic health record systems to embed eligibility and claims workflows into clinical workflows.
  name: EHR Systems
- description: Connects practice management software to payer networks for revenue cycle management and claims processing.
  name: Practice Management Systems
- description: Integrates with RCM platforms to automate eligibility verification, claim submission, and payment reconciliation.
  name: Revenue Cycle Management Platforms
- description: Direct integration with BCBS plans nationwide for eligibility, claims, and prior authorization transactions.
  name: Blue Cross Blue Shield Plans
- description: Integration with Humana for care reminders, eligibility verification, and claims processing.
  name: Humana
- description: Integration with Molina Healthcare for eligibility and benefits verification and care reminders.
  name: Molina Healthcare
- description: Integration with Florida Blue for care reminders and real-time eligibility verification.
  name: Florida Blue
- description: Integration with Healthfirst New York for eligibility and care gap identification.
  name: Healthfirst New York
json_schemas:
- name: AsyncJobResponse
  property_count: 2
  slug: availity-asyncjobresponse
- name: AttachmentRequest
  property_count: 6
  slug: availity-attachmentrequest
- name: AttachmentStatusResponse
  property_count: 2
  slug: availity-attachmentstatusresponse
- name: Benefit
  property_count: 7
  slug: availity-benefit
- name: ClaimAttachmentRequest
  property_count: 5
  slug: availity-claimattachmentrequest
- name: ClaimAttachmentResponse
  property_count: 3
  slug: availity-claimattachmentresponse
- name: ClaimStatusList
  property_count: 3
  slug: availity-claimstatuslist
- name: ClaimStatusRequest
  property_count: 6
  slug: availity-claimstatusrequest
- name: ClaimStatusResponse
  property_count: 6
  slug: availity-claimstatusresponse
- name: Coverage
  property_count: 8
  slug: availity-coverage
- name: Dependent
  property_count: 5
  slug: availity-dependent
- name: DetailSearchRequest
  property_count: 6
  slug: availity-detailsearchrequest
- name: Availity Eligibility Response
  property_count: 8
  slug: availity-eligibility
- name: EligibilityError
  property_count: 4
  slug: availity-eligibilityerror
- name: EligibilityList
  property_count: 3
  slug: availity-eligibilitylist
- name: EligibilityRequest
  property_count: 6
  slug: availity-eligibilityrequest
- name: EligibilityResponse
  property_count: 8
  slug: availity-eligibilityresponse
- name: Error
  property_count: 3
  slug: availity-error
- name: IsAuthRequiredRequest
  property_count: 1
  slug: availity-isauthrequiredrequest
- name: IsAuthRequiredResponse
  property_count: 3
  slug: availity-isauthrequiredresponse
- name: Payer
  property_count: 2
  slug: availity-payer
- name: PayerInfo
  property_count: 3
  slug: availity-payerinfo
- name: PayerList
  property_count: 1
  slug: availity-payerlist
- name: PlanInformation
  property_count: 5
  slug: availity-planinformation
- name: Provider
  property_count: 6
  slug: availity-provider
- name: SearchBy276Request
  property_count: 8
  slug: availity-searchby276request
- name: ServiceReviewList
  property_count: 3
  slug: availity-servicereviewlist
- name: ServiceReviewRequest
  property_count: 5
  slug: availity-servicereviewrequest
- name: ServiceReviewResponse
  property_count: 5
  slug: availity-servicereviewresponse
- name: Subscriber
  property_count: 7
  slug: availity-subscriber
- name: SubscriberInfo
  property_count: 7
  slug: availity-subscriberinfo
- name: SummarySearchRequest
  property_count: 8
  slug: availity-summarysearchrequest
- name: ClaimAttachmentRequest
  property_count: 5
  slug: claim-attachments-claim-attachment-request
- name: ClaimAttachmentResponse
  property_count: 3
  slug: claim-attachments-claim-attachment-response
- name: AsyncJobResponse
  property_count: 2
  slug: claim-status-async-job-response
- name: ClaimStatusList
  property_count: 3
  slug: claim-status-claim-status-list
- name: ClaimStatusRequest
  property_count: 6
  slug: claim-status-claim-status-request
- name: ClaimStatusResponse
  property_count: 6
  slug: claim-status-claim-status-response
- name: DetailSearchRequest
  property_count: 6
  slug: claim-status-detail-search-request
- name: SearchBy276Request
  property_count: 8
  slug: claim-status-search-by276-request
- name: SummarySearchRequest
  property_count: 8
  slug: claim-status-summary-search-request
- name: Benefit
  property_count: 7
  slug: eligibility-benefit
- name: Coverage
  property_count: 8
  slug: eligibility-coverage
- name: Dependent
  property_count: 5
  slug: eligibility-dependent
- name: EligibilityError
  property_count: 4
  slug: eligibility-eligibility-error
- name: EligibilityList
  property_count: 3
  slug: eligibility-eligibility-list
- name: EligibilityRequest
  property_count: 6
  slug: eligibility-eligibility-request
- name: EligibilityResponse
  property_count: 8
  slug: eligibility-eligibility-response
- name: PayerInfo
  property_count: 3
  slug: eligibility-payer-info
- name: PayerList
  property_count: 1
  slug: eligibility-payer-list
- name: Payer
  property_count: 2
  slug: eligibility-payer
- name: PlanInformation
  property_count: 5
  slug: eligibility-plan-information
- name: Provider
  property_count: 6
  slug: eligibility-provider
- name: SubscriberInfo
  property_count: 7
  slug: eligibility-subscriber-info
- name: Subscriber
  property_count: 7
  slug: eligibility-subscriber
- name: AsyncJobResponse
  property_count: 2
  slug: service-reviews-async-job-response
- name: AttachmentRequest
  property_count: 6
  slug: service-reviews-attachment-request
- name: AttachmentStatusResponse
  property_count: 2
  slug: service-reviews-attachment-status-response
- name: IsAuthRequiredRequest
  property_count: 1
  slug: service-reviews-is-auth-required-request
- name: IsAuthRequiredResponse
  property_count: 3
  slug: service-reviews-is-auth-required-response
- name: ServiceReviewList
  property_count: 3
  slug: service-reviews-service-review-list
- name: ServiceReviewRequest
  property_count: 5
  slug: service-reviews-service-review-request
- name: ServiceReviewResponse
  property_count: 5
  slug: service-reviews-service-review-response
json_structures:
- name: Availity Eligibility Structure
  property_count: 8
  slug: availity-eligibility-structure
- name: Availity Structure
  property_count: 0
  slug: availity-structure
- name: Claim Attachments Claim Attachment Request Structure
  property_count: 5
  slug: claim-attachments-claim-attachment-request-structure
- name: Claim Attachments Claim Attachment Response Structure
  property_count: 3
  slug: claim-attachments-claim-attachment-response-structure
- name: Claim Status Async Job Response Structure
  property_count: 2
  slug: claim-status-async-job-response-structure
- name: Claim Status Claim Status List Structure
  property_count: 3
  slug: claim-status-claim-status-list-structure
- name: Claim Status Claim Status Request Structure
  property_count: 6
  slug: claim-status-claim-status-request-structure
- name: Claim Status Claim Status Response Structure
  property_count: 6
  slug: claim-status-claim-status-response-structure
- name: Claim Status Detail Search Request Structure
  property_count: 6
  slug: claim-status-detail-search-request-structure
- name: Claim Status Search By276 Request Structure
  property_count: 8
  slug: claim-status-search-by276-request-structure
- name: Claim Status Summary Search Request Structure
  property_count: 8
  slug: claim-status-summary-search-request-structure
- name: Eligibility Benefit Structure
  property_count: 7
  slug: eligibility-benefit-structure
- name: Eligibility Coverage Structure
  property_count: 8
  slug: eligibility-coverage-structure
- name: Eligibility Dependent Structure
  property_count: 5
  slug: eligibility-dependent-structure
- name: Eligibility Eligibility Error Structure
  property_count: 4
  slug: eligibility-eligibility-error-structure
- name: Eligibility Eligibility List Structure
  property_count: 3
  slug: eligibility-eligibility-list-structure
- name: Eligibility Eligibility Request Structure
  property_count: 6
  slug: eligibility-eligibility-request-structure
- name: Eligibility Eligibility Response Structure
  property_count: 8
  slug: eligibility-eligibility-response-structure
- name: Eligibility Payer Info Structure
  property_count: 3
  slug: eligibility-payer-info-structure
- name: Eligibility Payer List Structure
  property_count: 1
  slug: eligibility-payer-list-structure
- name: Eligibility Payer Structure
  property_count: 2
  slug: eligibility-payer-structure
- name: Eligibility Plan Information Structure
  property_count: 5
  slug: eligibility-plan-information-structure
- name: Eligibility Provider Structure
  property_count: 6
  slug: eligibility-provider-structure
- name: Eligibility Subscriber Info Structure
  property_count: 7
  slug: eligibility-subscriber-info-structure
- name: Eligibility Subscriber Structure
  property_count: 7
  slug: eligibility-subscriber-structure
- name: Service Reviews Async Job Response Structure
  property_count: 2
  slug: service-reviews-async-job-response-structure
- name: Service Reviews Attachment Request Structure
  property_count: 6
  slug: service-reviews-attachment-request-structure
- name: Service Reviews Attachment Status Response Structure
  property_count: 2
  slug: service-reviews-attachment-status-response-structure
- name: Service Reviews Is Auth Required Request Structure
  property_count: 1
  slug: service-reviews-is-auth-required-request-structure
- name: Service Reviews Is Auth Required Response Structure
  property_count: 3
  slug: service-reviews-is-auth-required-response-structure
- name: Service Reviews Service Review List Structure
  property_count: 3
  slug: service-reviews-service-review-list-structure
- name: Service Reviews Service Review Request Structure
  property_count: 5
  slug: service-reviews-service-review-request-structure
- name: Service Reviews Service Review Response Structure
  property_count: 5
  slug: service-reviews-service-review-response-structure
jsonld:
- class_count: 2
  name: Availity Availity Context
  property_count: 32
  slug: availity-availity-context
- class_count: 9
  name: Availity Claim Context
  property_count: 45
  slug: availity-claim-context
- class_count: 0
  name: Availity Context
  property_count: 5
  slug: availity-context
- class_count: 15
  name: Availity Eligibility Context
  property_count: 58
  slug: availity-eligibility-context
- class_count: 8
  name: Availity Service Context
  property_count: 30
  slug: availity-service-context
layout: provider
modified: '2026-10-20'
name: Availity
nav: Providers
network: true
overview: 'Availity publishes 14 API contracts, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including Auth Attachments API, Claim Attachments API, Claim Status API, and 15 more. Tagged areas include Healthcare, Clearinghouse, HIPAA, X12 EDI, and Eligibility.


  The Availity catalog on APIs.io includes 5 JSON-LD contexts and 3 Spectral governance rulesets.


  Availity''s developer surface includes developer portal, documentation, getting-started guide, support, authentication, API reference, engineering blog, and 75 more developer resources.'
plans:
- name: Availity Plans Pricing
  plan_count: 7
  slug: availity-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 4
  name: Availity Rate Limits
  slug: availity-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Availity — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: availity-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 56
  extends:
  - spectral:oas
  name: Availity API Rules
  rule_count: 15
  severity_counts:
    error: 13
    hint: 0
    info: 1
    warn: 1
  slug: availity-rules
- authorship: generated
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: Availity API Rules
  rule_count: 10
  severity_counts:
    error: 1
    hint: 0
    info: 2
    warn: 7
  slug: availity-spectral-rules
scopes:
- name: Availity Scopes
  scope_count: 10
  slug: availity-scopes
  summary_line: 10 scopes
score:
  band: strong
  composite: 66.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.59
      facet: regulatory
      mean: 16.6
      score: 27.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 65.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.18
  coverage:
    artifact_dirs: 47
    catalog_earned: 89.4
    catalog_earned_first_party: 24.0
    catalog_gap: 25.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 31.8
    contract_quality: 68.7
    developer_ergonomics: 78.5
    discoverability: 78.6
    operational_transparency: 54.8
  previous_composite: 66.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 16
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 27.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/availity/availity-2026-06-20T172716.png
security:
- kind: authentication
  name: Availity Authentication
  slug: availity-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Availity Domain Security
  slug: availity-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: availity-authenticate
  slug: availity-authenticate
  url: https://artifacts.apis.io/availity/skills/availity-authenticate.md
- name: availity-claim-status-inquiry
  slug: availity-claim-status-inquiry
  url: https://artifacts.apis.io/availity/skills/availity-claim-status-inquiry.md
- name: availity-eligibility-and-benefits
  slug: availity-eligibility-and-benefits
  url: https://artifacts.apis.io/availity/skills/availity-eligibility-and-benefits.md
- name: availity-patient-cost-estimate
  slug: availity-patient-cost-estimate
  url: https://artifacts.apis.io/availity/skills/availity-patient-cost-estimate.md
- name: availity-prior-authorization
  slug: availity-prior-authorization
  url: https://artifacts.apis.io/availity/skills/availity-prior-authorization.md
slug: availity
tags:
- Healthcare
- Clearinghouse
- HIPAA
- X12 EDI
- Eligibility
- Claims
- Prior Authorization
- Revenue Cycle Management
- Payers
- Price Transparency
- Health Insurance
use_cases:
- description: Verify patient insurance coverage, co-pays, deductibles, and benefits in real time before scheduling or rendering services.
  name: Real-Time Eligibility Verification
- description: Track submitted claims through adjudication, checking ACKNOWLEDGED, PENDING, PAID, DENIED, and ADJUSTED statuses.
  name: Claim Status Tracking
- description: Submit and track prior authorization requests using X12 278 transactions to check if authorization is required before service delivery.
  name: Prior Authorization Management
- description: Estimate patient out-of-pocket costs before services are rendered to meet price transparency requirements and inform patients.
  name: Patient Cost Estimation
- description: Electronically attach clinical documentation to claims and authorizations, reducing manual faxing and accelerating adjudication.
  name: Electronic Claim Attachments
- description: Retrieve real-time care reminders during eligibility checks to identify preventive care gaps and coordinate outreach.
  name: Care Gap Identification
- description: Retrieve member ID cards digitally during eligibility verification, reducing administrative burden and improving patient experience.
  name: Digital Member ID Cards
- description: Connect to all major payers through a single clearinghouse API rather than managing individual payer connections.
  name: Multi-Payer Data Consolidation
website: https://www.availity.com
---
