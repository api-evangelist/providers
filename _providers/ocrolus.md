---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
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
    auth_clarity: negotiable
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
  score: 38.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 33
  human_in_the_loop: 1
  name: Ocrolus Agentic Access
  operation_count: 82
  slug: ocrolus-agentic-access
  summary_line: 82 operations · 33 acting · 1 human-in-the-loop
api_count: 14
apis:
- baseURL: https://api.ocrolus.com
  baseurl_source: declared
  description: The Book Commands API from Ocrolus — 3 operation(s) for book commands.
  name: Ocrolus Book Commands API
  phrasing_intents:
  - id: create-a-book
    intent: Create a book to group documents
    question: How do I create a book before uploading documents?
  - id: delete-a-book
    intent: Delete a book
    question: Can I delete a book and its contained items in one action?
  - id: update-book
    intent: Update a book's properties
    question: How do I rename a book?
  phrasing_ops: 3
  slug: ocrolus-book-commands-api
- baseURL: https://api.ocrolus.com
  baseurl_source: declared
  conformant_ops: 4
  description: The Book Queries API from Ocrolus — 5 operation(s) for book queries.
  name: Ocrolus Book Queries API
  phrasing_intents:
  - id: book-from-loan
    intent: Look up an Encompass loan from a book
    question: Which Encompass loan is a given book tied to?
  - id: loan-from-book
    intent: Get an Encompass loan from a book UUID
    question: What Encompass loan does a book UUID point to?
  - id: book-info
    intent: Get a book's details
    question: What bank account and transaction periods are on a book?
  - id: book-list
    intent: List books
    question: Which books have I uploaded?
  - id: book-status
    intent: Check a book's status
    question: Is my book still processing?
  phrasing_ops: 5
  slug: ocrolus-book-queries-api
- baseURL: https://api.ocrolus.com
  baseurl_source: declared
  description: The Business history API from Ocrolus — 4 operation(s) for business history.
  name: Ocrolus Business history API
  phrasing_intents:
  - id: business-identifier
    intent: Find the business behind a book
    question: Which business does a particular book belong to?
  - id: business-overview
    intent: Get a business's metadata profile
    question: What industry is a business in, and how many loan inquiries has it had?
  - id: business-transactions
    intent: List a business's enriched transactions
    question: What transactions have been recorded for a business across all its books?
  - id: business-summary
    intent: Get a business's financial summary
    question: What are the total revenue and expenses for a business over a period?
  phrasing_ops: 4
  slug: ocrolus-business-history-api
- baseURL: https://api.ocrolus.com
  baseurl_source: declared
  description: The Business Verification (Deprecated) API from Ocrolus — 3 operation(s) for business verification (deprecated).
  name: Ocrolus Business Verification (Deprecated) API
  phrasing_intents:
  - id: create-business
    intent: Start a business verification
    question: How do I start verifying a company's legitimacy with Middesk?
  - id: retrieve-business
    intent: Get a business verification
    question: What firmographic data is stored for a verified business?
  - id: vendor-auth
    intent: Store a vendor API key
    question: How do I give Ocrolus access to Middesk?
  phrasing_ops: 3
  slug: ocrolus-business-verification-deprecated-api
- baseURL: https://api.ocrolus.com
  baseurl_source: declared
  conformant_ops: 4
  description: The Capture API from Ocrolus — 7 operation(s) for capture.
  name: Ocrolus Capture API
  phrasing_intents:
  - id: book-form-data
    intent: Get form data from a book
    question: Where can I pull the forms I uploaded to a book?
  - id: book-paystub-data
    intent: Get pay stub data for a book
    question: How do I read the pay stub data from a book?
  - id: doc-form-data
    intent: Get form data for a document
    question: How do I get the form data from a document?
  - id: doc-paystub-data
    intent: Get pay stub data for a document
    question: How do I read the pay stub data from a document?
  - id: form-field-data
    intent: Get field data for a form
    question: How do I read the field data from a form?
  - id: paystub-data
    intent: Get pay stub data
    question: What does a specific pay stub contain?
  - id: transactions
    intent: List transactions from a book or document
    question: How do I list all transactions from a book?
  phrasing_ops: 7
  slug: ocrolus-capture-api
