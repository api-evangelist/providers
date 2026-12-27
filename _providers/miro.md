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
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 54.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 112
  human_in_the_loop: 3
  name: Miro Agentic Access
  operation_count: 197
  slug: miro-agentic-access
  summary_line: 197 operations · 112 acting · 3 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.miro.com/v2
  baseurl_source: declared
  description: The AI Interaction Logs API from Miro — 1 operation(s) for ai interaction logs.
  name: Miro AI Interaction Logs API
  phrasing_intents:
  - id: enterprise-get-ai-interaction-logs
    intent: Get AI interaction logs for an org
    question: Which users interacted with AI features in my organization last month?
  phrasing_ops: 1
  slug: miro-ai-interaction-logs-api
- baseURL: https://api.miro.com/v2
  baseurl_source: declared
  description: The App card items API from Miro — 2 operation(s) for app card items.
  name: Miro App card items API
  phrasing_intents:
  - id: create-app-card-item
    intent: Add an app card to a board
    question: How do I add a custom app card to a Miro board?
  - id: get-app-card-item
    intent: Get an app card item
    question: What title and description does a specific app card have?
  - id: update-app-card-item
    intent: Update an app card item
    question: Can I change the title or style of an existing app card?
  - id: delete-app-card-item
    intent: Delete an app card from a board
    question: How do I remove an app card from a board?
  phrasing_ops: 4
  slug: miro-app-card-items-api
- baseURL: https://api.miro.com/v2
  baseurl_source: declared
  description: The App metrics (experimental) API from Miro — 2 operation(s) for app metrics (experimental).
  name: Miro App metrics (experimental) API
  phrasing_intents:
  - id: get-metrics
    intent: Get usage metrics for an app over a date range
    question: How many times has my app been used each day over a given period?
  - id: get-metrics-total
    intent: Get total usage metrics for an app
    question: How many times has my app been used since it was created?
  phrasing_ops: 2
  slug: miro-app-metrics-experimental-api
- baseURL: https://api.miro.com/v2
  baseurl_source: declared
  description: The Audit Logs API from Miro — 1 operation(s) for audit logs.
  name: Miro Audit Logs API
  phrasing_intents:
  - id: enterprise-get-audit-logs
    intent: Get audit log events
    question: Who changed a board or workspace recently?
  phrasing_ops: 1
  slug: miro-audit-logs-api
- baseURL: https://api.miro.com/v2
  baseurl_source: declared
  description: 'The Board classification: Board level API from Miro — 1 operation(s) for board classification: board level.'
  name: 'Miro Board classification: Board level API'
  phrasing_intents:
  - id: enterprise-dataclassification-board-get
    intent: Get a board's data classification label
    question: What data classification label is set on a board?
  - id: enterprise-dataclassification-board-set
    intent: Set a board's data classification label
    question: How do I label a board with a data classification label?
  phrasing_ops: 2
  slug: miro-board-classification-board-level-api
- baseURL: https://api.miro.com/v2
  baseurl_source: declared
  description: 'The Board classification: Organization level API from Miro — 1 operation(s) for board classification: organization level.'
  name: 'Miro Board classification: Organization level API'
  phrasing_intents:
  - id: enterprise-dataclassification-organization-settings-get
    intent: Get an organization's board classification settings
    question: What board classification settings are configured for my organization?
  phrasing_ops: 1
  slug: miro-board-classification-organization-level-api
- baseURL: https://api.miro.com/v2
  baseurl_source: declared
  description: 'The Board classification: Team level API from Miro — 2 operation(s) for board classification: team level.'
  name: 'Miro Board classification: Team level API'
  phrasing_intents:
  - id: enterprise-dataclassification-team-boards-bulk
    intent: Classify all boards in a team
    question: How do I apply a data classification label to every board in a team?
  - id: enterprise-dataclassification-team-settings-get
    intent: Get a team's board classification settings
    question: What data classification label is set as default for a team?
  - id: enterprise-dataclassification-team-settings-set
    intent: Update a team's board classification settings
    question: How do I turn board classification on or off for a team?
  phrasing_ops: 3
  slug: miro-board-classification-team-level-api
- baseURL: https://api.miro.com/v2
  baseurl_source: declared
  description: The Board Content Logs API from Miro — 1 operation(s) for board content logs.
  name: Miro Board Content Logs API
  phrasing_intents:
  - id: enterprise-board-content-item-logs-fetch
    intent: Export board item content change logs
    question: How do I export every change made to board items in my organization?
  phrasing_ops: 1
  slug: miro-board-content-logs-api
- baseURL: https://api.miro.com/v2
  baseurl_source: declared
  description: The Board Export API from Miro — 6 operation(s) for board export.
  name: Miro Board Export API
  phrasing_intents:
  - id: enterprise-create-board-export
    intent: Export boards to a file
    question: How do I export several boards as PDF or SVG files?
  - id: enterprise-board-export-jobs
    intent: List board export jobs
    question: Which board export jobs have been run in my organization?
  - id: enterprise-board-export-job-status
    intent: Check a board export job's status
    question: Has my board export job finished yet?
  - id: enterprise-board-export-job-results
    intent: Get the results of a board export job
    question: Where are the files from my board export job?
  - id: enterprise-update-board-export-job
    intent: Cancel a board export job
    question: Can I cancel a board export job that is still in progress?
  - id: enterprise-board-export-job-tasks
    intent: List tasks in a board export job
    question: What tasks make up a board export job?
  - id: enterprise-create-board-export-task-export-link
    intent: Create a download link for a board export task
    question: How do I get a download link for one exported board?
  phrasing_ops: 7
  slug: miro-board-export-api
- baseURL: https://api.miro.com/v2
  baseurl_source: declared
  description: The Board members API from Miro — 2 operation(s) for board members.
  name: Miro Board members API
  phrasing_intents:
  - id: share-board
    intent: Invite people to a board
    question: How do I invite someone to collaborate on a board?
  - id: get-board-members
    intent: List members of a board
    question: Who are the members of a board?
  - id: get-specific-board-member
    intent: Get a board member's role
    question: What role does a specific member have on a board?
  - id: update-board-member
    intent: Change a board member's role
    question: How do I make someone a co-owner of a board?
  - id: remove-board-member
    intent: Remove a member from a board
    question: How do I remove someone from a board?
  phrasing_ops: 5
  slug: miro-board-members-api
- baseURL: https://api.miro.com/v2
  baseurl_source: declared
  description: The Boards API from Miro — 2 operation(s) for boards.
  name: Miro Boards API
  phrasing_intents:
  - id: create-board
    intent: Create a board
    question: How do I create a new board?
  - id: get-boards
    intent: List boards
    question: Which boards can my app see?
  - id: copy-board
    intent: Copy a board
    question: How do I duplicate a board?
  - id: get-specific-board
    intent: Get a board
    question: What are the details of one board?
  - id: update-board
    intent: Update a board
    question: How do I rename a board?
  - id: delete-board
    intent: Delete a board
    question: How do I delete a board?
  phrasing_ops: 6
  slug: miro-boards-api
- baseURL: https://api.miro.com/v2
  baseurl_source: declared
  description: The Bulk operations API from Miro — 2 operation(s) for bulk operations.
  name: Miro Bulk operations API
  phrasing_intents:
  - id: create-items
    intent: Create several items on a board in one call
    question: How do I add many shapes, cards and sticky notes to a board at once?
  - id: create-items-in-bulk-using-file-from-device
    intent: Create board items from device files
    question: How do I upload a PDF or image from my own computer onto a Miro board?
  phrasing_ops: 2
  slug: miro-bulk-operations-api
