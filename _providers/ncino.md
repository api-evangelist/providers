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
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 61.0
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: Two hosted, remote Model Context Protocol servers for the nCino Mortgage platform — an LO server for loan officers and an Admin server for organization administrators. Both use OAuth 2.1 authorization
  name: nCino Mortgage MCP Servers
  slug: mortgage-mcp
- baseURL: https://api.ncinomortgage.com
  baseurl_source: declared
  description: Webhook events pertaining to account assignment records
  name: nCino Account Assignment Webhooks API
  slug: ncino-account-assignment-webhooks-api
- baseURL: https://evault.ncino.com/api
  baseurl_source: contract
  description: The Audit Logs API from nCino — 1 operation(s) for audit logs.
  name: nCino Audit Logs API
  phrasing_intents:
  - id: getAuditLog
    intent: Get one audit log entry
    question: Can I fetch a single audit log entry by its guid?
  phrasing_ops: 1
  slug: ncino-audit-logs-api
- baseURL: https://evault.ncino.com/api
  baseurl_source: contract
  description: The Authentication API from nCino — 3 operation(s) for authentication.
  name: nCino Authentication API
  phrasing_intents:
  - id: postOauthAuthToken
    intent: Exchange credentials for an access token
    question: How do I get a JWT access token for the Ncino API?
  - id: authentication-create
    intent: Start the OAuth authentication workflow
    question: How do I begin the OAuth login flow for my API client?
  - id: authentication-show
    intent: Get information about the current access token
    question: What scopes and expiry does my current access token have?
  - id: authentication-actions
    intent: Revoke or introspect an access token
    question: How do I revoke an access token that leaked?
  phrasing_ops: 4
  slug: ncino-authentication-api
- baseURL: https://api.ncinomortgage.com
  baseurl_source: declared
  description: Endpoints pertaining to borrower task reminders
  name: nCino Borrower Task Reminders API
  phrasing_intents:
  - id: borrower_task_reminders-create
    intent: Remind a borrower of incomplete tasks
    question: How do I remind a borrower about tasks they haven't completed on a loan?
  phrasing_ops: 1
  slug: ncino-borrower-task-reminders-api
- baseURL: https://api.ncinomortgage.com
  baseurl_source: declared
  description: Endpoints pertaining to <<glossary:borrower account>>s in the nCino Mortgage platform
  name: nCino Borrowers API
  phrasing_intents:
  - id: borrowers-create
    intent: Create a borrower account
    question: How do I create a borrower account so they can log in to the shared application?
  - id: borrowers-index
    intent: List borrower accounts
    question: Which borrower accounts have custom consent enabled?
  - id: borrowers-show
    intent: Retrieve a borrower account
    question: What details are stored on a single borrower account?
  - id: borrowers-update
    intent: Update a borrower account
    question: Can I change a borrower's phone number?
  - id: borrowers-destroy
    intent: Delete a borrower account
    question: What happens to a borrower's loan applications when I delete their account?
  - id: borrowers-actions
    intent: Perform an action on a borrower account
    question: How do I resend a borrower's welcome email?
  phrasing_ops: 6
  slug: ncino-borrowers-api
- baseURL: https://api.ncinomortgage.com
  baseurl_source: declared
  description: Endpoints pertaining to <<glossary:branch>> images
  name: nCino Branch Images API
  phrasing_intents:
  - id: branch_images-update
    intent: Upload an image to a branch
    question: How do I upload a logo or app icon to a branch?
  - id: branch_images-destroy
    intent: Delete a branch image
    question: How do I remove an image from a branch?
  phrasing_ops: 2
  slug: ncino-branch-images-api
- baseURL: https://api.ncinomortgage.com
  baseurl_source: declared
  description: Endpoints pertaining to <<glossary:branch>> links
  name: nCino Branch Links API
  phrasing_intents:
  - id: branch_links-index
    intent: List a branch's links
    question: What links are on a branch's page?
  - id: branch_links-create
    intent: Add a link to a branch
    question: How do I add a link to a branch's page?
  - id: branch_links-update
    intent: Update a branch link
    question: How do I change the URL of a branch link?
  - id: branch_links-show
    intent: Get one branch link
    question: How do I view a single link on a branch?
  - id: branch_links-destroy
    intent: Delete a branch link
    question: How do I remove a link from a branch?
  phrasing_ops: 5
  slug: ncino-branch-links-api
- baseURL: https://api.ncinomortgage.com
  baseurl_source: declared
  description: Endpoints pertaining to <<glossary:branch>> reports
  name: nCino Branch Reports API
  phrasing_intents:
  - id: branch_reports-generate
    intent: Generate a branch report
    question: How do I generate a report for a mortgage branch?
  - id: branch_reports-download
    intent: Download a branch report
    question: How do I download a branch report once it's ready?
  phrasing_ops: 2
  slug: ncino-branch-reports-api
- baseURL: https://api.ncinomortgage.com
  baseurl_source: declared
  description: Endpoints pertaining to <<glossary:branch>> <<glossary:state license>>s
  name: nCino Branch State Licenses API
  phrasing_intents:
  - id: branch_state_licenses-create
    intent: Add a state license to a branch
    question: How do I add a state license to a branch?
  - id: branch_state_licenses-index
    intent: List a branch's state licenses
    question: What state licenses does a branch hold?
  - id: branch_state_licenses-update
    intent: Update a branch state license
    question: Can I change the license number on a branch state license?
  - id: branch_state_licenses-show
    intent: Get a branch's state license
    question: What are the details of a state license held by a branch?
  - id: branch_state_licenses-destroy
    intent: Delete a branch state license
    question: Can I remove a state license from a branch?
  phrasing_ops: 5
  slug: ncino-branch-state-licenses-api
- baseURL: https://api.ncinomortgage.com
  baseurl_source: declared
  description: Endpoints pertaining to <<glossary:company>> records
  name: nCino Companies API
  phrasing_intents:
  - id: companies-index
    intent: List companies
    question: Which companies exist in my nCino instance?
  - id: companies-show
    intent: Get a company
    question: What are the details of one company?
  - id: companies-update
    intent: Update a company's address or contact
    question: How do I change a company's address or phone number?
  - id: companies-actions
    intent: Perform an action on a company
    question: Can I reorder a company's milestones?
  phrasing_ops: 4
  slug: ncino-companies-api
- baseURL: https://api.ncinomortgage.com
  baseurl_source: declared
  description: Endpoints pertaining to <<glossary:company>> images
  name: nCino Company Images API
  phrasing_intents:
  - id: company_images-update
    intent: Update a company's logo or image
    question: How do I replace a company's logo image?
  - id: company_images-destroy
    intent: Delete a company's image
    question: How do I remove a company's logo image?
  phrasing_ops: 2
  slug: ncino-company-images-api
- baseURL: https://api.ncinomortgage.com
  baseurl_source: declared
  description: Endpoints pertaining to <<glossary:company>> <<glossary:link>>s
  name: nCino Company Links API
  phrasing_intents:
  - id: company_links-create
    intent: Add a link to a company's profile
    question: How do I add a custom link to a company's profile?
  - id: company_links-index
    intent: List a company's links
    question: What links are configured on a company's profile?
  - id: company_links-show
    intent: Get one company link
    question: What URL and label does a specific company link have?
  - id: company_links-update
    intent: Update a company link
    question: How do I change the URL of an existing company link?
  - id: company_links-destroy
    intent: Delete a company link
    question: How do I remove a link from a company's profile?
  phrasing_ops: 5
  slug: ncino-company-links-api
- baseURL: https://api.ncinomortgage.com
  baseurl_source: declared
  description: Endpoints pertaining to company milestones
  name: nCino Company Milestones API
  phrasing_intents:
  - id: company_milestones-create
    intent: Create a company loan milestone
    question: How do I add a new milestone to a company's loan process?
  - id: company_milestones-index
    intent: List a company's loan milestones
    question: What loan milestones are set up for a company?
  - id: company_milestones-show
    intent: Get a company's milestone
    question: How do I read the status and dates of a company milestone?
  - id: company_milestones-update
    intent: Update a company milestone
    question: Can I rename a milestone or change its messages?
  - id: company_milestones-destroy
    intent: Delete a company milestone
    question: How do I remove a milestone from a company?
  phrasing_ops: 5
  slug: ncino-company-milestones-api
- baseURL: https://api.ncinomortgage.com
  baseurl_source: declared
  description: Endpoints pertaining to <<glossary:company>> regions
  name: nCino Company Regions API
  phrasing_intents:
  - id: company_regions-show
    intent: Get one company region
    question: What is the address of a specific region in my company?
  - id: company_regions-update
    intent: Update a company region
    question: Can I change the address or NMLS number of a region?
  - id: company_regions-destroy
    intent: Delete a company region
    question: How do I remove a region from my company?
  - id: company_regions-create
    intent: Create a company region
    question: How do I add a new region to my company?
  - id: company_regions-index
    intent: List a company's regions
    question: Which regions does my company have?
  phrasing_ops: 5
  slug: ncino-company-regions-api
