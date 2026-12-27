---
access_model:
  confidence: medium
  label: Requires approval
  onboarding: approval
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
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 34.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 57
  human_in_the_loop: 0
  name: Dotfile Agentic Access
  operation_count: 100
  slug: dotfile-agentic-access
  summary_line: 100 operations · 57 acting
api_count: 27
apis:
- baseURL: https://api.dotfile.com/v1
  baseurl_source: declared
  description: The Activities API from Dotfile — 1 operation(s) for activities.
  name: Dotfile Activities API
  phrasing_intents:
  - id: activity-get-many
    intent: List activities in a workspace
    question: What activities have been logged in my workspace?
  phrasing_ops: 1
  slug: dotfile-activities-api
- baseURL: https://api.dotfile.com/v1
  baseurl_source: declared
  description: The AML check API from Dotfile — 5 operation(s) for aml check.
  name: Dotfile AML check API
  phrasing_intents:
  - id: aml-create-one
    intent: Create an AML check
    question: How do I start a new AML check for a transaction?
  - id: aml-get-one
    intent: Get an AML check
    question: What are the results of a specific AML check?
  - id: aml-review-hits
    intent: Review hits on an AML check
    question: How do I confirm or ignore the suspicious hits flagged in an AML check?
  - id: aml-review
    intent: Approve or reject an AML check
    question: How do I approve or reject an entire AML check?
  - id: aml-update-monitoring
    intent: Enable or disable monitoring on an AML check
    question: Can I turn monitoring on or off for an AML check?
  phrasing_ops: 5
  slug: dotfile-aml-check-api
- baseURL: https://api.dotfile.com/v1
  baseurl_source: declared
  description: The Cases API from Dotfile — 10 operation(s) for cases.
  name: Dotfile Cases API
  phrasing_intents:
  - id: case-get-many
    intent: List all cases in a workspace
    question: What cases exist in my Dotfile workspace?
  - id: case-create-one
    intent: Create a case
    question: How do I open a new case in Dotfile?
  - id: case-get-one
    intent: Get a case's details
    question: What are the details of a specific case?
  - id: case-update-one
    intent: Update a case
    question: How do I change the status or assignee of an existing case?
  - id: case-delete-one
    intent: Delete a case
    question: How do I delete a case from my workspace?
  - id: case-get-many-notes
    intent: List a case's notes
    question: What notes have been added to a case?
  - id: case-get-document
    intent: Get a case's documents
    question: Which documents are attached to a case?
  - id: case-generate-report
    intent: Request a case report
    question: How do I generate a case report?
  phrasing_ops: 14
  slug: dotfile-cases-api
- baseURL: https://api.dotfile.com/v1
  baseurl_source: declared
  description: The Checks API from Dotfile — 2 operation(s) for checks.
  name: Dotfile Checks API
  phrasing_intents:
  - id: check-get-many
    intent: List checks in my workspace
    question: Which checks have been created in my Dotfile workspace?
  - id: check-delete-one
    intent: Delete a check
    question: How do I delete a check I no longer need?
  phrasing_ops: 2
  slug: dotfile-checks-api
- baseURL: https://api.dotfile.com/v1
  baseurl_source: declared
  description: The Client portal API from Dotfile — 3 operation(s) for client portal.
  name: Dotfile Client portal API
  phrasing_intents:
  - id: client-portal-share-client-portal-link
    intent: Share a client portal link
    question: How do I send a client portal link to a business contact?
  - id: client-portal-complete-client-portal-wait-step
    intent: Mark a client portal wait step as done
    question: How do I mark a client portal wait step as completed?
  - id: client-portal-get-many
    intent: List client portals
    question: Which client portals exist?
  phrasing_ops: 3
  slug: dotfile-client-portal-api