- baseURL: https://api.miro.com/v2
  baseurl_source: declared
  description: The Card items API from Miro — 2 operation(s) for card items.
  name: Miro Card items API
  phrasing_intents:
  - id: create-card-item
    intent: Add a card to a board
    question: How do I add a sticky note card to a Miro board?
  - id: get-card-item
    intent: Get a card on a board
    question: What title and due date does a card on a board have?
  - id: update-card-item
    intent: Update a card on a board
    question: How do I change a card's title or assignee on a board?
  - id: delete-card-item
    intent: Delete a card from a board
    question: How do I remove a card from a board?
  phrasing_ops: 4
  slug: miro-card-items-api
- baseURL: https://api.miro.com/v2
  baseurl_source: declared
  description: The Code widget items (experimental) API from Miro — 3 operation(s) for code widget items (experimental).
  name: Miro Code widget items (experimental) API
  phrasing_intents:
  - id: get-code-widget-items
    intent: List code widgets on a board
    question: What code snippets are on a board?
  - id: create-code-widget-item
    intent: Add a code widget to a board
    question: How do I add a code snippet to a board?
  - id: get-code-widget-item
    intent: Get a code widget
    question: What code is in a specific code widget?
  - id: update-code-widget-item
    intent: Update a code widget's content
    question: Can I change the code inside an existing code widget?
  - id: delete-code-widget-item
    intent: Delete a code widget
    question: How do I remove a code snippet from a board?
  - id: move-code-widget-item
    intent: Move a code widget on a board
    question: How do I reposition a code snippet on a board?
  phrasing_ops: 6
  slug: miro-code-widget-items-experimental-api
- baseURL: https://api.miro.com/v2
  baseurl_source: declared
  description: The Connectors API from Miro — 2 operation(s) for connectors.
  name: Miro Connectors API
  phrasing_intents:
  - id: create-connector
    intent: Draw a connector between two items
    question: How do I connect two shapes on a board with a line?
  - id: get-connectors
    intent: List connectors on a board
    question: Which connectors are on a board?
  - id: get-connector
    intent: Get a connector's details
    question: What start and end points does a connector have?
  - id: update-connector
    intent: Move or restyle a connector
    question: Can I move a connector's endpoints after drawing it?
  - id: delete-connector
    intent: Delete a connector
    question: How do I remove a connector from a board?
  phrasing_ops: 5
  slug: miro-connectors-api
- baseURL: https://api.miro.com/v2
  baseurl_source: declared
  description: The Discovery API from Miro — 5 operation(s) for discovery.
  name: Miro Discovery API
  phrasing_intents:
  - id: listServiceProviderConfigs
    intent: Get SCIM service provider config
    question: What SCIM operations does the Miro service provider support?
  - id: listResourceTypes
    intent: List SCIM resource types
    question: Which SCIM resource types does Miro support?
  - id: getResourceType
    intent: Get SCIM resource type metadata
    question: What metadata is available for a SCIM resource type?
  - id: listSchemas
    intent: List SCIM schemas
    question: What schemas are supported for Users, Groups and enterprise attributes?
  - id: getSchema
    intent: Get a SCIM schema by URI
    question: How do I look up the schema for a specific resource type by its URI?
  phrasing_ops: 5
  slug: miro-discovery-api
- baseURL: https://api.miro.com/v2
  baseurl_source: declared
  description: The doc formats API from Miro — 2 operation(s) for doc formats.
  name: Miro doc formats API
  phrasing_intents:
  - id: create-doc-format-item
    intent: Add a doc format item to a board
    question: How do I add a document-format item to a Miro board?
  - id: get-doc-format-item
    intent: Get a doc format item on a board
    question: How do I fetch a document-format item from a board?
  - id: delete-doc-format-item
    intent: Delete a doc format item from a board
    question: How do I remove a document-format item from a board?
  phrasing_ops: 3
  slug: miro-doc-formats-api
- baseURL: https://api.miro.com/v2
  baseurl_source: declared
  description: The Document items API from Miro — 2 operation(s) for document items.
  name: Miro Document items API
  phrasing_intents:
  - id: create-document-item-using-url
    intent: Add a hosted document to a board
    question: How do I embed a hosted PDF or web page onto a board?
  - id: get-document-item
    intent: Get a document item on a board
    question: What URL and position does a document item have on a board?
  - id: update-document-item-using-url
    intent: Change a document item's URL
    question: Can I point an existing document item at a new URL?
  - id: delete-document-item
    intent: Remove a document item from a board
    question: How do I remove a pinned document from a board?
  phrasing_ops: 4
  slug: miro-document-items-api
- baseURL: https://api.miro.com/v2
  baseurl_source: declared
  description: The documents API from Miro — 2 operation(s) for documents.
  name: Miro Documents API
  phrasing_intents:
  - id: create-document-item-using-file-from-device
    intent: Add a file to a board
    question: How do I upload a PDF or image to a Miro board?
  - id: update-document-item-using-file-from-device
    intent: Replace a file on a board
    question: Can I swap the file behind an existing document item on a board?
  phrasing_ops: 2
  slug: miro-documents-api
- baseURL: https://api.miro.com/v2
  baseurl_source: declared
  description: The Embed items API from Miro — 2 operation(s) for embed items.
  name: Miro Embed items API
  phrasing_intents:
  - id: create-embed-item
    intent: Embed external content on a board
    question: How do I add a YouTube video or Google Doc to a board?
  - id: get-embed-item
    intent: Get an embed item on a board
    question: What URL and size is an embedded item on my board?
  - id: update-embed-item
    intent: Resize or reposition an embed item
    question: Can I change the size of an embedded item after adding it?
  - id: delete-embed-item
    intent: Remove an embed item from a board
    question: How do I remove an embedded video from a board?
  phrasing_ops: 4
  slug: miro-embed-items-api
- baseURL: https://api.miro.com/v2
  baseurl_source: declared
  description: The Flowchart shapes (experimental) API from Miro — 4 operation(s) for flowchart shapes (experimental).
  name: Miro Flowchart shapes (experimental) API
  phrasing_intents:
  - id: get-items-experimental
    intent: List items on a board
    question: What shapes and text items are on a board?
  - id: get-specific-item-experimental
    intent: Get a board item
    question: How do I read one item on a board?
  - id: create-shape-item-flowchart
    intent: Add a flowchart shape to a board
    question: How do I add a flowchart shape to a board?
  - id: get-shape-item-flowchart
    intent: Get a flowchart shape
    question: How do I read a flowchart shape's content and style?
  - id: update-shape-item-flowchart
    intent: Update a flowchart shape
    question: How do I change the text or style of a shape?
  - id: delete-shape-item-flowchart
    intent: Delete a flowchart shape
    question: How do I delete a shape from a board?
  phrasing_ops: 6
  slug: miro-flowchart-shapes-experimental-api
- baseURL: https://api.miro.com/v2
  baseurl_source: declared
  description: The frames API from Miro — 2 operation(s) for frames.
  name: Miro Frames API
  phrasing_intents:
  - id: create-frame-item
    intent: Add a frame to a board
    question: How do I add a frame to a Miro board?
  - id: get-frame-item
    intent: Get a frame on a board
    question: What title and type does a frame on my board have?
  - id: update-frame-item
    intent: Update a frame on a board
    question: Can I change the title of a frame after creating it?
  - id: delete-frame-item
    intent: Delete a frame from a board
    question: How do I remove a frame from a board?
  phrasing_ops: 4
  slug: miro-frames-api
