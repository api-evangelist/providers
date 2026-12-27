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
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: true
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
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: full
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 54.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 72
  human_in_the_loop: 2
  name: Shortcut Software Agentic Access
  operation_count: 143
  slug: shortcut-software-agentic-access
  summary_line: 143 operations · 72 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.app.shortcut.com
  baseurl_source: declared
  description: The Categories API from Shortcut Software — 4 operation(s) for categories.
  name: Shortcut Software Categories API
  phrasing_intents:
  - id: listCategories
    intent: List all categories
    question: What categories exist in my Shortcut workspace?
  - id: createCategory
    intent: Create a category
    question: How do I create a new category for my objectives?
  - id: getCategory
    intent: Get a category
    question: What are the details of one category?
  - id: updateCategory
    intent: Rename or archive a category
    question: Can I rename an existing category?
  - id: deleteCategory
    intent: Delete a category
    question: How do I delete a category I no longer use?
  - id: listCategoryMilestones
    intent: List a category's milestones
    question: Which milestones belong to a given category?
  - id: listCategoryObjectives
    intent: List a category's objectives
    question: What objectives are in a particular category?
  phrasing_ops: 7
  slug: shortcut-software-categories-api
- baseURL: https://api.app.shortcut.com
  baseurl_source: declared
  description: The Custom Fields API from Shortcut Software — 2 operation(s) for custom fields.
  name: Shortcut Software Custom Fields API
  phrasing_intents:
  - id: listCustomFields
    intent: List custom fields
    question: What custom fields exist in my workspace?
  - id: getCustomField
    intent: Get a custom field
    question: How do I look up one custom field by its public ID?
  - id: updateCustomField
    intent: Update a custom field
    question: How do I rename a custom field or change its description?
  - id: deleteCustomField
    intent: Delete a custom field
    question: How do I delete a custom field I no longer use?
  phrasing_ops: 4
  slug: shortcut-software-custom-fields-api
- baseURL: https://api.app.shortcut.com
  baseurl_source: declared
  description: The Documents API from Shortcut Software — 4 operation(s) for documents.
  name: Shortcut Software Documents API
  phrasing_intents:
  - id: listDocs
    intent: List documents
    question: Which documents can I read in Shortcut?
  - id: createDoc
    intent: Create a document
    question: How do I create a new document?
  - id: getDoc
    intent: Get a document's content
    question: How do I read the content of a document?
  - id: updateDoc
    intent: Update a document
    question: How do I edit an existing document?
  - id: deleteDoc
    intent: Delete a document
    question: How do I permanently delete a document?
  - id: listDocumentEpics
    intent: List epics linked to a document
    question: Which epics are linked to this document?
  - id: linkDocumentToEpic
    intent: Link a document to an epic
    question: How do I attach a document to an epic?
  - id: unlinkDocumentFromEpic
    intent: Unlink a document from an epic
    question: How do I detach a document from an epic?
  phrasing_ops: 8
  slug: shortcut-software-documents-api
- baseURL: https://api.app.shortcut.com
  baseurl_source: declared
  description: The Entity Templates API from Shortcut Software — 4 operation(s) for entity templates.
  name: Shortcut Software Entity Templates API
  phrasing_intents:
  - id: listEntityTemplates
    intent: List story templates
    question: What story templates are available in my workspace?
  - id: createEntityTemplate
    intent: Create a story template
    question: How do I create a reusable story template?
  - id: disableStoryTemplates
    intent: Disable story templates
    question: Can I turn off story templates for the whole workspace?
  - id: enableStoryTemplates
    intent: Enable story templates
    question: How do I turn story templates back on?
  - id: getEntityTemplate
    intent: Get a story template
    question: What story attributes does a particular template prefill?
  - id: updateEntityTemplate
    intent: Update a story template
    question: Can I change the name or attributes of an existing story template?
  - id: deleteEntityTemplate
    intent: Delete a story template
    question: How do I delete a story template?
  phrasing_ops: 7
  slug: shortcut-software-entity-templates-api
