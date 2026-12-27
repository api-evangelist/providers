---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
    event_surface_described: verified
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
  score: 37.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 30
  human_in_the_loop: 0
  name: Sikoia Agentic Access
  operation_count: 71
  slug: sikoia-agentic-access
  summary_line: 71 operations · 30 acting
api_count: 1
apis:
- baseURL: https://api.sikoia.com
  baseurl_source: declared
  description: The Adverse Media API from Sikoia — 2 operation(s) for adverse media.
  name: Sikoia Adverse Media API
  phrasing_intents:
  - id: POST_v2-adverse-media
    intent: Check an entity for adverse media
    question: Has this company or person been mentioned in adverse media?
  - id: GET_v2-entity_type-entity_id-adverse-media
    intent: List adverse media searches for an entity
    question: How many adverse media searches have been run on this entity?
  phrasing_ops: 2
  slug: sikoia-adverse-media-api
- baseURL: https://api.sikoia.com
  baseurl_source: declared
  description: The Affordability Insights API from Sikoia — 5 operation(s) for affordability insights.
  name: Sikoia Affordability Insights API
  phrasing_intents:
  - id: POST_v2-affordability-insights
    intent: Request an affordability insight
    question: Can I get an affordability insight for a case, person or company?
  - id: GET_v2-entity_type-entity_id-affordability-insights
    intent: List affordability insight requests for an entity
    question: Which affordability insight requests have been made for a person or company?
  - id: GET_v2-affordability-insights-request_id
    intent: Retrieve an affordability insight
    question: How do I get the affordability insight once its request is done?
  - id: GET_v2-affordability-insights-request_id-transactions
    intent: Get a monthly transaction summary for an insight
    question: Can I see how much a person or company spent each month for an affordability insight?
  - id: GET_v2-affordability-insights-request_id-transaction-details
    intent: Get all transaction details for an insight
    question: Can I see every transaction used to generate an affordability insight?
  phrasing_ops: 5
  slug: sikoia-affordability-insights-api
- baseURL: https://api.sikoia.com
  baseurl_source: declared
  description: The Authentication API from Sikoia — 1 operation(s) for authentication.
  name: Sikoia Authentication API
  phrasing_intents:
  - id: POST_token
    intent: Get an access token for the API
    question: How do I get an access token to call the Sikoia API?
  phrasing_ops: 1
  slug: sikoia-authentication-api
- baseURL: https://api.sikoia.com
  baseurl_source: declared
  description: The Banking API from Sikoia — 8 operation(s) for banking.
  name: Sikoia Banking API
  phrasing_intents:
  - id: POST_v2-openbanking
    intent: Start an Open Banking connection
    question: How do I get a customer's bank accounts connected through Open Banking?
  - id: GET_v2-openbanking-bank_connection_id
    intent: Check an Open Banking connection
    question: Has the customer finished consenting to their bank connection?
  - id: DELETE_v2-openbanking-bank_connection_id
    intent: Delete an Open Banking connection
    question: Can I disconnect a customer's bank connection and remove all its data?
  - id: GET_v2-entity_type-entity_id-openbanking
    intent: List Open Banking connections
    question: Which Open Banking connections have I requested for a customer?
  - id: GET_v2-bankaccounts-account_connection_id
    intent: Get an account's details
    question: What are the details of a bank account connected through Open Banking?
  - id: GET_v2-entity_type-entity_id-bankaccounts
    intent: List an entity's bank accounts
    question: Which bank accounts are linked to a customer?
  - id: GET_v2-bankaccounts-account_connection_id-balances
    intent: Get an account's balances
    question: What are the current balances of a connected bank account?
  - id: GET_v2-bankaccounts-account_connection_id-transactions
    intent: Get an account's transactions
    question: What transactions are in a connected bank account?
  phrasing_ops: 9
  slug: sikoia-banking-api