- baseURL: https://api.ncinomortgage.com
  baseurl_source: declared
  description: Endpoints pertaining to <<glossary:company>> reports
  name: nCino Company Reports API
  phrasing_intents:
  - id: company_reports-generate
    intent: Generate a company report
    question: How do I generate a company report for a customer?
  - id: company_reports-download
    intent: Download a company report
    question: How do I download a company report once it's generated?
  phrasing_ops: 2
  slug: ncino-company-reports-api
- baseURL: https://api.ncinomortgage.com
  baseurl_source: declared
  description: Endpoints pertaining to company state license templates
  name: nCino Company State License Templates API
  phrasing_intents:
  - id: company_state_license_templates-create
    intent: Create a company state license template
    question: How do I add a state license template for a state?
  - id: company_state_license_templates-index
    intent: List a company's state license templates
    question: Which state license templates does my company have?
  - id: company_state_license_templates-show
    intent: Get a company state license template
    question: What message template does a specific license template use?
  - id: company_state_license_templates-update
    intent: Update a company state license template
    question: How do I deactivate a state license template?
  phrasing_ops: 4
  slug: ncino-company-state-license-templates-api
- baseURL: https://api.ncinomortgage.com
  baseurl_source: declared
  description: Endpoints pertaining to <<glossary:company>> state licenses
  name: nCino Company State Licenses API
  phrasing_intents:
  - id: company_state_licenses-create
    intent: Add a state license for a company
    question: How do I add a state license number for a mortgage company?
  - id: company_state_licenses-index
    intent: List a company's state licenses
    question: Which states is a mortgage company licensed in?
  - id: company_state_licenses-show
    intent: Get one company state license
    question: What state and license number does a specific license record hold?
  - id: company_state_licenses-update
    intent: Update a company state license
    question: Can I change the license number on an existing state license?
  - id: company_state_licenses-destroy
    intent: Delete a company state license
    question: How do I remove a state license from a company?
  phrasing_ops: 5
  slug: ncino-company-state-licenses-api
- baseURL: https://evault.ncino.com/api
  baseurl_source: contract
  description: The Connectivity API from nCino — 1 operation(s) for connectivity.
  name: nCino Connectivity API
  phrasing_intents:
  - id: getConnectivityCheck
    intent: Check API connectivity and token validity
    question: Is my bearer token valid and can I reach the eVault API?
  phrasing_ops: 1
  slug: ncino-connectivity-api
- baseURL: https://api.ncinomortgage.com
  baseurl_source: declared
  description: Endpoints pertaining to custom form requests (e.g. econsent, credit auth)
  name: nCino Custom Form Requests API
  phrasing_intents:
  - id: custom_form_requests-create
    intent: Request a custom form for a borrower
    question: How do I request a custom form for a borrower on a loan?
  phrasing_ops: 1
  slug: ncino-custom-form-requests-api
- baseURL: https://api.ncinomortgage.com
  baseurl_source: declared
  description: Endpoints pertaining to doc package orders
  name: nCino Doc Package Orders API
  phrasing_intents:
  - id: doc_package_orders-index
    intent: List a loan's document package orders
    question: Which document package orders have been placed on a loan?
  - id: doc_package_orders-create
    intent: Place document package orders on a loan
    question: How do I order documents for all borrower pairs on a loan?
  - id: doc_package_orders-update
    intent: Retry failed document package orders
    question: How do I retry the failed document package orders on a loan?
  - id: doc_package_orders-show
    intent: Get one document package order
    question: What is the status of a single document package order?
  phrasing_ops: 4
  slug: ncino-doc-package-orders-api
- baseURL: https://api.ncinomortgage.com
  baseurl_source: declared
  description: Webhook events pertaining to loan document changes
  name: nCino Document Webhooks API
  slug: ncino-document-webhooks-api
- baseURL: https://evault.ncino.com/api
  baseurl_source: contract
  description: The Enotes API from nCino — 6 operation(s) for enotes.
  name: nCino Enotes API
  phrasing_intents:
  - id: postByEnvironmentEnotes
    intent: Create an eNote in eVault
    question: How do I create an eNote in eVault from a borrower, property and loan?
  - id: getEnote
    intent: Get an eNote's details and status
    question: What is the current status of an eNote in eVault?
  - id: getEnoteSmartdoc
    intent: Get an eNote's smartdoc
    question: Can I retrieve the SMART Doc® representation of an eNote?
  - id: getEnotePdf
    intent: Get an eNote's PDF
    question: Can I download the PDF rendering of an eNote?
  - id: getEnoteAuditLog
    intent: Get an eNote's audit log
    question: What events have been recorded against an eNote's electronic record?
  - id: postByEnvironmentEnotesByEnoteIdDocumentsUpload
    intent: Upload documents to an eNote
    question: How do I attach an appraisal or title policy to an eNote?
  phrasing_ops: 6
  slug: ncino-enotes-api
- baseURL: https://api.ncinomortgage.com
  baseurl_source: declared
  description: Endpoints pertaining to inquiry <<glossary:task>>s
  name: nCino Inquiry Tasks API
  phrasing_intents:
  - id: inquiry_tasks-create
    intent: Create an inquiry task for a borrower
    question: How do I ask a borrower to confirm a checkbox before answering a question?
  phrasing_ops: 1
  slug: ncino-inquiry-tasks-api
- baseURL: https://api.ncinomortgage.com
  baseurl_source: declared
  description: Webhook events pertaining to jobs
  name: nCino Job Webhooks API
  slug: ncino-job-webhooks-api
- baseURL: https://api.ncinomortgage.com
  baseurl_source: declared
  description: Endpoints pertaining to jobs
  name: nCino Jobs API
  phrasing_intents:
  - id: jobs-show
    intent: Get a job record
    question: How do I look up a job record by its ID?
  phrasing_ops: 1
  slug: ncino-jobs-api
- baseURL: https://api.ncinomortgage.com
  baseurl_source: declared
  description: Endpoints pertaining to links
  name: nCino Links API
  phrasing_intents:
  - id: links-index
    intent: List organization links
    question: Which links are set up for my company's branches and regions?
  phrasing_ops: 1
  slug: ncino-links-api
- baseURL: https://api.ncinomortgage.com
  baseurl_source: declared
  description: Endpoints pertaining to borrower task reminders
  name: nCino Loan App Borrower Task Reminders API
  phrasing_intents:
  - id: loan_app_borrower_task_reminders-create
    intent: Remind a borrower of incomplete tasks
    question: How do I nudge a borrower to finish their tasks on a loan application?
  phrasing_ops: 1
  slug: ncino-loan-app-borrower-task-reminders-api
- baseURL: https://api.ncinomortgage.com
  baseurl_source: declared
  description: Endpoints pertaining to custom form requests (e.g. econsent, credit auth)
  name: nCino Loan App Custom Form Requests API
  phrasing_intents:
  - id: loan_app_custom_form_requests-create
    intent: Request a custom form for a borrower
    question: How do I request a custom form for a borrower on a loan application?
  phrasing_ops: 1
  slug: ncino-loan-app-custom-form-requests-api
- baseURL: https://api.ncinomortgage.com
  baseurl_source: declared
  description: Endpoints pertaining to loan doc <<glossary:task>>s
  name: nCino Loan App Doc Tasks API
  phrasing_intents:
  - id: loan_app_doc_tasks-create
    intent: Create a loan document task
    question: How do I assign a new document task to a borrower on a loan?
  - id: loan_app_doc_tasks-index
    intent: List loan document tasks
    question: Which document tasks are open on a mortgage loan application?
  - id: loan_app_doc_tasks-show
    intent: Get a loan document task
    question: What are the details of one loan doc task?
  - id: loan_app_doc_tasks-destroy
    intent: Delete a loan document task
    question: How do I remove a document task from a loan?
  - id: loan_app_doc_tasks-update
    intent: Update a loan document task
    question: Can I rename an existing loan doc task?
  - id: loan_app_doc_tasks-actions
    intent: Mark a loan doc task as complete
    question: How do I mark a borrower's document task as complete?
  phrasing_ops: 6
  slug: ncino-loan-app-doc-tasks-api
- baseURL: https://api.ncinomortgage.com
  baseurl_source: declared
  description: Endpoints pertaining to inquiry <<glossary:task>>s
  name: nCino Loan App Inquiry Tasks API
  phrasing_intents:
  - id: loan_app_inquiry_tasks-create
    intent: Create a borrower inquiry task
    question: How do I ask a borrower to confirm a document or information?
  phrasing_ops: 1
  slug: ncino-loan-app-inquiry-tasks-api
- baseURL: https://api.ncinomortgage.com
  baseurl_source: declared
  description: Endpoints pertaining to loan application borrowers
  name: nCino Loan Application Borrowers API
  phrasing_intents:
  - id: loan_application_borrowers-index
    intent: List borrowers on a loan application
    question: Who are the borrowers on a loan application?
  - id: loan_application_borrowers-show
    intent: Get a loan application borrower
    question: What details are on a specific borrower on a loan application?
  - id: loan_application_borrowers-actions
    intent: Take an action on a loan application borrower
    question: How do I send a verification reminder to a borrower?
  phrasing_ops: 3
  slug: ncino-loan-application-borrowers-api