- baseURL: https://api.dotfile.com/v1
  baseurl_source: declared
  description: The Companies API from Dotfile — 4 operation(s) for companies.
  name: Dotfile Companies API
  phrasing_intents:
  - id: company-get-many
    intent: List companies
    question: How do I find every company created in my workspace?
  - id: company-create-one
    intent: Create a company in a case
    question: How do I add a new company to a case?
  - id: company-get-one
    intent: Retrieve a company
    question: What are the details of one company?
  - id: company-update-one
    intent: Update a company
    question: Can I change a company's name or registration number?
  - id: company-delete-one
    intent: Delete a company
    question: How do I delete a company from a case?
  - id: company-get-one-vendor-data
    intent: List a company's vendor data
    question: What vendor data is available for a company?
  - id: company-set-relevant
    intent: Mark a company as relevant
    question: How do I mark a company as relevant to a case?
  phrasing_ops: 7
  slug: dotfile-companies-api
- baseURL: https://api.dotfile.com/v1
  baseurl_source: declared
  description: The Company data API from Dotfile — 6 operation(s) for company data.
  name: Dotfile Company data API
  phrasing_intents:
  - id: company-data-countries
    intent: List countries with vendor support
    question: Which countries are supported for company data?
  - id: company-data-entity-legal-forms
    intent: List entity legal forms
    question: What legal forms can I search for a company in a country?
  - id: company-data-search
    intent: Search companies by name or registration number
    question: How do I find a company by its registration number?
  - id: company-data-fetch
    intent: Fetch company data from a search reference
    question: How do I get full company data after a company search?
  - id: company-data-get-available-documents
    intent: List documents available for a company
    question: Which documents can I order for a company?
  - id: company-data-document-order-create-one
    intent: Order a document for a company
    question: How do I order a company document?
  phrasing_ops: 6
  slug: dotfile-company-data-api
- baseURL: https://api.dotfile.com/v1
  baseurl_source: declared
  description: The Company Monitoring check API from Dotfile — 1 operation(s) for company monitoring check.
  name: Dotfile Company Monitoring check API
  phrasing_intents:
  - id: company-monitoring-get-one
    intent: Get a company monitoring check
    question: What does a company monitoring check track?
  phrasing_ops: 1
  slug: dotfile-company-monitoring-check-api
- baseURL: https://api.dotfile.com/v1
  baseurl_source: declared
  description: The Custom properties API from Dotfile — 2 operation(s) for custom properties.
  name: Dotfile Custom properties API
  phrasing_intents:
  - id: custom-property-get-custom-properties
    intent: List custom properties for an entity type
    question: What custom properties are defined for a given entity type?
  - id: custom-property-get-custom-property
    intent: Get a custom property for an entity type
    question: How do I read the details of one custom property on an entity type?
  phrasing_ops: 2
  slug: dotfile-custom-properties-api
- baseURL: https://api.dotfile.com/v1
  baseurl_source: declared
  description: The Document check API from Dotfile — 6 operation(s) for document check.
  name: Dotfile Document check API
  phrasing_intents:
  - id: document-create-one
    intent: Create a document check
    question: How do I start a document check for a file?
  - id: document-add-file
    intent: Add files to a document check
    question: How do I attach files to an existing document check?
  - id: document-get-one
    intent: Get a document check
    question: What is the status of a document check?
  - id: document-force-review
    intent: Force a manual review of a document check
    question: How do I get a manual review of a document check that is stuck in progress?
  - id: document-review
    intent: Approve or reject a document check
    question: How do I approve a document check through the API?
  - id: document-type-get-many
    intent: List document types
    question: What document types are available for checks?
  phrasing_ops: 6
  slug: dotfile-document-check-api
- baseURL: https://api.dotfile.com/v1
  baseurl_source: declared
  description: The eKYC check API from Dotfile — 3 operation(s) for ekyc check.
  name: Dotfile eKYC check API
  phrasing_intents:
  - id: ekyc-create-one
    intent: Start an eKYC check for an individual
    question: How do I verify someone's identity with eKYC?
  - id: ekyc-get-one
    intent: Get an eKYC check
    question: What is the result of an eKYC check?
  - id: ekyc-review
    intent: Approve or reject an eKYC check
    question: How do I approve an eKYC check?
  phrasing_ops: 3
  slug: dotfile-ekyc-check-api
