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
  - scopes
  - rate-limits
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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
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
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 44.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 20
  human_in_the_loop: 0
  name: Authenticx Agentic Access
  operation_count: 53
  slug: authenticx-agentic-access
  summary_line: 53 operations · 20 acting
api_count: 1
apis:
- baseURL: https://api.beauthenticx.com
  baseurl_source: declared
  description: The Agent API from Authenticx — 3 operation(s) for agent.
  name: Authenticx Agent API
  phrasing_intents:
  - id: postAgent
    intent: Add an agent to the organization
    question: How do I add a new agent to my AuthenticX organization?
  - id: getAgentByAgentId
    intent: Get an agent's details
    question: What are the details of a specific agent?
  - id: putAgentByAgentId
    intent: Update an agent's details
    question: How do I deactivate an agent?
  - id: getAgentAll
    intent: List all agents in the organization
    question: Who are all the agents in my organization?
  phrasing_ops: 4
  slug: authenticx-agent-api
- baseURL: https://api.beauthenticx.com
  baseurl_source: declared
  description: The Conversations API from Authenticx — 4 operation(s) for conversations.
  name: Authenticx Conversations API
  phrasing_intents:
  - id: getConversationsClassifiers
    intent: List conversation classifiers
    question: Which classifiers are available for conversation tagging?
  - id: getConversationsInsights
    intent: Get conversation classifier results
    question: How do I get classifier results for sampled conversations?
  - id: postConversationsInsights
    intent: Post conversation insights filters
    question: Can I post classifier IDs to get conversation insights?
  - id: postConversationsTranscriptions
    intent: Batch-get conversation transcriptions
    question: Can I get transcriptions for many conversations in one request?
  - id: getConversationsTranscriptionsByConversationId
    intent: Get one conversation's transcription
    question: Where do I get the transcription for a single conversation?
  phrasing_ops: 5
  slug: authenticx-conversations-api
- baseURL: https://api.beauthenticx.com
  baseurl_source: declared
  description: The Evaluations API from Authenticx — 2 operation(s) for evaluations.
  name: Authenticx Evaluations API
  phrasing_intents:
  - id: getEvaluations
    intent: List evaluations
    question: Which evaluations have been completed?
  - id: getEvaluationsModules
    intent: List evaluations with modules
    question: Can I get each evaluation together with its modules?
  phrasing_ops: 2
  slug: authenticx-evaluations-api
- baseURL: https://api.beauthenticx.com
  baseurl_source: declared
  description: The Hierarchy API from Authenticx — 3 operation(s) for hierarchy.
  name: Authenticx Hierarchy API
  phrasing_intents:
  - id: postHierarchy
    intent: Create an organizational hierarchy node
    question: How do I add a new department or team to the org hierarchy?
  - id: putHierarchyByHierarchyId
    intent: Update an existing hierarchy node
    question: How do I rename an existing department in the hierarchy?
  - id: getHierarchyAll
    intent: List all hierarchies with contacts
    question: Which departments and teams are in my organization hierarchy?
  phrasing_ops: 3
  slug: authenticx-hierarchy-api
- baseURL: https://api.beauthenticx.com
  baseurl_source: declared
  description: The Interactions API from Authenticx — 2 operation(s) for interactions.
  name: Authenticx Interactions API
  phrasing_intents:
  - id: getInteractions
    intent: List interactions by date (legacy)
    question: How do I get interactions processed between two dates using the older interactions endpoint?
  - id: postInteractions
    intent: Search interactions by date and hierarchy (legacy)
    question: Can I filter interactions by a list of hierarchy IDs with the legacy endpoint?
  - id: getInteractionsByAmdID
    intent: Get an interaction by ID (legacy)
    question: How do I check the status of a single interaction?
  phrasing_ops: 3
  slug: authenticx-interactions-api
- baseURL: https://api.beauthenticx.com
  baseurl_source: declared
  description: The Media API from Authenticx — 1 operation(s) for media.
  name: Authenticx Media API
  phrasing_intents:
  - id: postMediaUpload
    intent: Upload an audio or chat file for processing
    question: How do I upload an audio file for processing?
  phrasing_ops: 1
  slug: authenticx-media-api