- baseURL: https://api.sikoia.com
  baseurl_source: declared
  description: The Cases API from Sikoia — 2 operation(s) for cases.
  name: Sikoia Cases API
  phrasing_intents:
  - id: GET_v2-cases
    intent: List cases
    question: Which cases are open in my Sikoia account?
  - id: POST_v2-cases
    intent: Create a case
    question: How do I open a new case for a company?
  - id: GET_v2-cases-case_id
    intent: Retrieve a case
    question: What companies and people are in a specific case?
  - id: PATCH_v2-cases-case_id
    intent: Update a case
    question: How do I change the stage of an existing case?
  - id: DELETE_v2-cases-case_id
    intent: Delete a case and its contents
    question: How do I delete a case and everything in it?
  phrasing_ops: 5
  slug: sikoia-cases-api
- baseURL: https://api.sikoia.com
  baseurl_source: declared
  description: The Checklist API from Sikoia — 1 operation(s) for checklist.
  name: Sikoia Checklist API
  phrasing_intents:
  - id: POST_v2-completeness-income-checks
    intent: Run a completeness and income check
    question: How do I check whether an entity's documents are complete and verify its income?
  phrasing_ops: 1
  slug: sikoia-checklist-api
- baseURL: https://api.sikoia.com
  baseurl_source: declared
  description: The Companies & People API from Sikoia — 2 operation(s) for companies & people.
  name: Sikoia Companies & People API
  phrasing_intents:
  - id: POST_v2-cases-case_id-entities
    intent: Add companies or people to a case
    question: How do I add a company to a case and get its registry data?
  - id: PATCH_v2-cases-case_id-entities
    intent: Update companies or people in a case
    question: How do I change the details of a company already in a case?
  - id: POST_v2-cases-case_id-entities-delete
    intent: Remove companies or people from a case
    question: How do I remove a company from a case?
  phrasing_ops: 3
  slug: sikoia-companies-people-api
- baseURL: https://api.sikoia.com
  baseurl_source: declared
  description: The Company Credit Report API from Sikoia — 4 operation(s) for company credit report.
  name: Sikoia Company Credit Report API
  phrasing_intents:
  - id: POST_v2-company-credit-reports
    intent: Request a company credit report
    question: How do I pull a credit report for a company?
  - id: GET_v2-companies-company_id-credit-reports
    intent: List a company's credit report requests
    question: Which credit report requests have been made for a company?
  - id: GET_v2-company-credit-reports-request_id
    intent: Retrieve a credit report
    question: How do I get the full credit report for a request?
  - id: POST_v2-company-credit-reports-picklist
    intent: Resolve a credit report picklist
    question: How do I resolve a company credit report picklist?
  phrasing_ops: 4
  slug: sikoia-company-credit-report-api
- baseURL: https://api.sikoia.com
  baseurl_source: declared
  description: The Company Registry API from Sikoia — 5 operation(s) for company registry.
  name: Sikoia Company Registry API
  phrasing_intents:
  - id: POST_v2-company-registry-data
    intent: Request registry data for a company
    question: How do I pull company registry data for a company I already have?
  - id: GET_v2-companies-company_id-registry-data
    intent: List registry data requests for a company
    question: Which registry data requests have been made for a company?
  - id: GET_v2-company-registry-data-request_id
    intent: Retrieve registry data for a request
    question: How do I get the full registry data for a request?
  - id: POST_v2-company-registry-data-picklist
    intent: Resolve a registry picklist
    question: How do I pick one company from a registry picklist?
  - id: POST_v2-company-registry-data-search
    intent: Search company registries
    question: How do I find a company in business registries by name?
  phrasing_ops: 5
  slug: sikoia-company-registry-api
- baseURL: https://api.sikoia.com
  baseurl_source: declared
  description: The Data Sources API from Sikoia — 1 operation(s) for data sources.
  name: Sikoia Data Sources API
  phrasing_intents:
  - id: GET_v2-entity_type-entity_id-insight-data-sources
    intent: List data sources for an entity
    question: Which data sources are attached to a customer and what status are they in?
  phrasing_ops: 1
  slug: sikoia-data-sources-api