- baseURL: https://api.dotfile.com/v1
  baseurl_source: declared
  description: The Electronic Signature check API from Dotfile — 3 operation(s) for electronic signature check.
  name: Dotfile Electronic Signature check API
  phrasing_intents:
  - id: electronic-signature-create-one
    intent: Start an electronic signature check
    question: How do I start an electronic signature check for an individual?
  - id: electronic-signature-get-one
    intent: Get an electronic signature check
    question: What are the details of an electronic signature check?
  - id: electronic-signature-review
    intent: Approve or reject an electronic signature check
    question: How do I approve or reject an electronic signature check?
  phrasing_ops: 3
  slug: dotfile-electronic-signature-check-api
- baseURL: https://api.dotfile.com/v1
  baseurl_source: declared
  description: The Files API from Dotfile — 2 operation(s) for files.
  name: Dotfile Files API
  phrasing_intents:
  - id: file-upload-file
    intent: Upload a file for checks
    question: How do I upload a document to use in an identity check?
  - id: file-get-file
    intent: Download a file
    question: How do I download a file I uploaded earlier?
  phrasing_ops: 2
  slug: dotfile-files-api
- baseURL: https://api.dotfile.com/v1
  baseurl_source: declared
  description: The Fraud database check API from Dotfile — 3 operation(s) for fraud database check.
  name: Dotfile Fraud database check API
  phrasing_intents:
  - id: fraud-database-create-one
    intent: Check an individual or company against the fraud database
    question: How do I check a person or company against the fraud database for known fraud records?
  - id: fraud-database-get-one
    intent: Get a fraud database check
    question: What did the fraud database check find for a given individual and company?
  - id: fraud-database-review
    intent: Approve or reject a fraud database check
    question: How do I approve or reject a fraud database check?
  phrasing_ops: 3
  slug: dotfile-fraud-database-check-api
- baseURL: https://api.dotfile.com/v1
  baseurl_source: declared
  description: The ID Document check API from Dotfile — 4 operation(s) for id document check.
  name: Dotfile ID Document check API
  phrasing_intents:
  - id: id-document-create-one
    intent: Start an ID document check
    question: How do I start an ID document check for a person?
  - id: id-document-get-one
    intent: Get an ID document check
    question: What is the status of an ID document check?
  - id: id-document-add-file
    intent: Add files to an ID document check
    question: How do I upload the front of an ID to an existing check?
  - id: id-document-review
    intent: Approve or reject an ID document check
    question: How do I approve an ID document check?
  phrasing_ops: 4
  slug: dotfile-id-document-check-api
- baseURL: https://api.dotfile.com/v1
  baseurl_source: declared
  description: The ID Verification check API from Dotfile — 4 operation(s) for id verification check.
  name: Dotfile ID Verification check API
  phrasing_intents:
  - id: id-verification-create-one
    intent: Start an ID verification check
    question: How do I start an ID verification check for a customer?
  - id: id-verification-get-one
    intent: Get an ID verification check
    question: What is the status of an ID verification check?
  - id: id-verification-review
    intent: Approve or reject an ID verification check
    question: How do I approve an ID verification check?
  - id: id-verification-refresh-url
    intent: Get a new verification URL for a check
    question: How do I get a fresh verification URL for an ID verification check?
  phrasing_ops: 4
  slug: dotfile-id-verification-check-api
- baseURL: https://api.dotfile.com/v1
  baseurl_source: declared
  description: The Individuals API from Dotfile — 3 operation(s) for individuals.
  name: Dotfile Individuals API
  phrasing_intents:
  - id: individual-get-many
    intent: List individuals
    question: Which individuals have a specific email address, like one of my co-workers?
  - id: individual-create-one
    intent: Add a person to a case
    question: How do I add a person to a case?
  - id: individual-get-one
    intent: Get one individual
    question: What are the details of a specific individual?
  - id: individual-update-one
    intent: Update an individual
    question: How do I change a person's address or phone number?
  - id: individual-delete-one
    intent: Delete an individual
    question: How do I remove a person from a case?
  - id: individual-set-relevant
    intent: Mark an individual relevant or irrelevant
    question: How do I mark a person as relevant to a case?
  phrasing_ops: 6
  slug: dotfile-individuals-api