- baseURL: https://api.app.shortcut.com
  baseurl_source: declared
  description: The Epic Workflow API from Shortcut Software — 1 operation(s) for epic workflow.
  name: Shortcut Software Epic Workflow API
  phrasing_intents:
  - id: getEpicWorkflow
    intent: Get the workspace's epic workflow
    question: What does my workspace's epic workflow look like?
  phrasing_ops: 1
  slug: shortcut-software-epic-workflow-api
- baseURL: https://api.app.shortcut.com
  baseurl_source: declared
  description: The Epics API from Shortcut Software — 9 operation(s) for epics.
  name: Shortcut Software Epics API
  phrasing_intents:
  - id: listEpics
    intent: List all epics
    question: What epics exist in my product backlog?
  - id: createEpic
    intent: Create an epic
    question: How do I create a new epic to group several stories?
  - id: listEpicsPaginated
    intent: List epics with pagination
    question: Can I page through epics a few at a time?
  - id: getEpic
    intent: Get an epic
    question: What are the details of one epic?
  - id: updateEpic
    intent: Update an epic
    question: How do I change an epic's name or deadline?
  - id: deleteEpic
    intent: Delete an epic
    question: How do I delete an epic?
  - id: listEpicComments
    intent: List comments on an epic
    question: What comments have been left on an epic?
  - id: createEpicComment
    intent: Comment on an epic
    question: How do I add a comment to an epic?
  phrasing_ops: 17
  slug: shortcut-software-epics-api
- baseURL: https://api.app.shortcut.com
  baseurl_source: declared
  description: The External Link API from Shortcut Software — 1 operation(s) for external link.
  name: Shortcut Software External Link API
  phrasing_intents:
  - id: getExternalLinkStories
    intent: Find stories linked to an external URL
    question: Which stories reference a given external link?
  phrasing_ops: 1
  slug: shortcut-software-external-link-api
- baseURL: https://api.app.shortcut.com
  baseurl_source: declared
  description: The Files API from Shortcut Software — 2 operation(s) for files.
  name: Shortcut Software Files API
  phrasing_intents:
  - id: listFiles
    intent: List uploaded files
    question: Which files have been uploaded to my workspace?
  - id: uploadFiles
    intent: Upload files
    question: How do I upload files to Shortcut?
  - id: getFile
    intent: Get an uploaded file
    question: What are the details of an uploaded file?
  - id: updateFile
    intent: Update an uploaded file's properties
    question: Can I change the description of an uploaded file?
  - id: deleteFile
    intent: Delete an uploaded file
    question: How do I delete a file I uploaded?
  phrasing_ops: 5
  slug: shortcut-software-files-api
- baseURL: https://api.app.shortcut.com
  baseurl_source: declared
  description: The Groups API from Shortcut Software — 3 operation(s) for groups.
  name: Shortcut Software Groups API
  phrasing_intents:
  - id: listGroups
    intent: List teams
    question: Which teams exist in my product?
  - id: createGroup
    intent: Create a team
    question: How do I create a new team?
  - id: getGroup
    intent: Get a team
    question: What are the details of a team?
  - id: updateGroup
    intent: Update a team
    question: How do I rename a team?
  - id: listGroupStories
    intent: List stories assigned to a team
    question: Which stories are assigned to a team?
  phrasing_ops: 5
  slug: shortcut-software-groups-api
- baseURL: https://api.app.shortcut.com
  baseurl_source: declared
  description: The Health API from Shortcut Software — 1 operation(s) for health.
  name: Shortcut Software Health API
  phrasing_intents:
  - id: updateHealth
    intent: Update an Epic's health status
    question: How do I mark an Epic as healthy or unhealthy?
  phrasing_ops: 1
  slug: shortcut-software-health-api
- baseURL: https://api.app.shortcut.com
  baseurl_source: declared
  description: The Integrations API from Shortcut Software — 2 operation(s) for integrations.
  name: Shortcut Software Integrations API
  phrasing_intents:
  - id: createGenericIntegration
    intent: Create a generic webhook integration
    question: How do I receive Shortcut events in my own webhook URL?
  - id: getGenericIntegration
    intent: Get a generic webhook integration
    question: What URL and secret does a generic webhook integration use?
  - id: deleteGenericIntegration
    intent: Delete a generic webhook integration
    question: How do I stop a generic webhook integration from receiving events?
  phrasing_ops: 3
  slug: shortcut-software-integrations-api
