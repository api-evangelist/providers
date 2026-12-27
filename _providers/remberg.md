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
  dimensions:
    agent_card: false
    agent_skills: documented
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
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 31.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 64
  human_in_the_loop: 0
  name: Remberg Agentic Access
  operation_count: 115
  slug: remberg-agentic-access
  summary_line: 115 operations · 64 acting
api_count: 12
apis:
- baseURL: https://api.remberg.de
  baseurl_source: declared
  description: The ai-chat API from Remberg — 2 operation(s) for ai-chat.
  name: Remberg AI Chat API
  phrasing_intents:
  - id: AiCopilotCfaController_getAnswer
    intent: Ask an AI copilot a question
    question: Can my AI copilot answer a question using a specific context?
  - id: AiCopilotCfaController_provideFeedback
    intent: Rate an AI answer
    question: How do I tell the AI copilot whether an answer was good or bad?
  phrasing_ops: 2
  slug: remberg-ai-chat-api
- baseURL: https://api.remberg.de
  baseurl_source: declared
  description: The asset-status-signals API from Remberg — 5 operation(s) for asset-status-signals.
  name: Remberg Asset Status Signals API
  phrasing_intents:
  - id: /v2/assets/{id}/status-signals_post
    intent: Create a status signal for an asset by ID
    question: How do I report a warning or stopped state on an asset using its internal ID?
  - id: /v2/assets/{id}/status-signals_get
    intent: List status signals for an asset by ID
    question: What status signals has a particular asset reported, looked up by its internal ID?
  - id: /v2/assets/number/{assetNumber}/status-signals_post
    intent: Create a status signal for an asset by number
    question: How do I flag an asset as warning or stopped using its asset number?
  - id: /v2/assets/number/{assetNumber}/status-signals_get
    intent: List status signals for an asset by number
    question: What status signals does the asset with a given asset number have?
  - id: /v2/assets/{id}/status-signals/resolve_patch
    intent: Resolve all status signals for an asset by ID
    question: How do I clear all active status signals on an asset using its internal ID?
  - id: /v2/assets/number/{assetNumber}/status-signals/resolve_patch
    intent: Resolve all status signals for an asset by number
    question: How do I resolve all active status signals for an asset using its asset number?
  - id: /v2/assets/status-signals_get
    intent: List status signals across all assets
    question: What status signals exist across my whole asset fleet?
  phrasing_ops: 7
  slug: remberg-asset-status-signals-api
- baseURL: https://api.remberg.de
  baseurl_source: declared
  description: The asset-types API from Remberg — 3 operation(s) for asset-types.
  name: Remberg Asset Types API
  slug: remberg-asset-types-api
- baseURL: https://api.remberg.de
  baseurl_source: declared
  description: The assets API from Remberg — 5 operation(s) for assets.
  name: Remberg Assets API
  phrasing_intents:
  - id: /v2/assets_get
    intent: List assets with filters
    question: Which assets are linked to a particular organization number?
  - id: /v2/assets_post
    intent: Create a new asset
    question: How do I register a new asset in remberg?
  - id: /v2/assets/{id}_get
    intent: Get an asset by its internal ID
    question: How can I look up a single asset using its internal ID?
  - id: /v2/assets/{id}_patch
    intent: Update an asset by its internal ID
    question: How do I change an existing asset's details using its internal ID?
  - id: /v2/assets/{id}_delete
    intent: Delete an asset by its internal ID
    question: How do I permanently remove an asset using its internal ID?
  - id: /v2/assets/number/{assetNumber}_get
    intent: Get an asset by its asset number
    question: How do I find an asset when I only know its asset number?
  - id: /v2/assets/number/{assetNumber}_patch
    intent: Update an asset by its asset number
    question: How do I edit an asset when I only have its asset number?
  - id: /v2/assets/number/{assetNumber}_delete
    intent: Delete an asset by its asset number
    question: How do I permanently delete an asset using its asset number?
  phrasing_ops: 10
  slug: remberg-assets-api
