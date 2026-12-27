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
    delegated_identity: documented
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
    openapi_examples: partial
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
  score: 37.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 39
  human_in_the_loop: 0
  name: GetAccept Agentic Access
  operation_count: 86
  slug: getaccept-agentic-access
  summary_line: 86 operations · 39 acting
api_count: 1
apis:
- baseURL: https://api.getaccept.com/v1
  baseurl_source: declared
  description: You can upload already signed documents to the document archive to make them searchable and use in your contract management process.
  name: GetAccept Archive API
  phrasing_intents:
  - id: UploadToArchive
    intent: Archive an already signed document
    question: How do I archive a signed contract into the contract management system?
  phrasing_ops: 1
  slug: getaccept-archive-api
- baseURL: https://api.getaccept.com/v1
  baseurl_source: declared
  description: You can upload an attachment and reuse it in many documents.
  name: GetAccept Attachments API
  phrasing_intents:
  - id: ListAttachments
    intent: List uploaded document attachments
    question: Which files have I uploaded to attach to documents?
  - id: UploadAttachment
    intent: Upload a file to attach to documents
    question: How do I upload a file so I can attach it to a document?
  phrasing_ops: 2
  slug: getaccept-attachments-api
- baseURL: https://api.getaccept.com/v1
  baseurl_source: declared
  description: Authentication with the GetAccept API can be made using JWT tokens (JSON Web Tokens) or OAuth 2.0 Authorization Framework http://oauth.net/2/ All requests must be made via HTTPS. All configuration URL
  name: GetAccept Authentication API
  phrasing_intents:
  - id: Authenticate
    intent: Get an access token with email and password
    question: How do I get an access token for the API using my email and password?
  - id: RefreshToken
    intent: Refresh an access token before it expires
    question: Can I get a new access token before the current one runs out?
  - id: SwitchEntity
    intent: Switch to a different entity using a refresh token
    question: How do I switch my API token to a different entity?
  - id: RevokeToken
    intent: Revoke an access token early
    question: How do I invalidate an access token before it expires?
  - id: TestAuthentication
    intent: Test my API token and check the current user
    question: Which user and entity does my current token belong to?
  phrasing_ops: 5
  slug: getaccept-authentication-api
- baseURL: https://api.getaccept.com/v1
  baseurl_source: declared
  description: Communication templates allow you to customize email and SMS messages sent to recipients.
  name: GetAccept Communication Templates API
  phrasing_intents:
  - id: GetCommunicationTemplates
    intent: List communication templates
    question: Which communication templates are available for sending emails?
  - id: CreateCommunicationTemplate
    intent: Create a communication template
    question: How do I create a new communication template for sending emails?
  - id: GetCommunicationTemplate
    intent: Get a communication template
    question: How do I look up one communication template?
  - id: UpdateCommunicationTemplate
    intent: Update a communication template
    question: How do I change the email template text of an existing communication template?
  phrasing_ops: 4
  slug: getaccept-communication-templates-api
- baseURL: https://api.getaccept.com/v1
  baseurl_source: declared
  description: Everything related to contacts
  name: GetAccept Contacts API
  phrasing_intents:
  - id: ListContacts
    intent: List contacts
    question: Who are the contacts saved in my account?
  - id: CreateContact
    intent: Create a contact
    question: How do I add a new person to my contacts?
  - id: DeleteContact
    intent: Delete a contact
    question: Can I delete a contact that is still on an active document?
  phrasing_ops: 3
  slug: getaccept-contacts-api
- baseURL: https://api.getaccept.com/v1
  baseurl_source: declared
  description: Custom Data enables you to define and use your own document properties as a complement to the default properties.
  name: GetAccept Custom Data API
  phrasing_intents:
  - id: GetEntityCustomData
    intent: Get the entity's custom data properties
    question: What custom data fields are set up for my company?
  - id: AddEntityCustomDataProperty
    intent: Add a custom data property to the entity
    question: How do I add a custom field to my company's settings?
  - id: DeleteEntityCustomDataProperty
    intent: Delete an entity custom data property
    question: How do I remove a custom data field from my company?
  - id: GetDocumentCustomData
    intent: Get a document's custom data properties
    question: What custom data is attached to a specific document?
  - id: AddDocumentCustomDataProperty
    intent: Add a custom data property to a document
    question: How do I attach a custom field to a document?
  - id: DeleteDocumentCustomDataProperty
    intent: Delete a custom data property from a document
    question: How do I remove a custom field from a document?
  - id: GetDocumentCustomDataProperty
    intent: Get one custom data property on a document
    question: What value does one custom field on a document hold?
  - id: UpdateDocumentCustomDataProperty
    intent: Update a custom data property on a document
    question: How do I change the value of a custom field on a document?
  phrasing_ops: 8
  slug: getaccept-custom-data-api