- baseURL: https://api.miro.com/v2
  baseurl_source: declared
  description: The Group API from Miro — 2 operation(s) for group.
  name: Miro Group API
  phrasing_intents:
  - id: listGroups
    intent: List groups and their members
    question: Which groups (teams) exist in my organization?
  - id: getGroup
    intent: Get a group and its members
    question: What members belong to a particular group?
  - id: patchGroup
    intent: Add or remove members from a group
    question: How do I add a user to a group?
  phrasing_ops: 3
  slug: miro-group-api
- baseURL: https://api.miro.com/v2
  baseurl_source: declared
  description: The groups API from Miro — 4 operation(s) for groups.
  name: Miro Groups API
  phrasing_intents:
  - id: createGroup
    intent: Create a group of items on a board
    question: How do I group several items together on a board?
  - id: get-all-groups
    intent: List all groups on a board
    question: What groups exist on a board and which items belong to each?
  - id: getItemsByGroupId
    intent: List items in a group
    question: Which items are inside a particular group?
  - id: getGroupById
    intent: Get a group's items
    question: What items are in a specific group?
  - id: unGroup
    intent: Ungroup items
    question: How do I take items out of a group without deleting them?
  - id: updateGroup
    intent: Replace a group's items
    question: How do I change which items a group contains?
  - id: deleteGroup
    intent: Delete a group and its items
    question: How do I delete a group along with all the items in it?
  phrasing_ops: 7
  slug: miro-groups-api
- baseURL: https://api.miro.com/v2
  baseurl_source: declared
  description: The Image items API from Miro — 2 operation(s) for image items.
  name: Miro Image items API
  phrasing_intents:
  - id: create-image-item-using-url
    intent: Add an image to a board from a URL
    question: How do I add a picture to a Miro board from a web address?
  - id: get-image-item
    intent: Get an image item on a board
    question: What URL and size does a specific image item on a board have?
  - id: update-image-item-using-url
    intent: Replace an image on a board
    question: How do I swap the image behind an existing image item?
  - id: delete-image-item
    intent: Delete an image item from a board
    question: How do I remove an image from a board?
  phrasing_ops: 4
  slug: miro-image-items-api
- baseURL: https://api.miro.com/v2
  baseurl_source: declared
  description: The images API from Miro — 2 operation(s) for images.
  name: Miro Images API
  phrasing_intents:
  - id: create-image-item-using-local-file
    intent: Add an image to a board from a file
    question: How do I upload a local image file onto a Miro board?
  - id: update-image-item-using-file-from-device
    intent: Replace an image on a board with a file
    question: Can I swap the image on a board item for a new file?
  phrasing_ops: 2
  slug: miro-images-api
- baseURL: https://api.miro.com/v2
  baseurl_source: declared
  description: The Items API from Miro — 4 operation(s) for items.
  name: Miro Items API
  phrasing_intents:
  - id: get-items
    intent: List items on a board
    question: How do I get every shape, text and line on a board?
  - id: get-specific-item
    intent: Get one item on a board
    question: How do I read the details of a single shape on a board?
  - id: update-item-position-or-parent
    intent: Move an item or change its parent
    question: How do I move a shape to a different position on a board?
  - id: delete-item
    intent: Delete an item from a board
    question: How do I remove a shape from a board?
  - id: get-items-within-frame
    intent: List items inside a frame
    question: How do I list only the items inside a frame?
  - id: delete-item-experimental
    intent: Delete an item (experimental)
    question: Is there an experimental endpoint for deleting items?
  phrasing_ops: 6
  slug: miro-items-api
- baseURL: https://api.miro.com/v2
  baseurl_source: declared
  description: The Legal holds API from Miro — 6 operation(s) for legal holds.
  name: Miro Legal holds API
  phrasing_intents:
  - id: get-all-cases
    intent: List eDiscovery cases in an organization
    question: What eDiscovery cases exist in my organization?
  - id: create-case
    intent: Create an eDiscovery case
    question: How do I start an eDiscovery process for a lawsuit?
  - id: delete-case
    intent: Close an eDiscovery case
    question: How do I close an eDiscovery case when litigation ends?
  - id: get-case
    intent: Get an eDiscovery case
    question: What are the details of a specific eDiscovery case?
  - id: edit-case
    intent: Edit an eDiscovery case
    question: Can I rename an existing eDiscovery case?
  - id: get-all-legal-holds
    intent: List legal holds within a case
    question: Which users are under legal hold in a case?
  - id: create-legal-hold
    intent: Add a legal hold to a case
    question: How do I preserve a user's boards before litigation?
  - id: get-legal-hold-export-jobs
    intent: List board export jobs for a case
    question: Which board exports have been run for a case?
  phrasing_ops: 12
  slug: miro-legal-holds-api
- baseURL: https://api.miro.com/v2
  baseurl_source: declared
  description: The Mind map nodes (experimental) API from Miro — 2 operation(s) for mind map nodes (experimental).
  name: Miro Mind map nodes (experimental) API
  phrasing_intents:
  - id: get-mindmap-node-experimental
    intent: Get a mind map node
    question: How do I read one node from a mind map board?
  - id: delete-mindmap-node-experimental
    intent: Delete a mind map node
    question: How do I remove a node from a mind map board?
  - id: get-mindmap-nodes-experimental
    intent: List a board's mind map nodes
    question: Which nodes are on a mind map board?
  - id: create-mindmap-nodes-experimental
    intent: Add a mind map node
    question: How do I add a node to a mind map board?
  phrasing_ops: 4
  slug: miro-mind-map-nodes-experimental-api
- baseURL: https://api.miro.com/v2
  baseurl_source: declared
  description: The Organization Members API from Miro — 2 operation(s) for organization members.
  name: Miro Organization Members API
  phrasing_intents:
  - id: enterprise-get-organization-members
    intent: List members of an organization
    question: Who are the members of my Miro organization?
  - id: enterprise-get-organization-member
    intent: Get one organization member
    question: What role and license does a specific member have?
  phrasing_ops: 2
  slug: miro-organization-members-api
- baseURL: https://api.miro.com/v2
  baseurl_source: declared
  description: The Organizations API from Miro — 1 operation(s) for organizations.
  name: Miro Organizations API
  phrasing_intents:
  - id: enterprise-get-organization
    intent: Get an organization's info
    question: What details can I pull about a Miro organization?
  phrasing_ops: 1
  slug: miro-organizations-api
- baseURL: https://api.miro.com/v2
  baseurl_source: declared
  description: The Project Members API from Miro — 2 operation(s) for project members.
  name: Miro Project Members API
  phrasing_intents:
  - id: enterprise-add-project-member
    intent: Add a member to a project
    question: How do I invite a teammate to a project?
  - id: enterprise-get-project-members
    intent: List members of a project
    question: Who are the members of a project?
  - id: enterprise-get-project-member
    intent: Get a project member
    question: What role does a specific member hold in a project?
  - id: enterprise-update-project-member
    intent: Change a member's role in a project
    question: How do I change one member's role in a shared project?
  - id: enterprise-delete-project-member
    intent: Remove a member from a project
    question: How do I take a teammate out of a project?
  phrasing_ops: 5
  slug: miro-project-members-api
- baseURL: https://api.miro.com/v2
  baseurl_source: declared
  description: The Project Settings API from Miro — 1 operation(s) for project settings.
  name: Miro Project Settings API
  phrasing_intents:
  - id: enterprise-get-project-settings
    intent: Get a project's settings
    question: What sharing policy is set on a project?
  - id: enterprise-update-project-settings
    intent: Update a project's settings
    question: How do I change the sharing policy of a project?
  phrasing_ops: 2
  slug: miro-project-settings-api
