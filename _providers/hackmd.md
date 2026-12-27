---
access_model:
  confidence: high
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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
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
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 43.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 29
  human_in_the_loop: 0
  name: HackMD Agentic Access
  operation_count: 59
  slug: hackmd-agentic-access
  summary_line: 59 operations · 29 acting
api_count: 1
apis:
- baseURL: https://api.hackmd.io/v1
  baseurl_source: declared
  description: Operations related to user's note history.
  name: HackMD History API
  phrasing_intents:
  - id: GetHistory
    intent: Get my note history
    question: What changes have been made to my notes recently?
  phrasing_ops: 1
  slug: hackmd-history-api
- baseURL: https://api.hackmd.io/v1
  baseurl_source: declared
  description: Operations to retrieve user profile information.
  name: HackMD Profile API
  phrasing_intents:
  - id: GetMe
    intent: Get my own profile
    question: What profile information is stored for the user I'm signed in as?
  phrasing_ops: 1
  slug: hackmd-profile-api
- baseURL: https://api.hackmd.io/v1
  baseurl_source: declared
  description: Operations related to folders within a team.
  name: HackMD Team Folders API
  phrasing_intents:
  - id: ListTeamFolders
    intent: List folders in a team workspace
    question: What folders exist in my team workspace?
  - id: CreateTeamFolder
    intent: Create a folder in a team workspace
    question: How do I create a new folder in a team workspace?
  - id: GetTeamFolderOrder
    intent: Get my folder order in a team workspace
    question: What order do my folders appear in a team workspace?
  - id: UpdateTeamFolderOrder
    intent: Reorder folders in a team workspace
    question: How do I change the order of folders in a team workspace?
  - id: GetTeamFolder
    intent: Get a folder in a team workspace
    question: What are the details of one folder in a team workspace?
  - id: UpdateTeamFolder
    intent: Update a folder in a team workspace
    question: How do I rename or move a folder in a team workspace?
  - id: DeleteTeamFolder
    intent: Delete a folder in a team workspace
    question: How do I delete a folder from a team workspace?
  phrasing_ops: 7
  slug: hackmd-team-folders-api
- baseURL: https://api.hackmd.io/v1
  baseurl_source: declared
  description: Operations related to notes within a team.
  name: HackMD Team Notes API
  phrasing_intents:
  - id: ListTeamNotes
    intent: List a team's notes
    question: What notes exist in a team's space?
  - id: CreateTeamNote
    intent: Create a team note
    question: How do I add a new note to a team document in HackMD?
  - id: GetTeamNote
    intent: Get a team note
    question: How do I read the content of one note in a team?
  - id: UpdateTeamNote
    intent: Update a team note
    question: How do I change the title or content of a team note?
  - id: DeleteTeamNote
    intent: Delete a team note
    question: How do I delete a note from a team?
  phrasing_ops: 5
  slug: hackmd-team-notes-api
- baseURL: https://api.hackmd.io/v1
  baseurl_source: declared
  description: Operations related to user teams.
  name: HackMD Teams API
  phrasing_intents:
  - id: ListTeams
    intent: List the teams I belong to
    question: Which teams is my HackMD account a member of?
  phrasing_ops: 1
  slug: hackmd-teams-api
- baseURL: https://api.hackmd.io/v1
  baseurl_source: declared
  description: Operations for listing and restoring trashed notes.
  name: HackMD Trash API
  phrasing_intents:
  - id: ListTrash
    intent: List my trashed notes
    question: Which notes have I deleted from my personal workspace?
  - id: BatchRestore
    intent: Restore several notes from trash at once
    question: Can I bring back many deleted notes in one request?
  - id: RestoreNote
    intent: Restore one note from trash
    question: How do I undelete a single note I moved to trash?
  - id: ListTeamTrash
    intent: List a team's trashed notes
    question: Which notes were deleted in a team workspace?
  phrasing_ops: 4
  slug: hackmd-trash-api
