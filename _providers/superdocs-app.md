---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: false
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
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
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: documented
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 46.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 44
  human_in_the_loop: 2
  name: superdocs-app Agentic Access
  operation_count: 82
  slug: superdocs-app-agentic-access
  summary_line: 82 operations · 44 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.superdocs.app
  baseurl_source: declared
  description: The account API from superdocs-app — 1 operation(s) for account.
  name: superdocs-app Account API
  phrasing_intents:
  - id: request_limit_increase
    intent: Request higher document or chat limits
    question: How do I get a higher per-document page limit?
  phrasing_ops: 1
  slug: superdocs-app-account-api
- baseURL: https://api.superdocs.app
  baseurl_source: declared
  conformant_ops: 0
  description: The agents API from superdocs-app — 7 operation(s) for agents.
  name: superdocs-app Agents API
  phrasing_intents:
  - id: agent_challenge_v1_agents_challenge_get
    intent: Get a signup proof-of-work challenge
    question: How do I solve the proof-of-work challenge before signing up as an agent?
  - id: agent_signup_v1_agents_signup_post
    intent: Sign up as an agent and get an API key
    question: Can an AI agent create a Typebar account and get an API key without a human?
  - id: get_account_status
    intent: Check my agent account status
    question: How many operations does my agent account have left this month?
  - id: agent_handoff_v1_agents_handoff_post
    intent: Hand an agent account to a human
    question: How do I hand an agent account over to a human operator?
  - id: agent_adopt_v1_agents_adopt_post
    intent: Take over an agent account
    question: How does a human take over an agent account in place?
  - id: agent_adopt_info_v1_agents_adopt_info_get
    intent: Get info to adopt an agent account
    question: Who set up an agent account and where does it run?
  - id: agent_request_upgrade_v1_agents_request_upgrade_post
    intent: Request an agent payment plan
    question: Can an agent register interest in paying for operations itself?
  phrasing_ops: 7
  slug: superdocs-app-agents-api
- baseURL: https://api.superdocs.app
  baseurl_source: declared
  description: The approval API from superdocs-app — 1 operation(s) for approval.
  name: superdocs-app Approval API
  phrasing_intents:
  - id: approve_change
    intent: Approve or deny AI document changes
    question: How do I approve an AI-suggested edit to a document in a regulated workflow?
  phrasing_ops: 1
  slug: superdocs-app-approval-api
- baseURL: https://api.superdocs.app
  baseurl_source: declared
  description: The attachments API from superdocs-app — 4 operation(s) for attachments.
  name: superdocs-app Attachments API
  phrasing_intents:
  - id: upload_attachment
    intent: Upload a file for the AI to reference
    question: How do I attach a PDF so the AI can search and reference it during chat?
  - id: delete_attachment
    intent: Remove an attachment from a session
    question: How do I stop the AI from referencing a sensitive file I attached?
  - id: get_attachment_status
    intent: Check processing status of a session's attachments
    question: Which attachments in my session have finished processing?
  - id: upload_attachment_base64
    intent: Upload a base64-encoded reference file
    question: Can I send a document as base64 so the AI can reference it?
  phrasing_ops: 4
  slug: superdocs-app-attachments-api
- baseURL: https://api.superdocs.app
  baseurl_source: declared
  description: The chat API from superdocs-app — 5 operation(s) for chat.
  name: superdocs-app Chat API
  phrasing_intents:
  - id: chat
    intent: Edit a document with the AI assistant
    question: How do I rewrite a paragraph or add a table row to my document with the AI?
  - id: chat_async
    intent: Start a long-running or human-approved AI edit
    question: How do I get human approval on every change the AI makes?
  - id: create_stream_token_v1_chat_stream_token_post
    intent: Get a stream token for real-time chat progress
    question: How do I stream AI progress for a chat job without exposing my API key?
  - id: stream_chat_progress_v1_chat__session_id__stream_get
    intent: Stream real-time progress for a chat job
    question: Can I see the AI's progress on a chat job as it happens?
  - id: continue_chat
    intent: Resume or stop a paused large-edit chat
    question: What do I do when the AI asks whether to keep going on a large edit?
  phrasing_ops: 5
  slug: superdocs-app-chat-api