- baseURL: https://api.getaccept.com/v1
  baseurl_source: declared
  description: Everything related to documents
  name: GetAccept Documents API
  phrasing_intents:
  - id: ListDocuments
    intent: List documents
    question: Which documents have I created in GetAccept?
  - id: CreateDocument
    intent: Create and send a document
    question: How do I create a new proposal document and send it to a client?
  - id: GetDocumentByExternalId
    intent: Get a document by external ID
    question: How do I find a document using the external ID I stored?
  - id: DeleteDocument
    intent: Delete a document
    question: How do I delete a document I no longer need?
  - id: GetDocumentDetails
    intent: Get a document's details
    question: What are the details of a specific document?
  - id: UpdateDocument
    intent: Update a document's properties
    question: How do I change the value or tags on an existing document?
  - id: GetDocumentAttachments
    intent: List a document's attachments
    question: Which attachments are attached to a document?
  - id: UploadFileToDocumentAttachment
    intent: Upload a file to a document attachment
    question: How do I add a file to an existing attachment on a document?
  phrasing_ops: 30
  slug: getaccept-documents-api
- baseURL: https://api.getaccept.com/v1
  baseurl_source: declared
  description: Additional endpoints used in various integrations.
  name: GetAccept Others API
  phrasing_intents:
  - id: ListFolders
    intent: List folders
    question: Which folders exist in my account?
  - id: GetFolderDetails
    intent: Get a folder's subfolders and path
    question: What subfolders are in a given folder?
  - id: ListNotifications
    intent: List my notifications
    question: What notifications have I received?
  - id: CreateRejectedSubscription
    intent: Subscribe to document rejection events
    question: How do I get notified when a recipient rejects a document?
  - id: CreateReviewedSubscription
    intent: Subscribe to document review events
    question: Can I be told when a recipient reviews a document?
  - id: CreateSignedSubscription
    intent: Subscribe to document signing events
    question: How do I get notified when a document is signed by all parties?
  phrasing_ops: 6
  slug: getaccept-others-api
- baseURL: https://api.getaccept.com/v1
  baseurl_source: declared
  description: 'To simplify the process of checking a documents status and make it more efficient in an integrated application, you can enable API Webhooks. Enable webhooks as a user with administrator privileges in '
  name: GetAccept Subscriptions API
  phrasing_intents:
  - id: ListSubscriptions
    intent: List webhook subscriptions
    question: Which webhook subscriptions exist for my entity?
  - id: CreateSubscription
    intent: Subscribe to document events
    question: How do I get a webhook when a document is signed?
  - id: GetSubscriptionErrors
    intent: Get webhook subscription errors
    question: What errors have my active subscriptions hit recently?
  - id: ListSubscriptionEvents
    intent: List available subscription events
    question: Which document events can I subscribe to?
  - id: TestSubscription
    intent: Simulate a webhook event
    question: Can I fire a fake subscription event without sending a real webhook?
  - id: DeleteSubscription
    intent: Delete a webhook subscription
    question: How do I stop a webhook subscription?
  - id: GetSubscriptionDetails
    intent: Get a webhook subscription
    question: What URL and events does a specific subscription target?
  phrasing_ops: 7
  slug: getaccept-subscriptions-api
- baseURL: https://api.getaccept.com/v1
  baseurl_source: declared
  description: GetAccept has extensive support for creating templates in different formats. You can use form fields to receive input data from a recipient or word files to merge custom data into a document.
  name: GetAccept Templates API
  phrasing_intents:
  - id: ListEmailTemplates
    intent: List email templates
    question: What email templates are available on my account?
  - id: CreateEmailTemplate
    intent: Create an email template
    question: How do I create a new email template with HTML code?
  - id: GetEmailTemplateDetails
    intent: Get an email template
    question: What HTML code is in a particular email template?
  - id: UpdateEmailTemplate
    intent: Update an email template
    question: Can I change the HTML code of an existing email template?
  - id: ListTemplates
    intent: List document templates
    question: Which document templates are available in GetAccept?
  - id: GetTemplateCustomImages
    intent: List custom images on a template
    question: What custom images are attached to a template?
  - id: ListFields
    intent: List fields on a template
    question: What fields are defined on a template?
  - id: ListTemplateFieldRoles
    intent: List field roles on a template
    question: Which roles are assigned to each field on a template?
  phrasing_ops: 10
  slug: getaccept-templates-api
- baseURL: https://api.getaccept.com/v1
  baseurl_source: declared
  description: General user methods for creating, listing of users, single user details and statistics and managing existing users.
  name: GetAccept Users API
  phrasing_intents:
  - id: ListTeams
    intent: List teams in the entity
    question: Which teams exist in my GetAccept entity?
  - id: ListUsers
    intent: List active users
    question: Who are the active users in my entity?
  - id: CreateUser
    intent: Create a user contact
    question: How do I add a new contact to my entity?
  - id: DeleteUser
    intent: Delete a user
    question: How do I remove a user from my entity?
  - id: GetUserDetails
    intent: Get a user's details
    question: What are the details of a specific user?
  - id: GetUserStatistics
    intent: Get a user's statistics
    question: What statistics are available for a user?
  phrasing_ops: 6
  slug: getaccept-users-api