- baseURL: https://api.hackmd.io/v1
  baseurl_source: declared
  description: Operations related to a user's personal folders.
  name: HackMD User Folders API
  phrasing_intents:
  - id: ListFolders
    intent: List my folders
    question: What folders exist in my HackMD workspace?
  - id: CreateFolder
    intent: Create a folder
    question: How do I create a new folder in my workspace?
  - id: GetFolderOrder
    intent: Get my folder order
    question: In what order do my folders appear?
  - id: UpdateFolderOrder
    intent: Set my folder order
    question: How do I change the order my folders appear in?
  - id: GetFolder
    intent: Get a folder
    question: What are the details of one folder?
  - id: UpdateFolder
    intent: Update a folder
    question: How do I rename or move a folder?
  - id: DeleteFolder
    intent: Delete a folder
    question: How do I delete a folder?
  phrasing_ops: 7
  slug: hackmd-user-folders-api
- baseURL: https://api.hackmd.io/v1
  baseurl_source: declared
  description: Operations related to a user's personal notes.
  name: HackMD User Notes API
  phrasing_intents:
  - id: ListNotes
    intent: List my notes
    question: What notes have I saved in HackMD?
  - id: CreateNote
    intent: Create a new note
    question: How do I create a blank note?
  - id: GetNote
    intent: Get one note
    question: How do I read the content of a single note?
  - id: DeleteNote
    intent: Delete a note
    question: How do I delete a note I no longer need?
  - id: UpdateNote
    intent: Update a note's content or permissions
    question: How do I change the content of an existing note?
  - id: UploadNoteImage
    intent: Upload an image to a note
    question: How do I add an image to a note?
  phrasing_ops: 6
  slug: hackmd-user-notes-api
- baseURL: https://api.hackmd.io/v1
  baseurl_source: declared
  description: Operations for reading and resolving note comments.
  name: HackMD Comments API
  phrasing_intents:
  - id: ListNoteComments
    intent: List comments on a note
    question: What comments have been left on a HackMD note?
  - id: GetNoteComment
    intent: Get one comment or reply
    question: Can I fetch a single comment from a note?
  - id: ResolveNoteComment
    intent: Mark a comment as resolved
    question: How do I mark a comment on a note as resolved?
  - id: UnresolveNoteComment
    intent: Unresolve a comment
    question: Can I reopen a comment that was resolved?
  phrasing_ops: 4
  slug: hackmd-comments-api
- baseURL: https://api.hackmd.io/v1
  baseurl_source: declared
  description: Operations for managing webhooks in a team workspace.
  name: HackMD Team Webhooks API
  phrasing_intents:
  - id: ListTeamWebhooks
    intent: List a team's webhooks
    question: Which webhooks are configured in my team workspace?
  - id: CreateTeamWebhook
    intent: Create a team webhook
    question: How do I send team activity to a Slack channel with a webhook?
  - id: GetTeamWebhook
    intent: Get a team webhook
    question: What URL and scope does a specific team webhook use?
  - id: UpdateTeamWebhook
    intent: Update a team webhook
    question: Can I change the URL or name of an existing team webhook?
  - id: DeleteTeamWebhook
    intent: Delete a team webhook
    question: How do I stop a team webhook from receiving events?
  - id: PingTeamWebhook
    intent: Send a test delivery to a team webhook
    question: Can I test that a team webhook is receiving events?
  - id: ListTeamWebhookDeliveries
    intent: List a team webhook's deliveries
    question: Which events has a team webhook delivered?
  - id: ExportTeamWebhookDeliveries
    intent: Export a team webhook's deliveries
    question: Can I download a team webhook's deliveries as JSON?
  phrasing_ops: 9
  slug: hackmd-team-webhooks-api
- baseURL: https://api.hackmd.io/v1
  baseurl_source: declared
  description: Operations for listing, retrieving, comparing, creating, and updating note versions.
  name: HackMD Versions API
  phrasing_intents:
  - id: ListVersions
    intent: List saved versions of a note
    question: Which saved versions exist for a HackMD note?
  - id: CreateVersion
    intent: Name a saved version of a note
    question: How do I save the current live content of a note as a named version?
  - id: UpdateVersion
    intent: Update metadata of a named version
    question: Can I change the metadata of a version I already named?
  - id: CompareVersions
    intent: Compare two note versions
    question: How do I compare two saved versions of a note?
  - id: GetVersion
    intent: Get one saved version of a note
    question: Can I fetch the reconstructed content of a saved version?
  phrasing_ops: 5
  slug: hackmd-versions-api
