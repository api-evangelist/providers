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
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 44.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 40
  human_in_the_loop: 0
  name: Namirial Agentic Access
  operation_count: 81
  slug: namirial-agentic-access
  summary_line: 81 operations · 40 acting
api_count: 3
apis:
- baseURL: https://saas.esignanywhere.net/api
  baseurl_source: declared
  description: Access to authentication endpoints
  name: Namirial Auth API
  phrasing_intents:
  - id: getAuthAuthorize
    intent: Start the authorization code flow
    question: How do I begin the OAuth2 authorization code flow for eSAW?
  - id: postAuthToken
    intent: Exchange an authorization code for tokens
    question: How do I get access and refresh tokens from an authorization code?
  - id: postAuthInstancesFind
    intent: Find authentication instances for a client
    question: Which authentication instances exist for my client?
  - id: getAuthUserinfo
    intent: Get the authenticated user's information
    question: What user information is available after I authenticate?
  phrasing_ops: 4
  slug: namirial-auth-api
- baseURL: https://saas.esignanywhere.net/api
  baseurl_source: declared
  description: The Authorization API from Namirial — 2 operation(s) for authorization.
  name: Namirial Authorization API
  phrasing_intents:
  - id: Authorization_WhoAmI
    intent: Get the authenticated user's details
    question: Which Namirial user am I authenticated as?
  - id: Authorization_Validate
    intent: Check my API authorization
    question: Is my current token authorized to use the API?
  phrasing_ops: 2
  slug: namirial-authorization-api
- baseURL: https://saas.esignanywhere.net/api
  baseurl_source: declared
  description: The AutomaticProfile API from Namirial — 1 operation(s) for automaticprofile.
  name: Namirial Automatic Profile API
  phrasing_intents:
  - id: AutomaticProfile_GetAll
    intent: List automatic signing profiles
    question: Which automatic signing profiles are available for my organization?
  phrasing_ops: 1
  slug: namirial-automaticprofile-api
- baseURL: https://saas.esignanywhere.net/api
  baseurl_source: declared
  description: Manage clients
  name: Namirial Clients API
  phrasing_intents:
  - id: getClients
    intent: List clients
    question: Which clients are registered in Namirial Connectors?
  - id: postClients
    intent: Create a client
    question: How do I add a new client to Connectors?
  - id: getClientsByClientId
    intent: Get a client's details
    question: What details are stored for a specific client?
  - id: putClientsByClientId
    intent: Change a client's password
    question: How do I reset the password of a client?
  - id: deleteClientsByClientId
    intent: Delete a client
    question: How do I remove a client from Connectors?
  phrasing_ops: 5
  slug: namirial-clients-api
- baseURL: https://saas.esignanywhere.net/api
  baseurl_source: declared
  description: Manage association between clients and instances
  name: Namirial Clients Instances API
  phrasing_intents:
  - id: postClientsInstances
    intent: Assign an instance to a client
    question: How do I attach an instance to a client?
  - id: deleteClientsInstancesByClientIdByInstanceId
    intent: Remove an instance from a client
    question: How do I take an instance away from a client?
  phrasing_ops: 2
  slug: namirial-clientsinstances-api
- baseURL: https://saas.esignanywhere.net/api
  baseurl_source: declared
  description: Manage documents
  name: Namirial Documents API
  phrasing_intents:
  - id: getDocumentsByDocumentId
    intent: Download a document from eSAW
    question: How do I download a signed document from eSAW by its ID?
  - id: getDocumentsUrls
    intent: Get presigned URLs for document downloads
    question: How do I get presigned URLs to download documents?
  phrasing_ops: 2
  slug: namirial-documents-api