- baseURL: https://api.getaccept.com/v1
  baseurl_source: declared
  description: You can upload videos and reuse it in many documents.
  name: GetAccept Videos API
  phrasing_intents:
  - id: UploadVideo
    intent: Upload a video for documents
    question: How do I upload a video file so I can attach it to a document?
  - id: GetVideoJobStatus
    intent: Check a video's processing status
    question: Has my uploaded video finished processing?
  - id: ListVideos
    intent: List videos on the account
    question: Which videos are available on my account?
  - id: GetVideo
    intent: Get a video by ID
    question: How do I fetch one video by its ID?
  phrasing_ops: 4
  slug: getaccept-videos-api
artifact_total: 36
asyncapis:
- description: ''
  name: Getaccept Webhooks
  slug: getaccept-webhooks
collections:
- collection_type: open
  name: GetAccept Archive API
  slug: open-getaccept-archive-api
- collection_type: open
  name: GetAccept Archive Attachments API
  slug: open-getaccept-attachments-api
- collection_type: open
  name: GetAccept Archive Authentication API
  slug: open-getaccept-authentication-api
- collection_type: open
  name: GetAccept Archive Communication Templates API
  slug: open-getaccept-communication-templates-api
- collection_type: open
  name: GetAccept Archive Contacts API
  slug: open-getaccept-contacts-api
- collection_type: open
  name: GetAccept Archive Custom Data API
  slug: open-getaccept-custom-data-api
- collection_type: open
  name: GetAccept Archive Documents API
  slug: open-getaccept-documents-api
- collection_type: open
  name: GetAccept Archive Others API
  slug: open-getaccept-others-api
- collection_type: open
  name: GetAccept Archive Subscriptions API
  slug: open-getaccept-subscriptions-api
- collection_type: open
  name: GetAccept Archive Templates API
  slug: open-getaccept-templates-api
- collection_type: open
  name: GetAccept Archive Users API
  slug: open-getaccept-users-api
- collection_type: open
  name: GetAccept Archive Videos API
  slug: open-getaccept-videos-api
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.getaccept.com/blog/rss.xml
- group: other
  href: https://artifacts.apis.io/getaccept/capabilities/getaccept-capability-edges.yml
  title: GetAccept Business Capability Map
  type: CapabilityMap
  url: capabilities/getaccept-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/getaccept/overlays/getaccept-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/getaccept-openapi-overlay.yaml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.getaccept.com/api
- group: docs
  title: ''
  type: Documentation
  url: https://help.getaccept.com/en/collections/9436688-api
- group: docs
  title: ''
  type: APIReference
  url: https://app.getaccept.com/api/
- group: start
  title: ''
  type: GettingStarted
  url: https://help.getaccept.com/en/articles/2393314-how-to-use-the-getaccept-public-api
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/GetAccept
- group: company
  title: ''
  type: Blog
  url: https://www.getaccept.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.getaccept.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.getaccept.com/signup
- group: start
  title: ''
  type: Login
  url: https://login.getaccept.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.getaccept.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.getaccept.com/privacy-policy
- group: operate
  title: ''
  type: Support
  url: mailto:support@getaccept.com
- group: operate
  title: ''
  type: StatusPage
  url: https://status.getaccept.com
- group: auth
  title: ''
  type: Compliance
  url: https://www.getaccept.com/security
- group: auth
  href: https://artifacts.apis.io/getaccept/authentication/getaccept-authentication.yml
  title: ''
  type: Authentication
  url: authentication/getaccept-authentication.yml
- group: auth
  href: https://artifacts.apis.io/getaccept/scopes/getaccept-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/getaccept-scopes.yml
- group: design
  href: https://artifacts.apis.io/getaccept/conventions/getaccept-conventions.yml
  title: ''
  type: Conventions
  url: conventions/getaccept-conventions.yml
- group: design
  href: https://artifacts.apis.io/getaccept/errors/getaccept-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/getaccept-problem-types.yml
- group: design
  href: https://artifacts.apis.io/getaccept/data-model/getaccept-data-model.yml
  title: ''
  type: DataModel
  url: data-model/getaccept-data-model.yml
- group: design
  href: https://artifacts.apis.io/getaccept/lifecycle/getaccept-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/getaccept-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/getaccept/conformance/getaccept-conformance.yml
  title: ''
  type: Conformance
  url: conformance/getaccept-conformance.yml
