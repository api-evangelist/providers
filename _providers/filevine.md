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
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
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
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 14
  human_in_the_loop: 0
  name: Filevine Agentic Access
  operation_count: 25
  slug: filevine-agentic-access
  summary_line: 25 operations · 14 acting
api_count: 2
apis:
- baseURL: https://api.filevine.io
  baseurl_source: spec
  description: Exchange a Filevine Personal Access Token (PAT) for a short-lived bearer access token used to call the Filevine API Gateway. Tokens are issued at https://identity.filevine.io/connect/token with grant_
  name: Filevine Identity API
  phrasing_intents:
  - id: getAccessToken
    intent: Exchange a personal access token for a bearer token
    question: How do I trade my personal access token for an OAuth bearer token?
  phrasing_ops: 1
  slug: filevine-identity-api
- baseURL: https://api.filevine.io
  baseurl_source: spec
  description: 'List, create, read, and update Filevine projects (matters/cases). Each project belongs to a project type, carries a primary client contact, has a phase, and a customizable set of sections and fields. '
  name: Filevine Projects API
  phrasing_intents:
  - id: listProjects
    intent: List projects
    question: Which projects do I have access to?
  - id: createProject
    intent: Create a project
    question: How do I create a new project with a client?
  - id: getProject
    intent: Get a project
    question: What are the details of one project?
  - id: updateProject
    intent: Update a project
    question: How do I change a project's phase or name?
  phrasing_ops: 4
  slug: filevine-projects-api
- baseURL: https://api.filevine.io
  baseurl_source: spec
  description: Manage the global Filevine contact list and project-scoped contact attachments. Contacts represent clients, opposing parties, witnesses, experts, and adjusters with structured emails, phones, and orga
  name: Filevine Contacts API
  phrasing_intents:
  - id: listContacts
    intent: Search the organization's contact list
    question: How do I find a person or organization in our Filevine account?
  - id: createContact
    intent: Create a new contact card
    question: How do I add a new person or organization to our contacts?
  - id: getContact
    intent: Get a contact card by ID
    question: How do I look up one contact card by its ID?
  - id: attachProjectContact
    intent: Attach a contact to a project
    question: How do I add a contact to a project as a witness or adjuster?
  phrasing_ops: 4
  slug: filevine-contacts-api
- baseURL: https://api.filevine.io
  baseurl_source: spec
  description: Upload, list, and read documents attached to Filevine projects. Documents support folders, tags, versioning, locking, and optional sharing to the secure client portal.
  name: Filevine Documents API
  phrasing_intents:
  - id: listProjectDocuments
    intent: List a project's documents
    question: Which documents are in a project?
  - id: uploadProjectDocument
    intent: Upload a document into a project
    question: How do I upload a file into a project?
  - id: getDocument
    intent: Get a document's metadata
    question: What are the details of a document in a project?
  phrasing_ops: 3
  slug: filevine-documents-api
- baseURL: https://api.filevine.io
  baseurl_source: spec
  description: Append, edit, and read project notes and activity items. Notes carry a typed kind (note, task, portal message, phone call, text) and support @mentions, pinning, and attached documents.
  name: Filevine Notes API
  phrasing_intents:
  - id: listProjectNotes
    intent: List a project's notes
    question: What notes have been added to a project recently?
  - id: createNote
    intent: Add a note to a project
    question: How do I add a note to a project?
  - id: updateNote
    intent: Edit a note's body or pin status
    question: Can I edit the text of a note?
  phrasing_ops: 3
  slug: filevine-notes-api
- baseURL: https://api.filevine.io
  baseurl_source: spec
  description: Manage the date-driven legal milestones on a project — statutes of limitations, court dates, response deadlines — with assignees and reminder notifications. Deadlines can chain off a parent deadline.
  name: Filevine Deadlines API
  phrasing_intents:
  - id: listProjectDeadlines
    intent: List a project's deadlines
    question: What deadlines are due on a project?
  - id: createDeadline
    intent: Add a deadline to a project
    question: How do I add a deadline to a project?
  phrasing_ops: 2
  slug: filevine-deadlines-api