- baseURL: https://api.superdocs.app
  baseurl_source: declared
  description: The documents API from superdocs-app — 4 operation(s) for documents.
  name: superdocs-app Documents API
  phrasing_intents:
  - id: upload_document_to_editor
    intent: Upload a file to the editor
    question: How do I load a Word or PDF document into the editor so I can chat with it?
  - id: upload_inline_image
    intent: Upload an image for the editor
    question: How do I upload a screenshot so it can be embedded in a document?
  - id: request_large_export_email
    intent: Request a large document export
    question: How do I get a large document exported to a secure download link?
  - id: upload_document_base64
    intent: Upload a document by base64
    question: How do I upload a .docx or PDF as editable HTML with chunk IDs?
  phrasing_ops: 4
  slug: superdocs-app-documents-api
- baseURL: https://api.superdocs.app
  baseurl_source: declared
  description: The downloads API from superdocs-app — 1 operation(s) for downloads.
  name: superdocs-app Downloads API
  phrasing_intents:
  - id: request_download_url
    intent: Get a download link for an exported document
    question: How do I download the exported version of a document from a session without proxying the bytes?
  phrasing_ops: 1
  slug: superdocs-app-downloads-api
- baseURL: https://api.superdocs.app
  baseurl_source: declared
  conformant_ops: 0
  description: The Health API from superdocs-app — 1 operation(s) for health.
  name: superdocs-app Health API
  phrasing_intents:
  - id: health_check_deep_health_deep_get
    intent: Run a deep health check
    question: Is the AI workflow state store, job queue and database all responsive?
  phrasing_ops: 1
  slug: superdocs-app-health-api
- baseURL: https://api.superdocs.app
  baseurl_source: declared
  description: The jobs API from superdocs-app — 4 operation(s) for jobs.
  name: superdocs-app Jobs API
  phrasing_intents:
  - id: list_jobs
    intent: List async chat jobs
    question: Which AI edits are still in progress or waiting for approval?
  - id: get_job
    intent: Get an async chat job
    question: What is the current state of an AI edit job?
  - id: cancel_job
    intent: Cancel an async chat job
    question: How do I stop an AI edit that is still running?
  - id: get_session_jobs
    intent: List a session's async chat jobs
    question: What has the AI done to one document over time?
  phrasing_ops: 4
  slug: superdocs-app-jobs-api
- baseURL: https://api.superdocs.app
  baseurl_source: declared
  conformant_ops: 0
  description: The Mcp API from superdocs-app — 39 operation(s) for mcp.
  name: superdocs-app MCP API
  phrasing_intents:
  - id: oauth_protected_resource_mcp__well_known_oauth_protected_resource_get
    intent: Get the OAuth protected resource endpoint
    question: Where is the OAuth protected resource endpoint for the MCP server?
  - id: oauth_authorization_server_mcp__well_known_oauth_authorization_server_get
    intent: Get the OAuth authorization server endpoint
    question: Where is the OAuth authorization server endpoint for the MCP server?
  - id: openid_configuration_mcp__well_known_openid_configuration_get
    intent: Get the OpenID configuration
    question: Where is the OpenID configuration endpoint for the MCP server?
  - id: chat
    intent: Edit a document with the AI assistant
    question: How do I rewrite a paragraph in a document with the AI?
  - id: list_sessions
    intent: List active editing sessions
    question: Which editing sessions have I worked on recently?
  - id: list_documents
    intent: List saved documents
    question: What documents have I saved?
  - id: clear_cross_session_memory
    intent: Clear my cross-session memory
    question: How do I clear my cross-session memory note?
  - id: get_document_detail
    intent: Get a saved document's structure and chats
    question: What does a saved document's structure look like?
  phrasing_ops: 41
  slug: superdocs-app-mcp-api
- baseURL: https://api.superdocs.app
  baseurl_source: declared
  description: The promo API from superdocs-app — 2 operation(s) for promo.
  name: superdocs-app Promo API
  phrasing_intents:
  - id: redeem_promo_v1_promo_redeem_post
    intent: Redeem a promo code
    question: How do I redeem a promo code for extra operations?
  - id: list_my_promotions_v1_users_me_promotions_get
    intent: List my promo redemptions
    question: Which promo codes have I already redeemed?
  phrasing_ops: 2
  slug: superdocs-app-promo-api