- baseURL: https://api.ocrolus.com
  baseurl_source: declared
  description: The Cash Flow Analytics API from Ocrolus — 10 operation(s) for cash flow analytics.
  name: Ocrolus Cash Flow Analytics API
  phrasing_intents:
  - id: bsic
    intent: Get bank statement income for a book
    question: How much income does a book's bank statements show?
  - id: bsic-excel
    intent: Download bank statement income as Excel
    question: Can I download the bank statement income calculator output as an Excel file?
  - id: Book-summary
    intent: Get the book summary analytics
    question: What are the daily balances and transaction categories for a book?
  - id: cash-flow-features
    intent: Get pre-engineered cash flow features
    question: What pre-engineered cash flow features are available for a book?
  - id: enriched-transactions
    intent: Get enriched transactions for a book
    question: How are each transaction in a book categorized?
  - id: analytics-excel
    intent: Download full lender analytics as Excel
    question: Can I download all lender analytics for a book as an Excel file?
  - id: risk-score
    intent: Get the cash flow risk score for a book
    question: How likely is a borrower to default based on cash flow?
  - id: benchmarking-CFB
    intent: Benchmark a book against peers
    question: Where does a book rank against peers in revenue and expenses?
  phrasing_ops: 10
  slug: ocrolus-cash-flow-analytics-api
- baseURL: https://api.ocrolus.com
  baseurl_source: declared
  description: The Detect API from Ocrolus — 4 operation(s) for detect.
  name: Ocrolus Detect API
  phrasing_intents:
  - id: book-fraud-signals
    intent: Scan a book for tampering fraud signals
    question: Does this uploaded book show signs of tampering?
  - id: doc-fraud-signals
    intent: Scan a single document for tampering fraud signals
    question: Is a specific uploaded document fraudulent?
  - id: signal-visualization
    intent: Get a fraud signal visualization image
    question: Can I download the image that shows fraud signals on a book?
  - id: suspicious-activity-flags
    intent: Get legacy tampering flags for a book
    question: Can I still read the older suspicious activity flags for a book?
  phrasing_ops: 4
  slug: ocrolus-detect-api
- baseURL: https://api.ocrolus.com
  baseurl_source: declared
  conformant_ops: 2
  description: The Encore API from Ocrolus — 5 operation(s) for encore.
  name: Ocrolus Encore API
  phrasing_intents:
  - id: create-book-copy-jobs
    intent: Copy a book to an organization
    question: How do I duplicate a borrower's book to another organization?
  - id: list-book-copy-jobs
    intent: List book copy jobs
    question: Which book copy jobs has my organization sent out?
  - id: copy-jobs-accept
    intent: Accept a book copy request
    question: How do I accept a book copy request from a sender?
  - id: copy-jobs-reject
    intent: Reject a book copy request
    question: Can I decline a book copy request I received?
  - id: run-kick-outs
    intent: Automatically accept or reject pending book copies
    question: Can Encore automatically accept or reject book copy requests?
  - id: get-book-copy-settings-allow-list
    intent: List allowed book copy recipients
    question: Which organizations can I copy books to?
  phrasing_ops: 6
  slug: ocrolus-encore-api
- baseURL: https://api.ocrolus.com
  baseurl_source: declared
  description: The File Uploads API from Ocrolus — 7 operation(s) for file uploads.
  name: Ocrolus File Uploads API
  phrasing_intents:
  - id: upload-pdf-to-book
    intent: Upload a PDF to a book
    question: How do I upload a PDF document to an existing book?
  - id: upload-mixed-document
    intent: Upload a multi-document PDF to a book
    question: How do I upload a single PDF containing several different documents into a book?
  - id: upload-paystub
    intent: Upload a pay stub PDF
    question: Can I upload an employee's pay stub directly into a book?
  - id: upload-image
    intent: Upload image files to a book
    question: How do I upload image files into a book?
  - id: mark-image-group-complete
    intent: Finalize an image group into a document
    question: How do I turn a group of uploaded images into a document?
  - id: upload-json
    intent: Upload aggregator JSON into a book
    question: How do I import a Plaid Asset Report JSON bundle into a book?
  - id: import-plaid-asset-report
    intent: Import a Plaid Asset Report into a book
    question: Can I import a Plaid Asset Report directly into a book without downloading it?
  phrasing_ops: 7
  slug: ocrolus-file-uploads-api
