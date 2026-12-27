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
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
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
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 34.3
  scored_at: '2026-12-26'
api_count: 5
apis:
- baseURL: https://nexus.accredify.io
  baseurl_source: declared
  description: Batch Items
  name: Accredify Batch Items API
  phrasing_intents:
  - id: getBatchItems
    intent: List batch items
    question: Which batch items have I issued?
  - id: getBatchItemById
    intent: Get a batch item
    question: What documents are attached to a batch item?
  - id: revokeBatchItem
    intent: Revoke a batch item
    question: How do I revoke a batch item I issued?
  phrasing_ops: 3
  slug: accredify0604-batch-items-api
- baseURL: https://nexus.accredify.io
  baseurl_source: declared
  description: Batches
  name: Accredify Batches API
  phrasing_intents:
  - id: getBatches
    intent: List batches
    question: Which batches have I created?
  - id: createBatch
    intent: Create and issue a batch
    question: How do I create a batch of credentials for a course?
  - id: getBatchById
    intent: Get a batch and its items
    question: What items and documents are in a batch?
  - id: deleteBatch
    intent: Delete a batch
    question: Can I delete a batch that is still being issued?
  - id: issueBatch
    intent: Issue a batch
    question: How do I issue a batch so it gets distributed?
  phrasing_ops: 5
  slug: accredify0604-batches-api
- baseURL: https://nexus.accredify.io
  baseurl_source: declared
  description: Courses
  name: Accredify Courses API
  phrasing_intents:
  - id: getCourses
    intent: List courses in the dashboard
    question: Which courses have I created in the dashboard?
  - id: createCourse
    intent: Create a course with an issuance method
    question: How do I create a course that issues badges or certificates?
  - id: getCourseById
    intent: Get a course by ID
    question: What are the details of a course I already created?
  - id: updateCourse
    intent: Update a course's details
    question: How do I rename an existing course or change its description?
  - id: get-courses
    intent: List courses in the API v1
    question: Which courses are in my organization's course catalog?
  - id: create-course
    intent: Create a course with SSEC and EQA codes
    question: How do I create a course that has an SSEC and EQA code?
  - id: get-course-by-id
    intent: Retrieve a course with its versions and workflows
    question: What versions does a particular course have, and which one is the latest?
  - id: update-course
    intent: Replace a course's workflow associations
    question: How do I fully replace the workflows a course is attached to?
  phrasing_ops: 12
  slug: accredify0604-courses-api
- baseURL: https://nexus.accredify.io
  baseurl_source: declared
  description: The Design Templates API from Accredify — 4 operation(s) for design templates.
  name: Accredify Design Templates API
  phrasing_intents:
  - id: get-design-templates
    intent: List design templates
    question: What design templates are available for my workflow modules?
  - id: generate-design-template-signed-edit-link
    intent: Generate an edit link for a design template
    question: How do I give someone a temporary link to edit a design template?
  - id: get-design-template-by-id
    intent: Get a design template
    question: What configuration does a specific design template have?
  - id: generate-design-template-preview
    intent: Generate a PDF preview of a design template
    question: Can I preview a design template as a PDF before using it?
  phrasing_ops: 4
  slug: accredify0604-design-templates-api
- baseURL: https://nexus.accredify.io
  baseurl_source: declared
  description: The Document Templates API from Accredify — 2 operation(s) for document templates.
  name: Accredify Document Templates API
  phrasing_intents:
  - id: get-document-templates
    intent: List document templates
    question: Which document templates are available for my workflow?
  - id: get-document-template-by-id
    intent: Get a document template
    question: How do I see the configuration of one document template?
  phrasing_ops: 2
  slug: accredify0604-document-templates-api
- baseURL: https://nexus.accredify.io
  baseurl_source: declared
  description: Documents
  name: Accredify Documents API
  phrasing_intents:
  - id: getDocuments
    intent: List documents for my issuer or institution
    question: Which documents have I issued through my issuer or institution?
  - id: get-documents
    intent: List documents from a workflow run
    question: Which documents were created in a particular workflow run?
  - id: get-documents-by_recipient
    intent: Find documents sent to a recipient
    question: Which documents were sent to a particular email address?
  - id: get-document-by-id
    intent: Get a document's details and download links
    question: What is the status and download link for one document?
  - id: revoke-document
    intent: Revoke a document
    question: Can I void a document I issued by mistake?
  phrasing_ops: 5
  slug: accredify0604-documents-api