- baseURL: https://api.ncinomortgage.com
  baseurl_source: declared
  description: Endpoints pertaining to a loan application in nested format.
  name: nCino Loan Application (Nested) API
  phrasing_intents:
  - id: loan_application_(nested)-show
    intent: Get a nested loan application
    question: Can I fetch a loan application with its nested fields like borrower and documents?
  phrasing_ops: 1
  slug: ncino-loan-application-nested-api
- baseURL: https://api.ncinomortgage.com
  baseurl_source: declared
  description: Endpoints pertaining to a loan application's assets. > 🚧 Interim identifier scheme `_id` is an opaque string, stable only for the lifetime of the loan application's current field ordering. A persisted
  name: nCino Loan Application (Nested) Assets API
  phrasing_intents:
  - id: loan_application_(nested)_assets-index
    intent: List assets on a nested loan application
    question: What assets are on a nested loan application?
  - id: loan_application_(nested)_assets-create
    intent: Add assets to a nested loan application
    question: How do I add assets to a nested loan application?
  - id: loan_application_(nested)_assets-update
    intent: Update many assets on a nested loan application
    question: Can I update several assets on a nested loan application at once?
  - id: loan_application_(nested)_assets-show
    intent: Get one asset on a nested loan application
    question: How do I read a single asset record on a nested loan application?
  - id: loan_application_(nested)_assets-update_item
    intent: Update one asset on a nested loan application
    question: How do I change the value of a single asset on a nested loan application?
  - id: loan_application_(nested)_assets-destroy
    intent: Delete one asset on a nested loan application
    question: How do I remove an asset from a nested loan application?
  phrasing_ops: 6
  slug: ncino-loan-application-nested-assets-api
- baseURL: https://api.ncinomortgage.com
  baseurl_source: declared
  description: Endpoints pertaining to a loan application's borrower's income sources. > 🚧 Interim identifier scheme `_id` is an opaque string, stable only for the lifetime of the loan application's current field or
  name: nCino Loan Application (Nested) Borrower Incomes API
  phrasing_intents:
  - id: loan_application_(nested)_borrower_incomes-index
    intent: List borrower income records
    question: What income records does a borrower have on a loan application?
  - id: loan_application_(nested)_borrower_incomes-create
    intent: Add borrower income records
    question: How do I add a borrower's W-2 or self-employment income to a loan application?
  - id: loan_application_(nested)_borrower_incomes-update
    intent: Update several borrower income records
    question: Can I bulk update multiple borrower income records at once?
  - id: loan_application_(nested)_borrower_incomes-show
    intent: Get one borrower income record
    question: What amount and frequency does a specific borrower income record show?
  - id: loan_application_(nested)_borrower_incomes-update_item
    intent: Update a borrower income record
    question: How do I change the amount or frequency of one borrower income record?
  - id: loan_application_(nested)_borrower_incomes-destroy
    intent: Delete a borrower income record
    question: How do I remove a borrower's income record from a loan application?
  phrasing_ops: 6
  slug: ncino-loan-application-nested-borrower-incomes-api
- baseURL: https://api.ncinomortgage.com
  baseurl_source: declared
  description: Endpoints pertaining to a loan application's co-borrower's income sources. > 🚧 Interim identifier scheme `_id` is an opaque string, stable only for the lifetime of the loan application's current field
  name: nCino Loan Application (Nested) Co-borrower Incomes API
  phrasing_intents:
  - id: loan_application_(nested)_co-borrower_incomes-index
    intent: List a co-borrower's income records
    question: What income records does the co-borrower have on a loan application?
  - id: loan_application_(nested)_co-borrower_incomes-create
    intent: Add income records for a co-borrower
    question: How do I add a co-borrower's salary and bonus to a loan application?
  - id: loan_application_(nested)_co-borrower_incomes-update
    intent: Update many co-borrower income records at once
    question: Can I bulk update several co-borrower income records in one call?
  - id: loan_application_(nested)_co-borrower_incomes-show
    intent: Get one co-borrower income record
    question: How do I look up a single income record for the co-borrower?
  - id: loan_application_(nested)_co-borrower_incomes-update_item
    intent: Update one co-borrower income record
    question: Can I change the amount or frequency of one co-borrower income entry?
  - id: loan_application_(nested)_co-borrower_incomes-destroy
    intent: Delete a co-borrower income record
    question: How do I remove a co-borrower income record?
  phrasing_ops: 6
  slug: ncino-loan-application-nested-co-borrower-incomes-api
- baseURL: https://api.ncinomortgage.com
  baseurl_source: declared
  description: Endpoints pertaining to a loan application's expenses. > 🚧 Interim identifier scheme `_id` is an opaque string, stable only for the lifetime of the loan application's current field ordering. A persist
  name: nCino Loan Application (Nested) Expenses API
  phrasing_intents:
  - id: loan_application_(nested)_expenses-index
    intent: List expenses on a nested loan application
    question: What expenses are recorded on a nested loan application?
  - id: loan_application_(nested)_expenses-create
    intent: Create expenses on a nested loan application
    question: How do I add new expenses to a nested loan application?
  - id: loan_application_(nested)_expenses-update
    intent: Update many expenses on a nested loan application
    question: Can I update several expense records on a nested loan application at once?
  - id: loan_application_(nested)_expenses-show
    intent: Get one expense on a nested loan application
    question: How do I look up a single expense on a nested loan application?
  - id: loan_application_(nested)_expenses-update_item
    intent: Update one expense on a nested loan application
    question: How do I change the amount of a single expense on a nested loan application?
  - id: loan_application_(nested)_expenses-destroy
    intent: Delete one expense on a nested loan application
    question: How do I remove a single expense from a nested loan application?
  phrasing_ops: 6
  slug: ncino-loan-application-nested-expenses-api
- baseURL: https://api.ncinomortgage.com
  baseurl_source: declared
  description: Endpoints pertaining to a loan application's liabilities. > 🚧 Interim identifier scheme `_id` is an opaque string, stable only for the lifetime of the loan application's current field ordering. A pers
  name: nCino Loan Application (Nested) Liabilities API
  phrasing_intents:
  - id: loan_application_(nested)_liabilities-index
    intent: List liabilities on a loan application
    question: What liabilities are on a mortgage loan application?
  - id: loan_application_(nested)_liabilities-create
    intent: Add liabilities to a loan application
    question: How do I add a car loan or student debt to a mortgage application?
  - id: loan_application_(nested)_liabilities-update
    intent: Update many liabilities on a loan application
    question: Can I edit several liabilities on a loan application in one call?
  - id: loan_application_(nested)_liabilities-show
    intent: Get one liability on a loan application
    question: How do I look up a single liability on a mortgage application?
  - id: loan_application_(nested)_liabilities-update_item
    intent: Update one liability on a loan application
    question: How do I change the balance of a single liability on a loan application?
  - id: loan_application_(nested)_liabilities-destroy
    intent: Delete one liability from a loan application
    question: How do I remove a single liability from a mortgage application?
  phrasing_ops: 6
  slug: ncino-loan-application-nested-liabilities-api
- baseURL: https://api.ncinomortgage.com
  baseurl_source: declared
  description: Webhook events pertaining to loan applications
  name: nCino Loan Application Webhooks API
  slug: ncino-loan-application-webhooks-api
- baseURL: https://api.ncinomortgage.com
  baseurl_source: declared
  description: Endpoints pertaining to loan applications
  name: nCino Loan Applications API
  phrasing_intents:
  - id: loan_applications-create
    intent: Create a mortgage loan application (beta)
    question: How do I create a new mortgage loan application through the beta API?
  - id: loan_applications-index
    intent: List loan applications
    question: Which mortgage loan applications are open for a given borrower?
  - id: loan_applications-show
    intent: Get a loan application (beta)
    question: How do I look up a mortgage loan application in beta?
  - id: loan_applications-update
    intent: Update a mortgage loan application
    question: How do I update a borrower's income on a loan application?
  - id: loan_applications-destroy
    intent: Delete a loan application (beta)
    question: How do I delete a loan application in beta?
  - id: loan_applications-actions
    intent: Run an action on a loan application
    question: Can I deactivate a loan application that's not ready yet?
  phrasing_ops: 6
  slug: ncino-loan-applications-api
- baseURL: https://api.ncinomortgage.com
  baseurl_source: declared
  description: Endpoints pertaining to <<glossary:loan borrower>> <<glossary:verification>>s
  name: nCino Loan Borrower Verifications API
  phrasing_intents:
  - id: loan_borrower_verifications-index
    intent: List a borrower's verification records
    question: What verification records exist for a borrower?
  phrasing_ops: 1
  slug: ncino-loan-borrower-verifications-api