- baseURL: https://api.app.shortcut.com
  baseurl_source: declared
  description: The Iterations API from Shortcut Software — 5 operation(s) for iterations.
  name: Shortcut Software Iterations API
  phrasing_intents:
  - id: listIterations
    intent: List release iterations
    question: What release iterations are set up in Shortcut?
  - id: createIteration
    intent: Create a release iteration
    question: How do I create a new release iteration with a start and end date?
  - id: disableIterations
    intent: Turn off release iterations
    question: How do I disable release iterations for my workspace?
  - id: enableIterations
    intent: Turn on release iterations
    question: How do I re-enable release iterations?
  - id: getIteration
    intent: Get a release iteration
    question: What are the dates of a specific release iteration?
  - id: updateIteration
    intent: Change a release iteration
    question: How do I change the end date of an existing iteration?
  - id: deleteIteration
    intent: Delete a release iteration
    question: How do I delete a release iteration?
  - id: listIterationStories
    intent: List stories in an iteration
    question: Which stories are in a given release iteration?
  phrasing_ops: 8
  slug: shortcut-software-iterations-api
- baseURL: https://api.app.shortcut.com
  baseurl_source: declared
  description: The Key Results API from Shortcut Software — 1 operation(s) for key results.
  name: Shortcut Software Key Results API
  phrasing_intents:
  - id: getKeyResult
    intent: Get a key result
    question: What is the current observed value of a key result?
  - id: updateKeyResult
    intent: Update a key result's values
    question: How do I change the target value of a key result?
  phrasing_ops: 2
  slug: shortcut-software-key-results-api
- baseURL: https://api.app.shortcut.com
  baseurl_source: declared
  description: The Labels API from Shortcut Software — 4 operation(s) for labels.
  name: Shortcut Software Labels API
  phrasing_intents:
  - id: listLabels
    intent: List labels
    question: What labels exist in my Shortcut project?
  - id: createLabel
    intent: Create a label
    question: How do I create a new label with a color?
  - id: getLabel
    intent: Get a label
    question: What color and description does a label have?
  - id: updateLabel
    intent: Rename or archive a label
    question: How do I rename an existing label?
  - id: deleteLabel
    intent: Delete a label
    question: How do I delete a label?
  - id: listLabelEpics
    intent: List epics with a label
    question: Which epics carry a given label?
  - id: listLabelStories
    intent: List stories with a label
    question: Which stories carry a given label?
  phrasing_ops: 7
  slug: shortcut-software-labels-api
- baseURL: https://api.app.shortcut.com
  baseurl_source: declared
  description: The Linked Files API from Shortcut Software — 2 operation(s) for linked files.
  name: Shortcut Software Linked Files API
  phrasing_intents:
  - id: listLinkedFiles
    intent: List linked files
    question: Which files have been linked to stories in Shortcut?
  - id: createLinkedFile
    intent: Link a file from an integration
    question: How do I attach a file from Google Drive or Dropbox to a story?
  - id: getLinkedFile
    intent: Get a linked file
    question: What story is a particular linked file attached to?
  - id: updateLinkedFile
    intent: Update a linked file
    question: Can I change the description or thumbnail of a linked file?
  - id: deleteLinkedFile
    intent: Delete a linked file
    question: How do I unlink a file from a story?
  phrasing_ops: 5
  slug: shortcut-software-linked-files-api
- baseURL: https://api.app.shortcut.com
  baseurl_source: declared
  description: The Member API from Shortcut Software — 1 operation(s) for member.
  name: Shortcut Software Member API
  phrasing_intents:
  - id: getCurrentMemberInfo
    intent: Get my own Shortcut profile
    question: Which user is the API token authenticated as?
  phrasing_ops: 1
  slug: shortcut-software-member-api
- baseURL: https://api.app.shortcut.com
  baseurl_source: declared
  description: The Members API from Shortcut Software — 2 operation(s) for members.
  name: Shortcut Software Members API
  phrasing_intents:
  - id: listMembers
    intent: List members of the workspace
    question: Who are the members of my Shortcut workspace?
  - id: getMember
    intent: Get a workspace member
    question: What role and email does a particular member have?
  phrasing_ops: 2
  slug: shortcut-software-members-api