- baseURL: https://api.miro.com/v2
  baseurl_source: declared
  description: The Projects API from Miro — 2 operation(s) for projects.
  name: Miro Projects API
  phrasing_intents:
  - id: enterprise-create-project
    intent: Create a project
    question: How do I create a new project to organize boards?
  - id: enterprise-get-projects
    intent: List projects in a team
    question: Which projects exist in a team of my organization?
  - id: enterprise-get-project
    intent: Get a project's details
    question: What name does a project have?
  - id: enterprise-update-project
    intent: Rename a project
    question: Can I rename an existing project?
  - id: enterprise-delete-project
    intent: Delete a project
    question: How do I delete a project?
  phrasing_ops: 5
  slug: miro-projects-api
- baseURL: https://api.miro.com/v2
  baseurl_source: declared
  description: The Reset all sessions of a user API from Miro — 1 operation(s) for reset all sessions of a user.
  name: Miro Reset all sessions of a user API
  phrasing_intents:
  - id: enterprise-post-user-sessions-reset
    intent: End all sessions of a user
    question: How do I force a user to sign in again across all devices?
  phrasing_ops: 1
  slug: miro-reset-all-sessions-of-a-user-api
- baseURL: https://api.miro.com/v2
  baseurl_source: declared
  description: The Shape items API from Miro — 2 operation(s) for shape items.
  name: Miro Shape items API
  phrasing_intents:
  - id: create-shape-item
    intent: Add a shape to a board
    question: How do I draw a shape on a Miro board?
  - id: get-shape-item
    intent: Get a shape on a board
    question: What type and style does a shape on a board have?
  - id: update-shape-item
    intent: Update a shape on a board
    question: How do I move or restyle an existing shape?
  - id: delete-shape-item
    intent: Delete a shape from a board
    question: How do I remove a shape from a board?
  phrasing_ops: 4
  slug: miro-shape-items-api
- baseURL: https://api.miro.com/v2
  baseurl_source: declared
  description: The Share boards with groups API from Miro — 2 operation(s) for share boards with groups.
  name: Miro Share boards with groups API
  phrasing_intents:
  - id: enterprise-boards-get-groups
    intent: List user groups invited to a board
    question: Which user groups have been invited to a board?
  - id: enterprise-boards-create-group
    intent: Share a board with user groups
    question: How do I share a board with a group of users?
  - id: enterprise-boards-delete-groups
    intent: Remove a group from a board
    question: How do I revoke a group's access to a board?
  phrasing_ops: 3
  slug: miro-share-boards-with-groups-api
- baseURL: https://api.miro.com/v2
  baseurl_source: declared
  description: The Share projects with groups API from Miro — 2 operation(s) for share projects with groups.
  name: Miro Share projects with groups API
  phrasing_intents:
  - id: enterprise-projects-get-groups
    intent: List user groups invited to a project
    question: Which user groups have been invited to a project?
  - id: enterprise-project-create-group
    intent: Share a project with user groups
    question: How do I share a project with a group of users?
  - id: enterprise-project-delete-groups
    intent: Remove a user group from a project
    question: How do I revoke a group's access to a project?
  phrasing_ops: 3
  slug: miro-share-projects-with-groups-api
- baseURL: https://api.miro.com/v2
  baseurl_source: declared
  description: The Sticky note items API from Miro — 2 operation(s) for sticky note items.
  name: Miro Sticky note items API
  phrasing_intents:
  - id: create-sticky-note-item
    intent: Add a sticky note to a board
    question: How do I add a sticky note to a Miro board?
  - id: get-sticky-note-item
    intent: Get a sticky note on a board
    question: What text and style does a sticky note on my board have?
  - id: update-sticky-note-item
    intent: Update a sticky note on a board
    question: Can I change the text or color of an existing sticky note?
  - id: delete-sticky-note-item
    intent: Delete a sticky note from a board
    question: How do I remove a sticky note from a board?
  phrasing_ops: 4
  slug: miro-sticky-note-items-api
- baseURL: https://api.miro.com/v2
  baseurl_source: declared
  description: The tags API from Miro — 5 operation(s) for tags.
  name: Miro Tags API
  phrasing_intents:
  - id: get-tags-from-item
    intent: List tags on a board item
    question: Which tags are on a specific card or sticky note on my board?
  - id: create-tag
    intent: Create a tag on a board
    question: How do I add a new label to a board?
  - id: get-tags-from-board
    intent: List all tags on a board
    question: What tags exist across my whole board?
  - id: get-tag
    intent: Get a tag's details
    question: What color and text does a particular tag have?
  - id: update-tag
    intent: Rename or recolor a tag
    question: Can I change the text of an existing tag?
  - id: delete-tag
    intent: Delete a tag from a board
    question: How do I remove a label from a board?
  - id: get-items-by-tag
    intent: Find items with a tag
    question: Which cards or sticky notes carry a given tag?
  - id: attach-tag-to-item
    intent: Add a tag to an item
    question: How do I label a card or sticky note with an existing tag?
  phrasing_ops: 9
  slug: miro-tags-api
- baseURL: https://api.miro.com/v2
  baseurl_source: declared
  description: The Team Members API from Miro — 2 operation(s) for team members.
  name: Miro Team Members API
  phrasing_intents:
  - id: enterprise-invite-team-member
    intent: Invite a user to a team
    question: How do I add an existing user to a team?
  - id: enterprise-get-team-members
    intent: List members of an organization team
    question: Which members belong to a team in my organization?
  - id: enterprise-get-team-member
    intent: Get a team member
    question: What role does a specific member hold on a team?
  - id: enterprise-update-team-member
    intent: Change a team member's role
    question: Can I promote a team member to admin?
  - id: enterprise-delete-team-member
    intent: Remove a member from a team
    question: How do I remove someone from a team?
  phrasing_ops: 5
  slug: miro-team-members-api
- baseURL: https://api.miro.com/v2
  baseurl_source: declared
  description: The Team Settings API from Miro — 2 operation(s) for team settings.
  name: Miro Team Settings API
  phrasing_intents:
  - id: enterprise-get-default-team-settings
    intent: Get an organization's default team settings
    question: What are the default team settings for my organization?
  - id: enterprise-get-team-settings
    intent: Get a team's settings
    question: How do I see the settings of one specific team?
  - id: enterprise-update-team-settings
    intent: Update a team's settings
    question: How do I change the sharing policy for a team?
  phrasing_ops: 3
  slug: miro-team-settings-api
- baseURL: https://api.miro.com/v2
  baseurl_source: declared
  description: The Team user groups API from Miro — 2 operation(s) for team user groups.
  name: Miro Team user groups API
  phrasing_intents:
  - id: enterprise-teams-get-groups
    intent: List user groups on a team
    question: Which user groups are part of a team in my organization?
  - id: enterprise-teams-create-group
    intent: Add a user group to a team
    question: How do I give a user group access to a team?
  - id: enterprise-teams-get-group
    intent: Get a user group on a team
    question: What role does a specific user group hold on a team?
  - id: enterprise-teams-delete-group
    intent: Remove a user group from a team
    question: How do I revoke a user group's access to a team?
  phrasing_ops: 4
  slug: miro-team-user-groups-api