- baseURL: https://api.ncinomortgage.com
  baseurl_source: declared
  description: Endpoints pertaining to <<glossary:loan borrower>>s
  name: nCino Loan Borrowers API
  phrasing_intents:
  - id: loan_borrowers-create
    intent: Add a borrower to a loan
    question: How do I add a new borrower to a mortgage loan?
  - id: loan_borrowers-index
    intent: List the borrowers on a loan
    question: Who are the borrowers on a mortgage loan?
  - id: loan_borrowers-show
    intent: Get one borrower on a loan
    question: What are the details of a specific borrower on a loan?
  - id: loan_borrowers-update
    intent: Update a borrower on a loan
    question: How do I change a borrower's phone number on a loan?
  - id: loan_borrowers-destroy
    intent: Remove a borrower from a loan
    question: How do I remove a borrower from a mortgage loan?
  - id: loan_borrowers-actions
    intent: Perform an action on a borrower
    question: How do I set a borrower as the primary borrower on a loan?
  phrasing_ops: 6
  slug: ncino-loan-borrowers-api
- baseURL: https://api.ncinomortgage.com
  baseurl_source: declared
  description: Endpoints pertaining to loan doc <<glossary:task>>s
  name: nCino Loan Doc Tasks API
  phrasing_intents:
  - id: loan_doc_tasks-create
    intent: Create a loan document task
    question: How do I assign a document task to a borrower on a loan?
  - id: loan_doc_tasks-index
    intent: List a loan's document tasks
    question: What document tasks are assigned to a borrower on a loan?
  - id: loan_doc_tasks-show
    intent: Get a loan document task
    question: How do I look up one document task on a loan?
  - id: loan_doc_tasks-destroy
    intent: Delete a loan document task
    question: How do I remove a document task from a loan?
  - id: loan_doc_tasks-update
    intent: Update a loan document task
    question: Can I rename an existing document task?
  - id: loan_doc_tasks-actions
    intent: Mark a loan doc task complete
    question: How do I mark a document task as complete?
  phrasing_ops: 6
  slug: ncino-loan-doc-tasks-api
- baseURL: https://api.ncinomortgage.com
  baseurl_source: declared
  description: Endpoints for retrieving documents uploaded to a loan.
  name: nCino Loan Documents API
  phrasing_intents:
  - id: loan_documents-index
    intent: List a loan's uploaded documents
    question: Which documents have been uploaded to a loan?
  - id: loan_documents-show
    intent: Get a loan document's metadata
    question: What metadata is stored for a document on a loan?
  - id: loan_documents-download
    intent: Download a loan document's binary
    question: How do I download the actual file behind a loan document?
  phrasing_ops: 3
  slug: ncino-loan-documents-api
- baseURL: https://api.ncinomortgage.com
  baseurl_source: declared
  description: Webhook events pertaining to loan milestone status changes
  name: nCino Loan Milestone Webhooks API
  slug: ncino-loan-milestone-webhooks-api
- baseURL: https://api.ncinomortgage.com
  baseurl_source: declared
  description: Endpoints pertaining to loan milestone instances on a specific loan. These represent the completion status of milestones, not milestone definitions.
  name: nCino Loan Milestones API
  phrasing_intents:
  - id: loan_milestones-index
    intent: List a loan's milestones
    question: What milestones are on a mortgage loan?
  - id: loan_milestones-show
    intent: Get one loan milestone
    question: Has a particular loan milestone been completed?
  - id: loan_milestones-update
    intent: Complete or note a loan milestone
    question: How do I mark a loan milestone as completed?
  - id: loan_milestones-actions
    intent: Cascade a loan milestone's status
    question: Can I mark every milestone before this one as complete when I finish it?
  phrasing_ops: 4
  slug: ncino-loan-milestones-api
- baseURL: https://api.ncinomortgage.com
  baseurl_source: declared
  description: Endpoints pertaining to <<glossary:loan officer>> <<glossary:alias>>es
  name: nCino Loan Officer Aliases API
  phrasing_intents:
  - id: loan_officer_aliases-create
    intent: Add an alias to a loan officer
    question: How do I add an alternate name for a loan officer?
  - id: loan_officer_aliases-index
    intent: List a loan officer's aliases
    question: What aliases are set up for a loan officer?
  - id: loan_officer_aliases-show
    intent: Get one loan officer alias
    question: What is the name of a specific loan officer alias?
  - id: loan_officer_aliases-destroy
    intent: Delete a loan officer alias
    question: How do I remove an alias from a loan officer?
  phrasing_ops: 4
  slug: ncino-loan-officer-aliases-api
- baseURL: https://api.ncinomortgage.com
  baseurl_source: declared
  description: Endpoints pertaining to sharing a <<glossary:loan officer>>'s app link
  name: nCino Loan Officer App Shares API
  phrasing_intents:
  - id: loan_officer_app_shares-create
    intent: Share a loan officer's app link
    question: How do I send a loan officer's app link to a client by email?
  phrasing_ops: 1
  slug: ncino-loan-officer-app-shares-api
- baseURL: https://api.ncinomortgage.com
  baseurl_source: declared
  description: Endpoints pertaining to <<glossary:loan officer>> <<glossary:assignment>>s
  name: nCino Loan Officer Assignments API
  phrasing_intents:
  - id: loan_officer_assignments-create
    intent: Assign a loan officer to a branch or role
    question: How do I give a loan officer access to a branch?
  - id: loan_officer_assignments-index
    intent: List a loan officer's assignments
    question: Which branches and roles are assigned to a loan officer?
  - id: loan_officer_assignments-index_available
    intent: List what a loan officer can be assigned to
    question: Which branches are available to assign a loan officer to?
  - id: loan_officer_assignments-show
    intent: Get one loan officer assignment
    question: How do I look up a single loan officer assignment?
  - id: loan_officer_assignments-destroy
    intent: Remove a loan officer assignment
    question: How do I take a loan officer off a branch?
  phrasing_ops: 5
  slug: ncino-loan-officer-assignments-api
- baseURL: https://api.ncinomortgage.com
  baseurl_source: declared
  description: Endpoints pertaining to <<glossary:loan officer>> images
  name: nCino Loan Officer Images API
  phrasing_intents:
  - id: loan_officer_images-update
    intent: Upload a loan officer's profile or header image
    question: How do I upload a new profile photo for a loan officer?
  - id: loan_officer_images-destroy
    intent: Delete a loan officer's image
    question: How do I remove a loan officer's profile photo?
  phrasing_ops: 2
  slug: ncino-loan-officer-images-api
- baseURL: https://api.ncinomortgage.com
  baseurl_source: declared
  description: Endpoints pertaining to <<glossary:loan officer>> links
  name: nCino Loan Officer Links API
  phrasing_intents:
  - id: loan_officer_links-create
    intent: Add a link to a loan officer's profile
    question: How do I add a quick link to a loan officer's profile?
  - id: loan_officer_links-index
    intent: List a loan officer's links
    question: What links have been added to a loan officer's profile?
  - id: loan_officer_links-update
    intent: Update a loan officer link
    question: Can I change the URL of a link on a loan officer's profile?
  - id: loan_officer_links-show
    intent: Get one loan officer link
    question: What URL and text does a specific loan officer link have?
  - id: loan_officer_links-destroy
    intent: Delete a loan officer link
    question: How do I remove a link from a loan officer's profile?
  phrasing_ops: 5
  slug: ncino-loan-officer-links-api
- baseURL: https://api.ncinomortgage.com
  baseurl_source: declared
  description: Endpoints pertaining to loan doc <<glossary:task>>s aggregated at the <<glossary:loan officer>> level
  name: nCino Loan Officer Loan Doc Tasks API
  phrasing_intents:
  - id: loan_officer_loan_doc_tasks-index
    intent: List loan document tasks for a loan officer
    question: What document tasks are still open across a loan officer's loans?
  phrasing_ops: 1
  slug: ncino-loan-officer-loan-doc-tasks-api
- baseURL: https://api.ncinomortgage.com
  baseurl_source: declared
  description: Endpoints pertaining to a <<glossary:loan officer>>s' <<glossary:partner>>s
  name: nCino Loan Officer Partners API
  phrasing_intents:
  - id: loan_officer_partners-create
    intent: Add a partner to a loan officer
    question: How do I add a real estate agent as a partner for a loan officer?
  - id: loan_officer_partners-index
    intent: List a loan officer's partners
    question: Which partners are attached to a loan officer?
  - id: loan_officer_partners-show
    intent: Get one partner of a loan officer
    question: What role type and phone does a specific partner have?
  - id: loan_officer_partners-update
    intent: Update a partner's details
    question: Can I change a partner's phone number or role type?
  - id: loan_officer_partners-destroy
    intent: Remove a partner from a loan officer
    question: How do I remove a partner from a loan officer?
  - id: loan_officer_partners-actions
    intent: Send an invite or enable a partner
    question: How do I invite a partner to join a loan officer?
  phrasing_ops: 6
  slug: ncino-loan-officer-partners-api
- baseURL: https://api.ncinomortgage.com
  baseurl_source: declared
  description: Endpoints pertaining to <<glossary:loan officer>> prospects
  name: nCino Loan Officer Prospects API
  phrasing_intents:
  - id: loan_officer_prospects-create
    intent: Add a prospect to a loan officer
    question: How do I add a new prospect to a loan officer?
  - id: loan_officer_prospects-index
    intent: List a loan officer's prospects
    question: Which prospects are assigned to a loan officer?
  - id: loan_officer_prospects-show
    intent: Get one loan officer prospect
    question: What are the details of a single prospect?
  phrasing_ops: 3
  slug: ncino-loan-officer-prospects-api