- baseURL: https://api.beauthenticx.com
  baseurl_source: declared
  description: The Metadata API from Authenticx — 2 operation(s) for metadata.
  name: Authenticx Metadata API
  phrasing_intents:
  - id: getMetadata
    intent: List metadata files by date
    question: Which audio, email or chat metadata files arrived between two dates?
  - id: postMetadata
    intent: Search metadata with a request body
    question: How do I search metadata files with a request body instead of query parameters?
  - id: patchMetadataById
    intent: Update a metadata record
    question: How do I correct the timestamp or phone number on a metadata record?
  - id: getMetadataIngestionStats
    intent: Get metadata ingestion stats
    question: How many metadata files were ingested each day last month?
  phrasing_ops: 4
  slug: authenticx-metadata-api
- baseURL: https://api.beauthenticx.com
  baseurl_source: declared
  description: The ModelResults API from Authenticx — 2 operation(s) for modelresults.
  name: Authenticx Model Results API
  phrasing_intents:
  - id: getModelResults
    intent: Get model results for conversations
    question: How do I pull model predictions and human review results for conversations in a date range?
  - id: getModelResultsConversation
    intent: Get model results for specific conversations
    question: How do I get model results for a set of conversation IDs?
  phrasing_ops: 2
  slug: authenticx-modelresults-api
- baseURL: https://api.beauthenticx.com
  baseurl_source: declared
  description: The Receipts API from Authenticx — 1 operation(s) for receipts.
  name: Authenticx Receipts API
  phrasing_intents:
  - id: getReceipts
    intent: List export receipts for finished interactions
    question: Which interactions have finished processing and are ready to export?
  phrasing_ops: 1
  slug: authenticx-receipts-api
- baseURL: https://api.beauthenticx.com
  baseurl_source: declared
  description: The Roles API from Authenticx — 1 operation(s) for roles.
  name: Authenticx Roles API
  phrasing_intents:
  - id: getRolesAll
    intent: List all roles and their permissions
    question: What roles exist in my organization and what permissions do they have?
  phrasing_ops: 1
  slug: authenticx-roles-api
- baseURL: https://api.beauthenticx.com
  baseurl_source: declared
  description: The (Scim) ResourceTypes API from Authenticx — 2 operation(s) for (scim) resourcetypes.
  name: Authenticx (Scim) ResourceTypes API
  phrasing_intents:
  - id: getScimV2ResourceTypes
    intent: List SCIM resource types
    question: Which resource types does SCIM support for provisioning users?
  - id: getScimV2ResourceTypesByResourceTypeId
    intent: Get one SCIM resource type
    question: What attributes does a specific SCIM resource type define?
  phrasing_ops: 2
  slug: authenticx-scim-resourcetypes-api
- baseURL: https://api.beauthenticx.com
  baseurl_source: declared
  description: The (Scim) Schemas API from Authenticx — 2 operation(s) for (scim) schemas.
  name: Authenticx (Scim) Schemas API
  phrasing_intents:
  - id: getScimV2Schemas
    intent: List all SCIM schemas
    question: Which SCIM schemas does Authenticx define?
  - id: getScimV2SchemasBySchemaUri
    intent: Get one SCIM schema by URI
    question: How do I fetch a single SCIM schema definition by its URI?
  phrasing_ops: 2
  slug: authenticx-scim-schemas-api
- baseURL: https://api.beauthenticx.com
  baseurl_source: declared
  description: The (Scim) ServiceProviderConfig API from Authenticx — 1 operation(s) for (scim) serviceproviderconfig.
  name: Authenticx (Scim) ServiceProviderConfig API
  phrasing_intents:
  - id: getScimV2ServiceProviderConfig
    intent: Get the SCIM service provider config
    question: What SCIM capabilities does the service provider advertise?
  phrasing_ops: 1
  slug: authenticx-scim-serviceproviderconfig-api
- baseURL: https://api.beauthenticx.com
  baseurl_source: declared
  description: The (Scim) Users API from Authenticx — 2 operation(s) for (scim) users.
  name: Authenticx (Scim) Users API
  phrasing_intents:
  - id: getScimV2Users
    intent: List users via SCIM
    question: How do I pull all users from Authenticx using SCIM?
  - id: postScimV2Users
    intent: Create a user via SCIM
    question: How do I provision a new user through SCIM?
  - id: deleteScimV2UsersByUserId
    intent: Deactivate a user via SCIM
    question: How do I deactivate a user without deleting them?
  - id: getScimV2UsersByUserId
    intent: Get a user via SCIM
    question: How do I fetch one user by id through SCIM?
  - id: patchScimV2UsersByUserId
    intent: Patch a user via SCIM
    question: How do I change just one field on a user through SCIM?
  - id: putScimV2UsersByUserId
    intent: Replace a user via SCIM
    question: How do I overwrite a user's profile through SCIM?
  phrasing_ops: 6
  slug: authenticx-scim-users-api