- baseURL: https://api.miro.com/v2
  baseurl_source: declared
  description: The Teams API from Miro — 2 operation(s) for teams.
  name: Miro Teams API
  phrasing_intents:
  - id: enterprise-create-team
    intent: Create a team in an organization
    question: How do I create a new team for my organization?
  - id: enterprise-get-teams
    intent: List teams in an organization
    question: Which teams exist in our Miro organization?
  - id: enterprise-get-team
    intent: Get a team's details
    question: What are the details of a specific team?
  - id: enterprise-update-team
    intent: Rename a team
    question: Can I rename an existing team?
  - id: enterprise-delete-team
    intent: Delete a team
    question: How do I delete a team from our organization?
  phrasing_ops: 5
  slug: miro-teams-api
- baseURL: https://api.miro.com/v2
  baseurl_source: declared
  description: The Text items API from Miro — 2 operation(s) for text items.
  name: Miro Text items API
  phrasing_intents:
  - id: create-text-item
    intent: Add a text item to a board
    question: How do I add a text note to a Miro board?
  - id: get-text-item
    intent: Get a text item on a board
    question: What text is on a board at a given item id?
  - id: update-text-item
    intent: Update a text item on a board
    question: Can I change the text or style of an existing text item?
  - id: delete-text-item
    intent: Delete a text item from a board
    question: How do I remove a text note from a board?
  phrasing_ops: 4
  slug: miro-text-items-api
- baseURL: https://api.miro.com/v2
  baseurl_source: declared
  description: The tokens API from Miro — 2 operation(s) for tokens.
  name: Miro Tokens API
  phrasing_intents:
  - id: revoke-token
    intent: Revoke an access token (v1)
    question: Is there a v1 endpoint for revoking an access token, and is it still safe to use?
  - id: token-info
    intent: Get information about an access token
    question: Which scopes and team does my current access token have?
  phrasing_ops: 2
  slug: miro-tokens-api
- baseURL: https://api.miro.com/v2
  baseurl_source: declared
  description: The User API from Miro — 2 operation(s) for user.
  name: Miro User API
  phrasing_intents:
  - id: listUsers
    intent: List organization users
    question: Which users are members of my organization?
  - id: createUser
    intent: Add a new user to the organization
    question: How do I provision a new user into my organization?
  - id: getUser
    intent: Get a user's profile
    question: What role and status does a particular user have?
  - id: replaceUser
    intent: Replace a user's profile
    question: How do I overwrite a user's entire profile at once?
  - id: patchUser
    intent: Patch a user's attributes
    question: Can I deactivate a user without replacing their whole record?
  - id: deleteUser
    intent: Delete a user from the organization
    question: How do I remove a user from my organization?
  phrasing_ops: 6
  slug: miro-user-api
- baseURL: https://api.miro.com/v2
  baseurl_source: declared
  description: The User group members API from Miro — 2 operation(s) for user group members.
  name: Miro User group members API
  phrasing_intents:
  - id: enterprise-get-group-members
    intent: List members of a user group
    question: Who are the members of a user group in my organization?
  - id: enterprise-create-group-member
    intent: Add a user to a user group
    question: How do I add a new employee to a user group?
  - id: enterprise-update-group-members
    intent: Add and remove members of a user group
    question: Can I remove one user from a group and add another in a single request?
  - id: enterprise-get-group-member
    intent: Get a user group member
    question: What role and status does a specific user have in a group?
  - id: enterprise-delete-group-member
    intent: Remove a user from a user group
    question: How do I take a user out of a user group?
  phrasing_ops: 5
  slug: miro-user-group-members-api
- baseURL: https://api.miro.com/v2
  baseurl_source: declared
  description: The User group to teams API from Miro — 2 operation(s) for user group to teams.
  name: Miro User group to teams API
  phrasing_intents:
  - id: enterprise-groups-get-teams
    intent: List the teams a user group belongs to
    question: Which teams is a particular user group a member of?
  - id: enterprise-groups-get-team
    intent: Get one team a user group belongs to
    question: What are the details of a specific team a user group is in?
  phrasing_ops: 2
  slug: miro-user-group-to-teams-api
- baseURL: https://api.miro.com/v2
  baseurl_source: declared
  description: The User groups API from Miro — 2 operation(s) for user groups.
  name: Miro User groups API
  phrasing_intents:
  - id: enterprise-get-groups
    intent: List user groups in an organization
    question: Which user groups exist in my organization?
  - id: enterprise-create-group
    intent: Create a user group
    question: How do I create a new user group for my organization?
  - id: enterprise-get-group
    intent: Get a user group
    question: What are the details of one user group?
  - id: enterprise-update-group
    intent: Update a user group
    question: Can I rename an existing user group?
  - id: enterprise-delete-group
    intent: Delete a user group
    question: How do I delete a user group from my organization?
  phrasing_ops: 5
  slug: miro-user-groups-api
- baseURL: https://api.miro.com/v2
  baseurl_source: declared
  description: The OAuth API from Miro — 1 operation(s) for oauth.
  name: Miro O Auth API
  phrasing_intents:
  - id: revoke-token-v2
    intent: Revoke an access token
    question: How do I revoke an access token so the app can no longer call the API for a user?
  phrasing_ops: 1
  slug: miro-oauth-api
artifact_total: 237
collections:
- collection_type: open
  name: Miro Developer Platform AI Interaction Logs API
  slug: open-miro-ai-interaction-logs-api
- collection_type: open
  name: Miro Developer Platform AI Interaction Logs App card items API
  slug: open-miro-app-card-items-api
- collection_type: open
  name: Miro Developer Platform AI Interaction Logs App metrics (experimental) API
  slug: open-miro-app-metrics-experimental-api
- collection_type: open
  name: Miro Developer Platform AI Interaction Logs Audit Logs API
  slug: open-miro-audit-logs-api
- collection_type: open
  name: 'Miro Developer Platform AI Interaction Logs Board classification: Board level API'
  slug: open-miro-board-classification-board-level-api
- collection_type: open
  name: 'Miro Developer Platform AI Interaction Logs Board classification: Organization level API'
  slug: open-miro-board-classification-organization-level-api
- collection_type: open
  name: 'Miro Developer Platform AI Interaction Logs Board classification: Team level API'
  slug: open-miro-board-classification-team-level-api
- collection_type: open
  name: Miro Developer Platform AI Interaction Logs Board Content Logs API
  slug: open-miro-board-content-logs-api
- collection_type: open
  name: Miro Developer Platform AI Interaction Logs Board Export API
  slug: open-miro-board-export-api
- collection_type: open
  name: Miro Developer Platform AI Interaction Logs Board members API
  slug: open-miro-board-members-api
- collection_type: open
  name: Miro Developer Platform AI Interaction Logs Boards API
  slug: open-miro-boards-api
- collection_type: open
  name: Miro Developer Platform AI Interaction Logs Bulk operations API
  slug: open-miro-bulk-operations-api
- collection_type: open
  name: Miro Developer Platform AI Interaction Logs Card items API
  slug: open-miro-card-items-api
- collection_type: open
  name: Miro Developer Platform AI Interaction Logs Code widget items (experimental) API
  slug: open-miro-code-widget-items-experimental-api
- collection_type: open
  name: Miro Developer Platform AI Interaction Logs Connectors API
  slug: open-miro-connectors-api
- collection_type: open
  name: Miro Developer Platform AI Interaction Logs Discovery API
  slug: open-miro-discovery-api
- collection_type: open
  name: Miro Developer Platform AI Interaction Logs doc formats API
  slug: open-miro-doc-formats-api