- baseURL: https://api.ncinomortgage.com
  baseurl_source: declared
  description: Endpoints pertaining to <<glossary:loan officer>> <<glossary:state license>>s
  name: nCino Loan Officer State Licenses API
  phrasing_intents:
  - id: loan_officer_state_licenses-create
    intent: Add a state license for a loan officer
    question: How do I add a state license for a loan officer?
  - id: loan_officer_state_licenses-index
    intent: List a loan officer's state licenses
    question: Which states is a loan officer licensed in?
  - id: loan_officer_state_licenses-update
    intent: Update a loan officer state license
    question: How do I change a loan officer's state license number?
  - id: loan_officer_state_licenses-show
    intent: Get one loan officer state license
    question: What license number and state does one state license record hold?
  - id: loan_officer_state_licenses-destroy
    intent: Delete one state license for a loan officer
    question: How do I remove a state license from a loan officer?
  phrasing_ops: 5
  slug: ncino-loan-officer-state-licenses-api
- baseURL: https://api.ncinomortgage.com
  baseurl_source: declared
  description: Webhook events pertaining to <<glossary:loan officer>>s
  name: nCino Loan Officer Webhooks API
  slug: ncino-loan-officer-webhooks-api
- baseURL: https://api.ncinomortgage.com
  baseurl_source: declared
  description: Endpoints pertaining to <<glossary:loan officer>>s
  name: nCino Loan Officers API
  phrasing_intents:
  - id: loan_officers-create
    intent: Add a loan officer
    question: How do I add a new loan officer to the organization?
  - id: loan_officers-index
    intent: List loan officers
    question: Which loan officers are set up in our nCino organization?
  - id: loan_officers-show
    intent: Get a loan officer
    question: What details are stored for one loan officer?
  - id: loan_officers-update
    intent: Update a loan officer
    question: How do I change a loan officer's phone number or bio?
  - id: loan_officers-actions
    intent: Take an action on a loan officer
    question: How do I send a welcome email to a new loan officer?
  phrasing_ops: 5
  slug: ncino-loan-officers-api
- baseURL: https://api.ncinomortgage.com
  baseurl_source: declared
  description: Webhook events pertaining to loans
  name: nCino Loan Webhooks API
  slug: ncino-loan-webhooks-api
- baseURL: https://api.ncinomortgage.com
  baseurl_source: declared
  description: Endpoints for loans
  name: nCino Loans API
  phrasing_intents:
  - id: loans-create
    intent: Create a mortgage loan
    question: How do I create a new mortgage loan?
  - id: loans-index
    intent: List mortgage loans
    question: Which mortgage loans are active?
  - id: loans-show
    intent: Retrieve a mortgage loan
    question: What are the details of one mortgage loan?
  - id: loans-update
    intent: Update a mortgage loan
    question: Can I change the interest rate on an existing loan?
  - id: loans-destroy
    intent: Delete a mortgage loan
    question: Can I delete a mortgage loan?
  - id: loans-actions
    intent: Run an action on a mortgage loan
    question: How do I reactivate a mortgage loan that was deactivated?
  - id: loans-check_ron_eligibility
    intent: Check RON eligibility for a loan
    question: Is this loan eligible for Remote Online Notarization?
  phrasing_ops: 7
  slug: ncino-loans-api
- baseURL: https://api.ncinomortgage.com
  baseurl_source: declared
  description: Webhook events pertaining to milestone records
  name: nCino Milestone Webhooks API
  slug: ncino-milestone-webhooks-api
- baseURL: https://api.ncinomortgage.com
  baseurl_source: declared
  description: Webhook events pertaining to organization records (i.e. companies, regions, and branches)
  name: nCino Organization Webhooks API
  slug: ncino-organization-webhooks-api
- baseURL: https://api.ncinomortgage.com
  baseurl_source: declared
  description: Endpoints pertaining to partners
  name: nCino Partner Images API
  phrasing_intents:
  - id: partner_images-update
    intent: Upload a partner profile or header image
    question: How do I upload a profile photo for a partner?
  - id: partner_images-destroy
    intent: Delete a partner's image
    question: How do I remove a partner's profile photo?
  phrasing_ops: 2
  slug: ncino-partner-images-api
- baseURL: https://api.ncinomortgage.com
  baseurl_source: declared
  description: Endpoints pertaining to partner links
  name: nCino Partner Links API
  phrasing_intents:
  - id: partner_links-create
    intent: Add a link to a partner's profile
    question: How do I add a new link to a partner's profile?
  - id: partner_links-index
    intent: List a partner's links
    question: What links have I added to a partner's profile?
  - id: partner_links-update
    intent: Update a partner link
    question: Can I change the URL of a link on a partner's profile?
  - id: partner_links-destroy
    intent: Delete a partner link
    question: How do I remove a link from a partner's profile?
  - id: partner_links-show
    intent: Get one partner link
    question: How do I view a single link on a partner's profile?
  phrasing_ops: 5
  slug: ncino-partner-links-api
- baseURL: https://api.ncinomortgage.com
  baseurl_source: declared
  description: Endpoints pertaining to permissions
  name: nCino Permissions API
  phrasing_intents:
  - id: permissions-index
    intent: List all available permissions
    question: Which permissions can be granted to a role?
  - id: permissions-show
    intent: List the permissions in a role template
    question: What permissions make up one of the built-in role templates?
  phrasing_ops: 2
  slug: ncino-permissions-api
- baseURL: https://api.ncinomortgage.com
  baseurl_source: declared
  description: Endpoints pertaining to a region's <<glossary:branch>>es
  name: nCino Region Branches API
  phrasing_intents:
  - id: region_branches-create
    intent: Create a branch in a region
    question: How do I add a new branch to a region?
  - id: region_branches-index
    intent: List branches in a region
    question: Which branches belong to a given region?
  - id: region_branches-show
    intent: Get one branch in a region
    question: What is the address of a specific branch?
  - id: region_branches-update
    intent: Update a branch's details
    question: Can I change a branch's address or NMLS number?
  - id: region_branches-destroy
    intent: Delete a branch
    question: How do I remove a branch from a region?
  phrasing_ops: 5
  slug: ncino-region-branches-api
- baseURL: https://api.ncinomortgage.com
  baseurl_source: declared
  description: Endpoints pertaining to region images
  name: nCino Region Images API
  phrasing_intents:
  - id: region_images-update
    intent: Upload an image to a region
    question: How do I upload a logo or icon to a region?
  - id: region_images-destroy
    intent: Delete a region's image
    question: How do I remove an icon from a region?
  phrasing_ops: 2
  slug: ncino-region-images-api
- baseURL: https://api.ncinomortgage.com
  baseurl_source: declared
  description: Endpoints pertaining to region links
  name: nCino Region Links API
  phrasing_intents:
  - id: region_links-index
    intent: List links on a region
    question: What links are configured on a region?
  - id: region_links-create
    intent: Add a link to a region
    question: How do I add a new link to a region?
  - id: region_links-update
    intent: Update a region link
    question: How do I change the URL of a region link?
  - id: region_links-show
    intent: Get a region link
    question: What URL and text does a specific region link have?
  - id: region_links-destroy
    intent: Delete a region link
    question: How do I remove a link from a region?
  phrasing_ops: 5
  slug: ncino-region-links-api
- baseURL: https://api.ncinomortgage.com
  baseurl_source: declared
  description: Endpoints pertaining to region reports
  name: nCino Region Reports API
  phrasing_intents:
  - id: region_reports-generate
    intent: Generate a region report
    question: How do I generate a report for a mortgage region?
  - id: region_reports-download
    intent: Download a region report
    question: How do I download a report once it's ready?
  phrasing_ops: 2
  slug: ncino-region-reports-api
- baseURL: https://api.ncinomortgage.com
  baseurl_source: declared
  description: Endpoints pertaining to region state licenses
  name: nCino Region State Licenses API
  phrasing_intents:
  - id: region_state_licenses-create
    intent: Add a state license to a region
    question: How do I add a state license for a mortgage agent in a region?
  - id: region_state_licenses-index
    intent: List a region's state licenses
    question: Which state licenses are held by a mortgage region?
  - id: region_state_licenses-update
    intent: Update a region state license
    question: Can I change the license number on a region license?
  - id: region_state_licenses-show
    intent: Get one region state license
    question: What license number and state does a specific region license have?
  - id: region_state_licenses-destroy
    intent: Delete a region state license
    question: How do I remove a state license from a region?
  phrasing_ops: 5
  slug: ncino-region-state-licenses-api
- baseURL: https://api.ncinomortgage.com
  baseurl_source: declared
  description: Endpoints for managing the <<glossary:permission>>s assigned to a <<glossary:role>>. Permissions are identified by their string *key* (e.g. `manage_roles`). Requests are scoped to the authenticated to
  name: nCino Role Permissions API
  phrasing_intents:
  - id: role_permissions-index
    intent: List a role's permissions
    question: Which permission keys are enabled on a given role?
  - id: role_permissions-create
    intent: Grant additional permissions to a role
    question: How do I add a few new permission keys to a role?
  - id: role_permissions-update
    intent: Replace a role's permissions
    question: How do I overwrite a role's permission set with a new list?
  - id: role_permissions-destroy
    intent: Revoke permissions from a role
    question: How do I remove specific permission keys from a role?
  phrasing_ops: 4
  slug: ncino-role-permissions-api