- baseURL: https://api.ocrolus.com
  baseurl_source: declared
  description: The Income API from Ocrolus — 5 operation(s) for income.
  name: Ocrolus Income API
  phrasing_intents:
  - id: income-summary
    intent: Summarize a book's income data
    question: How do I get a quick summary of a borrower's income from a book?
  - id: income-calculations
    intent: Get income calculations for a book
    question: What are the calculated income values for a book under a given guideline?
  - id: income-entity-config
    intent: Configure a borrower-employer income record
    question: How do I set the employment start date for a borrower with a specific employer?
  - id: save-income-guideline
    intent: Set the income guideline for a book
    question: How do I set the Fannie Mae guideline on a book for underwriting?
  - id: self-employed-income-calculation-fm
    intent: Calculate Fannie Mae self-employed income
    question: How do I calculate self-employed income for a borrower under Fannie Mae guidelines?
  phrasing_ops: 5
  slug: ocrolus-income-api
- baseURL: https://api.ocrolus.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Legacy Cash Flow Analytics (Deprecated) API from Ocrolus — 4 operation(s) for legacy cash flow analytics (deprecated).
  name: Ocrolus Legacy Cash Flow Analytics (Deprecated) API
  phrasing_intents:
  - id: analytics
    intent: Get cash flow analytics as JSON
    question: Can I pull cash flow analytics for a book as JSON for my app?
  - id: legacy-analytics-excel
    intent: Download cash flow analytics as Excel
    question: Can I download cash flow analytics as an XLSX file?
  - id: async-analytics-request
    intent: Request cash flow analytics asynchronously
    question: How do I kick off cash flow analytics for a book without waiting?
  - id: async-analytics-result
    intent: Check async cash flow analytics results
    question: Has my async cash flow analytics request finished?
  phrasing_ops: 4
  slug: ocrolus-legacy-cash-flow-analytics-deprecated-api
- baseURL: https://api.ocrolus.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Org Level Webhooks API from Ocrolus — 8 operation(s) for org level webhooks.
  name: Ocrolus Org Level Webhooks API
  phrasing_intents:
  - id: add-webhook
    intent: Set up an org-level webhook
    question: How do I get my app notified in real time when documents are uploaded?
  - id: configure-webhook-secret-org-level
    intent: Rotate a webhook's secret key
    question: How do I rotate the HMAC secret on a webhook?
  - id: delete-webhook
    intent: Delete an org-level webhook
    question: How do I stop a webhook from sending notifications?
  - id: list-webhooks
    intent: List org-level webhooks
    question: Which webhooks are configured for my organization?
  - id: list-events
    intent: List events a webhook is configured for
    question: Which events is a particular webhook set up to notify on?
  - id: get-webhook
    intent: Retrieve an org-level webhook
    question: What URL and events does a specific webhook have?
  - id: test-org-webhook
    intent: Send a test payload to a webhook
    question: How do I test that my webhook endpoint receives notifications?
  - id: update-webhook
    intent: Update an org-level webhook
    question: How do I change the URL or events of an existing webhook?
  phrasing_ops: 8
  slug: ocrolus-org-level-webhooks-api