- baseURL: https://api.sikoia.com
  baseurl_source: declared
  description: The Documents API from Sikoia — 5 operation(s) for documents.
  name: Sikoia Documents API
  phrasing_intents:
  - id: POST_v2-documents
    intent: Upload a document to a case, person or company
    question: How do I upload a scanned contract into a case?
  - id: GET_v2-documents-document_id
    intent: Get a document's download URI
    question: How do I download a document I uploaded?
  - id: DELETE_v2-documents-document_id
    intent: Delete a document
    question: Can I delete a document I uploaded by mistake?
  - id: GET_v2-entity_type-entity_id-documents
    intent: List documents attached to an entity
    question: Which documents are attached to a case or person?
  - id: GET_v2-entity_type-entity_id-integrity-checks
    intent: List integrity checklist requests for an entity
    question: Which integrity check requests have been made for a case?
  - id: GET_v2-documents-document_id-integrity-checks
    intent: Get an integrity checklist result
    question: What did the integrity check find for a document?
  phrasing_ops: 6
  slug: sikoia-documents-api
- baseURL: https://api.sikoia.com
  baseurl_source: declared
  description: The Excel Report API from Sikoia — 1 operation(s) for excel report.
  name: Sikoia Excel Report API
  phrasing_intents:
  - id: GET_v2-entity_type-entity_id-excel-report
    intent: Generate an Excel report for an entity
    question: Can I get an Excel summary of income and employment verification for an entity?
  phrasing_ops: 1
  slug: sikoia-excel-report-api
- baseURL: https://api.sikoia.com
  baseurl_source: declared
  description: The Identity Verification API from Sikoia — 3 operation(s) for identity verification.
  name: Sikoia Identity Verification API
  phrasing_intents:
  - id: POST_v2-identity
    intent: Start an identity verification for a person
    question: How do I start an identity verification for a person?
  - id: GET_v2-persons-person_id-identity-verifications
    intent: List a person's identity verification requests
    question: Which identity verification requests have been made for a person?
  - id: GET_v2-identity-request_id
    intent: Get the result of an identity verification
    question: What was the result of a specific identity verification?
  phrasing_ops: 3
  slug: sikoia-identity-verification-api
- baseURL: https://api.sikoia.com
  baseurl_source: declared
  description: The Income & Employer Verification API from Sikoia — 4 operation(s) for income & employer verification.
  name: Sikoia Income & Employer Verification API
  phrasing_intents:
  - id: POST_v2-income-employer
    intent: Request income and employer verification
    question: How do I verify a person's income and employer?
  - id: GET_v2-entity_type-entity_id-incomeemployer
    intent: List income and employer verifications
    question: Which income and employer verifications have been requested for a person?
  - id: GET_v2-income-employer-request_id
    intent: Retrieve an income and employer verification
    question: What does a specific income and employer verification contain?
  - id: GET_v2-income-employer-request_id-additional-details
    intent: Get documents behind an income verification
    question: Which payslips and bank statements made up a specific income verification?
  phrasing_ops: 4
  slug: sikoia-income-employer-verification-api
- baseURL: https://api.sikoia.com
  baseurl_source: declared
  description: The Online Data API from Sikoia — 3 operation(s) for online data.
  name: Sikoia Online Data API
  phrasing_intents:
  - id: POST_v2-company-online-data
    intent: Request online data for a company
    question: How do I request online data for a company?
  - id: GET_v2-companies-company_id-online-data
    intent: List a company's online data requests
    question: Which online data requests have been made for a company?
  - id: GET_v2-company-online-data-request_id
    intent: Retrieve online data for a request
    question: How do I get the online data returned for a company?
  phrasing_ops: 3
  slug: sikoia-online-data-api