- baseURL: https://api.ncinomortgage.com
  baseurl_source: declared
  description: Endpoints for managing user assignments on a <<glossary:role>>.
  name: nCino Role Users API
  phrasing_intents:
  - id: role_users-index
    intent: List users assigned to a role
    question: Which users hold a given role in nCino?
  - id: role_users-create
    intent: Assign users to a role
    question: How do I give several users a role at once?
  - id: role_users-destroy
    intent: Remove users from a role
    question: How do I take a user off a role?
  phrasing_ops: 3
  slug: ncino-role-users-api
- baseURL: https://api.ncinomortgage.com
  baseurl_source: declared
  description: Endpoints pertaining to <<glossary:role>>s
  name: nCino Roles API
  phrasing_intents:
  - id: roles-create
    intent: Create a role
    question: How do I create a new role?
  - id: roles-index
    intent: List roles
    question: Which roles exist in the system?
  - id: roles-show
    intent: Get a role with its permissions
    question: What permissions does a particular role have?
  - id: roles-update
    intent: Update a role
    question: How do I rename a role?
  - id: roles-destroy
    intent: Delete a role
    question: How do I delete a role?
  - id: roles-actions
    intent: Duplicate a role
    question: Can I duplicate an existing role?
  phrasing_ops: 6
  slug: ncino-roles-api
- baseURL: https://api.ncinomortgage.com
  baseurl_source: declared
  description: Webhook events pertaining to state license records
  name: nCino State License Webhooks API
  slug: ncino-state-license-webhooks-api
- baseURL: https://api.ncinomortgage.com
  baseurl_source: declared
  description: Endpoints pertaining to <<glossary:State license>>s
  name: nCino State Licenses API
  phrasing_intents:
  - id: state_licenses-index
    intent: List state licenses
    question: Which state licenses are held by a company or branch?
  phrasing_ops: 1
  slug: ncino-state-licenses-api
- baseURL: https://api.ncinomortgage.com
  baseurl_source: declared
  description: Endpoints pertaining to webhook subscriptions
  name: nCino Subscriptions API
  phrasing_intents:
  - id: subscriptions-create
    intent: Subscribe a webhook to an event
    question: How do I get a webhook to fire when a loan is paid?
  - id: subscriptions-index
    intent: List a webhook's subscriptions
    question: Which events is a webhook currently subscribed to?
  - id: subscriptions-show
    intent: Get a webhook subscription
    question: What event and status does a particular webhook subscription have?
  - id: subscriptions-update
    intent: Change a webhook subscription
    question: Can I change which event a webhook subscription listens for?
  - id: subscriptions-destroy
    intent: Unsubscribe a webhook from an event
    question: How do I stop a webhook from firing for a loan paid event?
  phrasing_ops: 5
  slug: ncino-subscriptions-api
- baseURL: https://api.ncinomortgage.com
  baseurl_source: declared
  description: Endpoints pertaining to team member assignments
  name: nCino Team Member Assignments API
  phrasing_intents:
  - id: team_member_assignments-create
    intent: Assign a team member to a branch or office
    question: How do I give a loan officer access to a branch or office?
  - id: team_member_assignments-index
    intent: List a team member's assignments
    question: Which branches, offices or roles has a given loan officer been assigned to?
  - id: team_member_assignments-index_available
    intent: List what a team member can be assigned to
    question: Which branches or offices is a team member eligible to be assigned to?
  - id: team_member_assignments-show
    intent: Get one team member assignment
    question: What does a specific team member assignment cover?
  - id: team_member_assignments-destroy
    intent: Remove a team member assignment
    question: How do I take a loan officer off a branch or office?
  phrasing_ops: 5
  slug: ncino-team-member-assignments-api
- baseURL: https://api.ncinomortgage.com
  baseurl_source: declared
  description: Endpoints pertaining to team member images
  name: nCino Team Member Images API
  phrasing_intents:
  - id: team_member_images-update
    intent: Upload a team member's profile image
    question: How do I upload a new profile photo for a loan officer?
  - id: team_member_images-destroy
    intent: Delete a team member's image
    question: Can I remove a team member's profile photo?
  phrasing_ops: 2
  slug: ncino-team-member-images-api
- baseURL: https://api.ncinomortgage.com
  baseurl_source: declared
  description: Endpoints pertaining to team members
  name: nCino Team Members API
  phrasing_intents:
  - id: team_members-create
    intent: Add a team member
    question: How do I add a new loan officer to the org?
  - id: team_members-index
    intent: List team members
    question: Who are the loan officers and underwriters in my nCino org?
  - id: team_members-show
    intent: Get a team member
    question: What role and phone number does a specific team member have?
  - id: team_members-update
    intent: Update a team member
    question: Can I change a team member's role or phone number?
  - id: team_members-destroy
    intent: Delete a team member
    question: How do I remove a loan officer who left the company?
  - id: team_members-actions
    intent: Activate, deactivate or email a team member
    question: How do I send a welcome email to a new team member?
  phrasing_ops: 6
  slug: ncino-team-members-api
- baseURL: https://evault.ncino.com/api
  baseurl_source: contract
  description: The Transactions API from nCino — 8 operation(s) for transactions.
  name: nCino Transactions API
  phrasing_intents:
  - id: getTransaction
    intent: Get a transaction's status and details
    question: What is the current status of a transaction I submitted?
  - id: postByEnvironmentTransactionsByTransactionId
    intent: Confirm or update a pending transaction
    question: How do I accept or reject a pending transfer awaiting confirmation?
  - id: postByEnvironmentInquiry
    intent: Inquire about an eNote's registry state
    question: Is an eNote registered on MERS eRegistry?
  - id: postByEnvironmentConnectivity
    intent: Test connectivity to MERS eRegistry or eDelivery
    question: Is my environment connected to MERS eRegistry?
  - id: postByEnvironmentEnotesByEnoteIdRegister
    intent: Register a new eNote on MERS eRegistry
    question: How do I register a newly created eNote on MERS eRegistry?
  - id: postByEnvironmentEnotesByEnoteIdChangeStatus
    intent: Change an eNote's lifecycle status
    question: How do I mark an eNote as paid off or charged off?
  - id: postByEnvironmentEnotesByEnoteIdChangeData
    intent: Record a change on an eNote
    question: Can I add or release a secured party on an eNote without retransferring it?
  - id: postByEnvironmentEnotesByEnoteIdDeliver
    intent: Deliver an eNote to recipients
    question: How do I deliver an eNote to its recipients via MERS eDelivery?
  phrasing_ops: 9
  slug: ncino-transactions-api
- baseURL: https://api.ncinomortgage.com
  baseurl_source: declared
  description: Endpoints for querying a user's effective permissions, resolved across all of their assigned roles.
  name: nCino User Permissions API
  phrasing_intents:
  - id: user_permissions-index
    intent: List a user's resolved permissions
    question: Which roles and permissions does a given user hold across the platform?
  - id: user_permissions-show
    intent: Check whether a user holds a permission
    question: Does a user have a particular permission, like manage_users?
  phrasing_ops: 2
  slug: ncino-user-permissions-api
- baseURL: https://api.ncinomortgage.com
  baseurl_source: declared
  description: Endpoints for inspecting role assignments on a user.
  name: nCino User Roles API
  phrasing_intents:
  - id: user_roles-index
    intent: List roles assigned to a user
    question: Which roles has a given user been assigned?
  phrasing_ops: 1
  slug: ncino-user-roles-api
- baseURL: https://api.ncinomortgage.com
  baseurl_source: declared
  description: Webhook events pertaining to user records
  name: nCino User Webhooks API
  slug: ncino-user-webhooks-api
- baseURL: https://api.ncinomortgage.com
  baseurl_source: declared
  description: Webhook events pertaining to verification report records
  name: nCino Verification Webhooks API
  slug: ncino-verification-webhooks-api
- baseURL: https://api.ncinomortgage.com
  baseurl_source: declared
  description: Endpoints pertaining to <<glossary:verification>>s
  name: nCino Verifications API
  phrasing_intents:
  - id: verifications-index
    intent: List verification records
    question: What verification records exist for a loan?
  - id: verifications-download
    intent: Download a verification report
    question: How do I download a verification report as a PDF?
  - id: verifications-show
    intent: Get a verification record
    question: What is the status of a verification record?
  - id: verifications-actions
    intent: Refresh a verification record
    question: How do I refresh a verification that is stale?
  phrasing_ops: 4
  slug: ncino-verifications-api
- baseURL: https://evault.ncino.com/api
  baseurl_source: contract
  description: The Webhook Events API from nCino — 0 operation(s) for webhook events.
  name: nCino Webhook Events API
  slug: ncino-webhook-events-api