- baseURL: https://api.dotfile.com/v1
  baseurl_source: declared
  description: The Notes API from Dotfile — 2 operation(s) for notes.
  name: Dotfile Notes API
  phrasing_intents:
  - id: note-create-one-note
    intent: Create a note in a case
    question: How do I add a note to a case?
  - id: note-create-one-note-comment
    intent: Comment on a note
    question: Can I add a comment to an existing note?
  phrasing_ops: 2
  slug: dotfile-notes-api
- baseURL: https://api.dotfile.com/v1
  baseurl_source: declared
  description: The Online Reputation check API from Dotfile — 3 operation(s) for online reputation check.
  name: Dotfile Online Reputation check API
  phrasing_intents:
  - id: online-reputation-create-one
    intent: Check a company's online reputation
    question: How do I check a company's online reputation?
  - id: online-reputation-get-one
    intent: Get an online reputation check
    question: What's the result of an online reputation check?
  - id: online-reputation-review
    intent: Approve or reject an online reputation check
    question: Can I approve or reject an online reputation check?
  phrasing_ops: 3
  slug: dotfile-online-reputation-check-api
- baseURL: https://api.dotfile.com/v1
  baseurl_source: declared
  description: The Ping API from Dotfile — 1 operation(s) for ping.
  name: Dotfile Ping API
  phrasing_intents:
  - id: ping-ping
    intent: Test the API with a ping
    question: How do I check that my API key works?
  phrasing_ops: 1
  slug: dotfile-ping-api
- baseURL: https://api.dotfile.com/v1
  baseurl_source: declared
  description: The Routines API from Dotfile — 1 operation(s) for routines.
  name: Dotfile Routines API
  phrasing_intents:
  - id: routine-trigger-routine
    intent: Trigger a routine
    question: How do I kick off a routine in my Dotfile workspace?
  phrasing_ops: 1
  slug: dotfile-routines-api
- baseURL: https://api.dotfile.com/v1
  baseurl_source: declared
  description: The Tables API from Dotfile — 2 operation(s) for tables.
  name: Dotfile Tables API
  phrasing_intents:
  - id: table-get-many
    intent: List tables in the workspace
    question: Which tables are defined in my workspace?
  - id: table-get-one
    intent: Retrieve a table by key or ID
    question: How do I fetch one table's entries by its key?
  phrasing_ops: 2
  slug: dotfile-tables-api
- baseURL: https://api.dotfile.com/v1
  baseurl_source: declared
  description: The Tags API from Dotfile — 3 operation(s) for tags.
  name: Dotfile Tags API
  phrasing_intents:
  - id: case-tag-create-case-tags
    intent: Add tags to a case
    question: How do I tag a case with new labels?
  - id: case-tag-get-case-tags
    intent: List the tags on a case
    question: Which tags are attached to a particular case?
  - id: case-tag-delete-case-tags
    intent: Remove tags from a case
    question: How do I remove tags from a case?
  - id: tag-get-many
    intent: List all tags in the workspace
    question: What tags exist in my workspace?
  - id: tag-create-one
    intent: Create a tag
    question: How do I create a new tag?
  - id: tag-get-one
    intent: Retrieve a tag
    question: What label does a given tag have?
  - id: tag-update-one
    intent: Rename a tag
    question: How do I rename an existing tag?
  - id: tag-delete-one
    intent: Delete a tag
    question: How do I delete a tag?
  phrasing_ops: 8
  slug: dotfile-tags-api
- baseURL: https://api.dotfile.com/v1
  baseurl_source: declared
  description: The Templates API from Dotfile — 3 operation(s) for templates.
  name: Dotfile Templates API
  phrasing_intents:
  - id: template-get-many
    intent: List all templates
    question: Which templates are available in my workspace?
  - id: template-get-one
    intent: Get a template
    question: What does one template contain?
  - id: template-run-template
    intent: Run a template on a case
    question: How do I apply a template to a case?
  phrasing_ops: 3
  slug: dotfile-templates-api
- baseURL: https://api.dotfile.com/v1
  baseurl_source: declared
  description: The Users API from Dotfile — 2 operation(s) for users.
  name: Dotfile Users API
  phrasing_intents:
  - id: user-get-many
    intent: List users in the workspace
    question: Which users are in my Dotfile workspace?
  - id: user-get-one
    intent: Get a user
    question: How do I look up one user's details?
  phrasing_ops: 2
  slug: dotfile-users-api