- baseURL: https://api.ocrolus.com
  baseurl_source: declared
  conformant_ops: 2
  description: The Tag Management API from Ocrolus — 4 operation(s) for tag management.
  name: Ocrolus Tag Management API
  phrasing_intents:
  - id: create-tag
    intent: Create a custom transaction tag
    question: How do I create a custom tag to group transactions by a rule?
  - id: get-all-tags
    intent: List all transaction tags
    question: What custom and system tags are available for classifying transactions?
  - id: get-tag
    intent: Get a transaction tag
    question: What are the include and exclude terms of a specific tag?
  - id: modify-tag
    intent: Update a custom transaction tag
    question: How do I change the color or description of an existing custom tag?
  - id: delete-tag
    intent: Delete a custom transaction tag
    question: How do I delete a custom tag I no longer use?
  - id: get-revenue-deduction-tags
    intent: List revenue deduction tags
    question: Which transaction categories are excluded from Total Credits when calculating Net Revenue?
  - id: update-revenue-deduction-tag
    intent: Set the revenue deduction tag list
    question: How do I change which tags are deducted from credits to get Net Revenue?
  - id: override-transaction-tag
    intent: Override tags on a transaction
    question: How do I manually assign tags to a transaction in a book?
  phrasing_ops: 8
  slug: ocrolus-tag-management-api
- baseURL: https://api.ocrolus.com
  baseurl_source: declared
  conformant_ops: 2
  description: The User management API from Ocrolus — 2 operation(s) for user management.
  name: Ocrolus User management API
  phrasing_intents:
  - id: create-invitation
    intent: Invite a new user to the organization
    question: How do I invite a new person to our organization by email?
  - id: list-invitations
    intent: List pending organization invitations
    question: Which users have been invited to our organization but haven't accepted yet?
  - id: list-users
    intent: List organization users
    question: Who are the members of our organization in the dashboard?
  phrasing_ops: 3
  slug: ocrolus-user-management-api
- baseURL: https://api.ocrolus.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Webhooks API from Ocrolus — 4 operation(s) for webhooks.
  name: Ocrolus Webhooks API
  phrasing_intents:
  - id: configure-webhook
    intent: Set up an account-level webhook
    question: How do I get my app notified when documents are uploaded to my account?
  - id: webhook-configuration
    intent: Get the account webhook configuration
    question: Where is my account webhook currently configured?
  - id: test-webhook
    intent: Send a test payload to the account webhook
    question: Is my account webhook receiving test notifications?
  - id: configure-webhook-secret-account-level
    intent: Set the account webhook secret
    question: How do I sign my account webhook payloads with HMAC SHA256?
  phrasing_ops: 4
  slug: ocrolus-webhooks-api
- baseURL: https://auth.ocrolus.com
  baseurl_source: contract
  description: The Oauth API from Ocrolus — 1 operation(s) for oauth.
  name: Ocrolus OAUTH API
  phrasing_intents:
  - id: grant-authentication-token
    intent: Get an API access token
    question: How do I get a JWT access token for the Ocrolus API?
  phrasing_ops: 1
  slug: ocrolus-oauth-api
artifact_total: 60
asyncapis:
- description: ''
  name: Ocrolus Webhooks
  slug: ocrolus-webhooks
collections:
- collection_type: postman
  name: Account Level Webhooks Book Commands API
  slug: postman-ocrolus-book-commands-api
- collection_type: postman
  name: Account Level Webhooks Book Commands Book Queries API
  slug: postman-ocrolus-book-queries-api
- collection_type: postman
  name: Account Level Webhooks Book Commands Business history API
  slug: postman-ocrolus-business-history-api
- collection_type: postman
  name: Account Level Webhooks Book Commands Business Verification (Deprecated) API
  slug: postman-ocrolus-business-verification-deprecated-api
- collection_type: postman
  name: Account Level Webhooks Book Commands Capture API
  slug: postman-ocrolus-capture-api
- collection_type: postman
  name: Account Level Webhooks Book Commands Cash Flow Analytics API
  slug: postman-ocrolus-cash-flow-analytics-api
- collection_type: postman
  name: Account Level Webhooks Book Commands Detect API
  slug: postman-ocrolus-detect-api
- collection_type: postman
  name: Account Level Webhooks Book Commands Encore API
  slug: postman-ocrolus-encore-api