- baseURL: https://api.app.shortcut.com
  baseurl_source: declared
  description: The Milestones API from Shortcut Software — 3 operation(s) for milestones.
  name: Shortcut Software Milestones API
  phrasing_intents:
  - id: listMilestones
    intent: List milestones (deprecated)
    question: How do I list milestones in Shortcut?
  - id: createMilestone
    intent: Create a milestone (deprecated)
    question: How do I create a milestone through the API?
  - id: getMilestone
    intent: Get a milestone (deprecated)
    question: How do I look up one milestone by its public ID?
  - id: updateMilestone
    intent: Update a milestone (deprecated)
    question: How do I mark a milestone as completed?
  - id: deleteMilestone
    intent: Delete a milestone (deprecated)
    question: How do I delete a milestone?
  - id: listMilestoneEpics
    intent: List epics in a milestone (deprecated)
    question: Which epics belong to a milestone?
  phrasing_ops: 6
  slug: shortcut-software-milestones-api
- baseURL: https://api.app.shortcut.com
  baseurl_source: declared
  description: The Objectives API from Shortcut Software — 5 operation(s) for objectives.
  name: Shortcut Software Objectives API
  phrasing_intents:
  - id: listObjectives
    intent: List objectives
    question: What objectives are set up in Shortcut?
  - id: createObjective
    intent: Create an objective
    question: How do I create a new objective?
  - id: getObjective
    intent: Get an objective
    question: What are the details of one objective?
  - id: updateObjective
    intent: Update an objective
    question: How do I rename an objective?
  - id: deleteObjective
    intent: Delete an objective
    question: How do I delete an objective?
  - id: listObjectiveEpics
    intent: List an objective's epics
    question: Which epics belong to an objective?
  - id: getObjectiveHealth
    intent: Get an objective's health status
    question: What is the current health status of an objective?
  - id: createObjectiveHealth
    intent: Record an objective's health status
    question: How do I record a health status for an objective?
  phrasing_ops: 9
  slug: shortcut-software-objectives-api
- baseURL: https://api.app.shortcut.com
  baseurl_source: declared
  description: The Projects API from Shortcut Software — 3 operation(s) for projects.
  name: Shortcut Software Projects API
  phrasing_intents:
  - id: listProjects
    intent: List projects
    question: Which projects exist in our workspace?
  - id: createProject
    intent: Create a project
    question: How do I create a new project?
  - id: getProject
    intent: Get a project
    question: What are the details of one project?
  - id: updateProject
    intent: Update a project
    question: How do I rename a project or change its color?
  - id: deleteProject
    intent: Delete a project
    question: How do I delete a project?
  - id: listStories
    intent: List stories in a project
    question: What stories are in a project?
  phrasing_ops: 6
  slug: shortcut-software-projects-api
- baseURL: https://api.app.shortcut.com
  baseurl_source: declared
  description: The Repositories API from Shortcut Software — 2 operation(s) for repositories.
  name: Shortcut Software Repositories API
  phrasing_intents:
  - id: listRepositories
    intent: List linked repositories
    question: Which version control repositories are linked to Shortcut?
  - id: getRepository
    intent: Get a linked repository
    question: What is the name and URL of a linked repository?
  phrasing_ops: 2
  slug: shortcut-software-repositories-api
- baseURL: https://api.app.shortcut.com
  baseurl_source: declared
  description: The Search API from Shortcut Software — 7 operation(s) for search.
  name: Shortcut Software Search API
  phrasing_intents:
  - id: search
    intent: Search Epics and Stories
    question: How do I find stories and epics matching a keyword?
  - id: searchDocuments
    intent: Search documents by title
    question: How do I find documents whose title matches a word?
  - id: searchEpics
    intent: Search epics
    question: How do I find epics matching a keyword?
  - id: searchIterations
    intent: Search iterations
    question: How do I find iterations matching a keyword?
  - id: searchMilestones
    intent: Search milestones
    question: How do I find milestones matching a keyword?
  - id: searchObjectives
    intent: Search objectives
    question: How do I find objectives matching a keyword?
  - id: searchStories
    intent: Search stories
    question: How do I find stories matching a keyword?
  phrasing_ops: 7
  slug: shortcut-software-search-api