- baseURL: https://saas.esignanywhere.net/api
  baseurl_source: declared
  description: The Draft API from Namirial — 10 operation(s) for draft.
  name: Namirial Draft API
  phrasing_intents:
  - id: Draft_Get
    intent: Get an overview of a draft
    question: What is the status and signer order of a draft?
  - id: Draft_GetFiles
    intent: Get the documents in a draft
    question: Which documents are attached to a draft?
  - id: Draft_GetElements
    intent: Get the form fields in a draft's documents
    question: What form fields are in the documents of a draft?
  - id: Draft_GetConfiguration
    intent: Get a draft's signing configuration
    question: What signing configuration does a draft use?
  - id: Draft_Find
    intent: Find drafts by date or text
    question: Which drafts were created between two dates?
  - id: Draft_SendDraft
    intent: Send a draft to its signers
    question: How do I send a draft so signers can sign it?
  - id: Draft_Create
    intent: Create a new signing draft
    question: How do I create a draft with documents and signing steps?
  - id: Draft_Delete
    intent: Delete a draft
    question: How do I delete a draft I no longer need?
  phrasing_ops: 10
  slug: namirial-draft-api
- baseURL: https://saas.esignanywhere.net/api
  baseurl_source: declared
  description: The DraftActivity API from Namirial — 1 operation(s) for draftactivity.
  name: Namirial Draft Activity API
  phrasing_intents:
  - id: DraftActivity_Replace
    intent: Replace an activity on a draft
    question: How do I swap out an existing activity on a draft for a new one?
  phrasing_ops: 1
  slug: namirial-draftactivity-api
- baseURL: https://saas.esignanywhere.net/api
  baseurl_source: declared
  description: The Envelope API from Namirial — 13 operation(s) for envelope.
  name: Namirial Envelope API
  phrasing_intents:
  - id: Envelope_Get
    intent: Get an envelope overview
    question: What is the status of a specific envelope?
  - id: Envelope_GetFiles
    intent: Get an envelope's documents and files
    question: Where can I download the documents in an envelope?
  - id: Envelope_GetHistory
    intent: Get an envelope's event history
    question: What actions have been recorded on an envelope?
  - id: Envelope_GetElements
    intent: Get the form elements in an envelope
    question: Which form fields are in the documents of an envelope?
  - id: Envelope_GetViewerLinks
    intent: Get links to the SignAnyWhere Viewer
    question: Where can recipients open an envelope in the viewer?
  - id: Envelope_GetConfiguration
    intent: Get an envelope's configuration
    question: What are the settings of an envelope?
  - id: Envelope_Find
    intent: Find envelopes by filter
    question: Which envelopes were sent by a particular sender?
  - id: Envelope_Send
    intent: Create and send an envelope
    question: How do I send a new envelope with documents and signers?
  phrasing_ops: 13
  slug: namirial-envelope-api
- baseURL: https://saas.esignanywhere.net/api
  baseurl_source: declared
  description: The EnvelopeActivity API from Namirial — 2 operation(s) for envelopeactivity.
  name: Namirial Envelope Activity API
  phrasing_intents:
  - id: EnvelopeActivity_Delete
    intent: Delete an unfinished activity
    question: How do I remove an unfinished step from an active envelope?
  - id: EnvelopeActivity_Replace
    intent: Replace an unfinished activity
    question: Can I swap an unfinished envelope activity for a new one?
  phrasing_ops: 2
  slug: namirial-envelopeactivity-api
- baseURL: https://saas.esignanywhere.net/api
  baseurl_source: declared
  description: The EnvelopeBulk API from Namirial — 7 operation(s) for envelopebulk.
  name: Namirial Envelope Bulk API
  phrasing_intents:
  - id: EnvelopeBulk_Get
    intent: Get an envelope bulk and its children
    question: How do I see the status of every envelope in a bulk?
  - id: EnvelopeBulk_Find
    intent: Find envelope bulks by criteria
    question: Which envelope bulks were sent to a particular recipient?
  - id: EnvelopeBulk_Send
    intent: Create and send an envelope bulk
    question: How do I send a batch of envelopes to several recipients?
  - id: EnvelopeBulk_Cancel
    intent: Cancel all envelopes in a bulk
    question: How do I cancel every active envelope in a bulk?
  - id: EnvelopeBulk_Delete
    intent: Delete an envelope bulk and its children
    question: How do I permanently delete a bulk envelope and its envelopes?
  - id: EnvelopeBulk_Remind
    intent: Remind recipients of a bulk
    question: How do I nudge recipients who haven't signed a bulk envelope?
  - id: EnvelopeBulk_RestartExpired
    intent: Restart expired envelopes in a bulk
    question: How do I restart envelopes in a bulk that expired?
  phrasing_ops: 7
  slug: namirial-envelopebulk-api