- baseURL: https://api.dotfile.com/v1
  baseurl_source: declared
  description: The Webhooks API from Dotfile — 3 operation(s) for webhooks.
  name: Dotfile Webhooks API
  phrasing_intents:
  - id: webhook-get-many
    intent: List registered webhook endpoints
    question: Which webhook endpoints have I registered?
  - id: webhook-create-one
    intent: Register a new webhook endpoint
    question: How do I get notified when a case is assigned?
  - id: webhook-get-one
    intent: Retrieve a webhook endpoint
    question: What URL and events does a specific webhook have?
  - id: webhook-update-one
    intent: Update a webhook endpoint
    question: Can I change the URL of an existing webhook?
  - id: webhook-delete-one
    intent: Delete a webhook endpoint
    question: How do I stop a webhook from receiving events?
  - id: webhook-log-get-many
    intent: List delivered webhook events
    question: Did my webhook actually deliver the events I subscribed to?
  phrasing_ops: 6
  slug: dotfile-webhooks-api
artifact_total: 39
asyncapis:
- description: ''
  name: Dotfile Webhooks
  slug: dotfile-webhooks
common:
- group: other
  href: https://artifacts.apis.io/dotfile/capabilities/dotfile-capability-edges.yml
  title: Dotfile Business Capability Map
  type: CapabilityMap
  url: capabilities/dotfile-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.dotfile.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.dotfile.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.dotfile.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.dotfile.com/reference/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.dotfile.com/docs/quick-start
- group: operate
  title: ''
  type: Support
  url: https://docs.dotfile.com/reference/getting-help
- group: company
  title: ''
  type: Blog
  url: https://www.dotfile.com/resources
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/DotfileTech
- group: start
  title: ''
  type: Login
  url: https://app.dotfile.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.dotfile.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.dotfile.com/privacy
- group: agent
  href: https://artifacts.apis.io/dotfile/llms/dotfile-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dotfile-llms.txt
- group: agent
  href: https://artifacts.apis.io/dotfile/well-known/dotfile-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dotfile-well-known.yml
- group: other
  href: https://artifacts.apis.io/dotfile/well-known/dotfile-api-catalog.json
  title: ''
  type: APICatalog
  url: well-known/dotfile-api-catalog.json
- group: auth
  href: https://artifacts.apis.io/dotfile/authentication/dotfile-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dotfile-authentication.yml
- group: design
  href: https://artifacts.apis.io/dotfile/conventions/dotfile-conventions.yml
  title: ''
  type: Conventions
  url: conventions/dotfile-conventions.yml
- group: design
  href: https://artifacts.apis.io/dotfile/errors/dotfile-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/dotfile-problem-types.yml
- group: design
  href: https://artifacts.apis.io/dotfile/data-model/dotfile-data-model.yml
  title: ''
  type: DataModel
  url: data-model/dotfile-data-model.yml
- group: design
  href: https://artifacts.apis.io/dotfile/lifecycle/dotfile-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/dotfile-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.dotfile.com/
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.dotfile.com/reference/api-release-changes
- group: operate
  href: https://artifacts.apis.io/dotfile/changelog/dotfile-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/dotfile-changelog.yml
- group: operate
  href: https://artifacts.apis.io/dotfile/rate-limits/dotfile-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/dotfile-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/dotfile/plans/dotfile-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dotfile-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/dotfile/conformance/dotfile-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dotfile-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.dotfile.com/
- group: auth
  href: https://artifacts.apis.io/dotfile/security/dotfile-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/dotfile-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/dotfile/security/dotfile-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dotfile-domain-security.yml
- group: design
  href: https://artifacts.apis.io/dotfile/asyncapi/dotfile-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/dotfile-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/dotfile/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/dotfile/overlays/dotfile-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/dotfile-api-overlay.yaml
- group: design
  href: https://artifacts.apis.io/dotfile/components/dotfile-components.yml
  title: ''
  type: Components
  url: components/dotfile-components.yml