- baseURL: https://api.app.shortcut.com
  baseurl_source: declared
  description: The Stories API from Shortcut Software — 13 operation(s) for stories.
  name: Shortcut Software Stories API
  phrasing_intents:
  - id: createStory
    intent: Create a story
    question: How do I add a new feature or bug to a project?
  - id: createMultipleStories
    intent: Create several stories in one request
    question: Can I create many stories in a single request?
  - id: updateMultipleStories
    intent: Update several stories at once
    question: Can I move a batch of stories to a different workflow state?
  - id: deleteMultipleStories
    intent: Delete several archived stories
    question: Can I delete a batch of archived stories at once?
  - id: createStoryFromTemplate
    intent: Create a story from a template
    question: How do I create a story from a saved story template?
  - id: queryStories
    intent: Search stories
    question: Which stories are overdue or have a deadline?
  - id: getStory
    intent: Get a story
    question: How do I look up a story by its public ID?
  - id: updateStory
    intent: Update a story
    question: Can I change a story's name, description or owner?
  phrasing_ops: 23
  slug: shortcut-software-stories-api
- baseURL: https://api.app.shortcut.com
  baseurl_source: declared
  description: The Story Links API from Shortcut Software — 2 operation(s) for story links.
  name: Shortcut Software Story Links API
  phrasing_intents:
  - id: createStoryLink
    intent: Link two stories together
    question: How do I say one story blocks another?
  - id: getStoryLink
    intent: Get a story link
    question: What stories and relationship does a story link connect?
  - id: updateStoryLink
    intent: Change a story link
    question: Can I change the verb on an existing story link?
  - id: deleteStoryLink
    intent: Remove a story link
    question: How do I unlink two stories?
  phrasing_ops: 4
  slug: shortcut-software-story-links-api
- baseURL: https://api.app.shortcut.com
  baseurl_source: declared
  description: The Workflows API from Shortcut Software — 2 operation(s) for workflows.
  name: Shortcut Software Workflows API
  phrasing_intents:
  - id: listWorkflows
    intent: List workflows in the workspace
    question: Which workflows are available in my Shortcut workspace?
  - id: getWorkflow
    intent: Get a workflow's details
    question: What does a particular workflow do and how is it configured?
  phrasing_ops: 2
  slug: shortcut-software-workflows-api
artifact_total: 91
asyncapis:
- description: ''
  name: Shortcut Software Webhooks
  slug: shortcut-software-webhooks
collections:
- collection_type: postman
  name: Shortcut Categories API
  slug: postman-shortcut-software-categories-api
- collection_type: postman
  name: Shortcut Categories Custom Fields API
  slug: postman-shortcut-software-custom-fields-api
- collection_type: postman
  name: Shortcut Categories Documents API
  slug: postman-shortcut-software-documents-api
- collection_type: postman
  name: Shortcut Categories Entity Templates API
  slug: postman-shortcut-software-entity-templates-api
- collection_type: postman
  name: Shortcut Categories Epic Workflow API
  slug: postman-shortcut-software-epic-workflow-api
- collection_type: postman
  name: Shortcut Categories Epics API
  slug: postman-shortcut-software-epics-api
- collection_type: postman
  name: Shortcut Categories External Link API
  slug: postman-shortcut-software-external-link-api
- collection_type: postman
  name: Shortcut Categories Files API
  slug: postman-shortcut-software-files-api
- collection_type: postman
  name: Shortcut Categories Groups API
  slug: postman-shortcut-software-groups-api
- collection_type: postman
  name: Shortcut Categories Health API
  slug: postman-shortcut-software-health-api
- collection_type: postman
  name: Shortcut Categories Integrations API
  slug: postman-shortcut-software-integrations-api
- collection_type: postman
  name: Shortcut Categories Iterations API
  slug: postman-shortcut-software-iterations-api
- collection_type: postman
  name: Shortcut Categories Key Results API
  slug: postman-shortcut-software-key-results-api
- collection_type: postman
  name: Shortcut Categories Labels API
  slug: postman-shortcut-software-labels-api
- collection_type: postman
  name: Shortcut Categories Linked Files API
  slug: postman-shortcut-software-linked-files-api
- collection_type: postman
  name: Shortcut Categories Member API
  slug: postman-shortcut-software-member-api