- baseURL: https://evault.ncino.com/api
  baseurl_source: contract
  description: The Webhooks API from nCino — 6 operation(s) for webhooks.
  name: nCino Webhooks API
  phrasing_intents:
  - id: addWebhookConfiguration
    intent: Create a webhook configuration
    question: How do I create a webhook that eVault calls when events fire?
  - id: webhooks-create
    intent: Create a webhook record
    question: Can I create a new webhook record with a specific API version?
  - id: webhooks-index
    intent: List webhook configurations
    question: Which webhook configurations are set up in eVault?
  - id: getWebhookConfiguration
    intent: Get a webhook configuration
    question: What events does a given webhook configuration subscribe to?
  - id: editWebhookConfiguration
    intent: Edit a webhook configuration
    question: How do I change the URL or events of an existing webhook?
  - id: deleteWebhookConfiguration
    intent: Delete a webhook configuration
    question: How do I remove a webhook configuration?
  - id: webhooks-update
    intent: Update a webhook record
    question: Can I rename a webhook record?
  - id: updateWebhookConfigurationActiveStatus
    intent: Enable or disable a webhook configuration
    question: How do I temporarily stop a webhook without deleting it?
  phrasing_ops: 11
  slug: ncino-webhooks-api
artifact_total: 182
asyncapis:
- description: ''
  name: Ncino Mortgage Webhooks
  slug: ncino-mortgage-webhooks
collections:
- collection_type: open
  name: Webhooks Account Assignment Webhooks API
  slug: open-ncino-account-assignment-webhooks-api
- collection_type: open
  name: nCino eVault Audit Logs API
  slug: open-ncino-audit-logs-api
- collection_type: open
  name: Ncino Authentication API
  slug: open-ncino-authentication-api
- collection_type: open
  name: nCino Mortgage Borrower Task Reminders API
  slug: open-ncino-borrower-task-reminders-api
- collection_type: open
  name: nCino Mortgage Borrowers API
  slug: open-ncino-borrowers-api
- collection_type: open
  name: nCino Mortgage Branch Images API
  slug: open-ncino-branch-images-api
- collection_type: open
  name: nCino Mortgage Branch Links API
  slug: open-ncino-branch-links-api
- collection_type: open
  name: nCino Mortgage Branch Reports API
  slug: open-ncino-branch-reports-api
- collection_type: open
  name: nCino Mortgage Branch State Licenses API
  slug: open-ncino-branch-state-licenses-api
- collection_type: open
  name: nCino Mortgage Companies API
  slug: open-ncino-companies-api
- collection_type: open
  name: nCino Mortgage Company Images API
  slug: open-ncino-company-images-api
- collection_type: open
  name: nCino Mortgage Company Links API
  slug: open-ncino-company-links-api
- collection_type: open
  name: nCino Mortgage Company Milestones API
  slug: open-ncino-company-milestones-api
- collection_type: open
  name: nCino Mortgage Company Regions API
  slug: open-ncino-company-regions-api
- collection_type: open
  name: nCino Mortgage Company Reports API
  slug: open-ncino-company-reports-api
- collection_type: open
  name: nCino Mortgage Company State License Templates API
  slug: open-ncino-company-state-license-templates-api
- collection_type: open
  name: nCino Mortgage Company State Licenses API
  slug: open-ncino-company-state-licenses-api
- collection_type: open
  name: nCino eVault Connectivity API
  slug: open-ncino-connectivity-api
- collection_type: open
  name: nCino Mortgage Custom Form Requests API
  slug: open-ncino-custom-form-requests-api
- collection_type: open
  name: nCino Mortgage Doc Package Orders API
  slug: open-ncino-doc-package-orders-api
- collection_type: open
  name: Webhooks Document Webhooks API
  slug: open-ncino-document-webhooks-api
- collection_type: open
  name: nCino eVault Enotes API
  slug: open-ncino-enotes-api
- collection_type: open
  name: nCino Mortgage Inquiry Tasks API
  slug: open-ncino-inquiry-tasks-api
- collection_type: open
  name: Webhooks Job Webhooks API
  slug: open-ncino-job-webhooks-api
- collection_type: open
  name: nCino Mortgage Jobs API
  slug: open-ncino-jobs-api
- collection_type: open
  name: nCino Mortgage Links API
  slug: open-ncino-links-api
- collection_type: open
  name: nCino Mortgage Loan App Borrower Task Reminders API
  slug: open-ncino-loan-app-borrower-task-reminders-api
- collection_type: open
  name: nCino Mortgage Loan App Custom Form Requests API
  slug: open-ncino-loan-app-custom-form-requests-api
- collection_type: open
  name: nCino Mortgage Loan App Doc Tasks API
  slug: open-ncino-loan-app-doc-tasks-api
- collection_type: open
  name: nCino Mortgage Loan App Inquiry Tasks API
  slug: open-ncino-loan-app-inquiry-tasks-api
- collection_type: open
  name: nCino Mortgage Loan Application Borrowers API
  slug: open-ncino-loan-application-borrowers-api
- collection_type: open
  name: nCino Mortgage Loan Application (Nested) Loan Application (Nested) API
  slug: open-ncino-loan-application-nested-api
- collection_type: open
  name: nCino Mortgage Loan Application (Nested) Assets API
  slug: open-ncino-loan-application-nested-assets-api
- collection_type: open
  name: nCino Mortgage Loan Application (Nested) Borrower Incomes API
  slug: open-ncino-loan-application-nested-borrower-incomes-api
- collection_type: open
  name: nCino Mortgage Loan Application (Nested) Co-borrower Incomes API
  slug: open-ncino-loan-application-nested-co-borrower-incomes-api
- collection_type: open
  name: nCino Mortgage Loan Application (Nested) Expenses API
  slug: open-ncino-loan-application-nested-expenses-api
- collection_type: open
  name: nCino Mortgage Loan Application (Nested) Liabilities API
  slug: open-ncino-loan-application-nested-liabilities-api
- collection_type: open
  name: Webhooks Loan Application Webhooks API
  slug: open-ncino-loan-application-webhooks-api
- collection_type: open
  name: nCino Mortgage Loan Applications API
  slug: open-ncino-loan-applications-api
- collection_type: open
  name: nCino Mortgage Loan Borrower Verifications API
  slug: open-ncino-loan-borrower-verifications-api
- collection_type: open
  name: nCino Mortgage Loan Borrowers API
  slug: open-ncino-loan-borrowers-api
- collection_type: open
  name: nCino Mortgage Loan Doc Tasks API
  slug: open-ncino-loan-doc-tasks-api
- collection_type: open
  name: nCino Mortgage Loan Documents API
  slug: open-ncino-loan-documents-api
- collection_type: open
  name: Webhooks Loan Milestone Webhooks API
  slug: open-ncino-loan-milestone-webhooks-api
- collection_type: open
  name: nCino Mortgage Loan Milestones API
  slug: open-ncino-loan-milestones-api
- collection_type: open
  name: nCino Mortgage Loan Officer Aliases API
  slug: open-ncino-loan-officer-aliases-api
- collection_type: open
  name: nCino Mortgage Loan Officer App Shares API
  slug: open-ncino-loan-officer-app-shares-api
- collection_type: open
  name: nCino Mortgage Loan Officer Assignments API
  slug: open-ncino-loan-officer-assignments-api
- collection_type: open
  name: nCino Mortgage Loan Officer Images API
  slug: open-ncino-loan-officer-images-api
- collection_type: open
  name: nCino Mortgage Loan Officer Links API
  slug: open-ncino-loan-officer-links-api
- collection_type: open
  name: nCino Mortgage Loan Officer Loan Doc Tasks API
  slug: open-ncino-loan-officer-loan-doc-tasks-api
- collection_type: open
  name: nCino Mortgage Loan Officer Partners API
  slug: open-ncino-loan-officer-partners-api
- collection_type: open
  name: nCino Mortgage Loan Officer Prospects API
  slug: open-ncino-loan-officer-prospects-api
- collection_type: open
  name: nCino Mortgage Loan Officer State Licenses API
  slug: open-ncino-loan-officer-state-licenses-api
- collection_type: open
  name: Webhooks Loan Officer Webhooks API
  slug: open-ncino-loan-officer-webhooks-api
- collection_type: open
  name: nCino Mortgage Loan Officers API
  slug: open-ncino-loan-officers-api
- collection_type: open
  name: Webhooks Loan Webhooks API
  slug: open-ncino-loan-webhooks-api
- collection_type: open
  name: nCino Mortgage Loans API
  slug: open-ncino-loans-api
- collection_type: open
  name: Webhooks Milestone Webhooks API
  slug: open-ncino-milestone-webhooks-api
- collection_type: open
  name: Webhooks Organization Webhooks API
  slug: open-ncino-organization-webhooks-api
- collection_type: open
  name: nCino Mortgage Partner Images API
  slug: open-ncino-partner-images-api
- collection_type: open
  name: nCino Mortgage Partner Links API
  slug: open-ncino-partner-links-api
- collection_type: open
  name: nCino Mortgage Permissions API
  slug: open-ncino-permissions-api
- collection_type: open
  name: nCino Mortgage Region Branches API
  slug: open-ncino-region-branches-api