- baseURL: https://api.beauthenticx.com
  baseurl_source: declared
  description: The TextMedia API from Authenticx — 1 operation(s) for textmedia.
  name: Authenticx Text Media API
  phrasing_intents:
  - id: postTextMediaUpload
    intent: Upload a text media file for processing
    question: How do I upload a JSON chat transcript so AuthenticX can process it?
  phrasing_ops: 1
  slug: authenticx-textmedia-api
- baseURL: https://api.beauthenticx.com
  baseurl_source: declared
  description: The User API from Authenticx — 3 operation(s) for user.
  name: Authenticx User API
  phrasing_intents:
  - id: getUser
    intent: Look up a user by username
    question: How do I find a user's profile from their username?
  - id: postUser
    intent: Create a user in the organization
    question: How do I add a new person to my AuthenticX organization?
  - id: getUserByUserId
    intent: Get a user by ID
    question: How do I fetch a user's details when I only have their user ID?
  - id: putUserByUserId
    intent: Update a user's details
    question: How do I change an existing user's role or phone number?
  - id: getUserAll
    intent: List all users in the organization
    question: How do I get a list of every user in my organization?
  phrasing_ops: 5
  slug: authenticx-user-api
- baseURL: https://api.beauthenticx.com
  baseurl_source: declared
  description: The UserHierarchy API from Authenticx — 2 operation(s) for userhierarchy.
  name: Authenticx User Hierarchy API
  phrasing_intents:
  - id: getUserHierarchyByUserIdByHierarchyId
    intent: Get one hierarchy's permissions for a user
    question: What permissions does a user have in one specific hierarchy?
  - id: putUserHierarchyByUserIdByHierarchyId
    intent: Update a user's permissions in a hierarchy
    question: How do I change a user's access level in a hierarchy?
  - id: getUserHierarchyByUserIdAll
    intent: Get all hierarchies' permissions for a user
    question: Which hierarchies is a user a member of and what are their permissions?
  phrasing_ops: 3
  slug: authenticx-userhierarchy-api
- baseURL: https://api.beauthenticx.com
  baseurl_source: declared
  description: The Workflows API from Authenticx — 1 operation(s) for workflows.
  name: Authenticx Workflows API
  phrasing_intents:
  - id: getWorkflows
    intent: List workflows in a date range
    question: Which workflows were created between two dates?
  phrasing_ops: 1
  slug: authenticx-workflows-api
- baseURL: https://api.beauthenticx.com
  baseurl_source: declared
  description: The (Scim) Groups API from Authenticx — 2 operation(s) for (scim) groups.
  name: Authenticx (Scim) Groups API
  phrasing_intents:
  - id: getScimV2Groups
    intent: List SCIM groups
    question: Which groups exist in the directory?
  - id: postScimV2Groups
    intent: Create a SCIM group
    question: How do I create a group in the directory?
  - id: deleteScimV2GroupsByGroupId
    intent: Delete a SCIM group
    question: How do I delete a group from the directory?
  - id: getScimV2GroupsByGroupId
    intent: Get a SCIM group
    question: What are the details of one group?
  - id: patchScimV2GroupsByGroupId
    intent: Update a SCIM group
    question: How do I change a few fields of an existing group?
  - id: putScimV2GroupsByGroupId
    intent: Replace a SCIM group
    question: How do I fully replace a group's details?
  phrasing_ops: 6
  slug: authenticx-scim-groups-api
artifact_total: 50
asyncapis:
- description: ''
  name: Authenticx Emissions Webhooks
  slug: authenticx-emissions-webhooks
collections:
- collection_type: open
  name: AcxApi Production Agent API
  slug: open-authenticx-agent-api
- collection_type: open
  name: AcxApi Production Conversations API
  slug: open-authenticx-conversations-api
- collection_type: open
  name: AcxApi Production Evaluations API
  slug: open-authenticx-evaluations-api
- collection_type: open
  name: AcxApi Production Hierarchy API
  slug: open-authenticx-hierarchy-api
- collection_type: open
  name: AcxApi Production Interactions API
  slug: open-authenticx-interactions-api
- collection_type: open
  name: AcxApi Production Media API
  slug: open-authenticx-media-api
- collection_type: open
  name: AcxApi Production Metadata API
  slug: open-authenticx-metadata-api
- collection_type: open
  name: AcxApi Production Model Results API
  slug: open-authenticx-modelresults-api