- collection_type: postman
  name: Shortcut Categories Members API
  slug: postman-shortcut-software-members-api
- collection_type: postman
  name: Shortcut Categories Milestones API
  slug: postman-shortcut-software-milestones-api
- collection_type: postman
  name: Shortcut Categories Objectives API
  slug: postman-shortcut-software-objectives-api
- collection_type: postman
  name: Shortcut Categories Projects API
  slug: postman-shortcut-software-projects-api
- collection_type: postman
  name: Shortcut Categories Repositories API
  slug: postman-shortcut-software-repositories-api
- collection_type: postman
  name: Shortcut Categories Search API
  slug: postman-shortcut-software-search-api
- collection_type: postman
  name: Shortcut Categories Stories API
  slug: postman-shortcut-software-stories-api
- collection_type: postman
  name: Shortcut Categories Story Links API
  slug: postman-shortcut-software-story-links-api
- collection_type: postman
  name: Shortcut Categories Workflows API
  slug: postman-shortcut-software-workflows-api
- collection_type: open
  name: Shortcut Categories API
  slug: open-shortcut-software-categories-api
- collection_type: open
  name: Shortcut Categories Custom Fields API
  slug: open-shortcut-software-custom-fields-api
- collection_type: open
  name: Shortcut Categories Documents API
  slug: open-shortcut-software-documents-api
- collection_type: open
  name: Shortcut Categories Entity Templates API
  slug: open-shortcut-software-entity-templates-api
- collection_type: open
  name: Shortcut Categories Epic Workflow API
  slug: open-shortcut-software-epic-workflow-api
- collection_type: open
  name: Shortcut Categories Epics API
  slug: open-shortcut-software-epics-api
- collection_type: open
  name: Shortcut Categories External Link API
  slug: open-shortcut-software-external-link-api
- collection_type: open
  name: Shortcut Categories Files API
  slug: open-shortcut-software-files-api
- collection_type: open
  name: Shortcut Categories Groups API
  slug: open-shortcut-software-groups-api
- collection_type: open
  name: Shortcut Categories Health API
  slug: open-shortcut-software-health-api
- collection_type: open
  name: Shortcut Categories Integrations API
  slug: open-shortcut-software-integrations-api
- collection_type: open
  name: Shortcut Categories Iterations API
  slug: open-shortcut-software-iterations-api
- collection_type: open
  name: Shortcut Categories Key Results API
  slug: open-shortcut-software-key-results-api
- collection_type: open
  name: Shortcut Categories Labels API
  slug: open-shortcut-software-labels-api
- collection_type: open
  name: Shortcut Categories Linked Files API
  slug: open-shortcut-software-linked-files-api
- collection_type: open
  name: Shortcut Categories Member API
  slug: open-shortcut-software-member-api
- collection_type: open
  name: Shortcut Categories Members API
  slug: open-shortcut-software-members-api
- collection_type: open
  name: Shortcut Categories Milestones API
  slug: open-shortcut-software-milestones-api
- collection_type: open
  name: Shortcut Categories Objectives API
  slug: open-shortcut-software-objectives-api
- collection_type: open
  name: Shortcut Categories Projects API
  slug: open-shortcut-software-projects-api
- collection_type: open
  name: Shortcut Categories Repositories API
  slug: open-shortcut-software-repositories-api
- collection_type: open
  name: Shortcut Categories Search API
  slug: open-shortcut-software-search-api
- collection_type: open
  name: Shortcut Categories Stories API
  slug: open-shortcut-software-stories-api
- collection_type: open
  name: Shortcut Categories Story Links API
  slug: open-shortcut-software-story-links-api
- collection_type: open
  name: Shortcut Categories Workflows API
  slug: open-shortcut-software-workflows-api
common:
- group: commercial
  href: https://artifacts.apis.io/shortcut-software/plans/shortcut-software-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/shortcut-software-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/shortcut-software/rate-limits/shortcut-software-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/shortcut-software-rate-limits.yml
- group: company
  title: ''
  type: Blog
  url: https://www.shortcut.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.shortcut.com/blog/rss.xml