- collection_type: open
  name: Miro Developer Platform AI Interaction Logs Document items API
  slug: open-miro-document-items-api
- collection_type: open
  name: Miro Developer Platform AI Interaction Logs documents API
  slug: open-miro-documents-api
- collection_type: open
  name: Miro Developer Platform AI Interaction Logs Embed items API
  slug: open-miro-embed-items-api
- collection_type: open
  name: Miro Developer Platform AI Interaction Logs Flowchart shapes (experimental) API
  slug: open-miro-flowchart-shapes-experimental-api
- collection_type: open
  name: Miro Developer Platform AI Interaction Logs frames API
  slug: open-miro-frames-api
- collection_type: open
  name: Miro Developer Platform AI Interaction Logs Group API
  slug: open-miro-group-api
- collection_type: open
  name: Miro Developer Platform AI Interaction Logs groups API
  slug: open-miro-groups-api
- collection_type: open
  name: Miro Developer Platform AI Interaction Logs Image items API
  slug: open-miro-image-items-api
- collection_type: open
  name: Miro Developer Platform AI Interaction Logs images API
  slug: open-miro-images-api
- collection_type: open
  name: Miro Developer Platform AI Interaction Logs Items API
  slug: open-miro-items-api
- collection_type: open
  name: Miro Developer Platform AI Interaction Logs Legal holds API
  slug: open-miro-legal-holds-api
- collection_type: open
  name: Miro Developer Platform AI Interaction Logs Mind map nodes (experimental) API
  slug: open-miro-mind-map-nodes-experimental-api
- collection_type: open
  name: Miro Developer Platform AI Interaction Logs OAuth API
  slug: open-miro-oauth-api
- collection_type: open
  name: Miro Developer Platform AI Interaction Logs Organization Members API
  slug: open-miro-organization-members-api
- collection_type: open
  name: Miro Developer Platform AI Interaction Logs Organizations API
  slug: open-miro-organizations-api
- collection_type: open
  name: Miro Developer Platform AI Interaction Logs Project Members API
  slug: open-miro-project-members-api
- collection_type: open
  name: Miro Developer Platform AI Interaction Logs Project Settings API
  slug: open-miro-project-settings-api
- collection_type: open
  name: Miro Developer Platform AI Interaction Logs Projects API
  slug: open-miro-projects-api
- collection_type: open
  name: Miro Developer Platform AI Interaction Logs Reset all sessions of a user API
  slug: open-miro-reset-all-sessions-of-a-user-api
- collection_type: open
  name: Miro Developer Platform AI Interaction Logs Shape items API
  slug: open-miro-shape-items-api
- collection_type: open
  name: Miro Developer Platform AI Interaction Logs Share boards with groups API
  slug: open-miro-share-boards-with-groups-api
- collection_type: open
  name: Miro Developer Platform AI Interaction Logs Share projects with groups API
  slug: open-miro-share-projects-with-groups-api
- collection_type: open
  name: Miro Developer Platform AI Interaction Logs Sticky note items API
  slug: open-miro-sticky-note-items-api
- collection_type: open
  name: Miro Developer Platform AI Interaction Logs tags API
  slug: open-miro-tags-api
- collection_type: open
  name: Miro Developer Platform AI Interaction Logs Team Members API
  slug: open-miro-team-members-api
- collection_type: open
  name: Miro Developer Platform AI Interaction Logs Team Settings API
  slug: open-miro-team-settings-api
- collection_type: open
  name: Miro Developer Platform AI Interaction Logs Team user groups API
  slug: open-miro-team-user-groups-api
- collection_type: open
  name: Miro Developer Platform AI Interaction Logs Teams API
  slug: open-miro-teams-api
- collection_type: open
  name: Miro Developer Platform AI Interaction Logs Text items API
  slug: open-miro-text-items-api
- collection_type: open
  name: Miro Developer Platform AI Interaction Logs tokens API
  slug: open-miro-tokens-api
- collection_type: open
  name: Miro Developer Platform AI Interaction Logs User API
  slug: open-miro-user-api
- collection_type: open
  name: Miro Developer Platform AI Interaction Logs User group members API
  slug: open-miro-user-group-members-api
- collection_type: open
  name: Miro Developer Platform AI Interaction Logs User group to teams API
  slug: open-miro-user-group-to-teams-api
- collection_type: open
  name: Miro Developer Platform AI Interaction Logs User groups API
  slug: open-miro-user-groups-api
- collection_type: open
  name: Miro Developer Platform
  slug: open-miro
common:
- group: design
  href: https://artifacts.apis.io/miro/rules/miro-rules.yml
  title: ''
  type: Spectral
  url: rules/miro-rules.yml
- group: design
  href: https://artifacts.apis.io/miro/json-ld/miro-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/miro-context.jsonld
- group: design
  href: https://artifacts.apis.io/miro/vocabulary/miro-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/miro-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/miro/data-model/miro-data-model.yml
  title: ''
  type: DataModel
  url: data-model/miro-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.miro.com/
- group: design
  href: https://artifacts.apis.io/miro/errors/miro-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/miro-problem-types.yml
- group: design
  href: https://artifacts.apis.io/miro/conformance/miro-conformance.yml
  title: ''
  type: Conformance
  url: conformance/miro-conformance.yml
- group: other
  href: https://artifacts.apis.io/miro/overlays/miro-ai-interaction-logs-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/miro-ai-interaction-logs-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/miro/llms/miro-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/miro-llms.txt
- group: build
  href: https://artifacts.apis.io/miro/mcp/miro-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/miro-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/miro/mcp/miro-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/miro-mcp.yml
- group: auth
  href: https://artifacts.apis.io/miro/well-known/miro-trust-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/miro-trust-security.txt
- group: agent
  href: https://artifacts.apis.io/miro/well-known/miro-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/miro-well-known.yml
- group: other
  href: https://artifacts.apis.io/miro/hosts/miro-hosts.yml
  title: ''
  type: Hosts
  url: hosts/miro-hosts.yml
- group: build
  href: https://artifacts.apis.io/miro/integrations/miro-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/miro-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/miro/vendors/miro-vendors.yml
  title: ''
  type: Vendors
  url: vendors/miro-vendors.yml
- group: build
  href: https://artifacts.apis.io/miro/packages/miro-packages.yml
  title: ''
  type: SDKs
  url: packages/miro-packages.yml
- group: build
  href: https://artifacts.apis.io/miro/packages/miro-packages.yml
  title: ''
  type: Packages
  url: packages/miro-packages.yml
- group: docs
  title: ''
  type: Documentation
  url: https://developers.miro.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://developers.miro.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.miro.com/docs/rest-api-build-your-first-hello-world-app
- group: operate
  title: ''
  type: ChangeLog
  url: https://developers.miro.com/changelog
- group: operate
  title: ''
  type: StatusPage
  url: https://status.miro.com/
- group: operate
  title: ''
  type: Support
  url: https://help.miro.com/hc/en-us
- group: operate
  title: ''
  type: Community
  url: https://community.miro.com/
- group: start
  title: ''
  type: SignUp
  url: https://miro.com/signup/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://miro.com/legal/terms-of-service/
- group: commercial
  title: ''
  type: DeveloperTermsOfService
  url: https://miro.com/legal/developer-terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://miro.com/legal/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://miro.com/newsroom/
- group: auth
  title: ''
  type: Security
  url: https://trust.miro.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/miroapp