- collection_type: postman
  name: Account Level Webhooks Book Commands File Uploads API
  slug: postman-ocrolus-file-uploads-api
- collection_type: postman
  name: Account Level Webhooks Book Commands Income API
  slug: postman-ocrolus-income-api
- collection_type: postman
  name: Account Level Webhooks Book Commands Legacy Cash Flow Analytics (Deprecated) API
  slug: postman-ocrolus-legacy-cash-flow-analytics-deprecated-api
- collection_type: postman
  name: Account Level Webhooks Book Commands Oauth API
  slug: postman-ocrolus-oauth-api
- collection_type: postman
  name: Account Level Webhooks Book Commands Org Level Webhooks API
  slug: postman-ocrolus-org-level-webhooks-api
- collection_type: postman
  name: Account Level Webhooks Book Commands Tag Management API
  slug: postman-ocrolus-tag-management-api
- collection_type: postman
  name: Account Level Webhooks Book Commands User management API
  slug: postman-ocrolus-user-management-api
- collection_type: postman
  name: Account Level Book Commands Webhooks API
  slug: postman-ocrolus-webhooks-api
- collection_type: open
  name: Account Level Webhooks Book Commands API
  slug: open-ocrolus-book-commands-api
- collection_type: open
  name: Account Level Webhooks Book Commands Book Queries API
  slug: open-ocrolus-book-queries-api
- collection_type: open
  name: Account Level Webhooks Book Commands Business history API
  slug: open-ocrolus-business-history-api
- collection_type: open
  name: Account Level Webhooks Book Commands Business Verification (Deprecated) API
  slug: open-ocrolus-business-verification-deprecated-api
- collection_type: open
  name: Account Level Webhooks Book Commands Capture API
  slug: open-ocrolus-capture-api
- collection_type: open
  name: Account Level Webhooks Book Commands Cash Flow Analytics API
  slug: open-ocrolus-cash-flow-analytics-api
- collection_type: open
  name: Account Level Webhooks Book Commands Detect API
  slug: open-ocrolus-detect-api
- collection_type: open
  name: Account Level Webhooks Book Commands Encore API
  slug: open-ocrolus-encore-api
- collection_type: open
  name: Account Level Webhooks Book Commands File Uploads API
  slug: open-ocrolus-file-uploads-api
- collection_type: open
  name: Account Level Webhooks Book Commands Income API
  slug: open-ocrolus-income-api
- collection_type: open
  name: Account Level Webhooks Book Commands Legacy Cash Flow Analytics (Deprecated) API
  slug: open-ocrolus-legacy-cash-flow-analytics-deprecated-api
- collection_type: open
  name: Account Level Webhooks Book Commands Oauth API
  slug: open-ocrolus-oauth-api
- collection_type: open
  name: Account Level Webhooks Book Commands Org Level Webhooks API
  slug: open-ocrolus-org-level-webhooks-api
- collection_type: open
  name: Account Level Webhooks Book Commands Tag Management API
  slug: open-ocrolus-tag-management-api
- collection_type: open
  name: Account Level Webhooks Book Commands User management API
  slug: open-ocrolus-user-management-api
- collection_type: open
  name: Account Level Book Commands Webhooks API
  slug: open-ocrolus-webhooks-api
common:
- group: operate
  href: https://artifacts.apis.io/ocrolus/rate-limits/ocrolus-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ocrolus-rate-limits.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://www.ocrolus.com/feed/
- group: other
  href: https://artifacts.apis.io/ocrolus/capabilities/ocrolus-capability-edges.yml
  title: Ocrolus Business Capability Map
  type: CapabilityMap
  url: capabilities/ocrolus-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/ocrolus/overview
- group: company
  title: ''
  type: Website
  url: https://ocrolus.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.ocrolus.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.ocrolus.com/docs/guide
- group: docs
  title: ''
  type: APIReference
  url: https://docs.ocrolus.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.ocrolus.com/docs/getting-started
- group: auth
  href: https://artifacts.apis.io/ocrolus/authentication/ocrolus-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ocrolus-authentication.yml