- group: other
  href: https://artifacts.apis.io/shortcut-software/capabilities/shortcut-software-capability-edges.yml
  title: Shortcut Software Business Capability Map
  type: CapabilityMap
  url: capabilities/shortcut-software-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.shortcut.com/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/shortcut-software/overview
- group: commercial
  href: https://artifacts.apis.io/shortcut-software/terms/shortcut-software-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/shortcut-software-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/shortcut-software/privacy/shortcut-software-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/shortcut-software-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/shortcut-software/compliance/shortcut-software-compliance.yml
  title: ''
  type: Attestations
  url: compliance/shortcut-software-compliance.yml
- group: other
  href: https://artifacts.apis.io/shortcut-software/eligibility/shortcut-software-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/shortcut-software-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/shortcut-software/data-license/shortcut-software-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/shortcut-software-data-license.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.shortcut.com
- group: docs
  title: ''
  type: Documentation
  url: https://developer.shortcut.com/api/rest/v3
- group: docs
  title: ''
  type: APIReference
  url: https://developer.shortcut.com/api/rest/v3
- group: start
  title: ''
  type: GettingStarted
  url: https://help.shortcut.com/hc/en-us/articles/207696406-Using-the-Shortcut-API
- group: operate
  title: ''
  type: Support
  url: https://help.shortcut.com
- group: company
  title: ''
  type: Blog
  url: https://www.shortcut.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/useshortcut
- group: commercial
  title: ''
  type: Pricing
  url: https://www.shortcut.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://app.shortcut.com/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.shortcut.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.shortcut.com/privacy
- group: auth
  href: https://artifacts.apis.io/shortcut-software/authentication/shortcut-software-authentication.yml
  title: ''
  type: Authentication
  url: authentication/shortcut-software-authentication.yml
- group: auth
  href: https://artifacts.apis.io/shortcut-software/scopes/shortcut-software-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/shortcut-software-scopes.yml
- group: agent
  href: https://artifacts.apis.io/shortcut-software/well-known/shortcut-software-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/shortcut-software-well-known.yml
- group: build
  href: https://artifacts.apis.io/shortcut-software/packages/shortcut-software-packages.yml
  title: ''
  type: Packages
  url: packages/shortcut-software-packages.yml
- group: build
  href: https://artifacts.apis.io/shortcut-software/packages/shortcut-software-packages.yml
  title: ''
  type: SDKs
  url: packages/shortcut-software-packages.yml
- group: agent
  href: https://artifacts.apis.io/shortcut-software/mcp/shortcut-software-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/shortcut-software-mcp.yml
- group: agent
  href: https://artifacts.apis.io/shortcut-software/llms/shortcut-software-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/shortcut-software-llms.txt
- group: design
  href: https://artifacts.apis.io/shortcut-software/conventions/shortcut-software-conventions.yml
  title: ''
  type: Conventions
  url: conventions/shortcut-software-conventions.yml
- group: design
  href: https://artifacts.apis.io/shortcut-software/errors/shortcut-software-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/shortcut-software-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/shortcut-software/rate-limits/shortcut-software-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/shortcut-software-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/shortcut-software/lifecycle/shortcut-software-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/shortcut-software-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.shortcut.com
- group: operate
  href: https://artifacts.apis.io/shortcut-software/lifecycle/shortcut-software-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/shortcut-software-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/shortcut-software/changelog/shortcut-software-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/shortcut-software-changelog.yml
- group: design
  href: https://artifacts.apis.io/shortcut-software/conformance/shortcut-software-conformance.yml
  title: ''
  type: Conformance
  url: conformance/shortcut-software-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.shortcut.com/security
- group: auth
  href: https://artifacts.apis.io/shortcut-software/security/shortcut-software-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/shortcut-software-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.shortcut.com/disclosure/
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.shortcut.com/security
- group: auth
  href: https://artifacts.apis.io/shortcut-software/security/shortcut-software-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shortcut-software-domain-security.yml
- group: design
  href: https://artifacts.apis.io/shortcut-software/asyncapi/shortcut-software-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/shortcut-software-webhooks.yml
- group: design
  href: https://artifacts.apis.io/shortcut-software/data-model/shortcut-software-data-model.yml
  title: ''
  type: DataModel
  url: data-model/shortcut-software-data-model.yml