- baseURL: https://saas.esignanywhere.net/api
  baseurl_source: declared
  description: Manage eSignAnyWhere envelope
  name: Namirial Envelopes API
  phrasing_intents:
  - id: postEnvelopes
    intent: List envelopes
    question: Which envelopes are still waiting for signature?
  - id: getEnvelopesByEnvelopeId
    intent: Get an envelope
    question: What is the status of a specific envelope?
  phrasing_ops: 2
  slug: namirial-envelopes-api
- baseURL: https://saas.esignanywhere.net/api
  baseurl_source: declared
  description: The File API from Namirial — 4 operation(s) for file.
  name: Namirial File API
  phrasing_intents:
  - id: File_DownloadCompleted
    intent: Download a file from a completed envelope
    question: How do I download a file that belongs to an envelope I already completed?
  - id: File_Delete
    intent: Delete an uploaded file
    question: How do I remove an uploaded file I no longer need?
  - id: File_Upload
    intent: Upload a file for temporary use
    question: How do I upload a PDF to use in envelopes later?
  - id: File_Prepare
    intent: Prepare uploaded files for envelopes
    question: How do I extract elements and tags from files I've uploaded?
  phrasing_ops: 4
  slug: namirial-file-api
- baseURL: https://saas.esignanywhere.net/api
  baseurl_source: declared
  description: Manage instances
  name: Namirial Instances API
  phrasing_intents:
  - id: getInstances
    intent: List eSaw instances
    question: Which eSaw instances are configured in my Namirial account?
  - id: postInstances
    intent: Create an eSaw instance
    question: How do I add a new eSaw instance to my account?
  - id: getInstancesByInstanceId
    intent: Get an eSaw instance
    question: What domain URI and version does a specific eSaw instance use?
  - id: putInstancesByInstanceId
    intent: Edit an eSaw instance
    question: How do I change the eSaw domain URI of an existing instance?
  - id: deleteInstancesByInstanceId
    intent: Delete an eSaw instance
    question: How do I remove an eSaw instance from my account?
  phrasing_ops: 5
  slug: namirial-instances-api
- baseURL: https://saas.esignanywhere.net/api
  baseurl_source: declared
  description: The License API from Namirial — 1 operation(s) for license.
  name: Namirial License API
  phrasing_intents:
  - id: License_Get
    intent: Check the current license status
    question: Is my organization's license still valid?
  phrasing_ops: 1
  slug: namirial-license-api
- baseURL: https://saas.esignanywhere.net/api
  baseurl_source: declared
  description: Manage connector organizations
  name: Namirial Organizations API
  phrasing_intents:
  - id: getOrganizations
    intent: Find an organization by email
    question: How do I look up an organization using its email address?
  - id: getAuthOrganizations
    intent: List organizations
    question: Which organizations are available to my account?
  - id: postAuthOrganizations
    intent: Create an organization
    question: How do I create a new organization?
  - id: getAuthOrganizationsByOrganizationId
    intent: Get an organization
    question: What are the details of a specific organization?
  - id: putAuthOrganizationsByOrganizationId
    intent: Edit an organization
    question: How do I rename an organization?
  - id: deleteAuthOrganizationsByOrganizationId
    intent: Delete an organization
    question: How do I delete an organization?
  phrasing_ops: 6
  slug: namirial-organizations-api