- baseURL: https://nexus.accredify.io
  baseurl_source: declared
  description: Email Templates
  name: Accredify Email Templates API
  phrasing_intents:
  - id: 4a862272f8543a47968f625f87dbc219
    intent: List email templates
    question: Which email templates are available for my issuer?
  - id: 414a1ddc1aa9899758e173741648b698
    intent: Get an email template
    question: How do I view one email template's details?
  phrasing_ops: 2
  slug: accredify0604-email-templates-api
- baseURL: https://nexus.accredify.io
  baseurl_source: declared
  description: External App Integrations
  name: Accredify External App Integrations API
  phrasing_intents:
  - id: getCertificates
    intent: Get a user's certificates
    question: How do I get the certificates issued to a user by their identification number?
  phrasing_ops: 1
  slug: accredify0604-external-app-integrations-api
- baseURL: https://nexus.accredify.io
  baseurl_source: declared
  description: Institutions
  name: Accredify Institutions API
  phrasing_intents:
  - id: accessMatrix
    intent: Get the user access matrix for an institution
    question: Which users have access to which features in my institution?
  phrasing_ops: 1
  slug: accredify0604-institutions-api
- baseURL: https://nexus.accredify.io
  baseurl_source: declared
  description: Issue
  name: Accredify Issue API
  phrasing_intents:
  - id: uploadBatch
    intent: Upload a batch of unsigned JSON files
    question: How do I upload a batch of unsigned JSON files to the dashboard?
  - id: uploadBatchExcel
    intent: Upload a batch from an Excel file
    question: Can I upload a batch of certificates as an Excel file?
  - id: uploadIssueBatch
    intent: Upload and issue a batch to the blockchain
    question: Can I upload a batch and have the certificates issued on the blockchain right away?
  - id: sendEmails
    intent: Trigger email sending for certificates
    question: How do I trigger emails to be sent for issued certificates?
  phrasing_ops: 4
  slug: accredify0604-issue-api
- baseURL: https://nexus.accredify.io
  baseurl_source: declared
  description: The Keys API from Accredify — 1 operation(s) for keys.
  name: Accredify Keys API
  phrasing_intents:
  - id: extract-keys
    intent: Extract keys from a Verifiable Credential
    question: Which key fields can be extracted from a Verifiable Credential before I verify it?
  phrasing_ops: 1
  slug: accredify0604-keys-api
- baseURL: https://nexus.accredify.io
  baseurl_source: declared
  description: OAuth 2.0
  name: Accredify OAuth 2.0 API
  phrasing_intents:
  - id: authorizationCodeGrant
    intent: Exchange an authorization code for an access token
    question: How do I get an access token after the user approves my app?
  - id: redirect
    intent: Start the OAuth authorization flow
    question: How do I send a user to the authorization page?
  - id: refresh
    intent: Refresh an expired access token
    question: How do I get a new access token when the old one expires?
  - id: 6566d88c4b075dc49ecd14f458068a33
    intent: Log in a user with an access token
    question: How do I log a user in using their access token?
  phrasing_ops: 4
  slug: accredify0604-oauth-2-0-api
- baseURL: https://nexus.accredify.io
  baseurl_source: declared
  description: OpenBadges
  name: Accredify Open Badges API
  phrasing_intents:
  - id: issueOpenBadges
    intent: Issue open badges to a batch of learners
    question: How do I issue open badges to a whole course batch at once?
  - id: createOpenBadgesCourse
    intent: Create an open badges course
    question: How do I set up a new open badges course with its own badge settings?
  - id: revokeOpenBadge
    intent: Revoke an issued open badge
    question: How do I revoke a learner's open badge?
  - id: updateOpenBadge
    intent: Update an issued open badge
    question: Can I change the recipient or evidence on a badge I already issued?
  phrasing_ops: 4
  slug: accredify0604-openbadges-api
- baseURL: https://nexus.accredify.io
  baseurl_source: declared
  description: The Organization Groups API from Accredify — 2 operation(s) for organization groups.
  name: Accredify Organization Groups API
  phrasing_intents:
  - id: getApiV1OrganizationGroups
    intent: List organization groups
    question: Which groups exist in my organization?
  - id: postApiV1OrganizationGroupsByGroupUuidDuplicate
    intent: Duplicate an organization group
    question: How do I copy an organization group into a new one?
  phrasing_ops: 2
  slug: accredify0604-organization-groups-api
- baseURL: https://nexus.accredify.io
  baseurl_source: declared
  description: The Organization Roles API from Accredify — 1 operation(s) for organization roles.
  name: Accredify Organization Roles API
  phrasing_intents:
  - id: getApiV1OrganizationRoles
    intent: List organization roles
    question: Which roles can be mapped to users in my organization?
  phrasing_ops: 1
  slug: accredify0604-organization-roles-api