- group: other
  href: https://artifacts.apis.io/miro/capabilities/miro-capability-edges.yml
  title: Miro Business Capability Map
  type: CapabilityMap
  url: capabilities/miro-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/miro/agentic-access/miro-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/miro-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/miro/security/miro-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/miro-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/miro/security/miro-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/miro-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/miro/authentication/miro-authentication.yml
  title: ''
  type: Authentication
  url: authentication/miro-authentication.yml
- group: auth
  href: https://artifacts.apis.io/miro/scopes/miro-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/miro-scopes.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/mirohq
- group: company
  title: ''
  type: Website
  url: https://miro.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.miro.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://miro.com/pricing/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/miroapp
- group: commercial
  href: https://artifacts.apis.io/miro/plans/miro-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/miro-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/miro/rate-limits/miro-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/miro-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/miro/finops/miro-finops.yml
  title: ''
  type: FinOps
  url: finops/miro-finops.yml
- group: build
  title: ''
  type: Integrations
  url: https://miro.com/integrations/
- group: company
  title: ''
  type: Blog
  url: https://miro.com/blog/
- group: other
  href: https://artifacts.apis.io/miro/compliance/miro-compliance.yml
  title: ''
  type: Attestations
  url: compliance/miro-compliance.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/miroapp/miro-ai-github-agent
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/miroapp/miro-ai
created: '2026-05-08'
description: Miro is an online collaborative whiteboard used by distributed teams for brainstorming, diagramming, and workshops. The Miro REST API exposes boards, board items (sticky notes, cards, shapes, frames, images, embeds, etc.), connectors, tags, mind maps, members, organizations, teams, webhooks, audit logs, and SCIM provisioning. Miro also offers a Web SDK for in-board apps.
finops:
- has_sources: true
  method: derived
  name: Miro Finops
  primary_unit: member
  service_category: ''
  slug: miro-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/miro.png
json_schemas:
- name: AddProjectMemberRequest
  property_count: 2
  slug: miro-add-project-member-request
- name: AppCardCreateRequest
  property_count: 5
  slug: miro-app-card-create-request
- name: AppCardItem
  property_count: 12
  slug: miro-app-card-item
- name: AppCardUpdateRequest
  property_count: 5
  slug: miro-app-card-update-request
- name: AuditPage
  property_count: 5
  slug: miro-audit-page
- name: BoardChanges
  property_count: 5
  slug: miro-board-changes
- name: BoardDataClassificationLabel
  property_count: 7
  slug: miro-board-data-classification-label
- name: BoardExportJobId
  property_count: 1
  slug: miro-board-export-job-id
- name: BoardExportJobTasksList
  property_count: 3
  slug: miro-board-export-job-tasks-list
- name: BoardExportJobsList
  property_count: 3
  slug: miro-board-export-jobs-list
- name: BoardExportResult
  property_count: 2
  slug: miro-board-export-result
- name: BoardExportTaskExportLink
  property_count: 6
  slug: miro-board-export-task-export-link
- name: BoardMemberChanges
  property_count: 1
  slug: miro-board-member-changes
- name: BoardMemberWithLinks
  property_count: 5
  slug: miro-board-member-with-links
- name: BoardMembersInvite
  property_count: 3
  slug: miro-board-members-invite
- name: BoardMembersPagedResponse
  property_count: 7
  slug: miro-board-members-paged-response
- name: BoardUserGroup
  property_count: 3
  slug: miro-board-user-group
- name: BoardUserGroupsPage
  property_count: 5
  slug: miro-board-user-groups-page
- name: BoardWithLinksAndLastOpened
  property_count: 18
  slug: miro-board-with-links-and-last-opened
- name: BoardWithLinksAndWithoutProject
  property_count: 15
  slug: miro-board-with-links-and-without-project
- name: BoardWithLinks
  property_count: 16
  slug: miro-board-with-links
- name: BoardsPagedResponse
  property_count: 7
  slug: miro-boards-paged-response
- name: CardCreateRequest
  property_count: 5
  slug: miro-card-create-request
- name: CardItem
  property_count: 12
  slug: miro-card-item
- name: CardUpdateRequest
  property_count: 5
  slug: miro-card-update-request
- name: CaseRequest
  property_count: 2
  slug: miro-case-request
- name: CaseResponse
  property_count: 8
  slug: miro-case-response
- name: CodeWidgetCreateRequest
  property_count: 4
  slug: miro-code-widget-create-request
- name: CodeWidgetCursorPaged
  property_count: 6
  slug: miro-code-widget-cursor-paged
- name: CodeWidgetItem
  property_count: 10
  slug: miro-code-widget-item
- name: CodeWidgetUpdateRequest
  property_count: 4
  slug: miro-code-widget-update-request
- name: ConnectorChangesData
  property_count: 5
  slug: miro-connector-changes-data
- name: ConnectorCreationData
  property_count: 5
  slug: miro-connector-creation-data
- name: ConnectorWithLinks
  property_count: 13
  slug: miro-connector-with-links
- name: ConnectorsCursorPaged
  property_count: 6
  slug: miro-connectors-cursor-paged
- name: CopyBoardChanges
  property_count: 4
  slug: miro-copy-board-changes
- name: CreateBoardExportRequest
  property_count: 2
  slug: miro-create-board-export-request
- name: CreateBoardUserGroupsRequest
  property_count: 2
  slug: miro-create-board-user-groups-request
- name: CreateProjectRequest
  property_count: 1
  slug: miro-create-project-request
- name: CreateProjectUserGroupsRequest
  property_count: 2
  slug: miro-create-project-user-groups-request
- name: DataClassificationLabelId
  property_count: 1
  slug: miro-data-classification-label-id
- name: DataClassificationOrganizationSettings
  property_count: 3
  slug: miro-data-classification-organization-settings
- name: DataClassificationTeamSettings
  property_count: 3
  slug: miro-data-classification-team-settings
- name: DocFormatCreateRequest
  property_count: 3
  slug: miro-doc-format-create-request
- name: DocFormatItem
  property_count: 10
  slug: miro-doc-format-item
- name: DocumentCreateRequest
  property_count: 3
  slug: miro-document-create-request
- name: DocumentItem
  property_count: 11
  slug: miro-document-item
- name: DocumentUpdateRequest
  property_count: 4
  slug: miro-document-update-request
- name: EmbedCreateRequest
  property_count: 4
  slug: miro-embed-create-request
- name: EmbedItem
  property_count: 11
  slug: miro-embed-item
- name: EmbedUpdateRequest
  property_count: 4
  slug: miro-embed-update-request
- name: FixedRatioGeometry
  property_count: 3
  slug: miro-fixed-ratio-geometry
- name: FrameCreateRequest
  property_count: 4
  slug: miro-frame-create-request
- name: FrameItem
  property_count: 11
  slug: miro-frame-item
- name: FrameUpdateRequest
  property_count: 4
  slug: miro-frame-update-request
- name: GenericItemCursorPaged
  property_count: 6
  slug: miro-generic-item-cursor-paged
- name: GenericItem
  property_count: 10
  slug: miro-generic-item
- name: GenericItemUpdate
  property_count: 2
  slug: miro-generic-item-update
- name: GetAiInteractionLogsResponse
  property_count: 5
  slug: miro-get-ai-interaction-logs-response
- name: GetBoardItemContentLogsResponse
  property_count: 5
  slug: miro-get-board-item-content-logs-response
- name: GetTagsResponse
  property_count: 1
  slug: miro-get-tags-response
- name: GroupListResponse
  property_count: 5
  slug: miro-group-list-response
- name: GroupResource
  property_count: 5
  slug: miro-group-resource