- baseURL: https://api.remberg.de
  baseurl_source: declared
  description: The contacts API from Remberg — 2 operation(s) for contacts.
  name: Remberg Contacts API
  phrasing_intents:
  - id: ContactsCfaController_findOne
    intent: Get a contact by ID
    question: How do I look up one contact's profile by its ID?
  - id: ContactsCfaController_updateOne
    intent: Update a contact's details
    question: How do I change a contact's hourly rates or phone number?
  - id: ContactsCfaController_deleteOne
    intent: Delete a contact and their account
    question: How do I permanently remove a contact and deactivate their remberg account?
  - id: ContactsCfaController_findMany
    intent: List contacts in an organization
    question: How do I list all contacts in one organization?
  - id: ContactsCfaController_createOne
    intent: Add a contact to an organization
    question: How do I add a new person as a contact in an organization?
  phrasing_ops: 5
  slug: remberg-contacts-api
- baseURL: https://api.remberg.de
  baseurl_source: declared
  description: The failure-types API from Remberg — 2 operation(s) for failure-types.
  name: Remberg Failure Types API
  phrasing_intents:
  - id: /v2/assets/failure-types_get
    intent: List all failure types
    question: What failure types are available in my remberg tenant?
  - id: /v2/assets/failure-types_post
    intent: Create a new failure type
    question: How do I add a new failure type in remberg?
  - id: /v2/assets/failure-types/{reference}_patch
    intent: Update an existing failure type
    question: How do I change the label of a failure type I already created?
  - id: /v2/assets/failure-types/{reference}_delete
    intent: Delete a failure type
    question: How do I permanently remove a failure type?
  phrasing_ops: 4
  slug: remberg-failure-types-api
- baseURL: https://api.remberg.de
  baseurl_source: declared
  description: The files API from Remberg — 6 operation(s) for files.
  name: Remberg Files API
  phrasing_intents:
  - id: /v1/files_get
    intent: List files and folders
    question: How do I list the files and folders stored in remberg?
  - id: /v1/files_post
    intent: Upload files
    question: How do I upload a file to remberg?
  - id: /v1/files/resolve_get
    intent: Look up a file or folder by its path
    question: How can I find a file when I only know its folder path and name?
  - id: /v1/files/{id}_get
    intent: Get a file or folder's metadata by id
    question: How do I see the details of a single file when I have its id?
  - id: /v1/files/{id}_patch
    intent: Update a file or folder's metadata
    question: How do I rename a file or folder that already exists?
  - id: /v1/files/{id}_delete
    intent: Delete a file or folder
    question: How do I delete a file from remberg?
  - id: /v1/files/{id}/download_get
    intent: Download a file's contents
    question: How do I download the actual file from remberg?
  - id: /v1/files/folder_post
    intent: Create a folder
    question: How do I create a new folder in remberg?
  phrasing_ops: 9
  slug: remberg-files-api
- baseURL: https://api.remberg.de
  baseurl_source: declared
  description: The forms API from Remberg — 2 operation(s) for forms.
  name: Remberg Forms API
  phrasing_intents:
  - id: /v1/forms_get
    intent: List forms with filters and sorting
    question: Which forms have been finalized within a certain date range?
  - id: /v1/forms/{id}_get
    intent: Get the details of a single form
    question: How can I see the full details of one specific form?
  phrasing_ops: 2
  slug: remberg-forms-api
- baseURL: https://api.remberg.de
  baseurl_source: declared
  description: The inventories API from Remberg — 4 operation(s) for inventories.
  name: Remberg Inventories API
  phrasing_intents:
  - id: /v2/parts/{partTypeId}/inventories/storage/{storageAssetId}_get
    intent: Get a part's stock at a storage asset by ID
    question: How much of a given part is in a specific storage location, looked up by internal IDs?
  - id: /v2/parts/{partTypeId}/inventories/storage/{storageAssetId}_post
    intent: Set a part's target stock at a storage asset by ID
    question: How do I set the stock level of a part at a specific storage asset using internal IDs?
  - id: /v2/parts/number/{partNumber}/inventories/storage/number/{storageAssetNumber}_get
    intent: Get a part's stock at a storage asset by number
    question: How much of a part is in a storage asset when I only know the part number and storage asset number?
  - id: /v2/parts/number/{partNumber}/inventories/storage/number/{storageAssetNumber}_post
    intent: Set a part's stock at a storage asset by number
    question: How do I set the stock level of a part at a storage asset using the part number and storage asset number?
  - id: /v2/parts/{partTypeId}/inventories_get
    intent: List all inventories of a part by part ID
    question: Where is a given part stocked across all storage locations, looked up by its internal ID?
  - id: /v2/parts/number/{partNumber}/inventories_get
    intent: List all inventories of a part by part number
    question: Which storage locations hold a part when I only know its part number?
  phrasing_ops: 6
  slug: remberg-inventories-api