- baseURL: https://nexus.accredify.io
  baseurl_source: declared
  description: The Organization Users API from Accredify — 2 operation(s) for organization users.
  name: Accredify Organization Users API
  phrasing_intents:
  - id: getApiV1OrganizationUsers
    intent: List users in my organization
    question: Which users are in my organization?
  - id: postApiV1OrganizationUsers
    intent: Add a user to my organization
    question: How do I invite a new person into my organization?
  - id: getApiV1OrganizationUsersByUserUuid
    intent: Get one organization user
    question: What roles and groups does a specific user have?
  - id: patchApiV1OrganizationUsersByUserUuid
    intent: Update an organization user
    question: How do I change a user's name or roles?
  phrasing_ops: 4
  slug: accredify0604-organization-users-api
- baseURL: https://nexus.accredify.io
  baseurl_source: declared
  description: Revoke
  name: Accredify Revoke API
  phrasing_intents:
  - id: revokeCerts
    intent: Revoke certificates by hash
    question: How do I revoke certificates that were issued by their hash?
  phrasing_ops: 1
  slug: accredify0604-revoke-api
- baseURL: https://nexus.accredify.io
  baseurl_source: declared
  description: Templates
  name: Accredify Templates API
  phrasing_intents:
  - id: 0e5969fa18fdcfe544417bd17c33612d
    intent: List issuer templates
    question: Which templates are available to my issuer?
  - id: 80c8f9a5b93009c1d4f3e73356ea8d88
    intent: Get a template
    question: What does one template look like, including sample JSON?
  phrasing_ops: 2
  slug: accredify0604-templates-api
- baseURL: https://nexus.accredify.io
  baseurl_source: declared
  description: The User Tokens API from Accredify — 2 operation(s) for user tokens.
  name: Accredify User Tokens API
  phrasing_intents:
  - id: getApiV1OrganizationUsersByUserUuidUserTokens
    intent: List a user's API tokens
    question: Which API tokens exist for a particular organization user?
  - id: postApiV1OrganizationUsersByUserUuidUserTokens
    intent: Create an API token for a user
    question: How do I generate a new API token for an organization user?
  - id: postApiV1OrganizationUserTokensByTokenUuidRevoke
    intent: Revoke a user token
    question: Can I manually revoke a user's active context token?
  phrasing_ops: 3
  slug: accredify0604-user-tokens-api
- baseURL: https://nexus.accredify.io
  baseurl_source: declared
  description: The Verification API from Accredify — 1 operation(s) for verification.
  name: Accredify Verification API
  phrasing_intents:
  - id: verify-document
    intent: Verify a verifiable credential or document
    question: How do I check whether an OpenCerts or OpenAttestation credential is valid?
  phrasing_ops: 1
  slug: accredify0604-verification-api
- baseURL: https://nexus.accredify.io
  baseurl_source: declared
  description: The Workflow Runs API from Accredify — 3 operation(s) for workflow runs.
  name: Accredify Workflow Runs API
  phrasing_intents:
  - id: get-workflow-run-by-id
    intent: Get a workflow run
    question: What status is a particular workflow run in?
  - id: delete-workflow-run
    intent: Delete a workflow run
    question: Can I delete a workflow run that already issued documents?
  - id: resume-workflow-run
    intent: Resume a paused workflow run
    question: How do I continue a workflow run that paused?
  - id: download-workflow-run-documents
    intent: Download documents from a workflow run
    question: Can I download all documents a workflow run generated as a ZIP?
  phrasing_ops: 4
  slug: accredify0604-workflow-runs-api
- baseURL: https://nexus.accredify.io
  baseurl_source: declared
  description: The Workflows API from Accredify — 5 operation(s) for workflows.
  name: Accredify Workflows API
  phrasing_intents:
  - id: get-workflows
    intent: List workflows
    question: Which workflows have been published?
  - id: get-workflow-by-id
    intent: Get a workflow's details
    question: What configuration does a specific workflow have?
  - id: trigger-workflow-run
    intent: Run a workflow on documents
    question: How do I process a batch of documents through a workflow?
  - id: postApiV1WorkflowsByWorkflowDuplicate
    intent: Duplicate a published workflow
    question: Can I copy a workflow to create a new one?
  - id: get-workflow-runs
    intent: List a workflow's runs
    question: Which runs of a workflow failed?
  phrasing_ops: 5
  slug: accredify0604-workflows-api
- baseURL: https://nexus.accredify.io
  baseurl_source: declared
  description: The OAuth API from Accredify — 1 operation(s) for oauth.
  name: Accredify O Auth API
  phrasing_intents:
  - id: postOauthToken
    intent: Get an OAuth access token
    question: How do I get an access token with client credentials?
  phrasing_ops: 1
  slug: accredify0604-oauth-api