- group: other
  href: https://artifacts.apis.io/shortcut-software/overlays/shortcut-software-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/shortcut-software-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/shortcut-software/agentic-access/shortcut-software-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/shortcut-software-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/shortcut-software/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
created: '2026-07-17'
description: Shortcut (formerly Clubhouse, renamed 2021) is a fast, lightweight project-management platform where software teams and their AI agents plan, build, and ship together — issue tracking, sprints, docs, and roadmaps in one tool. Founded in 2014 in New York City by Kurt Schrader and Andrew Childs and backed by Battery Ventures and Greylock, it is used by more than 10,000 companies. Shortcut exposes a full REST API v3 (api.app.shortcut.com) covering Stories, Epics, Iterations, Objectives, Docs, Workflows, and more, secured by a Shortcut-Token API key or OAuth 2.0, plus outgoing webhooks and an official hosted MCP server for agent coordination (Korey AI).
finops:
- has_sources: true
  method: derived
  name: Shortcut Software Finops
  primary_unit: user/month
  service_category: ''
  slug: shortcut-software-finops
  template: false
image: https://www.shortcut.com/favicon.ico
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.shortcut.com over HTTP requiring OAuth.
  name: Shortcut Software MCP Server
  slug: shortcut
modified: '2026-10-06'
name: Shortcut Software
nav: Providers
network: true
overview: 'Shortcut Software publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 25 APIs, including Categories API, Custom Fields API, Documents API, and 22 more. Tagged areas include Company, Project Management, Issue Tracking, Agile, and Developer Tools.


  The Shortcut Software catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Shortcut Software''s developer surface includes engineering blog, documentation, API reference, getting-started guide, support, pricing, signup flow, and 41 more developer resources.'
plans:
- name: Shortcut Software Plans Pricing
  plan_count: 4
  slug: shortcut-software-plans-pricing
- name: Shortcut Software Price Estimates
  plan_count: 0
  slug: shortcut-software-price-estimates
random_paper: 12
rate_limits:
- limit_count: 1
  name: Shortcut Software Rate Limits
  slug: shortcut-software-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Shortcut Software API Rules
  rule_count: 57
  severity_counts:
    error: 46
    hint: 0
    info: 5
    warn: 6
  slug: shortcut-software-rules
scopes:
- name: Shortcut Software Scopes
  scope_count: 6
  slug: shortcut-software-scopes
  summary_line: 6 scopes · authorizationCode
score:
  band: exemplar
  composite: 68.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.78
      facet: regulatory
      mean: 15.1
      score: 47.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 64.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 68.67
  coverage:
    artifact_dirs: 42
    catalog_earned: 64.5
    catalog_earned_first_party: 20.0
    catalog_gap: 50.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 87.2
    contract_governance: 31.8
    contract_quality: 64.2
    developer_ergonomics: 49.4
    discoverability: 75.0
    operational_transparency: 76.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 68.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 25
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 47.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/shortcut-software/shortcut-software-2026-08-17T080443.png
security:
- kind: authentication
  name: Shortcut Software Authentication
  slug: shortcut-software-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Shortcut Software Domain Security
  slug: shortcut-software-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Shortcut Software Vulnerability Disclosure
  slug: shortcut-software-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: Shortcut Software Trust Center
  slug: shortcut-software-trust-center
  summary_line: SOC 2 Type 2, HIPAA (BAA on Business/Enterprise), GDPR, PCI DSS (card handling via Stripe)
skill_count: 3
skills:
- name: Create and track a Story
  slug: shortcut-software-create-and-track-story
  url: https://artifacts.apis.io/shortcut-software/skills/shortcut-software-create-and-track-story.md
- name: Plan an iteration (sprint)
  slug: shortcut-software-plan-an-iteration
  url: https://artifacts.apis.io/shortcut-software/skills/shortcut-software-plan-an-iteration.md
- name: Search the workspace
  slug: shortcut-software-search-workspace
  url: https://artifacts.apis.io/shortcut-software/skills/shortcut-software-search-workspace.md
slug: shortcut-software
tags:
- Company
- Project Management
- Issue Tracking
- Agile
- Developer Tools
- Software Development
- Sprints
- Roadmaps
website: https://www.shortcut.com/
---