- baseURL: https://api.remberg.de
  baseurl_source: declared
  description: The organizations API from Remberg — 4 operation(s) for organizations.
  name: Remberg Organizations API
  phrasing_intents:
  - id: OrganizationsCfaController_findOneByOrganizationNumber
    intent: Look up an organization by its number
    question: How do I find an organization when I only have its organization number?
  - id: OrganizationsCfaController_updateOneByOrganizationNumber
    intent: Update an organization by its number
    question: How do I change the name or email of an organization when I only have its organization number?
  - id: OrganizationsCfaController_deleteOneByOrganizationNumber
    intent: Delete an organization by its number
    question: How do I permanently delete an organization when I only know its organization number?
  - id: OrganizationsCfaController_findOneById
    intent: Look up an organization by ID
    question: How do I fetch an organization's details when I have its unique ID?
  - id: OrganizationsCfaController_updateOneById
    intent: Update an organization by ID
    question: How do I change an organization's website or language when I only have its ID?
  - id: OrganizationsCfaController_deleteOneById
    intent: Delete an organization by ID
    question: How do I permanently delete an organization when I only have its unique ID?
  - id: OrganizationsCfaController_findMany
    intent: List organizations
    question: Which organizations were created within a date range?
  - id: OrganizationsCfaController_createOne
    intent: Create an organization
    question: How do I create a new organization with a name and email?
  phrasing_ops: 9
  slug: remberg-organizations-api
- baseURL: https://api.remberg.de
  baseurl_source: declared
  description: The part-stock-changes API from Remberg — 2 operation(s) for part-stock-changes.
  name: Remberg Part Stock Changes API
  phrasing_intents:
  - id: /v2/parts/{partTypeId}/stock-changes_get
    intent: List stock changes for a part by its ID
    question: What inventory movements have been recorded for a part when I know its internal ID?
  - id: /v2/parts/number/{partNumber}/stock-changes_get
    intent: List stock changes for a part by its part number
    question: How do I see the stock history of a part when I only have its part number?
  phrasing_ops: 2
  slug: remberg-part-stock-changes-api
- baseURL: https://api.remberg.de
  baseurl_source: declared
  description: The parts API from Remberg — 3 operation(s) for parts.
  name: Remberg Parts API
  phrasing_intents:
  - id: /v2/parts_get
    intent: List and filter parts
    question: How do I get a paginated list of all parts in remberg?
  - id: /v2/parts_post
    intent: Create a new part
    question: How do I add a new part to my catalog?
  - id: /v2/parts/{id}_get
    intent: Get a part by its internal ID
    question: How do I look up a single part using its internal ID?
  - id: /v2/parts/{id}_patch
    intent: Update a part by its internal ID
    question: How do I change the details of a part when I know its internal ID?
  - id: /v2/parts/number/{partNumber}_get
    intent: Get a part by its part number
    question: How do I find a part when I only have its part number?
  - id: /v2/parts/number/{partNumber}_patch
    intent: Update a part by its part number
    question: How do I edit a part using its part number instead of its ID?
  phrasing_ops: 6
  slug: remberg-parts-api
- baseURL: https://api.remberg.de
  baseurl_source: declared
  description: The procedure-templates API from Remberg — 1 operation(s) for procedure-templates.
  name: Remberg Procedure Templates API
  phrasing_intents:
  - id: /v1/procedures/templates_get
    intent: List procedure templates
    question: How do I get a list of all my procedure templates in remberg?
  phrasing_ops: 1
  slug: remberg-procedure-templates-api