- group: operate
  title: ''
  type: Support
  url: https://www.ocrolus.com/contact-us/
- group: company
  title: ''
  type: Blog
  url: https://www.ocrolus.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ocrolus
- group: start
  title: ''
  type: SignUp
  url: https://app.ocrolus.com/signup
- group: start
  title: ''
  type: Login
  url: https://app.ocrolus.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://legal.ocrolus.com/legal/terms-of-use-88ee7151
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://legal.ocrolus.com/legal/privacy-policy-958a2463
- group: build
  title: ''
  type: Postman
  url: https://docs.ocrolus.com/docs/using-ocrolus-with-postman
- group: operate
  title: ''
  type: StatusPage
  url: https://status.ocrolus.com
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.ocrolus.com/changelog
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.ocrolus.com/docs/breaking-change-policy
- group: design
  href: https://artifacts.apis.io/ocrolus/lifecycle/ocrolus-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ocrolus-lifecycle.yml
- group: auth
  title: ''
  type: Compliance
  url: https://security.ocrolus.com/
- group: auth
  href: https://artifacts.apis.io/ocrolus/security/ocrolus-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/ocrolus-trust-center.yml
- group: auth
  title: ''
  type: Security
  url: https://security.ocrolus.com/
- group: auth
  href: https://artifacts.apis.io/ocrolus/security/ocrolus-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ocrolus-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ocrolus/security/ocrolus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ocrolus-domain-security.yml
- group: design
  href: https://artifacts.apis.io/ocrolus/conformance/ocrolus-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ocrolus-conformance.yml
- group: design
  href: https://artifacts.apis.io/ocrolus/conventions/ocrolus-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ocrolus-conventions.yml
- group: design
  href: https://artifacts.apis.io/ocrolus/data-model/ocrolus-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ocrolus-data-model.yml
- group: agent
  href: https://artifacts.apis.io/ocrolus/agentic-access/ocrolus-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ocrolus-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/ocrolus/mcp/ocrolus-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/ocrolus-mcp.yml
- group: agent
  href: https://artifacts.apis.io/ocrolus/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/ocrolus/llms/ocrolus-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ocrolus-llms.txt
- group: other
  href: https://artifacts.apis.io/ocrolus/overlays/ocrolus-account-level-webhooks-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ocrolus-account-level-webhooks-overlay.yaml
- group: other
  href: https://artifacts.apis.io/ocrolus/overlays/ocrolus-analyze-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ocrolus-analyze-overlay.yaml
- group: other
  href: https://artifacts.apis.io/ocrolus/overlays/ocrolus-authentication-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ocrolus-authentication-overlay.yaml
- group: other
  href: https://artifacts.apis.io/ocrolus/overlays/ocrolus-book-commands-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ocrolus-book-commands-overlay.yaml
- group: other
  href: https://artifacts.apis.io/ocrolus/overlays/ocrolus-book-queries-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ocrolus-book-queries-overlay.yaml
- group: other
  href: https://artifacts.apis.io/ocrolus/overlays/ocrolus-business-history-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ocrolus-business-history-overlay.yaml
- group: other
  href: https://artifacts.apis.io/ocrolus/overlays/ocrolus-capture-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ocrolus-capture-overlay.yaml
- group: other
  href: https://artifacts.apis.io/ocrolus/overlays/ocrolus-detect-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ocrolus-detect-overlay.yaml
- group: other
  href: https://artifacts.apis.io/ocrolus/overlays/ocrolus-encore-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ocrolus-encore-overlay.yaml
- group: other
  href: https://artifacts.apis.io/ocrolus/overlays/ocrolus-file-uploads-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ocrolus-file-uploads-overlay.yaml
- group: other
  href: https://artifacts.apis.io/ocrolus/overlays/ocrolus-income-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ocrolus-income-overlay.yaml
- group: other
  href: https://artifacts.apis.io/ocrolus/overlays/ocrolus-org-level-webhooks-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ocrolus-org-level-webhooks-overlay.yaml
- group: other
  href: https://artifacts.apis.io/ocrolus/overlays/ocrolus-tag-management-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ocrolus-tag-management-overlay.yaml