- baseURL: https://api.hackmd.io/v1
  baseurl_source: declared
  description: Operations for managing webhooks in a personal workspace.
  name: HackMD Webhooks API
  phrasing_intents:
  - id: ListWebhooks
    intent: List my workspace webhooks
    question: Which webhooks are set up in my HackMD workspace?
  - id: CreateWebhook
    intent: Create a webhook
    question: How do I get HackMD to send edit events to my server?
  - id: GetWebhook
    intent: Get a webhook
    question: What URL and scope does a specific webhook use?
  - id: UpdateWebhook
    intent: Update a webhook
    question: Can I deactivate a webhook without deleting it?
  - id: DeleteWebhook
    intent: Delete a webhook
    question: How do I stop a webhook from firing?
  - id: PingWebhook
    intent: Send a test delivery to a webhook
    question: Can I test that my webhook URL is receiving events?
  - id: ListWebhookDeliveries
    intent: List a webhook's deliveries
    question: Which events has a webhook already delivered?
  - id: ExportWebhookDeliveries
    intent: Export a webhook's deliveries
    question: Can I download all deliveries from a webhook as JSON?
  phrasing_ops: 9
  slug: hackmd-webhooks-api
artifact_total: 67
collections:
- collection_type: open
  name: HackMD Open History API
  slug: open-hackmd-history-api
- collection_type: open
  name: HackMD Open History Profile API
  slug: open-hackmd-profile-api
- collection_type: open
  name: HackMD Open History Team Folders API
  slug: open-hackmd-team-folders-api
- collection_type: open
  name: HackMD Open History Team Notes API
  slug: open-hackmd-team-notes-api
- collection_type: open
  name: HackMD Open History Teams API
  slug: open-hackmd-teams-api
- collection_type: open
  name: HackMD Open History Trash API
  slug: open-hackmd-trash-api
- collection_type: open
  name: HackMD Open History User Folders API
  slug: open-hackmd-user-folders-api
- collection_type: open
  name: HackMD Open History User Notes API
  slug: open-hackmd-user-notes-api
common:
- group: agent
  href: https://artifacts.apis.io/hackmd/agentic-access/hackmd-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hackmd-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/hackmd/finops/hackmd-finops.yml
  title: ''
  type: FinOps
  url: finops/hackmd-finops.yml
- group: design
  href: https://artifacts.apis.io/hackmd/rules/hackmd-rules.yml
  title: ''
  type: Spectral
  url: rules/hackmd-rules.yml
- group: design
  href: https://artifacts.apis.io/hackmd/json-ld/hackmd-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/hackmd-context.jsonld
- group: design
  href: https://artifacts.apis.io/hackmd/vocabulary/hackmd-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hackmd-vocabulary.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.hackmd.io/
- group: other
  href: https://artifacts.apis.io/hackmd/hosts/hackmd-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/hackmd-hosts.yml
- group: build
  href: https://artifacts.apis.io/hackmd/integrations/hackmd-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/hackmd-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/hackmd/vendors/hackmd-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/hackmd-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://hackmd.io/@hackmd/news
- group: company
  title: ''
  type: Website
  url: https://hackmd.io
- group: auth
  href: https://artifacts.apis.io/hackmd/security/hackmd-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/hackmd-trust-center.yml
- group: other
  href: https://artifacts.apis.io/hackmd/capabilities/hackmd-capability-edges.yml
  title: HackMD Business Capability Map
  type: X-CapabilityMap
  url: capabilities/hackmd-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/hackmd/plans/hackmd-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hackmd-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://hackmd.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://hackmd.io/@docs/developer-portal
- group: docs
  title: ''
  type: Documentation
  url: https://hackmd.io/@docs/developer-portal
- group: docs
  title: ''
  type: APIReference
  url: https://api.hackmd.io/v1/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://hackmd.io/@docs/how-to-issue-an-api-token
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/hackmdio
- group: company
  title: ''
  type: Blog
  url: https://hackmd.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://hackmd.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://hackmd.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hackmd.io/s/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hackmd.io/s/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.hackmd.io/
- group: operate
  href: https://artifacts.apis.io/hackmd/changelog/hackmd-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/hackmd-changelog.yml
- group: auth
  href: https://artifacts.apis.io/hackmd/authentication/hackmd-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hackmd-authentication.yml
- group: other
  href: https://artifacts.apis.io/hackmd/overlays/hackmd-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/hackmd-openapi-overlay.yaml