- baseURL: https://saas.esignanywhere.net/api
  baseurl_source: declared
  description: Manage association between organizations and instances
  name: Namirial Organizations Instances API
  phrasing_intents:
  - id: postAuthOrganizationsInstances
    intent: Assign an instance to an organization
    question: How do I assign a signing instance to an organization?
  - id: deleteAuthOrganizationsInstancesByOrganizationIdByInstanceId
    intent: Remove an instance from an organization
    question: How do I detach a signing instance from an organization?
  phrasing_ops: 2
  slug: namirial-organizationsinstances-api
- baseURL: https://saas.esignanywhere.net/api
  baseurl_source: declared
  description: Manage process signature
  name: Namirial Processes API
  phrasing_intents:
  - id: postProcessesCreateDraft
    intent: Create a draft signing process
    question: How do I start a new signing process from a template?
  - id: getProcessesByProcessId
    intent: Get a signing process
    question: What are the details of a signing process?
  phrasing_ops: 2
  slug: namirial-processes-api
- baseURL: https://saas.esignanywhere.net/api
  baseurl_source: declared
  description: The SealingCertificate API from Namirial — 1 operation(s) for sealingcertificate.
  name: Namirial Sealing Certificate API
  phrasing_intents:
  - id: SealingCertificate_GetAll
    intent: List sealing certificates
    question: Which sealing certificates are available to my organization?
  phrasing_ops: 1
  slug: namirial-sealingcertificate-api
- baseURL: https://saas.esignanywhere.net/api
  baseurl_source: declared
  description: The System API from Namirial — 1 operation(s) for system.
  name: Namirial System API
  phrasing_intents:
  - id: System_Version
    intent: Get the eSignAnyWhere system version
    question: Which version of eSignAnyWhere is the system running?
  phrasing_ops: 1
  slug: namirial-system-api
- baseURL: https://saas.esignanywhere.net/api
  baseurl_source: declared
  description: The Team API from Namirial — 2 operation(s) for team.
  name: Namirial Team API
  phrasing_intents:
  - id: Team_Get
    intent: List the organization's teams
    question: Which teams exist in our organization?
  - id: Team_Replace
    intent: Replace the organization's teams
    question: How do I overwrite all existing teams with a new team list?
  phrasing_ops: 2
  slug: namirial-team-api
- baseURL: https://saas.esignanywhere.net/api
  baseurl_source: declared
  description: The Template API from Namirial — 6 operation(s) for template.
  name: Namirial Template API
  phrasing_intents:
  - id: Template_GetTemplateById
    intent: Get an overview of a template
    question: What is the name and description of a template?
  - id: Template_GetFiles
    intent: List the documents in a template
    question: Which documents are part of a template?
  - id: Template_GetElements
    intent: List the elements in a template's documents
    question: What fields and signatures are in a template's documents?
  - id: Template_GetConfiguration
    intent: Get a template's configuration and activities
    question: What activities and configuration does a template have?
  - id: Template_Find
    intent: Find templates by text or recipient
    question: Which templates have a given text in their name or description?
  - id: Template_CreateDraft
    intent: Create a draft from a template
    question: How do I start a new envelope from a template?
  phrasing_ops: 6
  slug: namirial-template-api
artifact_total: 86
common:
- group: other
  href: https://artifacts.apis.io/namirial/capabilities/namirial-capability-edges.yml
  title: Namirial Business Capability Map
  type: CapabilityMap
  url: capabilities/namirial-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/namirial/agentic-access/namirial-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/namirial-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/namirial/plans/namirial-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/namirial-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/namirial/rules/namirial-rules.yml
  title: ''
  type: Spectral
  url: rules/namirial-rules.yml
- group: design
  href: https://artifacts.apis.io/namirial/json-ld/namirial-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/namirial-context.jsonld
- group: design
  href: https://artifacts.apis.io/namirial/vocabulary/namirial-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/namirial-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/namirial/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/namirial/data-model/namirial-data-model.yml
  title: ''
  type: DataModel
  url: data-model/namirial-data-model.yml
- group: design
  href: https://artifacts.apis.io/namirial/components/namirial-components.yml
  title: ''
  type: Components
  url: components/namirial-components.yml
- group: operate
  href: https://artifacts.apis.io/namirial/changelog/namirial-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/namirial-changelog.yml