- baseURL: https://api.superdocs.app
  baseurl_source: declared
  description: The sessions API from superdocs-app — 15 operation(s) for sessions.
  name: superdocs-app Sessions API
  phrasing_intents:
  - id: list_sessions
    intent: List my active editing sessions
    question: Which document editing sessions have I worked on recently?
  - id: open_documents
    intent: Open saved documents into a session
    question: How do I load saved documents into an existing session as editable tabs?
  - id: init_session
    intent: Start a session and open documents in one call
    question: Can I create a new editing session and open documents into it in a single call?
  - id: save_human_document
    intent: Save a human-edited document
    question: How do I persist my own edits to a document without an AI turn?
  - id: restore_document_keep_editing
    intent: Restore an archived document and keep editing
    question: How do I restore a document another session archived, keeping my current edits?
  - id: new_blank_document
    intent: Open a blank document in a session
    question: How do I open a blank document as a new tab in my session?
  - id: list_session_documents
    intent: List documents open in a session
    question: Which documents are currently open in my session?
  - id: session_document_events_v1_sessions__session_id__doc_events_get
    intent: Poll for cross-session document updates
    question: How do I get notified when another session edits a document I hold?
  phrasing_ops: 15
  slug: superdocs-app-sessions-api
- baseURL: https://api.superdocs.app
  baseurl_source: declared
  description: The templates API from superdocs-app — 4 operation(s) for templates.
  name: superdocs-app Templates API
  phrasing_intents:
  - id: upload_template_base64
    intent: Save a document template from base64
    question: How do I upload a contract template as base64 so the AI can reuse it?
  - id: upload_user_template
    intent: Upload a document template
    question: How do I upload a Word or PDF file as a personal template?
  - id: list_user_templates
    intent: List saved document templates
    question: Which document templates have I saved for the AI to draft from?
  - id: delete_user_template
    intent: Delete a saved document template
    question: How do I remove a template I no longer use?
  phrasing_ops: 4
  slug: superdocs-app-templates-api
- baseURL: https://api.superdocs.app
  baseurl_source: declared
  conformant_ops: 0
  description: 'The Typebar API: Universal Document AI API from superdocs-app — 1 operation(s) for typebar api: universal document ai.'
  name: 'superdocs-app Typebar API: Universal Document AI API'
  phrasing_intents:
  - id: root__get
    intent: Check the Universal Document AI API
    question: Is the Universal Document AI API up and running?
  phrasing_ops: 1
  slug: superdocs-app-typebar-api-universal-document-ai-api
- baseURL: https://api.superdocs.app
  baseurl_source: declared
  description: The uploads API from superdocs-app — 3 operation(s) for uploads.
  name: superdocs-app Uploads API
  phrasing_intents:
  - id: request_upload_url
    intent: Get a pre-signed URL to upload a large document
    question: How do I upload a large .docx or PDF to Typebar without sending the bytes through my server?
  - id: process_uploaded_document
    intent: Parse an uploaded file into editable chunks
    question: How do I turn an uploaded file into an editable document with chunk IDs?
  - id: request_download_url
    intent: Get a pre-signed URL to download an exported document
    question: How do I download an exported document without proxying the bytes through the agent?
  phrasing_ops: 3
  slug: superdocs-app-uploads-api
- baseURL: https://api.superdocs.app
  baseurl_source: declared
  description: The users API from superdocs-app — 7 operation(s) for users.
  name: superdocs-app Users API
  phrasing_intents:
  - id: get_current_user_profile_v1_users_me_get
    intent: Get my user profile
    question: What subscription tier am I on and what usage limits apply?
  - id: update_user_profile_v1_users_me_patch
    intent: Update my user profile
    question: Can I change my display name or timezone?
  - id: get_user_usage_stats_v1_users_me_usage_get
    intent: Get my usage statistics
    question: How many operations have I used and what are my success rates?
  - id: get_user_sessions_v1_users_me_sessions_get
    intent: List my chat sessions
    question: Which chat sessions have I worked on recently?
  - id: delete_user_session_v1_users_me_sessions__session_id__delete
    intent: Delete one of my chat sessions
    question: Can I remove a single chat session I no longer need?
  - id: check_user_limits_v1_users_me_limits_get
    intent: Check my usage limits
    question: How many operations do I have left before my limits reset?
  - id: list_api_keys_v1_users_me_api_keys_get
    intent: List my API keys
    question: Which API keys have I created and how are they masked?
  - id: create_api_key_v1_users_me_api_keys_post
    intent: Create an API key
    question: Can I generate a new API key for my app?
  phrasing_ops: 9
  slug: superdocs-app-users-api