- group: build
  href: https://artifacts.apis.io/hackmd/cli/hackmd-cli.yml
  title: ''
  type: CLI
  url: cli/hackmd-cli.yml
- group: agent
  href: https://artifacts.apis.io/hackmd/mcp/hackmd-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/hackmd-mcp.yml
- group: agent
  href: https://artifacts.apis.io/hackmd/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/hackmd/llms/hackmd-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hackmd-llms.txt
- group: agent
  href: https://artifacts.apis.io/hackmd/well-known/hackmd-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hackmd-well-known.yml
- group: other
  href: https://artifacts.apis.io/hackmd/well-known/hackmd-api-catalog.json
  title: ''
  type: APICatalog
  url: well-known/hackmd-api-catalog.json
- group: design
  href: https://artifacts.apis.io/hackmd/conventions/hackmd-conventions.yml
  title: ''
  type: Conventions
  url: conventions/hackmd-conventions.yml
- group: design
  href: https://artifacts.apis.io/hackmd/errors/hackmd-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/hackmd-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/hackmd/rate-limits/hackmd-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/hackmd-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/hackmd/lifecycle/hackmd-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/hackmd-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/hackmd/data-model/hackmd-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hackmd-data-model.yml
- group: design
  href: https://artifacts.apis.io/hackmd/conformance/hackmd-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hackmd-conformance.yml
- group: auth
  href: https://artifacts.apis.io/hackmd/security/hackmd-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hackmd-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/hackmd/terms/hackmd-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/hackmd-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/hackmd/privacy/hackmd-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hackmd-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/hackmd/eligibility/hackmd-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/hackmd-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/hackmd/ai-preferences/hackmd-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/hackmd-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/hackmd/data-license/hackmd-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/hackmd-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/hackmdio/hackmd-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/hackmdio/hackmd-mcp-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/hackmdio/cursor-plugin
created: '2026-07-17'
description: HackMD is a real-time collaborative Markdown editor and knowledge base for individuals and teams. Multiple people can co-edit a Markdown document live, organize notes into folders and team workspaces, and publish them as web pages, slide decks or books. HackMD exposes a v1 REST API at api.hackmd.io that lets developers programmatically create, read, update and delete personal and team notes, manage folders and folder ordering, upload image attachments, restore notes from trash, and read the current user profile and view history. The API authenticates with a personal access token sent as an HTTP bearer credential, is described by a published OpenAPI 3.0 specification and Swagger UI, ships an official Node.js/TypeScript client (@hackmd/api) and command-line interface, and advertises its full developer surface through an RFC 9727 api-catalog. HackMD is a Techstars-backed company.
finops:
- has_sources: true
  method: derived
  name: HackMD Finops
  primary_unit: team
  service_category: ''
  slug: hackmd-finops
  template: false
image: https://hackmd.io/favicon.png
json_schemas:
- name: ApiCommentDetail
  property_count: 0
  slug: hackmd-api-comment-detail
- name: ApiCommentResolutionResponse
  property_count: 2
  slug: hackmd-api-comment-resolution-response
- name: ApiFolderOrder
  property_count: 0
  slug: hackmd-api-folder-order
- name: ApiFolder
  property_count: 8
  slug: hackmd-api-folder
- name: ApiNoteFeatures
  property_count: 2
  slug: hackmd-api-note-features
- name: ApiTrashNote
  property_count: 9
  slug: hackmd-api-trash-note
- name: ApiWebhookDelivery
  property_count: 11
  slug: hackmd-api-webhook-delivery
- name: ApiWebhook
  property_count: 11
  slug: hackmd-api-webhook
- name: BatchRestoreTrashBody
  property_count: 1
  slug: hackmd-batch-restore-trash-body
- name: CommentPermissionType
  property_count: 0
  slug: hackmd-comment-permission-type
- name: CompareNoteVersions
  property_count: 1
  slug: hackmd-compare-note-versions
- name: CreateApiWebhookBody
  property_count: 4
  slug: hackmd-create-api-webhook-body
- name: CreateNoteMultiStatusResponse
  property_count: 2
  slug: hackmd-create-note-multi-status-response
- name: CreateNoteVersionBody
  property_count: 3
  slug: hackmd-create-note-version-body
- name: CreateTeamFolderBody
  property_count: 5
  slug: hackmd-create-team-folder-body
- name: CreateUserFolderBody
  property_count: 5
  slug: hackmd-create-user-folder-body