- baseURL: https://api.filevine.io
  baseurl_source: spec
  description: List, create, and update assignable to-do items on a project with status, priority, due dates, and completion tracking. Tasks are produced by workflow automation and by direct user assignment.
  name: Filevine Tasks API
  phrasing_intents:
  - id: listProjectTasks
    intent: List a project's tasks
    question: Who is assigned to tasks on a project?
  - id: createTask
    intent: Create a task on a project
    question: How do I add a new task to a project and assign it to someone?
  - id: updateTask
    intent: Update a task
    question: Can I change the due date or assignee of an existing task?
  phrasing_ops: 3
  slug: filevine-tasks-api
- baseURL: https://api.filevine.io
  baseurl_source: spec
  description: Manage organization webhook subscriptions and receive event callbacks (project.created, project.updated, document.uploaded, note.created, deadline.created, task.completed, payment.created, payment.upd
  name: Filevine Webhooks API
  phrasing_intents:
  - id: listWebhookSubscriptions
    intent: List webhook subscriptions
    question: Which webhook subscriptions are active for my organization?
  - id: createWebhookSubscription
    intent: Subscribe a URL to events
    question: How do I get webhook notifications sent to my own endpoint?
  - id: deleteWebhookSubscription
    intent: Delete a webhook subscription
    question: How do I stop a webhook from sending notifications?
  phrasing_ops: 3
  slug: filevine-webhooks-api
- description: The AdminMetrics API from Filevine, for adminmetrics.
  name: Filevine Admin Metrics API
  slug: filevine-adminmetrics-api
- description: The ApiTier API from Filevine, for apitier.
  name: Filevine API Tier API
  slug: filevine-apitier-api
- description: The BucketConfiguration API from Filevine, for bucketconfiguration.
  name: Filevine Bucket Configuration API
  slug: filevine-bucketconfiguration-api
- description: The Client API from Filevine, for client.
  name: Filevine Client API
  slug: filevine-client-api
- description: The CorsOrigin API from Filevine, for corsorigin.
  name: Filevine Cors Origin API
  slug: filevine-corsorigin-api
- description: The Metrics API from Filevine, for metrics.
  name: Filevine Metrics API
  slug: filevine-metrics-api
- description: The OAuthProtectedResource API from Filevine, for oauthprotectedresource.
  name: Filevine O Auth Protected Resource API
  slug: filevine-oauthprotectedresource-api
- description: The Quotas API from Filevine, for quotas.
  name: Filevine Quotas API
  slug: filevine-quotas-api
- description: The RecordMetric API from Filevine, for recordmetric.
  name: Filevine Record Metric API
  slug: filevine-recordmetric-api
- description: The Routing API from Filevine, for routing.
  name: Filevine Routing API
  slug: filevine-routing-api
- description: The ScheduledQueries API from Filevine, for scheduledqueries.
  name: Filevine Scheduled Queries API
  slug: filevine-scheduledqueries-api
- description: The Shard API from Filevine, for shard.
  name: Filevine Shard API
  slug: filevine-shard-api
- description: The Tenant API from Filevine, for tenant.
  name: Filevine Tenant API
  slug: filevine-tenant-api
- description: The TenantRateLimit API from Filevine, for tenantratelimit.
  name: Filevine Tenant Rate Limit API
  slug: filevine-tenantratelimit-api
- baseURL: https://api.filevine.io
  baseurl_source: declared
  description: Billable time tracking.
  name: Filevine Time Entries API
  phrasing_intents:
  - id: listTimeEntries
    intent: List time entries across the organization
    question: How do I see all time entries a user logged across the firm?
  - id: createTimeEntry
    intent: Record a time entry against a project
    question: How do I log a time entry against a project?
  phrasing_ops: 2
  slug: filevine-time-entries-api
artifact_total: 149
asyncapis:
- description: Filevine emits webhook events to subscribed callback URLs when activity occurs in the platform. Subscriptions are configured per organization and select from a curated event catalog. Each subscription
  name: Filevine Webhook Events
  slug: filevine-events-asyncapi
collections:
- collection_type: postman
  name: Filevine Contacts API
  slug: postman-filevine-contacts-api
- collection_type: postman
  name: Filevine Contacts Deadlines API
  slug: postman-filevine-deadlines-api
- collection_type: postman
  name: Filevine Contacts Documents API
  slug: postman-filevine-documents-api
- collection_type: postman
  name: Filevine Contacts Identity API
  slug: postman-filevine-identity-api
- collection_type: postman
  name: Filevine Contacts Notes API
  slug: postman-filevine-notes-api
- collection_type: postman
  name: Filevine Contacts Projects API
  slug: postman-filevine-projects-api
- collection_type: postman
  name: Filevine Contacts Tasks API
  slug: postman-filevine-tasks-api
- collection_type: postman
  name: Filevine Contacts TimeEntries API
  slug: postman-filevine-timeentries-api
- collection_type: postman
  name: Filevine Contacts Webhooks API
  slug: postman-filevine-webhooks-api
- collection_type: open
  name: Filevine Contacts API
  slug: open-filevine-contacts-api
- collection_type: open
  name: Filevine Contacts Deadlines API
  slug: open-filevine-deadlines-api
- collection_type: open
  name: Filevine Contacts Documents API
  slug: open-filevine-documents-api
- collection_type: open
  name: Filevine Contacts Identity API
  slug: open-filevine-identity-api
- collection_type: open
  name: Filevine Contacts Notes API
  slug: open-filevine-notes-api
- collection_type: open
  name: Filevine Contacts Projects API
  slug: open-filevine-projects-api
- collection_type: open
  name: Filevine Contacts Tasks API
  slug: open-filevine-tasks-api
- collection_type: open
  name: Filevine Time Entries API
  slug: open-filevine-time-entries-api
- collection_type: open
  name: Filevine Contacts TimeEntries API
  slug: open-filevine-timeentries-api
- collection_type: open
  name: Filevine Contacts Webhooks API
  slug: open-filevine-webhooks-api
common:
- group: operate
  href: https://artifacts.apis.io/filevine/changelog/filevine-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/filevine-changelog.yml
- group: design
  href: https://artifacts.apis.io/filevine/conventions/filevine-conventions.yml
  title: ''
  type: Conventions
  url: conventions/filevine-conventions.yml
- group: operate
  href: https://artifacts.apis.io/filevine/lifecycle/filevine-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/filevine-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/filevine/lifecycle/filevine-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/filevine-lifecycle.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.filevine.io/docs/v2-us/branches/main/7bd09e1e16fa3-get-user-orgs-with-token
- group: design
  href: https://artifacts.apis.io/filevine/rules/filevine-rules.yml
  title: ''
  type: Spectral
  url: rules/filevine-rules.yml
- group: design
  href: https://artifacts.apis.io/filevine/rules/filevine-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/filevine-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/filevine/rules/filevine-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/filevine-asyncapi-spectral-rules.yml
- group: agent
  href: https://artifacts.apis.io/filevine/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/filevine/data-model/filevine-data-model.yml
  title: ''
  type: DataModel
  url: data-model/filevine-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.filevine.com/security/
- group: design
  href: https://artifacts.apis.io/filevine/errors/filevine-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/filevine-problem-types.yml
- group: design
  href: https://artifacts.apis.io/filevine/conformance/filevine-conformance.yml
  title: ''
  type: Conformance
  url: conformance/filevine-conformance.yml
- group: other
  href: https://artifacts.apis.io/filevine/overlays/filevine-contacts-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/filevine-contacts-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/filevine/llms/filevine-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/filevine-llms.txt
- group: agent
  href: https://artifacts.apis.io/filevine/well-known/filevine-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/filevine-well-known.yml
- group: other
  href: https://artifacts.apis.io/filevine/hosts/filevine-hosts.yml
  title: ''
  type: Hosts
  url: hosts/filevine-hosts.yml
- group: build
  href: https://artifacts.apis.io/filevine/integrations/filevine-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/filevine-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/filevine/vendors/filevine-vendors.yml
  title: ''
  type: Vendors
  url: vendors/filevine-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.filevine.com/security/
- group: company
  title: ''
  type: Newsroom
  url: https://www.filevine.com/news/
- group: other
  href: https://artifacts.apis.io/filevine/capabilities/filevine-capability-edges.yml
  title: Filevine Business Capability Map
  type: CapabilityMap
  url: capabilities/filevine-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.filevine.com/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/filevine/overview
- group: agent
  href: https://artifacts.apis.io/filevine/agentic-access/filevine-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/filevine-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/filevine/security/filevine-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/filevine-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/filevine/security/filevine-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/filevine-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/filevine/security/filevine-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/filevine-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/filevine/authentication/filevine-authentication.yml
  title: ''
  type: Authentication
  url: authentication/filevine-authentication.yml
- group: start
  title: Filevine Homepage
  type: Portal
  url: https://www.filevine.com
- group: docs
  title: Filevine Developer Portal
  type: Documentation
  url: https://developer.filevine.io/
- group: docs
  title: Filevine API v2 (US)
  type: Documentation
  url: https://developer.filevine.io/docs/v2-us/branches/main/31e991e1bfac1-filevine-api-v2
- group: docs
  title: Filevine API v2 (Canada)
  type: Documentation
  url: https://developer.filevine.io/docs/v2-ca/branches/main/31e991e1bfac1-filevine-api-v2
- group: docs
  title: Filevine API Help Center
  type: Documentation
  url: https://support.filevine.com/hc/en-us/sections/28543097895835-API
- group: docs
  title: Authenticate Requests to the API Gateway
  type: Documentation
  url: https://support.filevine.com/hc/en-us/articles/27944810461851-Authenticate-Requests-to-the-API-Gateway
- group: docs
  title: API General Q&A
  type: Documentation
  url: https://support.filevine.com/hc/en-us/articles/29259311975707-General-API-Q-A
- group: docs
  title: API Authentication Q&A
  type: Documentation
  url: https://support.filevine.com/hc/en-us/articles/29937964706203-API-Authentication-Q-A
- group: docs
  title: Webhooks Subscriptions
  type: Documentation
  url: https://support.filevine.com/hc/en-us/articles/13644331859611-Webhooks-Subscriptions
- group: docs
  title: Intraday Data Feed
  type: Documentation
  url: https://support.filevine.com/hc/en-us/articles/18053591346331-Intraday-Data-Feed
- group: start
  title: Case Management Platform
  type: Portal
  url: https://www.filevine.com/platform/case-management-software/
- group: docs
  title: Client Portal
  type: Documentation
  url: https://www.filevine.com/platform/case-management-software/client-portal-software/
- group: docs
  title: Docs+ Document Management
  type: Documentation
  url: https://www.filevine.com/features/docsplus/
- group: docs
  title: Integrations
  type: Documentation
  url: https://www.filevine.com/integrations/
- group: commercial
  title: Pricing (custom-quoted)
  type: Pricing
  url: https://www.filevine.com/pricing/
- group: docs
  title: Security & Compliance
  type: Documentation
  url: https://www.filevine.com/security/
- group: auth
  title: Filevine Trust Center
  type: TrustCenter
  url: https://trust.paramify.com/filevine
- group: company
  title: Filevine Blog
  type: Blog
  url: https://www.filevine.com/blog/
- group: other
  title: Filevine Customers / Case Studies
  type: CaseStudies
  url: https://www.filevine.com/customers/
- group: company
  title: Filevine Careers
  type: Jobs
  url: https://www.filevine.com/company/jobs/
- group: operate
  title: Filevine Help Center
  type: Support
  url: https://support.filevine.com/
- group: operate
  title: Filevine Status Page
  type: StatusPage
  url: https://support.filevine.com/hc/en-us/articles/8671232852507-Status-Page
- group: commercial
  title: Subscription Agreement
  type: TermsOfService
  url: https://www.filevine.com/subscription-agreement/
- group: commercial
  title: End User Terms of Service
  type: TermsOfService
  url: https://www.filevine.com/terms-of-service/
- group: commercial
  title: Privacy Policy
  type: PrivacyPolicy
  url: https://www.filevine.com/privacy-policy/
- group: docs
  title: Subprocessors
  type: Documentation
  url: https://www.filevine.com/subprocessors/
- group: build
  title: Filevine GitHub Organization
  type: GitHubOrganization
  url: https://github.com/Filevine
- group: build
  title: Filevine API Examples (C#, JS, Python)
  type: CodeExamples
  url: https://github.com/Filevine/filevine-api-examples
- group: build
  title: Migration Helpers
  type: Tools
  url: https://github.com/Filevine/migration-helpers
- group: docs
  title: FedRAMP 20x Low Pilot Submission
  type: Documentation
  url: https://github.com/Filevine/fedramp20x-low-submission
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/filevine
- group: other
  title: ''
  type: X
  url: https://x.com/filevine
- group: commercial
  href: https://artifacts.apis.io/filevine/plans/filevine-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/filevine-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/filevine/rate-limits/filevine-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/filevine-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/filevine/finops/filevine-finops.yml
  title: ''
  type: FinOps
  url: finops/filevine-finops.yml
- group: design
  href: https://artifacts.apis.io/filevine/vocabulary/filevine-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/filevine-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/filevine/rules/filevine-rules.yml
  title: ''
  type: SpectralRules
  url: rules/filevine-rules.yml
- group: commercial
  href: https://artifacts.apis.io/filevine/terms/filevine-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/filevine-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/filevine/privacy/filevine-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/filevine-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/filevine/compliance/filevine-compliance.yml
  title: ''
  type: Attestations
  url: compliance/filevine-compliance.yml
- group: other
  href: https://artifacts.apis.io/filevine/eligibility/filevine-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/filevine-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/filevine/ai-preferences/filevine-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/filevine-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/filevine/data-license/filevine-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/filevine-data-license.yml
created: '2026-05-25'
description: Filevine is the leading legal case management and operating intelligence platform for plaintiff, personal-injury, mass-tort, family, immigration, criminal-defense, estate-planning, and government legal teams. The platform combines a customizable matter / project system with intake (Lead Docket), documents (Docs+), eSignature (Vinesign), contract management (Outlaw), deadline calendaring, time and billing, a secure client portal, and the LOIS Legal Operating Intelligence System for AI-assisted drafting, deposition prep, and case analysis. Filevine exposes a public REST API v2 with US and Canada gateways, PAT-based OAuth bearer authentication, and webhook subscriptions for event-driven integrations.
examples:
- key_count: 2
  name: Filevine Create Deadline Example
  slug: filevine-create-deadline-example
- key_count: 2
  name: Filevine Create Note Example
  slug: filevine-create-note-example
- key_count: 2
  name: Filevine Create Project Example
  slug: filevine-create-project-example
features:
- Matters / Projects — customizable per-practice-area templates with sections, custom fields, phases, and workflow automation
- Intake (Lead Docket) — lead capture, referrals, source tracking, conversion to matters
- LOIS — Legal Operating Intelligence System with Ask LOIS, LOIS for Word, AI Drafting, Depo CoPilot, Depo Summaries, MedChron, Phase Validation
- Docs+ — document storage, PDF editing, versioning, tags, folders, locking
- Vinesign — eSignature packets
- Outlaw — contract lifecycle management
- Client Portal — 24/7 case access, status updates, secure messaging
- Two-way SMS and captured email
- Timekeeping with context-aware timer, billable rates, expense tracking, invoice generation
- Deadlines and deadline chains with reminders
- Tasks with auto-assignment, priority, and completion tracking
- Periscope — analytics and reporting
- Timely — deadline calculation engine
- DataBridge — data integration platform
- REST API v2 with US (api.filevine.io) and Canada (api.filevineapp.ca) gateways
- PAT-based OAuth 2.0 bearer flow at https://identity.filevine.io/connect/token
- Webhook subscriptions for project, document, note, deadline, task, and payment events with signing keys
- Default rate limit of 320 req/min/endpoint; 250 req/min for billing endpoints; 5 req/min for report endpoints
- SOC 2 Type II (with HIPAA), CJIS 5.9.3/5.9.4, ISO 27001, HIPAA, GDPR, CCPA/CPRA, PCI DSS via Stripe
- FedRAMP Moderate authorization in progress; FIPS 140-3 in progress; ISO 27701/27017/27018 in progress
- AES-256 at rest, TLS 1.2/1.3 in transit, 2FA, RBAC, WAF, DDoS protection, public bug bounty
- Bilingual region support — US and Canada deployments
- Sample SDKs: C#, JavaScript, Python (Filevine/filevine-api-examples)
finops:
- has_sources: true
  method: derived
  name: Filevine Finops
  primary_unit: ''
  service_category: ''
  slug: filevine-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/filevine.png
integrations:
- description: Legal software with data insights and automated workflows for busy law firms.
  name: Lawmatics
- description: Court filing and process serving with smart document extraction synced to Filevine.
  name: InfoTrack
- description: Manage medical and billing record retrieval directly within Filevine.
  name: Record Retrieval Solutions
- description: Data transfer to Lead Docket and Filevine from inside Teams.
  name: Microsoft Teams
- description: Centralized client communication and call logging.
  name: Dialpad
- description: Physical mailing of letters and notices.
  name: DocuPost
- description: Personal injury settlement and lien resolution workflows.
  name: MoveDocs
- description: Copy and print cost tracking.
  name: Copitrak
- description: Postage and shipping integration.
  name: FedEx / Stamps
- description: Outlook Add-In for drag-and-drop email attachments into projects.
  name: Microsoft Outlook
- description: Custom Filevine API requests via Zapier custom request action.
  name: Zapier
json_schemas:
- name: AddOrUpdateClientCommandRequest
  property_count: 3
  slug: filevine-add-or-update-client-command-request
- name: AddOrUpdateClientResponse
  property_count: 3
  slug: filevine-add-or-update-client-response
- name: Filevine Contact
  property_count: 9
  slug: filevine-contact
- name: CreateBucketConfigCommandRequest
  property_count: 4
  slug: filevine-create-bucket-config-command-request
- name: CreateBucketConfigResponse
  property_count: 6
  slug: filevine-create-bucket-config-response
- name: CreateCorsOriginCommandRequest
  property_count: 2
  slug: filevine-create-cors-origin-command-request
- name: CreateDeadlineRequest
  property_count: 4
  slug: filevine-create-deadline-request
- name: CreateNoteRequest
  property_count: 4
  slug: filevine-create-note-request
- name: CreateRoutingRecordCommandRequest
  property_count: 4
  slug: filevine-create-routing-record-command-request
- name: CreateSubscriptionRequest
  property_count: 4
  slug: filevine-create-subscription-request
- name: CreateTaskRequest
  property_count: 5
  slug: filevine-create-task-request
- name: CreateTierConfigCommandRequest
  property_count: 3
  slug: filevine-create-tier-config-command-request
- name: CreateTierConfigResponse
  property_count: 4
  slug: filevine-create-tier-config-response
- name: CreateTimeEntryRequest
  property_count: 7
  slug: filevine-create-time-entry-request
- name: DeadlineList
  property_count: 2
  slug: filevine-deadline-list
- name: Deadline
  property_count: 7
  slug: filevine-deadline
- name: DeleteClientsCommandRequest
  property_count: 1
  slug: filevine-delete-clients-command-request
- name: DeleteClientsResponse
  property_count: 2
  slug: filevine-delete-clients-response
- name: Filevine Document
  property_count: 12
  slug: filevine-document
- name: ExecuteScheduledQueryRequest
  property_count: 3
  slug: filevine-execute-scheduled-query-request
- name: ExecuteScheduledQueryResponse
  property_count: 2
  slug: filevine-execute-scheduled-query-response
- name: GetClientSummaryResponse
  property_count: 3
  slug: filevine-get-client-summary-response
- name: GetPaginatedBucketConfigsResponse
  property_count: 4
  slug: filevine-get-paginated-bucket-configs-response
- name: GetPaginatedClientSummaryResponse
  property_count: 4
  slug: filevine-get-paginated-client-summary-response
- name: GetPaginatedRateLimitBucketEndpointResponse
  property_count: 4
  slug: filevine-get-paginated-rate-limit-bucket-endpoint-response
- name: GetPaginatedTenantSummaryResponse
  property_count: 4
  slug: filevine-get-paginated-tenant-summary-response
- name: ListApiTiersQueryResponse
  property_count: 4
  slug: filevine-list-api-tiers-query-response
- name: ListAssignedQueryResponse
  property_count: 4
  slug: filevine-list-assigned-query-response
- name: MetricsFiltersResponse
  property_count: 8
  slug: filevine-metrics-filters-response
- name: MetricsQueryResponse
  property_count: 2
  slug: filevine-metrics-query-response
- name: NoteList
  property_count: 2
  slug: filevine-note-list
- name: Note
  property_count: 10
  slug: filevine-note
- name: OAuthProtectedResourceMetadata
  property_count: 3
  slug: filevine-oauth-protected-resource-metadata
- name: Filevine Project
  property_count: 9
  slug: filevine-project
- name: QuotaQueryResponse
  property_count: 2
  slug: filevine-quota-query-response
- name: RecordMetricRequest
  property_count: 12
  slug: filevine-record-metric-request
- name: RemoveClientsFromApiTierResponse
  property_count: 2
  slug: filevine-remove-clients-from-api-tier-response
- name: RenameApiTierConfigResponse
  property_count: 3
  slug: filevine-rename-api-tier-config-response
- name: SubscriptionList
  property_count: 1
  slug: filevine-subscription-list
- name: Subscription
  property_count: 7
  slug: filevine-subscription
- name: SyncScheduledQueriesCommandHandler
  property_count: 0
  slug: filevine-sync-scheduled-queries-command-handler
- name: TaskList
  property_count: 2
  slug: filevine-task-list
- name: Task
  property_count: 9
  slug: filevine-task
- name: TimeEntryList
  property_count: 2
  slug: filevine-time-entry-list
- name: TimeEntry
  property_count: 10
  slug: filevine-time-entry
- name: TokenRequest
  property_count: 5
  slug: filevine-token-request
- name: TokenResponse
  property_count: 4
  slug: filevine-token-response
- name: UpdateBucketConfigCommandRequest
  property_count: 4
  slug: filevine-update-bucket-config-command-request
- name: UpdateBucketConfigResponse
  property_count: 4
  slug: filevine-update-bucket-config-response
- name: UpdateNoteRequest
  property_count: 2
  slug: filevine-update-note-request
- name: UpdateRoutingRecordCommandRequest
  property_count: 3
  slug: filevine-update-routing-record-command-request
- name: UpdateTaskRequest
  property_count: 4
  slug: filevine-update-task-request
json_structures:
- name: Filevine Project Structure
  property_count: 10
  slug: filevine-project-structure
jsonld:
- class_count: 0
  name: Filevine Context
  property_count: 7
  slug: filevine-context
layout: provider
modified: '2026-05-25'
name: Filevine
nav: Providers
network: true
overview: 'Filevine publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 23 APIs, including Identity API, Projects API, Contacts API, and 20 more. Tagged areas include Legal, Case Management, Matter, Intake, and Documents.


  The Filevine catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 3 Spectral governance rulesets.


  Filevine''s developer surface includes changelog, getting-started guide, authentication, developer portal, documentation, pricing, engineering blog, and 65 more developer resources.'
plans:
- name: Filevine Plans Pricing
  plan_count: 2
  slug: filevine-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 3
  name: Filevine Rate Limits
  slug: filevine-rate-limits
rules:
- authorship: generated
  effective_rule_count: 33
  extends:
  - spectral:asyncapi
  name: Filevine — asyncapi rules
  rule_count: 6
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 5
  slug: filevine-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Filevine — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: filevine-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 48
  extends:
  - spectral:oas
  name: Filevine API Rules
  rule_count: 7
  severity_counts:
    error: 3
    hint: 0
    info: 0
    warn: 4
  slug: filevine-rules
score:
  band: strong
  composite: 63.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.1
  coverage:
    artifact_dirs: 48
    catalog_earned: 66.0
    catalog_earned_first_party: 8.0
    catalog_gap: 49.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 31.8
    contract_quality: 69.9
    developer_ergonomics: 51.7
    discoverability: 66.1
    operational_transparency: 57.1
  previous_composite: 63.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 39.1
      derived: 0
      marker_coverage: 60.9
      total: 23
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/filevine/filevine-2026-06-20T181208.png
security:
- kind: authentication
  name: Filevine Authentication
  slug: filevine-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Filevine Domain Security
  slug: filevine-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Filevine Vulnerability Disclosure
  slug: filevine-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Filevine Trust Center
  slug: filevine-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, ISO 27018, PCI DSS, HIPAA, FedRAMP, GDPR, FIPS 140
skill_count: 4
skills:
- name: filevine-create-update-list-projects
  slug: filevine-create-update-list-projects
  url: https://artifacts.apis.io/filevine/skills/filevine-create-update-list-projects.md
- name: filevine-documents-upload-and-list
  slug: filevine-documents-upload-and-list
  url: https://artifacts.apis.io/filevine/skills/filevine-documents-upload-and-list.md
- name: filevine-manage-webhook-subscriptions
  slug: filevine-manage-webhook-subscriptions
  url: https://artifacts.apis.io/filevine/skills/filevine-manage-webhook-subscriptions.md
- name: filevine-task-management
  slug: filevine-task-management
  url: https://artifacts.apis.io/filevine/skills/filevine-task-management.md
slug: filevine
tags:
- Legal
- Case Management
- Matter
- Intake
- Documents
- LOIS
- Webhook
- Legal AI
- Personal Injury
- Mass Torts
website: https://www.filevine.com/
---