- baseURL: https://api.sikoia.com
  baseurl_source: declared
  description: The PEPs & Sanctions API from Sikoia — 2 operation(s) for peps & sanctions.
  name: Sikoia PEPs & Sanctions API
  phrasing_intents:
  - id: POST_v2-peps-sanctions
    intent: Check an entity against PEP and sanctions lists
    question: Is this company or person on any sanctions or PEP lists?
  - id: GET_v2-entity_type-entity_id-peps-sanctions
    intent: List PEP and sanctions searches for an entity
    question: How many PEP and sanctions searches have been run on this entity?
  phrasing_ops: 2
  slug: sikoia-peps-sanctions-api
- baseURL: https://api.sikoia.com
  baseurl_source: declared
  description: The User Management API from Sikoia — 1 operation(s) for user management.
  name: Sikoia User Management API
  phrasing_intents:
  - id: GET_v2-users
    intent: List all users in the organisation
    question: Who are all the users in my organisation?
  phrasing_ops: 1
  slug: sikoia-user-management-api
- baseURL: https://api.sikoia.com
  baseurl_source: declared
  description: The Validation Checklists API from Sikoia — 4 operation(s) for validation checklists.
  name: Sikoia Validation Checklists API
  phrasing_intents:
  - id: GET_v2-validation-checks-validation-types
    intent: List validation checklists
    question: What validation checklists are available for a case or person?
  - id: POST_v2-validation-checks
    intent: Run a validation checklist
    question: How do I check a person's payslips against a validation checklist?
  - id: GET_v2-entity_type-entity_id-validation-checks
    intent: List validation requests for an entity
    question: Which validation checklists have been requested for a person or company?
  - id: GET_v2-validation-checks-validation_instance_id
    intent: Get a validation checklist result
    question: What did a validation checklist find for a specific instance?
  phrasing_ops: 4
  slug: sikoia-validation-checklists-api
- baseURL: https://api.sikoia.com
  baseurl_source: declared
  description: The Webhooks API from Sikoia — 6 operation(s) for webhooks.
  name: Sikoia Webhooks API
  phrasing_intents:
  - id: POST_v2-webhooks
    intent: Create a webhook
    question: How do I get real-time notifications when events happen?
  - id: GET_v2-webhooks
    intent: List all webhooks
    question: Which webhooks are set up for my organisation?
  - id: GET_v2-webhooks-webhook_id
    intent: Retrieve a webhook
    question: What events does a particular webhook subscribe to?
  - id: PATCH_v2-webhooks-webhook_id
    intent: Update a webhook
    question: How do I change which events a webhook listens for?
  - id: DELETE_v2-webhooks-webhook_id
    intent: Delete a webhook
    question: Can I delete a webhook I no longer need?
  - id: GET_v2-webhooks-event-types
    intent: List supported webhook event types
    question: Which events can a webhook subscribe to?
  - id: GET_v2-webhooks-webhook_id-requests
    intent: List a webhook's requests
    question: What requests has a webhook received?
  - id: GET_v2-webhooks-secrets
    intent: Get the webhook signing secret
    question: What secret do I use to verify webhook signatures?
  phrasing_ops: 11
  slug: sikoia-webhooks-api
artifact_total: 50
asyncapis:
- description: ''
  name: Sikoia Webhooks
  slug: sikoia-webhooks
collections:
- collection_type: open
  name: Sikoia Adverse Media API
  slug: open-sikoia-adverse-media-api
- collection_type: open
  name: Sikoia Adverse Media Affordability Insights API
  slug: open-sikoia-affordability-insights-api
- collection_type: open
  name: Sikoia Adverse Media Authentication API
  slug: open-sikoia-authentication-api
- collection_type: open
  name: Sikoia Adverse Media Banking API
  slug: open-sikoia-banking-api
- collection_type: open
  name: Sikoia Adverse Media Cases API
  slug: open-sikoia-cases-api
- collection_type: open
  name: Sikoia Adverse Media Checklist API
  slug: open-sikoia-checklist-api