- baseURL: https://api.remberg.de
  baseurl_source: declared
  description: The tickets API from Remberg — 4 operation(s) for tickets.
  name: Remberg Tickets API
  phrasing_intents:
  - id: /v2/tickets/categories_get
    intent: Show the ticket category tree
    question: What ticket categories are available for my tenant?
  - id: /v2/tickets_get
    intent: List and filter tickets
    question: How do I list all open tickets in remberg?
  - id: /v2/tickets_post
    intent: Create a new ticket
    question: How do I create a new ticket?
  - id: /v2/tickets/{id}/conversations_get
    intent: Get a ticket's conversation history
    question: How can I see the email messages exchanged on a ticket?
  - id: /v2/tickets/{id}_get
    intent: Retrieve a single ticket
    question: How do I look up the details of one ticket by its ID?
  - id: /v2/tickets/{id}_patch
    intent: Update an existing ticket
    question: How do I change the status of an existing ticket?
  - id: /v2/tickets/{id}_delete
    intent: Delete a ticket permanently
    question: How do I permanently delete a ticket?
  phrasing_ops: 7
  slug: remberg-tickets-api
- baseURL: https://api.remberg.de
  baseurl_source: declared
  description: The user-groups API from Remberg — 1 operation(s) for user-groups.
  name: Remberg User Groups API
  phrasing_intents:
  - id: /v1/users/groups_get
    intent: List user groups
    question: How do I get a list of all the user groups in my remberg account?
  phrasing_ops: 1
  slug: remberg-user-groups-api
- baseURL: https://api.remberg.de
  baseurl_source: declared
  description: The user-roles API from Remberg — 1 operation(s) for user-roles.
  name: Remberg User Roles API
  phrasing_intents:
  - id: /v1/users/roles_get
    intent: List assignable user roles
    question: Which user roles can I assign to people in my remberg tenant?
  phrasing_ops: 1
  slug: remberg-user-roles-api
- baseURL: https://api.remberg.de
  baseurl_source: declared
  description: The users API from Remberg — 3 operation(s) for users.
  name: Remberg Users API
  phrasing_intents:
  - id: /v1/users_get
    intent: List and search internal users
    question: How do I list all internal users in my remberg tenant?
  - id: /v1/users_post
    intent: Create a new internal user
    question: How do I add a new internal user to my remberg tenant?
  - id: /v1/users/{id}_get
    intent: Retrieve a single user by ID
    question: How can I look up one specific internal user by their ID?
  - id: /v1/users/{id}_patch
    intent: Update an existing user's details
    question: How do I change an existing user's role or job position?
  - id: /v1/users/{id}/invite_post
    intent: Send or resend a user's activation invite
    question: How do I resend an activation invite whose link has expired?
  phrasing_ops: 5
  slug: remberg-users-api
- baseURL: https://api.remberg.de
  baseurl_source: declared
  description: The work-orders API from Remberg — 12 operation(s) for work-orders.
  name: Remberg Work Orders API
  phrasing_intents:
  - id: /v2/work-orders_get
    intent: List work orders with filters
    question: Which work orders were created or updated after a certain date?
  - id: /v2/work-orders_post
    intent: Create a work order
    question: How do I create a new work order in remberg?
  - id: /v2/work-orders/{id}_get
    intent: Get a work order by its internal ID
    question: How can I look up a single work order using its internal ID?
  - id: /v2/work-orders/{id}_patch
    intent: Update a work order by internal ID
    question: How do I change the subject or status of an existing work order by its internal ID?
  - id: /v2/work-orders/{id}_delete
    intent: Delete a work order by internal ID
    question: How do I permanently remove a work order using its internal ID?
  - id: /v2/work-orders/erp/{externalReference}_get
    intent: Get a work order by its ERP reference
    question: How do I find a work order using its ERP reference?
  - id: /v2/work-orders/erp/{externalReference}_patch
    intent: Update a work order by its ERP reference
    question: How do I update a work order when I only know its ERP reference?
  - id: /v2/work-orders/erp/{externalReference}_delete
    intent: Delete a work order by its ERP reference
    question: How do I permanently delete a work order using its ERP reference?
  phrasing_ops: 19
  slug: remberg-work-orders-api
- baseURL: https://api.remberg.de
  baseurl_source: declared
  description: The work-requests API from Remberg — 7 operation(s) for work-requests.
  name: Remberg Work Requests API
  slug: remberg-work-requests-api
artifact_total: 51
asyncapis:
- description: ''
  name: Remberg Events Webhooks
  slug: remberg-events-webhooks