- group: design
  href: https://artifacts.apis.io/getaccept/asyncapi/getaccept-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/getaccept-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/getaccept/mcp/getaccept-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/getaccept-mcp.yml
- group: agent
  href: https://artifacts.apis.io/getaccept/agentic-access/getaccept-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/getaccept-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/getaccept/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/getaccept/llms/getaccept-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getaccept-llms.txt
- group: auth
  href: https://artifacts.apis.io/getaccept/security/getaccept-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/getaccept-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/getaccept/security/getaccept-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getaccept-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.getaccept.com/
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.getaccept.com/
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/GetAccept/openapi
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.getaccept.com/whats-new
- group: operate
  href: https://artifacts.apis.io/getaccept/changelog/getaccept-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/getaccept-changelog.yml
- group: commercial
  href: https://artifacts.apis.io/getaccept/plans/getaccept-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/getaccept-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/getaccept/rate-limits/getaccept-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/getaccept-rate-limits.yml
- group: build
  href: https://artifacts.apis.io/getaccept/packages/getaccept-packages.yml
  title: ''
  type: Packages
  url: packages/getaccept-packages.yml
- group: commercial
  href: https://artifacts.apis.io/getaccept/terms/getaccept-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/getaccept-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/getaccept/privacy/getaccept-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/getaccept-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/getaccept/compliance/getaccept-compliance.yml
  title: ''
  type: Attestations
  url: compliance/getaccept-compliance.yml
- group: other
  href: https://artifacts.apis.io/getaccept/eligibility/getaccept-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/getaccept-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/getaccept/ai-preferences/getaccept-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/getaccept-ai-preferences.yml
created: '2026-07-17'
description: GetAccept is a digital sales room and sales enablement platform that helps revenue teams design, send, promote, track, and e-sign sales documents in one place — combining sales collateral, proposals, contract management, document tracking, and legally binding electronic signatures. The GetAccept REST API (v1, base https://api.getaccept.com/v1) exposes 86 operations across documents, e-signature, recipients, contacts, templates, users, videos, custom data, communication templates, and webhook subscriptions, secured with OAuth2 (authorization code) or bearer tokens. GetAccept is backed by Bessemer Venture Partners and Y Combinator.
finops:
- has_sources: true
  method: derived
  name: GetAccept Finops
  primary_unit: user
  service_category: ''
  slug: getaccept-finops
  template: false
image: https://www.getaccept.com/hubfs/logotype.svg
layout: provider
modified: '2026-10-06'
name: GetAccept
nav: Providers
network: true
overview: 'GetAccept publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Archive API, Attachments API, Authentication API, and 9 more. Tagged areas include Company, Cloud, Sales Enablement, E-Signature, and Digital Sales Room.


  The GetAccept catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  GetAccept''s developer surface includes documentation, API reference, getting-started guide, engineering blog, pricing, signup flow, support, and 37 more developer resources.'
plans:
- name: GetAccept Plans Pricing
  plan_count: 3
  slug: getaccept-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 0
  name: GetAccept Rate Limits
  slug: getaccept-rate-limits
rules:
- authorship: generated
  effective_rule_count: 125
  extends:
  - spectral:oas
  name: GetAccept API Rules
  rule_count: 84
  severity_counts:
    error: 69
    hint: 0
    info: 4
    warn: 11
  slug: getaccept-rules
scopes:
- name: GetAccept Scopes
  scope_count: 1
  slug: getaccept-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: strong
  composite: 63.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.12
      facet: regulatory
      mean: 15.1
      score: 35.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.04
  coverage:
    artifact_dirs: 40
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 97.9
    contract_governance: 31.8
    contract_quality: 64.7
    developer_ergonomics: 50.6
    discoverability: 66.1
    operational_transparency: 33.3
  previous_composite: 63.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 12
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: eidas
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/getaccept/getaccept-2026-07-25T215711.png
security:
- kind: authentication
  name: GetAccept Authentication
  slug: getaccept-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: GetAccept Domain Security
  slug: getaccept-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: GetAccept Trust Center
  slug: getaccept-trust-center
  summary_line: SOC 2 Type II, GDPR, CCPA, eIDAS (EU Regulation No 910/2014), ESIGN Act, UETA, Electronic Communications Act 2000
skill_count: 2
skills:
- name: Send a document for e-signature
  slug: getaccept-send-document-for-signature
  url: https://artifacts.apis.io/getaccept/skills/getaccept-send-document-for-signature.md
- name: Subscribe to document events (webhooks)
  slug: getaccept-subscribe-to-document-events
  url: https://artifacts.apis.io/getaccept/skills/getaccept-subscribe-to-document-events.md
slug: getaccept
tags:
- Company
- Cloud
- Sales Enablement
- E-Signature
- Digital Sales Room
- Document Management
- Contract Management
- Proposals
- Software-as-a-Service
website: https://www.getaccept.com/
---