- group: design
  href: https://artifacts.apis.io/namirial/conventions/namirial-conventions.yml
  title: ''
  type: Conventions
  url: conventions/namirial-conventions.yml
- group: start
  href: https://artifacts.apis.io/namirial/sandbox/namirial-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/namirial-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/namirial/lifecycle/namirial-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/namirial-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/namirial/lifecycle/namirial-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/namirial-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/namirial/errors/namirial-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/namirial-problem-types.yml
- group: design
  href: https://artifacts.apis.io/namirial/conformance/namirial-conformance.yml
  title: ''
  type: Conformance
  url: conformance/namirial-conformance.yml
- group: other
  href: https://artifacts.apis.io/namirial/overlays/namirial-connectors-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/namirial-connectors-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/namirial/llms/namirial-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/namirial-llms.txt
- group: other
  href: https://artifacts.apis.io/namirial/a2a/namirial-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/namirial-a2a.yml
- group: agent
  href: https://artifacts.apis.io/namirial/well-known/namirial-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/namirial-well-known.yml
- group: other
  href: https://artifacts.apis.io/namirial/hosts/namirial-hosts.yml
  title: ''
  type: Hosts
  url: hosts/namirial-hosts.yml
- group: build
  href: https://artifacts.apis.io/namirial/integrations/namirial-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/namirial-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/namirial/vendors/namirial-vendors.yml
  title: ''
  type: Vendors
  url: vendors/namirial-vendors.yml
- group: build
  href: https://artifacts.apis.io/namirial/packages/namirial-packages.yml
  title: ''
  type: SDKs
  url: packages/namirial-packages.yml
- group: build
  href: https://artifacts.apis.io/namirial/packages/namirial-packages.yml
  title: ''
  type: Packages
  url: packages/namirial-packages.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.namirial.com/en/blog/trust/
- group: start
  title: ''
  type: GettingStarted
  url: https://documentation.namirial.com/onboarding
- group: auth
  href: https://artifacts.apis.io/namirial/scopes/namirial-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/namirial-scopes.yml
- group: auth
  href: https://artifacts.apis.io/namirial/authentication/namirial-authentication.yml
  title: ''
  type: Authentication
  url: authentication/namirial-authentication.yml
- group: auth
  href: https://artifacts.apis.io/namirial/security/namirial-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/namirial-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.namirial.com/en/
- group: docs
  title: ''
  type: Documentation
  url: https://documentation.namirial.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://doc.namirial.com/
- group: docs
  title: ''
  type: APIReference
  url: https://doc.namirial.com/connectors-apis/latest/
- group: operate
  title: ''
  type: Support
  url: https://servicedesk.namirial.com/hc/en-gb
- group: company
  title: ''
  type: Blog
  url: https://www.namirial.com/en/blog/
- group: company
  title: ''
  type: Newsroom
  url: https://www.namirial.com/en/news/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.namirial.com/
- group: auth
  title: ''
  type: Security
  url: https://www.namirial.com/en/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.namirial.com/en/privacy-policy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/namirial/
- group: other
  href: https://artifacts.apis.io/namirial/privacy/namirial-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/namirial-privacy-policy.yml
created: '2026-10-18'
description: Namirial is a European digital trust services company and qualified trust service provider. Its own site describes products for customer identification and identity verification (Namirial Onboarding), electronic signatures, digital identity wallets (Wallet Gateway, Wallet App), and related trust and compliance services for large enterprises, SMEs and public administration. It publishes product documentation, developer SDK docs (Android, iOS, Windows) and a Connectors APIs reference.
finops:
- has_sources: true
  method: derived
  name: Namirial Finops
  primary_unit: subscription
  service_category: ''
  slug: namirial-finops
  template: false
image: https://www.namirial.com/wp-content/uploads/cropped-favicon-namirial-360x360.png
json_schemas:
- name: AuthorizationWhoAmIResponse
  property_count: 9
  slug: namirial-authorization-who-am-iresponse