- collection_type: open
  name: AcxApi Production Receipts API
  slug: open-authenticx-receipts-api
- collection_type: open
  name: AcxApi Production Roles API
  slug: open-authenticx-roles-api
- collection_type: open
  name: AcxApi Production (Scim) ResourceTypes (Scim) ResourceTypes API
  slug: open-authenticx-scim-resourcetypes-api
- collection_type: open
  name: AcxApi Production (Scim) Schemas (Scim) Schemas API
  slug: open-authenticx-scim-schemas-api
- collection_type: open
  name: AcxApi Production (Scim) ServiceProviderConfig (Scim) ServiceProviderConfig API
  slug: open-authenticx-scim-serviceproviderconfig-api
- collection_type: open
  name: AcxApi Production (Scim) Users (Scim) Users API
  slug: open-authenticx-scim-users-api
- collection_type: open
  name: AcxApi Production Text Media API
  slug: open-authenticx-textmedia-api
- collection_type: open
  name: AcxApi Production User API
  slug: open-authenticx-user-api
- collection_type: open
  name: AcxApi Production User Hierarchy API
  slug: open-authenticx-userhierarchy-api
- collection_type: open
  name: AcxApi Production Workflows API
  slug: open-authenticx-workflows-api
common:
- group: other
  href: https://artifacts.apis.io/authenticx/capabilities/authenticx-capability-edges.yml
  title: Authenticx Business Capability Map
  type: CapabilityMap
  url: capabilities/authenticx-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://authenticx.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://authenticx.readme.io/
- group: docs
  title: ''
  type: Documentation
  url: https://authenticx.readme.io/docs/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://authenticx.readme.io/reference/acxapi
- group: start
  title: ''
  type: GettingStarted
  url: https://authenticx.readme.io/docs/getting-started
- group: company
  title: ''
  type: Blog
  url: https://authenticx.com/resources
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/beacx
- group: commercial
  title: ''
  type: TermsOfService
  url: https://authenticx.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://authenticx.com/privacy
- group: start
  title: ''
  type: Login
  url: https://app.beauthenticx.com/
- group: auth
  title: ''
  type: Compliance
  url: https://authenticx.com/privacy-security
- group: agent
  href: https://artifacts.apis.io/authenticx/llms/authenticx-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/authenticx-llms.txt
- group: agent
  href: https://artifacts.apis.io/authenticx/well-known/authenticx-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/authenticx-well-known.yml
- group: other
  title: ''
  type: OpenIDConnect
  url: https://api.beauthenticx.com/.well-known/openid-configuration
- group: auth
  href: https://artifacts.apis.io/authenticx/authentication/authenticx-authentication.yml
  title: ''
  type: Authentication
  url: authentication/authenticx-authentication.yml
- group: auth
  href: https://artifacts.apis.io/authenticx/scopes/authenticx-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/authenticx-scopes.yml
- group: design
  href: https://artifacts.apis.io/authenticx/conventions/authenticx-conventions.yml
  title: ''
  type: Conventions
  url: conventions/authenticx-conventions.yml
- group: design
  href: https://artifacts.apis.io/authenticx/errors/authenticx-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/authenticx-problem-types.yml
- group: design
  href: https://artifacts.apis.io/authenticx/lifecycle/authenticx-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/authenticx-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/authenticx/conformance/authenticx-conformance.yml
  title: ''
  type: Conformance
  url: conformance/authenticx-conformance.yml
- group: design
  href: https://artifacts.apis.io/authenticx/data-model/authenticx-data-model.yml
  title: ''
  type: DataModel
  url: data-model/authenticx-data-model.yml
- group: start
  href: https://artifacts.apis.io/authenticx/sandbox/authenticx-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/authenticx-sandbox.yml
- group: build
  href: https://artifacts.apis.io/authenticx/packages/authenticx-packages.yml
  title: ''
  type: Packages
  url: packages/authenticx-packages.yml
- group: other
  href: https://artifacts.apis.io/authenticx/overlays/authenticx-acxapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/authenticx-acxapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/authenticx/mcp/authenticx-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/authenticx-mcp.yml
- group: agent
  href: https://artifacts.apis.io/authenticx/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/authenticx/agentic-access/authenticx-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/authenticx-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/authenticx/security/authenticx-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/authenticx-domain-security.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://authenticx.com/privacy-security
- group: commercial
  href: https://artifacts.apis.io/authenticx/plans/authenticx-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/authenticx-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/authenticx/rate-limits/authenticx-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/authenticx-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/authenticx/asyncapi/authenticx-emissions-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/authenticx-emissions-webhooks.yml