- collection_type: open
  name: nCino Mortgage Region Images API
  slug: open-ncino-region-images-api
- collection_type: open
  name: nCino Mortgage Region Links API
  slug: open-ncino-region-links-api
- collection_type: open
  name: nCino Mortgage Region Reports API
  slug: open-ncino-region-reports-api
- collection_type: open
  name: nCino Mortgage Region State Licenses API
  slug: open-ncino-region-state-licenses-api
- collection_type: open
  name: nCino Mortgage Role Permissions API
  slug: open-ncino-role-permissions-api
- collection_type: open
  name: nCino Mortgage Role Users API
  slug: open-ncino-role-users-api
- collection_type: open
  name: nCino Mortgage Roles API
  slug: open-ncino-roles-api
- collection_type: open
  name: Webhooks State License Webhooks API
  slug: open-ncino-state-license-webhooks-api
- collection_type: open
  name: nCino Mortgage State Licenses API
  slug: open-ncino-state-licenses-api
- collection_type: open
  name: Ncino Subscriptions API
  slug: open-ncino-subscriptions-api
- collection_type: open
  name: nCino Mortgage Team Member Assignments API
  slug: open-ncino-team-member-assignments-api
- collection_type: open
  name: nCino Mortgage Team Member Images API
  slug: open-ncino-team-member-images-api
- collection_type: open
  name: nCino Mortgage Team Members API
  slug: open-ncino-team-members-api
- collection_type: open
  name: nCino eVault Transactions API
  slug: open-ncino-transactions-api
- collection_type: open
  name: nCino Mortgage User Permissions API
  slug: open-ncino-user-permissions-api
- collection_type: open
  name: nCino Mortgage User Roles API
  slug: open-ncino-user-roles-api
- collection_type: open
  name: Webhooks User Webhooks API
  slug: open-ncino-user-webhooks-api
- collection_type: open
  name: Webhooks Verification Webhooks API
  slug: open-ncino-verification-webhooks-api
- collection_type: open
  name: nCino Mortgage Verifications API
  slug: open-ncino-verifications-api
- collection_type: open
  name: nCino eVault Webhook Events API
  slug: open-ncino-webhook-events-api
- collection_type: open
  name: Ncino Webhooks API
  slug: open-ncino-webhooks-api
common:
- group: other
  href: https://artifacts.apis.io/ncino/capabilities/ncino-capability-edges.yml
  title: nCino Business Capability Map
  type: CapabilityMap
  url: capabilities/ncino-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/ncino/security/ncino-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/ncino-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/ncino/security/ncino-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ncino-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ncino.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.ncino.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.ncinomortgage.com/mortgage/docs/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://developer.ncinomortgage.com/mortgage/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.ncinomortgage.com/mortgage/docs/getting-started
- group: operate
  title: ''
  type: Support
  url: https://www.ncino.com/customer-support
- group: company
  title: ''
  type: Blog
  url: https://www.ncino.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ncino
- group: start
  title: ''
  type: SignUp
  url: https://developer.ncinomortgage.com/mortgage/docs/obtaining-an-api-key
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ncino.com/terms-of-use-may-2024
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ncino.com/privacy-statement
- group: build
  title: ''
  type: Postman
  url: https://api.ncinomortgage.com/developer_info/postman_collection/1.0
- group: operate
  title: ''
  type: StatusPage
  url: https://status.ncino.com/
- group: auth
  title: ''
  type: Compliance
  url: https://www.ncino.com/compliance
- group: auth
  title: ''
  type: Trust
  url: https://www.ncino.com/ncino-trust
- group: agent
  href: https://artifacts.apis.io/ncino/llms/ncino-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ncino-llms.txt
- group: agent
  href: https://artifacts.apis.io/ncino/well-known/ncino-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ncino-well-known.yml
- group: other
  href: https://artifacts.apis.io/ncino/well-known/ncino-api-catalog.json
  title: ''
  type: APICatalog
  url: well-known/ncino-api-catalog.json
- group: build
  href: https://artifacts.apis.io/ncino/packages/ncino-packages.yml
  title: ''
  type: Packages
  url: packages/ncino-packages.yml
- group: auth
  href: https://artifacts.apis.io/ncino/authentication/ncino-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ncino-authentication.yml
- group: auth
  href: https://artifacts.apis.io/ncino/scopes/ncino-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/ncino-scopes.yml
- group: design
  href: https://artifacts.apis.io/ncino/conventions/ncino-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ncino-conventions.yml
- group: design
  href: https://artifacts.apis.io/ncino/errors/ncino-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ncino-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ncino/lifecycle/ncino-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ncino-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/ncino/conformance/ncino-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ncino-conformance.yml
- group: design
  href: https://artifacts.apis.io/ncino/data-model/ncino-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ncino-data-model.yml
- group: start
  href: https://artifacts.apis.io/ncino/sandbox/ncino-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/ncino-sandbox.yml
- group: design
  href: https://artifacts.apis.io/ncino/asyncapi/ncino-mortgage-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/ncino-mortgage-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/ncino/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/ncino/overlays/ncino-mortgage-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ncino-mortgage-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/ncino/mcp/ncino-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ncino-mcp.yml
- group: build
  href: https://artifacts.apis.io/ncino/mcp/ncino-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/ncino-tool-crosswalk.yml
- group: commercial
  href: https://artifacts.apis.io/ncino/terms/ncino-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ncino-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ncino/compliance/ncino-compliance.yml
  title: ''
  type: Attestations
  url: compliance/ncino-compliance.yml
- group: other
  href: https://artifacts.apis.io/ncino/eligibility/ncino-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ncino-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/ncino/ai-preferences/ncino-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/ncino-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/ncino/data-license/ncino-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ncino-data-license.yml
created: '2026-08-04'
description: 'nCino is a cloud banking software company whose platform runs commercial, small business, consumer and mortgage lending, deposit account opening, and portfolio analytics for banks and credit unions. Its public developer surface is split across two portals: the nCino Mortgage API (formerly SimpleNexus) at developer.ncinomortgage.com, an OAuth 2.0 client-credentials REST API of 251 operations across foundation, loans, loan applications, organizations, user management, RBAC, services and webhooks — plus 35 OpenAPI 3.1 webhook events and two OAuth-protected remote MCP servers for loan officers and administrators — and the nCino eVault API at developer.ncino.com, a 24-operation eNote registry, transfer and audit-log API. Platform, AI and Consumer Banking API reference sections on the developer portal are behind customer login.'
image: https://files.readme.io/38d104d-nCino_Logo-Full_color-Dark_bgWEB.png
layout: provider
mcp_servers:
- description: Remote MCP server at ncinomortgage.com; 61 tools listed.
  name: nCino MCP Server
  slug: ncino-mcp-yml
modified: '2026-08-04'
name: nCino
nav: Providers
network: true
overview: 'nCino publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 86 APIs, including Account Assignment Webhooks API, Audit Logs API, Authentication API, and 83 more. Tagged areas include Company, Banking, Financial Services, Lending, and Mortgage.


  The nCino catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  nCino''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, signup flow, authentication, and 33 more developer resources.'
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: nCino API Rules
  rule_count: 56
  severity_counts:
    error: 37
    hint: 0
    info: 2
    warn: 17
  slug: ncino-rules
scopes:
- name: nCino Scopes
  scope_count: 1
  slug: ncino-scopes
  summary_line: 1 scope · clientCredentials/authorizationCode
score:
  band: developing
  composite: 48.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.45
      facet: regulatory
      mean: 20.4
      score: 23.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.47
  coverage:
    artifact_dirs: 35
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 63.1
    developer_ergonomics: 56.4
    discoverability: 80.0
    operational_transparency: 26.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 48.5
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 85
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 23.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ncino/ncino-2026-08-07T184748.png
security:
- kind: authentication
  name: nCino Authentication
  slug: ncino-authentication
  summary_line: http/oauth2 · 3 schemes
- kind: domain-security
  name: nCino Domain Security
  slug: ncino-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: nCino Trust Center
  slug: ncino-trust-center
  summary_line: SOC 2, ISO 27001
skill_count: 4
skills:
- name: Authenticate against the nCino Mortgage API
  slug: ncino-authenticate-and-call
  url: https://artifacts.apis.io/ncino/skills/ncino-authenticate-and-call.md
- name: Manage loan officers, team members and the organization hierarchy
  slug: ncino-manage-users-and-orgs
  url: https://artifacts.apis.io/ncino/skills/ncino-manage-users-and-orgs.md
- name: Create a loan and attach borrowers
  slug: ncino-originate-a-loan
  url: https://artifacts.apis.io/ncino/skills/ncino-originate-a-loan.md
- name: Register and verify nCino Mortgage webhooks
  slug: ncino-subscribe-to-webhooks
  url: https://artifacts.apis.io/ncino/skills/ncino-subscribe-to-webhooks.md
slug: ncino
tags:
- Company
- Banking
- Financial Services
- Lending
- Mortgage
- Loan Origination
- Deposits
- Credit Union
- Salesforce
- E Vault
- E Note
- Webhook
- MCP
website: https://www.ncino.com/
---