- collection_type: open
  name: Sikoia Adverse Media Companies & People API
  slug: open-sikoia-companies-people-api
- collection_type: open
  name: Sikoia Adverse Media Company Credit Report API
  slug: open-sikoia-company-credit-report-api
- collection_type: open
  name: Sikoia Adverse Media Company Registry API
  slug: open-sikoia-company-registry-api
- collection_type: open
  name: Sikoia Adverse Media Data Sources API
  slug: open-sikoia-data-sources-api
- collection_type: open
  name: Sikoia Adverse Media Documents API
  slug: open-sikoia-documents-api
- collection_type: open
  name: Sikoia Adverse Media Excel Report API
  slug: open-sikoia-excel-report-api
- collection_type: open
  name: Sikoia Adverse Media Identity Verification API
  slug: open-sikoia-identity-verification-api
- collection_type: open
  name: Sikoia Adverse Media Income & Employer Verification API
  slug: open-sikoia-income-employer-verification-api
- collection_type: open
  name: Sikoia Adverse Media Online Data API
  slug: open-sikoia-online-data-api
- collection_type: open
  name: Sikoia Adverse Media PEPs & Sanctions API
  slug: open-sikoia-peps-sanctions-api
- collection_type: open
  name: Sikoia Adverse Media User Management API
  slug: open-sikoia-user-management-api
- collection_type: open
  name: Sikoia Adverse Media Validation Checklists API
  slug: open-sikoia-validation-checklists-api
- collection_type: open
  name: Sikoia Adverse Media Webhooks API
  slug: open-sikoia-webhooks-api
common:
- group: commercial
  href: https://artifacts.apis.io/sikoia/plans/sikoia-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sikoia-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/sikoia/capabilities/sikoia-capability-edges.yml
  title: Sikoia Business Capability Map
  type: CapabilityMap
  url: capabilities/sikoia-capability-edges.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.sikoia.com/docs/welcome
- group: docs
  title: ''
  type: Documentation
  url: https://docs.sikoia.com/docs/welcome
- group: docs
  title: ''
  type: APIReference
  url: https://docs.sikoia.com/reference/introduction-1
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.sikoia.com/docs/quickstart
- group: company
  title: ''
  type: Blog
  url: https://sikoia.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://sikoia.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://sikoia.com/request-demo
- group: start
  title: ''
  type: Login
  url: https://portal.sikoia.com
- group: operate
  title: ''
  type: Support
  url: mailto:support@sikoia.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sikoia.com/legal/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sikoia.com/legal/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://stats.uptimerobot.com/lg0E9f1r3V
- group: docs
  href: https://artifacts.apis.io/sikoia/openapi/_original/sikoia-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/sikoia-openapi.yml
- group: auth
  href: https://artifacts.apis.io/sikoia/authentication/sikoia-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sikoia-authentication.yml
- group: design
  href: https://artifacts.apis.io/sikoia/errors/sikoia-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sikoia-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sikoia/conventions/sikoia-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sikoia-conventions.yml
- group: design
  href: https://artifacts.apis.io/sikoia/conventions/sikoia-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/sikoia-conventions.yml
- group: operate
  href: https://artifacts.apis.io/sikoia/rate-limits/sikoia-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sikoia-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/sikoia/lifecycle/sikoia-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/sikoia-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/sikoia/lifecycle/sikoia-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/sikoia-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/sikoia/changelog/sikoia-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/sikoia-changelog.yml
- group: start
  href: https://artifacts.apis.io/sikoia/sandbox/sikoia-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/sikoia-sandbox.yml
- group: design
  href: https://artifacts.apis.io/sikoia/conformance/sikoia-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sikoia-conformance.yml
- group: auth
  href: https://artifacts.apis.io/sikoia/conformance/sikoia-conformance.yml
  title: ''
  type: Compliance
  url: conformance/sikoia-conformance.yml
- group: design
  href: https://artifacts.apis.io/sikoia/data-model/sikoia-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sikoia-data-model.yml