- group: commercial
  href: https://artifacts.apis.io/authenticx/terms/authenticx-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/authenticx-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/authenticx/eligibility/authenticx-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/authenticx-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/authenticx/data-license/authenticx-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/authenticx-data-license.yml
- group: other
  href: https://artifacts.apis.io/authenticx/privacy/authenticx-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/authenticx-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/authenticx/compliance/authenticx-compliance.yml
  title: ''
  type: Attestations
  url: compliance/authenticx-compliance.yml
created: '2026-08-06'
description: Authenticx is a healthcare conversation intelligence platform that ingests contact-center interactions — call audio, chat transcripts, and email — and applies speech analytics and machine-learning classifiers to surface patient and member experience signals, quality-assurance scoring, and pharmacovigilance / adverse-event detection. Its AcxAPI is a REST API described by a live OpenAPI 3.0.1 definition covering conversation insights, transcriptions, model results, evaluations, metadata, workflows, audio and text media upload, agent, hierarchy and role administration, and SCIM 2.0 user provisioning. Interaction ingestion also runs through out-of-the-box connectors for Genesys Cloud, Amazon Connect, NICE CXone, Five9, Vonage Contact Center and Talkdesk, plus Salesforce/MuleSoft conversation enrichment and SFTP batch delivery. Authentication is OAuth 2.0 client credentials against an OpenID Connect provider, with separate production and experimental (staging) hosts.
finops:
- has_sources: true
  method: derived
  name: Authenticx Finops
  primary_unit: ''
  service_category: ''
  slug: authenticx-finops
  template: true
image: https://files.readme.io/e7477e0-small-authenticx-logo-black.png
layout: provider
modified: '2026-08-14'
name: Authenticx
nav: Providers
network: true
overview: 'Authenticx publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 19 APIs, including Agent API, Conversations API, Evaluations API, and 16 more. Tagged areas include Conversation Intelligence, Healthcare, Speech Analytics, Contact Center, and Customer Experience.


  The Authenticx catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Authenticx''s developer surface includes documentation, API reference, getting-started guide, engineering blog, authentication, sandbox, and 32 more developer resources.'
plans:
- name: Authenticx Plans Pricing
  plan_count: 0
  slug: authenticx-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 0
  name: Authenticx Rate Limits
  slug: authenticx-rate-limits
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Authenticx API Rules
  rule_count: 52
  severity_counts:
    error: 42
    hint: 0
    info: 5
    warn: 5
  slug: authenticx-rules
scopes:
- name: Authenticx Scopes
  scope_count: 1
  slug: authenticx-scopes
  summary_line: 1 scope · clientCredentials
score:
  band: developing
  composite: 52.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.82
      facet: regulatory
      mean: 12.1
      score: 30.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.91
  coverage:
    artifact_dirs: 40
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 31.8
    contract_quality: 69.8
    developer_ergonomics: 45.9
    discoverability: 73.2
    operational_transparency: 11.9
  previous_composite: 52.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 19
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/authenticx/authenticx-2026-08-07T161942.png
security:
- kind: authentication
  name: Authenticx Authentication
  slug: authenticx-authentication
  summary_line: oauth2/openIdConnect · 1 scheme
- kind: domain-security
  name: Authenticx Domain Security
  slug: authenticx-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Authenticx Trust Center
  slug: authenticx-trust-center
  summary_line: SOC 2 Type I & II, HIPAA, GDPR, CCPA
skill_count: 3
skills:
- name: Reconcile Authenticx pharmacovigilance and model results with a downstream safety system
  slug: authenticx-pharmacovigilance-reconciliation
  url: https://artifacts.apis.io/authenticx/skills/authenticx-pharmacovigilance-reconciliation.md
- name: Provision Authenticx users, agents, roles and hierarchy
  slug: authenticx-provision-users-and-hierarchy
  url: https://artifacts.apis.io/authenticx/skills/authenticx-provision-users-and-hierarchy.md
- name: Upload a conversation to Authenticx and retrieve its insights
  slug: authenticx-upload-and-retrieve-insights
  url: https://artifacts.apis.io/authenticx/skills/authenticx-upload-and-retrieve-insights.md
slug: authenticx
tags:
- Conversation Intelligence
- Healthcare
- Speech Analytics
- Contact Center
- Customer Experience
- Quality Assurance
- Pharmacovigilance
- Patient Experience
- Transcription
- Life Sciences
- SCIM
- OAuth
- Authentication
website: https://authenticx.com/
---