- group: agent
  href: https://artifacts.apis.io/dotfile/agentic-access/dotfile-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/dotfile-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/dotfile/terms/dotfile-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/dotfile-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/dotfile/privacy/dotfile-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/dotfile-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/dotfile/deprecation/dotfile-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/dotfile-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/dotfile/compliance/dotfile-compliance.yml
  title: ''
  type: Attestations
  url: compliance/dotfile-compliance.yml
- group: docs
  href: https://artifacts.apis.io/dotfile/ai-preferences/dotfile-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/dotfile-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/dotfile/data-license/dotfile-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/dotfile-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/dotfiletech/dotfile-plugin
created: '2026-08-17'
description: 'Dotfile is a French (Paris-based) end-to-end business verification platform that automates KYB, KYC and AML compliance for regulated and high-growth companies. A single REST API and a case-management console act on the same data: a case holds the companies and individuals under verification, the checks run on them, and the decision that closes it. Nine check types are exposed — document, id_document, id_verification, ekyc, aml, company_monitoring, electronic_signature, fraud_database and online_reputation — alongside company-data search and fetch against official registries, document ordering, risk scoring, periodic review, templates, tables, custom properties, white-label client portals, tags, activities and an autonomous "Autonomy" agent routine trigger. The API is 100 operations over 82 paths, keyed with an X-DOTFILE-API-KEY header, and reports check outcomes asynchronously through 46 subscribable webhook events.'
finops:
- has_sources: true
  method: derived
  name: Dotfile Finops
  primary_unit: ''
  service_category: ''
  slug: dotfile-finops
  template: true
image: https://cdn.sanity.io/images/cfd7mhkz/production/be810f412f56503cdfcd6aa0e33debc99b73f00b-14528x7688.png?rect=0,31,14528,7627&w=1200&h=630
layout: provider
modified: '2026-08-17'
name: Dotfile
nav: Providers
network: true
overview: 'Dotfile publishes 27 API contracts, indexed on the [APIs.io](https://apis.io/) network as 26 APIs, including Activities API, AML check API, Cases API, and 23 more. Tagged areas include KYB, KYC, AML, Business Verification, and Identity Verification.


  The Dotfile catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Dotfile''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, authentication, changelog, and 34 more developer resources.'
plans:
- name: Dotfile Plans Pricing
  plan_count: 0
  slug: dotfile-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 2
  name: Dotfile Rate Limits
  slug: dotfile-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Dotfile API Rules
  rule_count: 60
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 10
  slug: dotfile-rules
score:
  band: strong
  composite: 57.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.49
  coverage:
    artifact_dirs: 41
    catalog_earned: 52.5
    catalog_earned_first_party: 8.0
    catalog_gap: 62.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 66.3
    developer_ergonomics: 57.6
    discoverability: 78.6
    operational_transparency: 69.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 57.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 26
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/dotfile/dotfile-2026-09-02T145309.png
security:
- kind: authentication
  name: Dotfile Authentication
  slug: dotfile-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Dotfile Domain Security
  slug: dotfile-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Dotfile Trust Center
  slug: dotfile-trust-center
  summary_line: SOC 2, GDPR
skill_count: 4
skills:
- name: Consume Dotfile webhooks and drive check review
  slug: dotfile-handle-check-review-webhooks
  url: https://artifacts.apis.io/dotfile/skills/dotfile-handle-check-review-webhooks.md
- name: Search registries and order company documents on Dotfile
  slug: dotfile-order-company-data-and-documents
  url: https://artifacts.apis.io/dotfile/skills/dotfile-order-company-data-and-documents.md
- name: Run a KYB verification on Dotfile
  slug: dotfile-run-kyb-verification
  url: https://artifacts.apis.io/dotfile/skills/dotfile-run-kyb-verification.md
- name: Run a KYC verification on Dotfile
  slug: dotfile-run-kyc-verification
  url: https://artifacts.apis.io/dotfile/skills/dotfile-run-kyc-verification.md
slug: dotfile
tags:
- KYB
- KYC
- AML
- Business Verification
- Identity Verification
- Compliance
- RegTech
- Onboarding
- Sanctions Screening
- Document Verification
- Fraud Prevention
- Company Data
- Beneficial Ownership
- Case Management
- E-Signature
- Webhook
website: https://www.dotfile.com/
---