artifact_total: 36
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.accredify.io/feed
- group: other
  href: https://artifacts.apis.io/accredify0604/capabilities/accredify0604-capability-edges.yml
  title: Accredify Business Capability Map
  type: CapabilityMap
  url: capabilities/accredify0604-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/accredify0604/overlays/accredify0604-nexus-auth-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/accredify0604-nexus-auth-overlay.yaml
- group: other
  href: https://artifacts.apis.io/accredify0604/overlays/accredify0604-nexus-workflow-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/accredify0604-nexus-workflow-overlay.yaml
- group: other
  href: https://artifacts.apis.io/accredify0604/overlays/accredify0604-nexus-verification-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/accredify0604-nexus-verification-overlay.yaml
- group: other
  href: https://artifacts.apis.io/accredify0604/overlays/accredify0604-dashboard-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/accredify0604-dashboard-v1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/accredify0604/overlays/accredify0604-dashboard-v2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/accredify0604-dashboard-v2-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.accredify.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.nexus.accredify.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.dashboard.accredify.io/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Accredifysg
- group: company
  title: ''
  type: Blog
  url: https://www.accredify.io/blog
- group: operate
  title: ''
  type: Support
  url: https://www.accredify.io/contact-us
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.accredify.io/faq
- group: start
  title: ''
  type: SignUp
  url: https://www.accredify.io/schedule-demo
- group: start
  title: ''
  type: Login
  url: https://dashboard.accredify.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.accredify.io/service-terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.accredify.io/data-protection-notice
- group: operate
  title: ''
  type: StatusPage
  url: https://status.accredify.io/
- group: auth
  title: ''
  type: Security
  url: https://www.accredify.io/security
- group: auth
  title: ''
  type: Compliance
  url: https://www.accredify.io/security
- group: auth
  href: https://artifacts.apis.io/accredify0604/security/accredify0604-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/accredify0604-trust-center.yml
- group: agent
  href: https://artifacts.apis.io/accredify0604/llms/accredify0604-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/accredify0604-llms.txt
- group: agent
  href: https://artifacts.apis.io/accredify0604/well-known/accredify0604-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/accredify0604-well-known.yml
- group: build
  href: https://artifacts.apis.io/accredify0604/packages/accredify0604-packages.yml
  title: ''
  type: Packages
  url: packages/accredify0604-packages.yml
- group: design
  href: https://artifacts.apis.io/accredify0604/conformance/accredify0604-conformance.yml
  title: ''
  type: Conformance
  url: conformance/accredify0604-conformance.yml
- group: design
  href: https://artifacts.apis.io/accredify0604/errors/accredify0604-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/accredify0604-problem-types.yml
- group: design
  href: https://artifacts.apis.io/accredify0604/lifecycle/accredify0604-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/accredify0604-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/accredify0604/scopes/accredify0604-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/accredify0604-scopes.yml
- group: auth
  href: https://artifacts.apis.io/accredify0604/authentication/accredify0604-authentication.yml
  title: ''
  type: Authentication
  url: authentication/accredify0604-authentication.yml
- group: auth
  href: https://artifacts.apis.io/accredify0604/security/accredify0604-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/accredify0604-domain-security.yml
- group: design
  href: https://artifacts.apis.io/accredify0604/conventions/accredify0604-conventions.yml
  title: ''
  type: Conventions
  url: conventions/accredify0604-conventions.yml
- group: start
  href: https://artifacts.apis.io/accredify0604/sandbox/accredify0604-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/accredify0604-sandbox.yml
- group: design
  href: https://artifacts.apis.io/accredify0604/data-model/accredify0604-data-model.yml
  title: ''
  type: DataModel
  url: data-model/accredify0604-data-model.yml
- group: commercial
  href: https://artifacts.apis.io/accredify0604/plans/accredify0604-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/accredify0604-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/accredify0604/rate-limits/accredify0604-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/accredify0604-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/accredify0604/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/accredify0604/terms/accredify0604-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/accredify0604-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/accredify0604/privacy/accredify0604-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/accredify0604-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/accredify0604/compliance/accredify0604-compliance.yml
  title: ''
  type: Attestations
  url: compliance/accredify0604-compliance.yml
- group: other
  href: https://artifacts.apis.io/accredify0604/eligibility/accredify0604-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/accredify0604-eligibility.yml