- name: AutomaticProfileGetAllResponse
  property_count: 2
  slug: namirial-automatic-profile-get-all-response
- name: ClientInstance
  property_count: 2
  slug: namirial-client-instance
- name: CreateProcessDraftRequest
  property_count: 6
  slug: namirial-create-process-draft-request
- name: DraftActivityReplaceRequest
  property_count: 3
  slug: namirial-draft-activity-replace-request
- name: DraftCreateRequest
  property_count: 19
  slug: namirial-draft-create-request
- name: DraftFindRequest
  property_count: 4
  slug: namirial-draft-find-request
- name: DraftGetConfigurationResponse
  property_count: 16
  slug: namirial-draft-get-configuration-response
- name: DraftGetResponse
  property_count: 4
  slug: namirial-draft-get-response
- name: DraftSendResponse
  property_count: 2
  slug: namirial-draft-send-response
- name: DraftUpdateRequest
  property_count: 17
  slug: namirial-draft-update-request
- name: EnvelopeActivityDeleteRequest
  property_count: 1
  slug: namirial-envelope-activity-delete-request
- name: EnvelopeActivityReplaceRequest
  property_count: 3
  slug: namirial-envelope-activity-replace-request
- name: EnvelopeBulkFindRequest
  property_count: 8
  slug: namirial-envelope-bulk-find-request
- name: EnvelopeBulkGetResponse
  property_count: 2
  slug: namirial-envelope-bulk-get-response
- name: EnvelopeBulkRemindResponse
  property_count: 4
  slug: namirial-envelope-bulk-remind-response
- name: EnvelopeBulkRestartExpiredRequest
  property_count: 3
  slug: namirial-envelope-bulk-restart-expired-request
- name: EnvelopeBulkSendRequest
  property_count: 15
  slug: namirial-envelope-bulk-send-request
- name: EnvelopeBulkSendResponse
  property_count: 2
  slug: namirial-envelope-bulk-send-response
- name: EnvelopeDetailResponse
  property_count: 6
  slug: namirial-envelope-detail-response
- name: EnvelopeFindRequest
  property_count: 10
  slug: namirial-envelope-find-request
- name: EnvelopeGetConfigurationResponse
  property_count: 12
  slug: namirial-envelope-get-configuration-response
- name: EnvelopeGetResponse
  property_count: 7
  slug: namirial-envelope-get-response
- name: EnvelopeRemindResponse
  property_count: 4
  slug: namirial-envelope-remind-response
- name: EnvelopeRestartExpiredRequest
  property_count: 3
  slug: namirial-envelope-restart-expired-request
- name: EnvelopeSendRequest
  property_count: 15
  slug: namirial-envelope-send-request
- name: FileDeleteRequest
  property_count: 1
  slug: namirial-file-delete-request
- name: FilePrepareRequest
  property_count: 3
  slug: namirial-file-prepare-request
- name: FilePrepareResponse
  property_count: 2
  slug: namirial-file-prepare-response
- name: FileUploadResponse
  property_count: 1
  slug: namirial-file-upload-response
- name: GetProcessResponse
  property_count: 5
  slug: namirial-get-process-response
- name: InstanceNoId
  property_count: 5
  slug: namirial-instance-no-id
- name: Instance
  property_count: 6
  slug: namirial-instance
- name: LicenseGetResponse
  property_count: 5
  slug: namirial-license-get-response
- name: OrganizationInstance
  property_count: 2
  slug: namirial-organization-instance
- name: Organization
  property_count: 4
  slug: namirial-organization
- name: SealingCertificateGetAllResponse
  property_count: 1
  slug: namirial-sealing-certificate-get-all-response
- name: TeamGetAllResponse
  property_count: 1
  slug: namirial-team-get-all-response
- name: TeamReplaceRequest
  property_count: 1
  slug: namirial-team-replace-request
- name: TemplateCreateDraftRequest
  property_count: 1
  slug: namirial-template-create-draft-request
- name: TemplateFindRequest
  property_count: 2
  slug: namirial-template-find-request