- name: GroupResponseShort
  property_count: 4
  slug: miro-group-response-short
- name: Group
  property_count: 4
  slug: miro-group
- name: ImageCreateRequest
  property_count: 4
  slug: miro-image-create-request
- name: ImageItem
  property_count: 11
  slug: miro-image-item
- name: ImageUpdateRequest
  property_count: 4
  slug: miro-image-update-request
- name: InvitationResult
  property_count: 2
  slug: miro-invitation-result
- name: ItemCreate
  property_count: 6
  slug: miro-item-create
- name: ItemPagedResponse
  property_count: 7
  slug: miro-item-paged-response
- name: Items
  property_count: 2
  slug: miro-items
- name: LegalHoldRequest
  property_count: 3
  slug: miro-legal-hold-request
- name: LegalHoldResponse
  property_count: 11
  slug: miro-legal-hold-response
- name: MindmapCreateRequest
  property_count: 4
  slug: miro-mindmap-create-request
- name: MindmapCursorPaged
  property_count: 6
  slug: miro-mindmap-cursor-paged
- name: MindmapItem
  property_count: 10
  slug: miro-mindmap-item
- name: OrganizationMember
  property_count: 9
  slug: miro-organization-member
- name: OrganizationMembersSearchByEmailsResponse
  property_count: 0
  slug: miro-organization-members-search-by-emails-response
- name: OrganizationMembersSearchResponse
  property_count: 5
  slug: miro-organization-members-search-response
- name: Organization
  property_count: 5
  slug: miro-organization
- name: PaginatedCaseExportJobsResponse
  property_count: 5
  slug: miro-paginated-case-export-jobs-response
- name: PaginatedLegalHoldContentItemsResponse
  property_count: 6
  slug: miro-paginated-legal-hold-content-items-response
- name: Parent
  property_count: 1
  slug: miro-parent
- name: PatchGroupResource
  property_count: 2
  slug: miro-patch-group-resource
- name: PositionChange
  property_count: 2
  slug: miro-position-change
- name: ProjectMemberPage
  property_count: 5
  slug: miro-project-member-page
- name: ProjectMember
  property_count: 4
  slug: miro-project-member
- name: ProjectPage
  property_count: 5
  slug: miro-project-page
- name: Project
  property_count: 3
  slug: miro-project
- name: ProjectSettings
  property_count: 2
  slug: miro-project-settings
- name: ProjectUserGroup
  property_count: 3
  slug: miro-project-user-group
- name: ProjectUserGroupsPage
  property_count: 5
  slug: miro-project-user-groups-page
- name: ResourceTypeListResponse
  property_count: 3
  slug: miro-resource-type-list-response
- name: ResourceType
  property_count: 7
  slug: miro-resource-type
- name: SchemaListResponse
  property_count: 3
  slug: miro-schema-list-response
- name: SchemaResource
  property_count: 5
  slug: miro-schema-resource
- name: ServiceProviderConfigResponse
  property_count: 9
  slug: miro-service-provider-config-response
- name: ShapeCreateRequest
  property_count: 5
  slug: miro-shape-create-request
- name: ShapeItem
  property_count: 12
  slug: miro-shape-item
- name: ShapeUpdateRequest
  property_count: 5
  slug: miro-shape-update-request
- name: StickyNoteCreateRequest
  property_count: 5
  slug: miro-sticky-note-create-request
- name: StickyNoteItem
  property_count: 12
  slug: miro-sticky-note-item
- name: StickyNoteUpdateRequest
  property_count: 5
  slug: miro-sticky-note-update-request
- name: TagCreateRequest
  property_count: 2
  slug: miro-tag-create-request
- name: TagUpdateRequest
  property_count: 2
  slug: miro-tag-update-request
- name: TagWithLinks
  property_count: 5
  slug: miro-tag-with-links
- name: TagsPagedResponse
  property_count: 7
  slug: miro-tags-paged-response
- name: TeamMemberChanges
  property_count: 1
  slug: miro-team-member-changes
- name: TeamMemberInvite
  property_count: 2
  slug: miro-team-member-invite
- name: TeamMember
  property_count: 8
  slug: miro-team-member
- name: TeamMembersPage
  property_count: 5
  slug: miro-team-members-page
- name: UpdateBoardsDataClassificationLabelRequest
  property_count: 2
  slug: miro-update-boards-data-classification-label-request
- name: UpdateBoardsDataClassificationLabel
  property_count: 2
  slug: miro-update-boards-data-classification-label
- name: UpdateProjectMemberRequest
  property_count: 1
  slug: miro-update-project-member-request
- name: UpdateProjectRequest
  property_count: 1
  slug: miro-update-project-request
- name: UpdateProjectSettingsRequest
  property_count: 1
  slug: miro-update-project-settings-request
- name: UpdateTeamSettingsRequest
  property_count: 2
  slug: miro-update-team-settings-request
- name: UploadFileFromDevice
  property_count: 2
  slug: miro-upload-file-from-device
jsonld:
- class_count: 120
  name: Miro Context
  property_count: 151
  slug: miro-context
layout: provider
mcp_servers:
- description: Miro's official hosted MCP server, which connects AI agents to a Miro team. Tool list transcribed from the provider's own documentation (53 tools in a Tool Name table); the live tools/list is gated be
  name: Miro MCP Server
  slug: miro-mcp-server
modified: '2026-11-11'
name: Miro
nav: Providers
network: true
overview: 'Miro publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 51 APIs, including AI Interaction Logs API, App card items API, App metrics (experimental) API, and 48 more. Tagged areas include Productivity, Whiteboard, Visual Collaboration, Diagramming, and Software-as-a-Service.


  The Miro catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Miro''s developer surface includes documentation, API reference, getting-started guide, changelog, support, signup flow, authentication, and 44 more developer resources.'
plans:
- name: Miro Plans Pricing
  plan_count: 4
  slug: miro-plans-pricing
- name: Miro Price Estimates
  plan_count: 0
  slug: miro-price-estimates
random_paper: 39
rate_limits:
- limit_count: 5
  name: Miro Rate Limits
  slug: miro-rate-limits
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Miro API Rules
  rule_count: 64
  severity_counts:
    error: 40
    hint: 0
    info: 5
    warn: 19
  slug: miro-rules
scopes:
- name: Miro Scopes
  scope_count: 8
  slug: miro-scopes
  summary_line: 8 scopes · authorizationCode
score:
  band: exemplar
  composite: 67.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.09
      facet: regulatory
      mean: 15.1
      score: 35.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 64.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 67.1
  coverage:
    artifact_dirs: 38
    catalog_earned: 89.8
    catalog_earned_first_party: 24.0
    catalog_gap: 25.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 22.0
    contract_quality: 75.3
    developer_ergonomics: 58.6
    discoverability: 86.7
    operational_transparency: 54.8
  previous_composite: 67.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 51
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/miro/miro-2026-08-07T183725.png
security:
- kind: authentication
  name: Miro Authentication
  slug: miro-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Miro Domain Security
  slug: miro-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Miro Trust Center
  slug: miro-trust-center
  summary_line: SOC 2, ISO 27001
skill_count: 3
skills:
- name: miro-code-explain-on-board
  slug: miro-code-explain-on-board
- name: miro-code-review
  slug: miro-code-review
- name: miro-code-spec
  slug: miro-code-spec
slug: miro
tags:
- Productivity
- Whiteboard
- Visual Collaboration
- Diagramming
- Software-as-a-Service
- Collaboration
- Online Whiteboard
- Developer Platform
website: https://miro.com/
---