created: '2026-09-06'
description: Accredify is a Singapore-headquartered verifiable-credentials and "TrustTech" platform that lets organisations create, issue, verify and manage tamper-proof digital documents. Its Nexus platform exposes an OAuth 2.0 client-credentials REST API covering organisation users, groups, roles and user tokens (Auth module), workflow definitions, workflow runs, documents, design/document templates and courses (Workflow module), and document verification plus verifiable-data key extraction (Verification module). A separate Accredify Dashboard API (v1 and v2) covers OAuth 2.0 grants, OpenBadges issuance and revocation, batch upload/issue, certificate revocation, courses, templates and email templates. Accredify also operates a live OpenID for Verifiable Credential Issuance (OID4VCI) credential issuer at nexus.accredify.io, publishing mso_mdoc credential configurations for ISO/IEC 18013-5 mobile driving licence and ISO/IEC 23220 photo ID. The company issues in W3C VC, EBSI, mDL, SMART Health
  Card, OpenCerts, OpenAttestation and OpenBadges standards, serves education, healthcare, associations, licensing and public-sector customers across nine markets, and built Singapore's HealthCerts COVID-19 verification system.
finops:
- has_sources: true
  method: derived
  name: Accredify Finops
  primary_unit: ''
  service_category: ''
  slug: accredify0604-finops
  template: true
image: https://www.accredify.io/wp-content/uploads/2022/10/Accredify-Logo.png
layout: provider
modified: '2026-10-06'
name: Accredify
nav: Providers
network: true
overview: 'Accredify publishes 5 API contracts, indexed on the [APIs.io](https://apis.io/) network as 23 APIs, including Batch Items API, Batches API, Courses API, and 20 more. Tagged areas include Company, Verifiable Credentials, Digital Credentials, Identity, and Document Verification.


  The Accredify catalog on APIs.io includes 1 Spectral governance ruleset.


  Accredify''s developer surface includes documentation, API reference, engineering blog, support, signup flow, authentication, sandbox, and 34 more developer resources.'
plans:
- name: Accredify Plans Pricing
  plan_count: 0
  slug: accredify0604-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 0
  name: Accredify Rate Limits
  slug: accredify0604-rate-limits
rules:
- authorship: generated
  effective_rule_count: 113
  extends:
  - spectral:oas
  name: Accredify API Rules
  rule_count: 72
  severity_counts:
    error: 45
    hint: 0
    info: 11
    warn: 16
  slug: accredify0604-rules
scopes:
- name: Accredify Scopes
  scope_count: 20
  slug: accredify0604-scopes
  summary_line: 20 scopes · clientCredentials
score:
  band: developing
  composite: 52.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.06
      facet: regulatory
      mean: 12.1
      score: 32.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.66
  coverage:
    artifact_dirs: 37
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 31.8
    contract_quality: 58.1
    developer_ergonomics: 43.6
    discoverability: 78.6
    operational_transparency: 33.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - singapore
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 52.7
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 23
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 32.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/accredify0604/accredify0604-2026-10-11T092534.png
security:
- kind: authentication
  name: Accredify Authentication
  slug: accredify0604-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Accredify Domain Security
  slug: accredify0604-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Accredify Trust Center
  slug: accredify0604-trust-center
  summary_line: ISO/IEC 27001:2022, ISO/IEC 27017:2015, ISO/IEC 27018:2019, CSA STAR CAIQ, ISO 22301, IMDA Data Protection Trustmark
skill_count: 5
skills:
- name: accredify0604-issue-credentials-via-workflow
  slug: accredify0604-issue-credentials-via-workflow
  url: https://artifacts.apis.io/accredify0604/skills/accredify0604-issue-credentials-via-workflow.md
- name: accredify0604-issue-openbadges-batch
  slug: accredify0604-issue-openbadges-batch
  url: https://artifacts.apis.io/accredify0604/skills/accredify0604-issue-openbadges-batch.md
- name: accredify0604-manage-organization-access
  slug: accredify0604-manage-organization-access
  url: https://artifacts.apis.io/accredify0604/skills/accredify0604-manage-organization-access.md
- name: accredify0604-revoke-a-credential
  slug: accredify0604-revoke-a-credential
  url: https://artifacts.apis.io/accredify0604/skills/accredify0604-revoke-a-credential.md
- name: accredify0604-verify-a-document
  slug: accredify0604-verify-a-document
  url: https://artifacts.apis.io/accredify0604/skills/accredify0604-verify-a-document.md
slug: accredify0604
tags:
- Company
- Verifiable Credentials
- Digital Credentials
- Identity
- Document Verification
- Credentialing
- Education
- Healthcare
- Trust
- Open Badges
- OID4VCI
- Singapore
website: https://www.accredify.io/
---