collections:
- collection_type: open
  name: AI ai-chat API
  slug: open-remberg-ai-chat-api
- collection_type: open
  name: AI ai-chat asset-status-signals API
  slug: open-remberg-asset-status-signals-api
- collection_type: open
  name: AI ai-chat asset-types API
  slug: open-remberg-asset-types-api
- collection_type: open
  name: AI ai-chat assets API
  slug: open-remberg-assets-api
- collection_type: open
  name: AI ai-chat contacts API
  slug: open-remberg-contacts-api
- collection_type: open
  name: AI ai-chat failure-types API
  slug: open-remberg-failure-types-api
- collection_type: open
  name: AI ai-chat files API
  slug: open-remberg-files-api
- collection_type: open
  name: AI ai-chat forms API
  slug: open-remberg-forms-api
- collection_type: open
  name: AI ai-chat inventories API
  slug: open-remberg-inventories-api
- collection_type: open
  name: AI ai-chat organizations API
  slug: open-remberg-organizations-api
- collection_type: open
  name: AI ai-chat part-stock-changes API
  slug: open-remberg-part-stock-changes-api
- collection_type: open
  name: AI ai-chat parts API
  slug: open-remberg-parts-api
- collection_type: open
  name: AI ai-chat procedure-templates API
  slug: open-remberg-procedure-templates-api
- collection_type: open
  name: AI ai-chat tickets API
  slug: open-remberg-tickets-api
- collection_type: open
  name: AI ai-chat user-groups API
  slug: open-remberg-user-groups-api
- collection_type: open
  name: AI ai-chat user-roles API
  slug: open-remberg-user-roles-api
- collection_type: open
  name: AI ai-chat users API
  slug: open-remberg-users-api
- collection_type: open
  name: AI ai-chat work-orders API
  slug: open-remberg-work-orders-api
- collection_type: open
  name: AI ai-chat work-requests API
  slug: open-remberg-work-requests-api
common:
- group: commercial
  href: https://artifacts.apis.io/remberg/plans/remberg-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/remberg-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/remberg/capabilities/remberg-capability-edges.yml
  title: Remberg Business Capability Map
  type: CapabilityMap
  url: capabilities/remberg-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/remberg/overlays/remberg-ai-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/remberg-ai-overlay.yaml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.remberg.de/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.remberg.de/docs
- group: docs
  title: ''
  type: APIReference
  url: https://developers.remberg.de/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.remberg.de/docs/getting-started
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.remberg.de/en/
- group: company
  title: ''
  type: Blog
  url: https://remberg.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://remberg.com/pricing
- group: company
  title: ''
  type: Website
  url: https://remberg.com
- group: auth
  href: https://artifacts.apis.io/remberg/authentication/remberg-authentication.yml
  title: ''
  type: Authentication
  url: authentication/remberg-authentication.yml
- group: docs
  title: ''
  type: OpenAPI
  url: https://developers.remberg.de/openapi
- group: design
  href: https://artifacts.apis.io/remberg/conventions/remberg-conventions.yml
  title: ''
  type: Conventions
  url: conventions/remberg-conventions.yml
- group: operate
  href: https://artifacts.apis.io/remberg/rate-limits/remberg-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/remberg-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/remberg/errors/remberg-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/remberg-problem-types.yml
- group: design
  href: https://artifacts.apis.io/remberg/lifecycle/remberg-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/remberg-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.remberg.de
- group: design
  href: https://artifacts.apis.io/remberg/asyncapi/remberg-events-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/remberg-events-webhooks.yml
- group: design
  href: https://artifacts.apis.io/remberg/data-model/remberg-data-model.yml
  title: ''
  type: DataModel
  url: data-model/remberg-data-model.yml
- group: design
  href: https://artifacts.apis.io/remberg/conformance/remberg-conformance.yml
  title: ''
  type: Conformance
  url: conformance/remberg-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://remberg.com/trust
- group: auth
  href: https://artifacts.apis.io/remberg/security/remberg-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/remberg-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/remberg/security/remberg-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/remberg-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/remberg/well-known/remberg-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/remberg-well-known.yml
- group: agent
  href: https://artifacts.apis.io/remberg/llms/remberg-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/remberg-llms.txt