- name: TemplateFindResponse
  property_count: 1
  slug: namirial-template-find-response
- name: TemplateGetConfigurationResponse
  property_count: 16
  slug: namirial-template-get-configuration-response
- name: TemplateGetElementsResponse
  property_count: 2
  slug: namirial-template-get-elements-response
- name: TemplateGetResponse
  property_count: 4
  slug: namirial-template-get-response
jsonld:
- class_count: 28
  name: Namirial Context
  property_count: 66
  slug: namirial-context
layout: provider
modified: '2026-10-18'
name: Namirial
nav: Providers
network: true
overview: 'Namirial publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 22 APIs, including Auth API, Authorization API, Automatic Profile API, and 19 more. Tagged areas include Company, Digital Trust, E-Signature, Identity Verification, and Digital Identity.


  The Namirial catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Namirial''s developer surface includes changelog, sandbox, getting-started guide, authentication, documentation, API reference, support, and 35 more developer resources.'
plans:
- name: Namirial Plans Pricing
  plan_count: 3
  slug: namirial-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 0
  name: Namirial Rate Limits
  slug: namirial-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Namirial API Rules
  rule_count: 60
  severity_counts:
    error: 44
    hint: 0
    info: 2
    warn: 14
  slug: namirial-rules
scopes:
- name: Namirial Scopes
  scope_count: 5
  slug: namirial-scopes
  summary_line: 5 scopes · authorizationCode/clientCredentials
score:
  band: strong
  composite: 59.8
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
    base: 57.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.81
  coverage:
    artifact_dirs: 42
    catalog_earned: 80.8
    catalog_earned_first_party: 12.0
    catalog_gap: 34.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 64.2
    developer_ergonomics: 71.5
    discoverability: 91.1
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 59.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 59.1
      derived: 0
      marker_coverage: 0.0
      total: 22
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
screenshot: https://apis.io/screenshots/namirial/namirial-2026-11-03T135958.png
security:
- kind: authentication
  name: Namirial Authentication
  slug: namirial-authentication
  summary_line: apiKey/http/oauth2 · 4 schemes
- kind: domain-security
  name: Namirial Domain Security
  slug: namirial-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 10
skills:
- name: bulk-send
  slug: namirial-bulk-send
  url: https://artifacts.apis.io/namirial/skills/namirial-bulk-send.md
- name: download-signed-documents
  slug: namirial-download-signed-documents
  url: https://artifacts.apis.io/namirial/skills/namirial-download-signed-documents.md
- name: namirial-draft-lifecycle
  slug: namirial-draft-lifecycle
  url: https://artifacts.apis.io/namirial/skills/namirial-draft-lifecycle.md
- name: manage-active-envelope
  slug: namirial-manage-active-envelope
  url: https://artifacts.apis.io/namirial/skills/namirial-manage-active-envelope.md
- name: namirial-process-file-workflow
  slug: namirial-process-file-workflow
  url: https://artifacts.apis.io/namirial/skills/namirial-process-file-workflow.md
- name: namirial-retrieve-envelope-details
  slug: namirial-retrieve-envelope-details
  url: https://artifacts.apis.io/namirial/skills/namirial-retrieve-envelope-details.md
- name: namirial-retrieve-template-information
  slug: namirial-retrieve-template-information
  url: https://artifacts.apis.io/namirial/skills/namirial-retrieve-template-information.md
- name: send-document-for-signature
  slug: namirial-send-document-for-signature
  url: https://artifacts.apis.io/namirial/skills/namirial-send-document-for-signature.md
- name: namirial-send-envelope-bulk
  slug: namirial-send-envelope-bulk
  url: https://artifacts.apis.io/namirial/skills/namirial-send-envelope-bulk.md
- name: send-from-template
  slug: namirial-send-from-template
  url: https://artifacts.apis.io/namirial/skills/namirial-send-from-template.md
slug: namirial
tags:
- Company
- Digital Trust
- E-Signature
- Identity Verification
- Digital Identity
- Trust Services
- Compliance
website: https://www.namirial.com/en/
---