- baseURL: https://api.superdocs.app
  baseurl_source: declared
  conformant_ops: 0
  description: The .well Known API from superdocs-app — 9 operation(s) for .well known.
  name: superdocs-app .well Known API
  phrasing_intents:
  - id: oauth_protected_resource__well_known_oauth_protected_resource_mcp_get
    intent: Get the OAuth protected resource descriptor
    question: Where is the OAuth protected resource descriptor for MCP?
  - id: oauth_protected_resource__well_known_oauth_protected_resource_get
    intent: Get the OAuth protected resource descriptor
    question: Where is the OAuth protected resource descriptor?
  - id: oauth_authorization_server__well_known_oauth_authorization_server_mcp_get
    intent: Get the OAuth authorization server descriptor
    question: Where is the OAuth authorization server descriptor for MCP?
  - id: oauth_authorization_server__well_known_oauth_authorization_server_get
    intent: Get the OAuth authorization server descriptor
    question: Where is the OAuth authorization server descriptor?
  - id: openid_configuration__well_known_openid_configuration_mcp_get
    intent: Get the OpenID configuration for MCP
    question: Where is the OpenID configuration for MCP?
  - id: openid_configuration__well_known_openid_configuration_get
    intent: Get the OpenID configuration
    question: Where is the OpenID configuration?
  - id: mcp_server_card__well_known_mcp_json_get
    intent: Get the MCP server card
    question: Where is the MCP server card?
  - id: mcp_server_card__well_known_mcp_server_card_get
    intent: Get the Typebar MCP server card
    question: Where can I find the Typebar MCP server card?
  phrasing_ops: 9
  slug: superdocs-app-well-known-api
artifact_total: 54
common:
- group: other
  href: https://artifacts.apis.io/superdocs-app/capabilities/superdocs-app-capability-edges.yml
  title: superdocs-app Business Capability Map
  type: CapabilityMap
  url: capabilities/superdocs-app-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/superdocs-app/agentic-access/superdocs-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/superdocs-app-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/superdocs-app/plans/superdocs-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/superdocs-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/superdocs-app/rules/superdocs-app-rules.yml
  title: ''
  type: Spectral
  url: rules/superdocs-app-rules.yml
- group: design
  href: https://artifacts.apis.io/superdocs-app/json-ld/superdocs-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/superdocs-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/superdocs-app/vocabulary/superdocs-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/superdocs-app-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/superdocs-app/data-model/superdocs-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/superdocs-app-data-model.yml
- group: auth
  href: https://artifacts.apis.io/superdocs-app/authentication/superdocs-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/superdocs-app-authentication.yml
- group: design
  href: https://artifacts.apis.io/superdocs-app/errors/superdocs-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/superdocs-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/superdocs-app/conformance/superdocs-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/superdocs-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/superdocs-app/llms/superdocs-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/superdocs-app-llms.txt
- group: other
  href: https://artifacts.apis.io/superdocs-app/a2a/superdocs-app-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/superdocs-app-a2a.yml
- group: agent
  href: https://artifacts.apis.io/superdocs-app/well-known/superdocs-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/superdocs-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/superdocs-app/hosts/superdocs-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/superdocs-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/superdocs-app/vendors/superdocs-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/superdocs-app-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.typebar.ai/introduction/quickstart
- group: auth
  href: https://artifacts.apis.io/superdocs-app/security/superdocs-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/superdocs-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://typebar.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.typebar.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.typebar.ai/
- group: commercial
  title: ''
  type: Pricing
  url: https://typebar.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://typebar.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://typebar.ai/privacy
- group: commercial
  href: https://artifacts.apis.io/superdocs-app/terms/superdocs-app-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/superdocs-app-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/superdocs-app/privacy/superdocs-app-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/superdocs-app-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/superdocs-app/eligibility/superdocs-app-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/superdocs-app-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/superdocs-app/ai-preferences/superdocs-app-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/superdocs-app-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/superdocs-app/data-license/superdocs-app-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/superdocs-app-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://typebar.ai/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.typebar.ai/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.typebar.ai/.well-known/skills/index.json
created: '2026-10-31'
description: Typebar (formerly SuperDocs) provides an AI‑powered document editing platform that lets developers integrate document creation, editing, search and management via a REST API, MCP, or web editor. The service supports multi‑tenant and organization‑scoped operations, offering universal document AI backend (v2) with features like versioned editing, AI‑assisted suggestions, and secure access. It targets individuals and teams building AI‑driven applications that need to manipulate documents programmatically.
finops:
- has_sources: true
  method: derived
  name: superdocs-app Finops
  primary_unit: ''
  service_category: ''
  slug: superdocs-app-finops
  template: true