- group: agent
  href: https://artifacts.apis.io/remberg/mcp/remberg-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/remberg-mcp.yml
- group: agent
  href: https://artifacts.apis.io/remberg/agentic-access/remberg-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/remberg-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/remberg/skills/remberg-manage-assets.md
  title: ''
  type: AgentSkill
  url: skills/remberg-manage-assets.md
- group: agent
  href: https://artifacts.apis.io/remberg/skills/remberg-manage-work-orders.md
  title: ''
  type: AgentSkill
  url: skills/remberg-manage-work-orders.md
- group: agent
  href: https://artifacts.apis.io/remberg/skills/remberg-sync-organizations-contacts.md
  title: ''
  type: AgentSkill
  url: skills/remberg-sync-organizations-contacts.md
created: '2026-07-17'
description: remberg is a Munich-based B2B SaaS provider of an Intelligent Asset Platform for maintenance, operations, and service — CMMS/EAM/CAFM software used by industrial companies (Vaillant, Remondis, Liqui Moly, SCHUNK, EDEKA, OSRAM) to manage assets, work orders, spare parts, tickets, forms, and preventive maintenance, with an AI Copilot and a lightweight execution layer alongside SAP. remberg exposes a public REST API (api.remberg.de) across Assets, Work Orders, Work Requests, Tickets, Parts, Organizations, Contacts, Users, Files, Forms, Procedures, and AI, with API-key auth, Svix-based webhooks, documented rate limits, and ISO 27001 certification.
finops:
- has_sources: true
  method: derived
  name: Remberg Finops
  primary_unit: user
  service_category: ''
  slug: remberg-finops
  template: false
image: https://cdn.prod.website-files.com/673f38dcff99b6e3a5b731cb/67b82bff96b78efd5092c4e4_main-hero-16-9-de-2-1024x576.png
layout: provider
modified: '2026-07-21'
name: Remberg
nav: Providers
network: true
overview: 'Remberg publishes 12 API contracts, indexed on the [APIs.io](https://apis.io/) network as 19 APIs, including AI Chat API, Asset Status Signals API, Asset Types API, and 16 more. Tagged areas include Maintenance, Asset Management, CMMS, EAM, and Field Service Management.


  The Remberg catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Remberg''s developer surface includes documentation, API reference, getting-started guide, engineering blog, pricing, authentication, and 25 more developer resources.'
plans:
- name: Remberg Plans Pricing
  plan_count: 4
  slug: remberg-plans-pricing
- name: Remberg Price Estimates
  plan_count: 0
  slug: remberg-price-estimates
random_paper: 20
rate_limits:
- limit_count: 2
  name: Remberg Rate Limits
  slug: remberg-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Remberg API Rules
  rule_count: 57
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 6
  slug: remberg-rules
score:
  band: developing
  composite: 52.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.29
      facet: regulatory
      mean: 15.1
      score: 17.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.49
  coverage:
    artifact_dirs: 33
    catalog_earned: 67.5
    catalog_earned_first_party: 20.0
    catalog_gap: 47.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 63.0
    developer_ergonomics: 57.6
    discoverability: 78.6
    operational_transparency: 38.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 52.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 52.6
      total: 19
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
    score: 17.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/remberg/remberg-2026-08-17T081515.png
security:
- kind: authentication
  name: Remberg Authentication
  slug: remberg-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Remberg Domain Security
  slug: remberg-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Remberg Trust Center
  slug: remberg-trust-center
  summary_line: ISO/IEC 27001, GDPR
skill_count: 3
skills:
- name: Manage assets and status signals
  slug: remberg-manage-assets
  url: https://artifacts.apis.io/remberg/skills/remberg-manage-assets.md
- name: Create and track work orders
  slug: remberg-manage-work-orders
  url: https://artifacts.apis.io/remberg/skills/remberg-manage-work-orders.md
- name: Sync organizations and contacts
  slug: remberg-sync-organizations-contacts
  url: https://artifacts.apis.io/remberg/skills/remberg-sync-organizations-contacts.md
slug: remberg
tags:
- Maintenance
- Asset Management
- CMMS
- EAM
- Field Service Management
- Work Orders
- Industrial
- Software-as-a-Service
- Germany
website: https://remberg.com
---