- group: other
  href: https://artifacts.apis.io/ocrolus/overlays/ocrolus-user-management-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ocrolus-user-management-overlay.yaml
- group: commercial
  href: https://artifacts.apis.io/ocrolus/terms/ocrolus-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ocrolus-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ocrolus/privacy/ocrolus-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ocrolus-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/ocrolus/deprecation/ocrolus-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/ocrolus-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/ocrolus/eligibility/ocrolus-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ocrolus-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/ocrolus/ai-preferences/ocrolus-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/ocrolus-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/ocrolus/data-license/ocrolus-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ocrolus-data-license.yml
created: '2026-07-17'
description: 'Ocrolus is a fintech document-automation and analytics platform that helps lenders analyze financial documents - bank statements, pay stubs, tax forms and more - with high accuracy. Its API covers Classify, Capture, Detect and Analyze: document classification and data extraction, fraud and authenticity detection, cash-flow analytics, income calculation for mortgage and SMB/consumer lending, business verification, tag management and webhooks. Authentication is OAuth 2.0 client credentials issuing JWT access tokens, over a REST API at api.ocrolus.com.'
image: https://www.ocrolus.com/wp-content/uploads/2025/10/social-home-page.jpg
layout: provider
modified: '2026-10-06'
name: Ocrolus
nav: Providers
network: true
overview: 'Ocrolus publishes 14 API contracts, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Book Commands API, Book Queries API, Business history API, and 13 more. Tagged areas include Company, Fintech, Document Automation, Lending, and Underwriting.


  The Ocrolus catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Ocrolus'' developer surface includes documentation, API reference, getting-started guide, authentication, support, engineering blog, signup flow, and 47 more developer resources.'
random_paper: 15
rate_limits:
- limit_count: 1
  name: Ocrolus Rate Limits
  slug: ocrolus-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Ocrolus API Rules
  rule_count: 53
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 14
  slug: ocrolus-rules
score:
  band: strong
  composite: 62.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.14
      facet: regulatory
      mean: 16.6
      score: 30.9
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 59.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.28
  coverage:
    artifact_dirs: 36
    catalog_earned: 52.5
    catalog_earned_first_party: 8.0
    catalog_gap: 62.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 31.8
    contract_quality: 56.1
    developer_ergonomics: 62.2
    discoverability: 78.6
    operational_transparency: 81.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 62.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 16
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    - jurisdiction: US
      standard: glba
    jurisdictions_satisfied: 2
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/ocrolus/ocrolus-2026-08-07T185929.png
security:
- kind: authentication
  name: Ocrolus Authentication
  slug: ocrolus-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Ocrolus Domain Security
  slug: ocrolus-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Ocrolus Vulnerability Disclosure
  slug: ocrolus-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Ocrolus Trust Center
  slug: ocrolus-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, GDPR, CSA STAR
skill_count: 4
skills:
- name: Analyze a bank statement with Ocrolus
  slug: ocrolus-analyze-bank-statement
  url: https://artifacts.apis.io/ocrolus/skills/ocrolus-analyze-bank-statement.md
- name: Configure Ocrolus webhooks for async completion
  slug: ocrolus-configure-webhooks
  url: https://artifacts.apis.io/ocrolus/skills/ocrolus-configure-webhooks.md
- name: Detect document fraud signals with Ocrolus
  slug: ocrolus-detect-fraud
  url: https://artifacts.apis.io/ocrolus/skills/ocrolus-detect-fraud.md
- name: Calculate income for mortgage underwriting with Ocrolus
  slug: ocrolus-mortgage-income
  url: https://artifacts.apis.io/ocrolus/skills/ocrolus-mortgage-income.md
slug: ocrolus
tags:
- Company
- Fintech
- Document Automation
- Lending
- Underwriting
- OCR
- Fraud Prevention
- Income Verification
- Bank Statement Analysis
- Mortgage
- Machine Learning
- Cash Flow Analytics
website: https://ocrolus.com
---