image: https://typebar.ai/images/og-image.png
json_schemas:
- name: AgentAdoptRequest
  property_count: 2
  slug: superdocs-app-agent-adopt-request
- name: AgentHandoffRequest
  property_count: 3
  slug: superdocs-app-agent-handoff-request
- name: AgentSignupRequest
  property_count: 5
  slug: superdocs-app-agent-signup-request
- name: AgentSignupResponse
  property_count: 9
  slug: superdocs-app-agent-signup-response
- name: AgentUpgradeRequest
  property_count: 1
  slug: superdocs-app-agent-upgrade-request
- name: AgentWhoamiResponse
  property_count: 6
  slug: superdocs-app-agent-whoami-response
- name: ApprovalRequest
  property_count: 5
  slug: superdocs-app-approval-request
- name: AsyncChatRequest
  property_count: 20
  slug: superdocs-app-async-chat-request
- name: Base64UploadRequest
  property_count: 4
  slug: superdocs-app-base64-upload-request
- name: Body_upload_attachment
  property_count: 2
  slug: superdocs-app-body-upload-attachment
- name: Body_upload_document_to_editor
  property_count: 3
  slug: superdocs-app-body-upload-document-to-editor
- name: Body_upload_inline_image
  property_count: 1
  slug: superdocs-app-body-upload-inline-image
- name: Body_upload_user_template
  property_count: 1
  slug: superdocs-app-body-upload-user-template
- name: DownloadUrlRequest
  property_count: 4
  slug: superdocs-app-download-url-request
- name: DownloadUrlResponse
  property_count: 6
  slug: superdocs-app-download-url-response
- name: ExportRequest
  property_count: 7
  slug: superdocs-app-export-request
- name: JobResponse
  property_count: 12
  slug: superdocs-app-job-response
- name: LargeExportEmailRequest
  property_count: 6
  slug: superdocs-app-large-export-email-request
- name: LimitIncreaseRequest
  property_count: 5
  slug: superdocs-app-limit-increase-request
- name: ProcessDocumentResponse
  property_count: 11
  slug: superdocs-app-process-document-response
- name: ProcessUploadRequest
  property_count: 5
  slug: superdocs-app-process-upload-request
- name: RedeemRequest
  property_count: 1
  slug: superdocs-app-redeem-request
- name: RedeemResponse
  property_count: 3
  slug: superdocs-app-redeem-response
- name: RevertResponse
  property_count: 11
  slug: superdocs-app-revert-response
- name: UniversalChatRequest
  property_count: 19
  slug: superdocs-app-universal-chat-request
- name: UploadUrlRequest
  property_count: 4
  slug: superdocs-app-upload-url-request
- name: UploadUrlResponse
  property_count: 6
  slug: superdocs-app-upload-url-response
- name: UserProfileResponse
  property_count: 14
  slug: superdocs-app-user-profile-response
- name: UserPromotionsResponse
  property_count: 2
  slug: superdocs-app-user-promotions-response
jsonld:
- class_count: 67
  name: Superdocs App Context
  property_count: 199
  slug: superdocs-app-context
layout: provider
modified: '2026-10-31'
name: superdocs-app
nav: Providers
network: true
overview: 'superdocs-app publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Account API, Agents API, Approval API, and 14 more. Tagged areas include Artificial Intelligence, Document Editing, REST API, MCP, and Software-as-a-Service.


  The superdocs-app catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  superdocs-app''s developer surface includes authentication, getting-started guide, documentation, API reference, pricing, and 26 more developer resources.'
plans:
- name: superdocs-app Plans Pricing
  plan_count: 4
  slug: superdocs-app-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 0
  name: superdocs-app Rate Limits
  slug: superdocs-app-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: superdocs-app API Rules
  rule_count: 58
  severity_counts:
    error: 42
    hint: 0
    info: 9
    warn: 7
  slug: superdocs-app-rules
score:
  band: developing
  composite: 50.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.5
  coverage:
    artifact_dirs: 44
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 22.0
    contract_quality: 69.9
    developer_ergonomics: 45.8
    discoverability: 83.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 50.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 17
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/superdocs-app/superdocs-app-2026-11-03T144036.png
security:
- kind: authentication
  name: superdocs-app Authentication
  slug: superdocs-app-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: superdocs-app Domain Security
  slug: superdocs-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: superdocs-app
tags:
- Artificial Intelligence
- Document Editing
- REST API
- MCP
- Software-as-a-Service
website: https://typebar.ai/
---