- name: GetNoteComments
  property_count: 2
  slug: hackmd-get-note-comments
- name: GetNoteVersions
  property_count: 2
  slug: hackmd-get-note-versions
- name: GetUserHistory
  property_count: 0
  slug: hackmd-get-user-history
- name: NoteImageUploadResponse
  property_count: 1
  slug: hackmd-note-image-upload-response
- name: NoteType
  property_count: 19
  slug: hackmd-note-type
- name: NoteVersionMetadata
  property_count: 8
  slug: hackmd-note-version-metadata
- name: NoteVersion
  property_count: 9
  slug: hackmd-note-version
- name: PaginatedResponse_ApiWebhookDelivery_
  property_count: 2
  slug: hackmd-paginated-response-api-webhook-delivery
- name: SingleNote
  property_count: 20
  slug: hackmd-single-note
- name: SuggestEditPermissionType
  property_count: 0
  slug: hackmd-suggest-edit-permission-type
- name: Team
  property_count: 9
  slug: hackmd-team
- name: TrashBatchOperationResponse
  property_count: 0
  slug: hackmd-trash-batch-operation-response
- name: UpdateApiWebhookBody
  property_count: 3
  slug: hackmd-update-api-webhook-body
- name: UpdateFolderOrderBody
  property_count: 1
  slug: hackmd-update-folder-order-body
- name: UpdateNoteVersionBody
  property_count: 0
  slug: hackmd-update-note-version-body
- name: UpdateTeamFolderBody
  property_count: 5
  slug: hackmd-update-team-folder-body
- name: UpdateUserFolderBody
  property_count: 5
  slug: hackmd-update-user-folder-body
- name: User
  property_count: 8
  slug: hackmd-user
jsonld:
- class_count: 69
  name: Hackmd Context
  property_count: 114
  slug: hackmd-context
layout: provider
modified: '2026-07-19'
name: HackMD
nav: Providers
network: true
overview: 'HackMD publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including History API, Profile API, Team Folders API, and 9 more. Tagged areas include Company, Markdown, Collaboration, Documentation, and Note Taking.


  The HackMD catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  HackMD''s developer surface includes documentation, API reference, getting-started guide, engineering blog, pricing, signup flow, changelog, and 43 more developer resources.'
plans:
- name: HackMD Plans Pricing
  plan_count: 3
  slug: hackmd-plans-pricing
- name: HackMD Price Estimates
  plan_count: 0
  slug: hackmd-price-estimates
random_paper: 16
rate_limits:
- limit_count: 2
  name: HackMD Rate Limits
  slug: hackmd-rate-limits
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: HackMD API Rules
  rule_count: 66
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 8
  slug: hackmd-rules
score:
  band: exemplar
  composite: 67.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.74
      facet: regulatory
      mean: 15.1
      score: 26.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 66.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 67.55
  coverage:
    artifact_dirs: 48
    catalog_earned: 85.8
    catalog_earned_first_party: 20.0
    catalog_gap: 29.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 5.9
  facets:
    access_clarity: 95.7
    contract_governance: 22.0
    contract_quality: 69.5
    developer_ergonomics: 62.2
    discoverability: 75.0
    operational_transparency: 57.1
  previous_composite: 61.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 12
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/hackmd/hackmd-2026-07-25T220526.png
security:
- kind: authentication
  name: HackMD Authentication
  slug: hackmd-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: HackMD Domain Security
  slug: hackmd-domain-security
  summary_line: TLSv1.2 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: HackMD Trust Center
  slug: hackmd-trust-center
  summary_line: SOC 2
skill_count: 3
skills:
- name: create-and-publish-note
  slug: hackmd-create-and-publish-note
  url: https://artifacts.apis.io/hackmd/skills/hackmd-create-and-publish-note.md
- name: manage-hackmd-team-notes
  slug: hackmd-manage-team-notes
  url: https://artifacts.apis.io/hackmd/skills/hackmd-manage-team-notes.md
- name: organize-hackmd-notes-with-folders
  slug: hackmd-organize-with-folders
  url: https://artifacts.apis.io/hackmd/skills/hackmd-organize-with-folders.md
slug: hackmd
tags:
- Company
- Markdown
- Collaboration
- Documentation
- Note Taking
- Knowledge Base
- Productivity
- Content
website: https://hackmd.io
---