- group: design
  href: https://artifacts.apis.io/sikoia/asyncapi/sikoia-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/sikoia-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/sikoia/mcp/sikoia-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/sikoia-mcp.yml
- group: agent
  href: https://artifacts.apis.io/sikoia/llms/sikoia-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sikoia-llms.txt
- group: other
  href: https://artifacts.apis.io/sikoia/overlays/sikoia-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/sikoia-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/sikoia/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/sikoia/agentic-access/sikoia-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sikoia-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/sikoia/security/sikoia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sikoia-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sikoia.com
- group: commercial
  href: https://artifacts.apis.io/sikoia/terms/sikoia-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sikoia-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sikoia/privacy/sikoia-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sikoia-privacy-policy.yml
created: '2026-07-17'
description: Sikoia is a UK-based (FCA-authorised AISP), ISO 27001-certified customer-verification platform for financial services. Its REST API automates KYC/KYB and onboarding by grouping companies and people into cases and enriching them with company registry data, company & consumer credit reports, identity verification (IDV), open banking, document upload with classification/extraction and integrity/tampering checks, income & employer verification, affordability insights, PEPs & sanctions and adverse-media screening, plus validation/completeness checklists. The v2 API uses OAuth 2.0 client-credentials, JSON over HTTPS, HMAC-signed webhooks, and a documented rate-limit, error, and deprecation model.
finops:
- has_sources: true
  method: derived
  name: Sikoia Finops
  primary_unit: ''
  service_category: ''
  slug: sikoia-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sikoia.png
layout: provider
modified: '2026-07-21'
name: Sikoia
nav: Providers
network: true
overview: 'Sikoia publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 19 APIs, including Adverse Media API, Affordability Insights API, Authentication API, and 16 more. Tagged areas include Company, Financial Services, Identity Verification, KYC, and KYB.


  The Sikoia catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Sikoia''s developer surface includes documentation, API reference, getting-started guide, engineering blog, pricing, signup flow, support, and 30 more developer resources.'
plans:
- name: Sikoia Plans Pricing
  plan_count: 1
  slug: sikoia-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 1
  name: Sikoia Rate Limits
  slug: sikoia-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Sikoia API Rules
  rule_count: 59
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 14
  slug: sikoia-rules
score:
  band: strong
  composite: 55.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.09
      facet: regulatory
      mean: 20.4
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.67
  coverage:
    artifact_dirs: 35
    catalog_earned: 57.5
    catalog_earned_first_party: 16.0
    catalog_gap: 57.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 31.8
    contract_quality: 60.1
    developer_ergonomics: 51.7
    discoverability: 73.2
    operational_transparency: 61.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 55.7
  provenance:
    agentic_access: derived
    conformance: first-party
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
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/sikoia/sikoia-2026-08-17T081855.png
security:
- kind: authentication
  name: Sikoia Authentication
  slug: sikoia-authentication
  summary_line: oauth2/http/apiKey · 2 schemes
- kind: domain-security
  name: Sikoia Domain Security
  slug: sikoia-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: Access company registry data
  slug: sikoia-company-registry
  url: https://artifacts.apis.io/sikoia/skills/sikoia-company-registry.md
- name: Verify income & employer
  slug: sikoia-income-employer
  url: https://artifacts.apis.io/sikoia/skills/sikoia-income-employer.md
- name: Set up an open banking connection
  slug: sikoia-open-banking
  url: https://artifacts.apis.io/sikoia/skills/sikoia-open-banking.md
- name: Screen an entity for PEPs, sanctions and adverse media
  slug: sikoia-screening
  url: https://artifacts.apis.io/sikoia/skills/sikoia-screening.md
slug: sikoia
tags:
- Company
- Financial Services
- Identity Verification
- KYC
- KYB
- Onboarding
- Open Banking
- Credit
- Affordability
- Fraud & AML
- Document Verification
- RegTech
website: https://sikoia.com
---
