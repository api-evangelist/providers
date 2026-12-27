---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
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
    cli: quarter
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
    openapi_examples: partial
    operation_distinctiveness: false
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 77
  human_in_the_loop: 0
  name: Workday Business Processes Agentic Access
  operation_count: 201
  slug: workday-business-processes-agentic-access
  summary_line: 201 operations · 77 acting
api_count: 5
apis:
- description: 'The Workday Web Services Integrations service, v47.0. Carries the eight SOAP business process operations — Approve, Cancel, Deny, Rescind and Send Back a business process, Reassign a business process '
  name: Workday Integrations SOAP Service (business process operations)
  slug: workday-business-processes-integrations-soap-service
- baseURL: https://{tenantHostname}/businessProcess/v1
  baseurl_source: declared
  description: Changes for v2023.10
  name: Workday Business Processes 03/11/2023 API
  phrasing_intents:
  - id: post202310EventStepsByIDToDo
    intent: Submit or save a to-do step
    question: How do I submit a to-do step in Adaptive Planning?
  phrasing_ops: 1
  slug: workday-business-processes-03-11-2023-api
- baseURL: https://{tenantHostname}/businessProcess/v1
  baseurl_source: declared
  description: Changes for v2021.13
  name: Workday Business Processes 03/15/2021 API
  phrasing_intents:
  - id: get202113Events
    intent: List business process events
    question: Which business process events were initiated after a certain date?
  phrasing_ops: 1
  slug: workday-business-processes-03-15-2021-api
- baseURL: https://{tenantHostname}/businessProcess/v1
  baseurl_source: declared
  description: Changes for v2026.11
  name: Workday Business Processes 03/18/2026 API
  phrasing_intents:
  - id: post202611EventStepsByIDReassign
    intent: Reassign a business process event step
    question: How do I reassign a step in a business process to someone else?
  - id: get202611TypesByIDAttachmentCategories
    intent: List attachment categories for a business process type
    question: Which attachment categories can be selected for a business process type?
  - id: post202611EventsByIDRescind
    intent: Rescind a business process event
    question: How do I revoke a business process event I already created?
  - id: post202611EventsByIDCancel
    intent: Cancel a business process event
    question: Can I cancel a business process event that's still in progress?
  - id: post202611EventStepsByIDDeny
    intent: Deny a business process event step
    question: How do I reject an assignment in a business process?
  - id: post202611EventStepsByIDToDo
    intent: Post a to-do action on a business process step
    question: How do I record a to-do action on a business process step?
  - id: post202611EventStepsByIDSendBack
    intent: Send a business process step back
    question: Can I return a business process step to the sender with a reason?
  - id: post202611EventStepsByIDApprove
    intent: Approve a business process event step
    question: How do I approve a business process step I've received?
  phrasing_ops: 18
  slug: workday-business-processes-03-18-2026-api
- baseURL: https://{tenantHostname}/businessProcess/v1
  baseurl_source: declared
  description: Changes for v2023.13
  name: Workday Business Processes 04/01/2023 API
  phrasing_intents:
  - id: post202313EventStepsByIDToDo
    intent: Approve or save a business process To Do step
    question: Can a business process worker submit or save a To Do action in a process step?
  phrasing_ops: 1
  slug: workday-business-processes-04-01-2023-api
- baseURL: https://{tenantHostname}/businessProcess/v1
  baseurl_source: declared
  description: Changes for v2022.14
  name: Workday Business Processes 04/02/2022 API
  phrasing_intents:
  - id: post202214EventStepsByIDSubmit
    intent: Submit a business process event step
    question: How do I submit a business process event step in Workday?
  phrasing_ops: 1
  slug: workday-business-processes-04-02-2022-api
- baseURL: https://{tenantHostname}/businessProcess/v1
  baseurl_source: declared
  description: Changes for v2023.16
  name: Workday Business Processes 04/24/2023 API
  phrasing_intents:
  - id: post202316EventStepsByIDQuestionnaire
    intent: Answer a questionnaire step in a business process
    question: How do I submit answers to a questionnaire step in a business process?
  phrasing_ops: 1
  slug: workday-business-processes-04-24-2023-api
- baseURL: https://{tenantHostname}/businessProcess/v1
  baseurl_source: declared
  description: Changes for v2025.20
  name: Workday Business Processes 05/17/2025 API
  phrasing_intents:
  - id: post202520EventsByIDRescind
    intent: Rescind a business process event
    question: How do I cancel a business process event by its ID?
  phrasing_ops: 1
  slug: workday-business-processes-05-17-2025-api
- baseURL: https://{tenantHostname}/businessProcess/v1
  baseurl_source: declared
  description: Changes for v2026.23
  name: Workday Business Processes 06/08/2026 API
  phrasing_intents:
  - id: post202623EventStepsByIDApprove
    intent: Approve a business process event step
    question: How do I approve a business process event step in Workday?
  - id: get202623EventSteps
    intent: List business process event steps
    question: Which steps in business processes am I waiting on?
  phrasing_ops: 2
  slug: workday-business-processes-06-08-2026-api
- baseURL: https://{tenantHostname}/businessProcess/v1
  baseurl_source: declared
  description: Changes for v2024.24
  name: Workday Business Processes 06/15/2024 API
  phrasing_intents:
  - id: get202424Types
    intent: List business process types
    question: What business process types are available for my tenant?
  - id: get202424TypesByID
    intent: Get a business process type
    question: What are the details of one business process type?
  - id: get202424TypesByIDAttachmentCategories
    intent: List attachment categories for a process type
    question: Which attachment categories can I attach to a process type?
  - id: post202424EventStepsByIDToDo
    intent: Submit or save a business process step
    question: How do I submit a business process step?
  - id: get202424Events
    intent: List business process events
    question: Which business process events are waiting for me?
  - id: get202424EventsByIDAttachments
    intent: List attachments on a process event
    question: What attachments are on a business process event?
  - id: get202424EventsByIDComments
    intent: List comments on a process event
    question: What comments have been left on a business process event?
  - id: get202424EventsByIDInProgressSteps
    intent: List steps in progress on a process event
    question: Which steps of a business process event are still in progress?
  phrasing_ops: 17
  slug: workday-business-processes-06-15-2024-api
- baseURL: https://{tenantHostname}/businessProcess/v1
  baseurl_source: declared
  description: Changes for v2026.24
  name: Workday Business Processes 06/15/2026 API
  phrasing_intents:
  - id: post202624EventsByIDRescind
    intent: Rescind a business process event
    question: How do I rescind a business process event I started by mistake?
  - id: post202624EventsByIDCancel
    intent: Cancel a business process event
    question: How do I cancel a business process event that is still in progress?
  - id: get202624Types
    intent: List business process types
    question: What business process types exist in Adaptive Planning?
  - id: get202624TypesByID
    intent: Get a business process type
    question: What are the details of one business process type?
  - id: get202624TypesByIDAttachmentCategories
    intent: List an event type's attachment categories
    question: Which attachment categories can I attach to a given business process type?
  - id: post202624EventStepsByIDReassign
    intent: Reassign a business process event step
    question: How do I reassign a business process step to someone else?
  - id: post202624EventStepsByIDDeny
    intent: Deny a business process event step
    question: How do I reject a step in a business process?
  - id: post202624EventStepsByIDApprove
    intent: Approve a business process event step
    question: How do I approve a pending step in my business process?
  phrasing_ops: 21
  slug: workday-business-processes-06-15-2026-api
- baseURL: https://{tenantHostname}/businessProcess/v1
  baseurl_source: declared
  description: Changes for v2026.26
  name: Workday Business Processes 06/30/2026 API
  phrasing_intents:
  - id: get202626Types
    intent: List business process types
    question: What types of business processes can I create events for?
  - id: get202626TypesByID
    intent: Get a business process type
    question: What are the details of one business process type?
  - id: get202626TypesByIDAttachmentCategories
    intent: List attachment categories for a process type
    question: Which attachments can I add to events of a given business process type?
  - id: post202626EventsByIDRescind
    intent: Rescind a business process event
    question: How do I rescind a business process event I started?
  - id: post202626EventsByIDCancel
    intent: Cancel a business process event
    question: How do I cancel a business process event?
  - id: post202626EventStepsByIDReassign
    intent: Reassign a business process event step
    question: Can I reassign a step in a business process to someone else?
  - id: post202626EventStepsByIDDeny
    intent: Deny a business process event step
    question: How do I reject a specific step in a business process?
  - id: post202626EventStepsByIDApprove
    intent: Approve a business process event step
    question: How do I approve a pending step in a business process?
  phrasing_ops: 20
  slug: workday-business-processes-06-30-2026-api
- baseURL: https://{tenantHostname}/businessProcess/v1
  baseurl_source: declared
  description: Changes for v2023.28
  name: Workday Business Processes 07/15/2023 API
  phrasing_intents:
  - id: get202328TypesByIDAttachmentCategories
    intent: List attachment categories for a type
    question: What attachment categories are defined for a business process type?
  - id: get202328EventsByIDAttachments
    intent: List attachments on a business process event
    question: Which attachments are on a business process event?
  - id: get202328EventsByIDComments
    intent: List comments on a business process event
    question: What comments have been left on a business process event?
  - id: post202328EventStepsByIDSendBack
    intent: Send a business process step back
    question: How do I send a business process step back to the previous approver?
  phrasing_ops: 4
  slug: workday-business-processes-07-15-2023-api
- baseURL: https://{tenantHostname}/businessProcess/v1
  baseurl_source: declared
  description: Changes for v2022.32
  name: Workday Business Processes 08/06/2022 API
  phrasing_intents:
  - id: get202232Types
    intent: List business process types
    question: Which business process types are available for adaptive planning?
  - id: get202232TypesByID
    intent: Get a business process type
    question: What are the details of one business process type?
  - id: get202232TypesByIDAttachmentCategories
    intent: List attachment categories for a process type
    question: Which attachment categories apply to a given business process type?
  - id: get202232Events
    intent: List business process events
    question: What business process events are in progress?
  - id: get202232EventsByIDAttachments
    intent: List attachments on a process event
    question: What documents are attached to a business process event?
  - id: get202232EventsByIDComments
    intent: List comments on a process event
    question: What comments have been left on a business process event?
  - id: get202232EventsByIDInProgressSteps
    intent: List steps in progress on a process event
    question: Which steps of a business process event are still in progress?
  - id: post202232EventStepsByIDDeny
    intent: Deny a step in a process event
    question: How do I reject a step in a business process event?
  phrasing_ops: 15
  slug: workday-business-processes-08-06-2022-api
- baseURL: https://{tenantHostname}/businessProcess/v1
  baseurl_source: declared
  description: Changes for v2026.33
  name: Workday Business Processes 08/17/2026 API
  phrasing_intents:
  - id: get202633TypesByID
    intent: Look up a business process type
    question: What are the details of a business process type?
  - id: get202633TypesByIDAttachmentCategories
    intent: List attachment categories for a process type
    question: Which attachment categories can a business process type have?
  - id: post202633EventsByIDRescind
    intent: Rescind a business process event
    question: How do I cancel a business process event entirely?
  - id: post202633EventsByIDCancel
    intent: Cancel a business process event
    question: Can I cancel a business process event that is still in progress?
  - id: get202633EventsByIDRemainingSteps
    intent: List steps left on a process event
    question: Which steps remain on a business process event?
  - id: get202633EventsByIDComments
    intent: List comments on a process event
    question: What comments have been left on a business process event?
  - id: get202633EventsByID
    intent: Get a business process event
    question: What are the details of a business process event?
  - id: get202633EventsByIDInProgressSteps
    intent: List steps in progress on a process event
    question: Which steps of a business process event are currently in progress?
  phrasing_ops: 17
  slug: workday-business-processes-08-17-2026-api
- baseURL: https://{tenantHostname}/businessProcess/v1
  baseurl_source: declared
  description: Changes for v2021.37
  name: Workday Business Processes 09/01/2021 API
  phrasing_intents:
  - id: get202137EventsByIDComments
    intent: List comments on a business process event
    question: What comments have been left on a business process event?
  - id: get202137Types
    intent: List business process types
    question: What business process types exist in Adaptive Planning?
  - id: get202137TypesByID
    intent: Get a business process type
    question: What are the details of one business process type?
  - id: get202137TypesByIDAttachmentCategories
    intent: List attachment categories for a process type
    question: Which attachment categories can I attach to a process type?
  - id: get202137Events
    intent: List business process events
    question: Which business process events are waiting for me?
  - id: get202137EventsByIDAttachments
    intent: List attachments on a business process event
    question: What files are attached to a business process event?
  - id: get202137EventsByIDInProgressSteps
    intent: List in-progress steps of a business process event
    question: Which steps of a business process event are still in progress?
  - id: post202137EventStepsByIDDeny
    intent: Deny a business process event step
    question: How do I reject a step in a business process event?
  phrasing_ops: 16
  slug: workday-business-processes-09-01-2021-api
- baseURL: https://{tenantHostname}/businessProcess/v1
  baseurl_source: declared
  description: Changes for v2021.38
  name: Workday Business Processes 09/09/2021 API
  phrasing_intents:
  - id: get202138EventSteps
    intent: List steps of a business process event
    question: What steps make up a business process event?
  phrasing_ops: 1
  slug: workday-business-processes-09-09-2021-api
- baseURL: https://{tenantHostname}/businessProcess/v1
  baseurl_source: declared
  description: Changes for v2022.38
  name: Workday Business Processes 09/19/2022 API
  phrasing_intents:
  - id: get202238Events
    intent: List business process events
    question: Which business process events were completed by a given date?
  - id: get202238EventSteps
    intent: List steps of business process events
    question: What steps are pending on a business process event?
  phrasing_ops: 2
  slug: workday-business-processes-09-19-2022-api
- baseURL: https://{tenantHostname}/businessProcess/v1
  baseurl_source: declared
  description: Changes for v2024.39
  name: Workday Business Processes 09/28/2024 API
  phrasing_intents:
  - id: post202439EventsByIDCancel
    intent: Cancel a business process event
    question: How do I cancel a business process event that's still running?
  phrasing_ops: 1
  slug: workday-business-processes-09-28-2024-api
- baseURL: https://{tenantHostname}/businessProcess/v1
  baseurl_source: declared
  description: Changes for v2025.49
  name: Workday Business Processes 12/06/2025 API
  phrasing_intents:
  - id: get202549ValuesSendBackTo
    intent: List values for send-back parameters
    question: Which values can I send back to another endpoint parameter?
  phrasing_ops: 1
  slug: workday-business-processes-12-06-2025-api
- baseURL: https://{tenantHostname}/businessProcess/v1
  baseurl_source: declared
  description: Changes for v2025.50
  name: Workday Business Processes 12/15/2025 API
  phrasing_intents:
  - id: get202550Types
    intent: List business process types
    question: What business process types are available in Workday?
  - id: post202550EventsByIDRescind
    intent: Rescind a business process event
    question: How do I cancel a business process event that was sent by mistake?
  - id: get202550TypesByID
    intent: Get a business process type
    question: What are the details of one business process type?
  - id: post202550EventsByIDCancel
    intent: Cancel a business process event
    question: How do I cancel a business process event that hasn't completed yet?
  - id: get202550TypesByIDAttachmentCategories
    intent: List attachment categories for a process type
    question: Which attachment categories can I attach to a business process type?
  - id: post202550EventStepsByIDToDo
    intent: Mark a process step as to do
    question: How do I mark a business process step as to do?
  - id: get202550Events
    intent: List business process events
    question: Which business process events have been completed?
  - id: get202550EventsByIDAttachments
    intent: List attachments on a process event
    question: What attachments are attached to a business process event?
  phrasing_ops: 19
  slug: workday-business-processes-12-15-2025-api
- baseURL: https://{tenantHostname}/businessProcess/v1
  baseurl_source: declared
  description: Manage approval steps and approval chains
  name: Workday Business Processes Approvals API
  phrasing_intents:
  - id: approveInboxItem
    intent: Approve an inbox item
    question: How do I approve an inbox item so the process moves forward?
  - id: denyInboxItem
    intent: Deny an inbox item
    question: How do I reject an inbox item in my Workday inbox?
  phrasing_ops: 2
  slug: workday-business-processes-approvals-api
- baseURL: https://{tenantHostname}/businessProcess/v1
  baseurl_source: declared
  description: Retrieve and manage business process type definitions
  name: Workday Business Processes Business Process Definitions API
  phrasing_intents:
  - id: listBusinessProcessDefinitions
    intent: List business process definitions
    question: Which business process types are available in my tenant?
  - id: getBusinessProcessDefinition
    intent: Get a business process definition
    question: What does a particular business process type definition contain?
  phrasing_ops: 2
  slug: workday-business-processes-business-process-definitions-api
- baseURL: https://{tenantHostname}/businessProcess/v1
  baseurl_source: declared
  description: A collection of Event Task Definitions for custom business process defined in Workday.
  name: Workday Business Processes Event Task Definitions API
  phrasing_intents:
  - id: createEventTaskDefinition
    intent: Create an event task definition
    question: How do I create a new event task definition for a VPS route?
  - id: getEventTaskDefinition
    intent: List event task definitions
    question: What event task definitions are configured in Workday?
  - id: viewEventTaskDefinition
    intent: Get an event task definition
    question: What application and site does a given event task definition point to?
  - id: updateEventTaskDefinition
    intent: Replace an event task definition
    question: How do I replace an event task definition's name and application?
  - id: patchEventTaskDefinition
    intent: Patch an event task definition
    question: Can I change just the description of an event task definition?
  - id: deleteEventTaskDefinition
    intent: Delete an event task definition
    question: How do I delete an event task definition?
  phrasing_ops: 6
  slug: workday-business-processes-event-task-definitions-api
- baseURL: https://{tenantHostname}/businessProcess/v1
  baseurl_source: declared
  description: Returns a collection of events based on the specified parameters. You must specify either the worker or initiating worker query parameter. If you did not specify the worker nor the initiating worker p
  name: Workday Business Processes Events API
  phrasing_intents:
  - id: getEvents
    intent: List business process events
    question: Which business process events were initiated by a given worker?
  - id: getEventsByIDRemainingSteps
    intent: List steps left on a business process event
    question: What steps remain on a business process event I'm tracking?
  - id: postEventsByIDRescind
    intent: Rescind a business process event
    question: Can I rescind a business process event I started by mistake?
  - id: getEventsByIDComments
    intent: List comments on a business process event
    question: What comments have been left on a business process event?
  - id: getEventsByID
    intent: Get a business process event
    question: What is the current status of a specific business process event?
  - id: getEventsByIDInProgressSteps
    intent: List steps in progress on a business process event
    question: Which steps of a business process event are currently in progress?
  - id: postEventsByIDCancel
    intent: Cancel a business process event
    question: Can I cancel a business process event that is still running?
  - id: getEventsByIDAttachments
    intent: List attachments on a business process event
    question: Which documents are attached to a business process event?
  phrasing_ops: 9
  slug: workday-business-processes-events-api
- baseURL: https://{tenantHostname}/businessProcess/v1
  baseurl_source: declared
  description: Returns a collection of business process event steps based on the specified parameters. Only event steps that are awaiting action from the processing person are returned.
  name: Workday Business Processes Event Steps API
  phrasing_intents:
  - id: getEventSteps
    intent: List business process event steps
    question: Which steps are in a business process event, like approvals or questionnaires?
  - id: postEventStepsByIDQuestionnaire
    intent: Answer a questionnaire step
    question: How do I submit the answers on a questionnaire step?
  - id: postEventStepsByIDReassign
    intent: Reassign a business process step
    question: Can I reassign a step to someone else?
  - id: postEventStepsByIDDeny
    intent: Deny a business process step
    question: How do I deny a step in a business process?
  - id: getEventStepsByID
    intent: Get a business process event step
    question: What are the details of one business process step?
  - id: postEventStepsByIDToDo
    intent: Complete a To Do step
    question: How do I mark a To Do step as done?
  - id: postEventStepsByIDApprove
    intent: Approve a business process step
    question: How do I approve a step in a business process?
  - id: postEventStepsByIDSendBack
    intent: Send a step back for changes
    question: How do I send a step back to the originator?
  phrasing_ops: 8
  slug: workday-business-processes-eventsteps-api
- baseURL: https://{tenantHostname}/businessProcess/v1
  baseurl_source: declared
  description: Manage user inbox items requiring action
  name: Workday Business Processes Inbox Items API
  phrasing_intents:
  - id: listInboxItems
    intent: List pending business process inbox items
    question: What approval tasks are waiting for me in Workday?
  phrasing_ops: 1
  slug: workday-business-processes-inbox-items-api
- baseURL: https://{tenantHostname}/businessProcess/v1
  baseurl_source: declared
  description: Manage running business process instances
  name: Workday Business Processes Process Instances API
  phrasing_intents:
  - id: listProcessInstances
    intent: List business process instances
    question: Which approval workflows are running right now?
  - id: initiateProcess
    intent: Start a business process
    question: How do I kick off a new approval workflow?
  - id: getProcessInstance
    intent: Get a business process instance
    question: What is the current status of a specific workflow?
  - id: cancelProcessInstance
    intent: Cancel a running business process
    question: How do I stop an approval workflow that is still running?
  - id: listProcessSteps
    intent: List steps of a business process
    question: What steps has a workflow completed so far?
  phrasing_ops: 5
  slug: workday-business-processes-process-instances-api
- baseURL: https://{tenantHostname}/businessProcess/v1
  baseurl_source: declared
  description: Retrieves instances that can be used as values for other endpoint parameters in this service.
  name: Workday Business Processes Prompt Values API
  phrasing_intents:
  - id: getValuesSendBackTo
    intent: Get values send back to an event step
    question: Which values can I send back to a Workday event step?
  phrasing_ops: 1
  slug: workday-business-processes-prompt-values-api
- baseURL: https://{tenantHostname}/businessProcess/v1
  baseurl_source: declared
  description: Returns all business process types. Secured by Public Business Processes.
  name: Workday Business Processes Types API
  phrasing_intents:
  - id: getTypes
    intent: List business process types
    question: What business process types are available in Workday?
  - id: create
    intent: Create a custom business process type
    question: How do I create a custom business process type with initiating actions?
  - id: getTypesByID
    intent: Get a business process type by ID
    question: How do I look up one business process type by its ID?
  - id: getTypesByIDAttachmentCategories
    intent: List attachment categories for a business process type
    question: Which attachment categories can be added to a business process type?
  - id: view
    intent: Look up a custom business process type
    question: Can I view a custom business process type I created in Workday?
  - id: update
    intent: Update a custom business process type
    question: How do I rename an existing custom business process type?
  - id: delete
    intent: Delete a custom business process type
    question: How do I delete a custom business process type?
  phrasing_ops: 7
  slug: workday-business-processes-types-api
artifact_total: 74
collections:
- collection_type: postman
  name: Workday Business Process Approvals API
  slug: postman-workday-business-processes-approvals-api
- collection_type: postman
  name: Workday Business Process Approvals Business Process Definitions API
  slug: postman-workday-business-processes-business-process-definitions-api
- collection_type: postman
  name: Workday Business Process Approvals Inbox Items API
  slug: postman-workday-business-processes-inbox-items-api
- collection_type: postman
  name: Workday Business Process Approvals Process Instances API
  slug: postman-workday-business-processes-process-instances-api
- collection_type: open
  name: Workday Business Process Approvals API
  slug: open-workday-business-processes-approvals-api
- collection_type: open
  name: Workday Business Process Approvals Business Process Definitions API
  slug: open-workday-business-processes-business-process-definitions-api
- collection_type: open
  name: Workday Business Process Approvals Inbox Items API
  slug: open-workday-business-processes-inbox-items-api
- collection_type: open
  name: Workday Business Process Approvals Process Instances API
  slug: open-workday-business-processes-process-instances-api
- collection_type: open
  name: Workday Business Process API
  slug: open-workday-business-processes
common:
- group: commercial
  href: https://artifacts.apis.io/workday-business-processes/finops/workday-business-processes-finops.yml
  title: ''
  type: FinOps
  url: finops/workday-business-processes-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.workday.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.workday.com/
- group: start
  title: ''
  type: Portal
  url: https://community.workday.com
- group: docs
  title: Business Process REST APIs
  type: Documentation
  url: https://developer.workday.com/doc/GUID-e31b535f-7722-4f61-9795-a27ef9d78a86-enHYPHENus.md
- group: docs
  title: Workday REST Services Directory
  type: APIReference
  url: https://community.workday.com/sites/default/files/file-hosting/restapi/index.html
- group: start
  title: Create Your API Client
  type: GettingStarted
  url: https://developer.workday.com/doc/zwx1518028675482.md
- group: operate
  title: ''
  type: Support
  url: https://community.workday.com
- group: operate
  title: Workday Developer Forum
  type: HelpCenter
  url: https://forum.developer.workday.com/
- group: company
  title: ''
  type: Blog
  url: https://blog.workday.com/en-us/homepage.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Workday
- group: start
  title: Workday Developer Site sign in / registration
  type: SignUp
  url: https://developer.workday.com/login
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/workday-business-processes/overview
- group: commercial
  title: Workday Site Terms
  type: TermsOfService
  url: https://www.workday.com/en-us/legal/site-terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.workday.com/en-us/privacy.html
- group: auth
  title: Workday compliance certifications
  type: Compliance
  url: https://www.workday.com/en-us/why-workday/trust/compliance.html
- group: auth
  href: https://artifacts.apis.io/workday-business-processes/security/workday-business-processes-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/workday-business-processes-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/workday-business-processes/security/workday-business-processes-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/workday-business-processes-domain-security.yml
- group: operate
  title: Workday service status (customer sign-in required)
  type: StatusPage
  url: https://status.workday.com
- group: operate
  href: https://artifacts.apis.io/workday-business-processes/changelog/workday-business-processes-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/workday-business-processes-changelog.yml
- group: design
  href: https://artifacts.apis.io/workday-business-processes/lifecycle/workday-business-processes-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/workday-business-processes-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/workday-business-processes/authentication/workday-business-processes-authentication.yml
  title: ''
  type: Authentication
  url: authentication/workday-business-processes-authentication.yml
- group: auth
  href: https://artifacts.apis.io/workday-business-processes/scopes/workday-business-processes-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/workday-business-processes-scopes.yml
- group: design
  href: https://artifacts.apis.io/workday-business-processes/conventions/workday-business-processes-conventions.yml
  title: ''
  type: Conventions
  url: conventions/workday-business-processes-conventions.yml
- group: design
  href: https://artifacts.apis.io/workday-business-processes/errors/workday-business-processes-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/workday-business-processes-problem-types.yml
- group: design
  href: https://artifacts.apis.io/workday-business-processes/conformance/workday-business-processes-conformance.yml
  title: ''
  type: Conformance
  url: conformance/workday-business-processes-conformance.yml
- group: design
  href: https://artifacts.apis.io/workday-business-processes/data-model/workday-business-processes-data-model.yml
  title: ''
  type: DataModel
  url: data-model/workday-business-processes-data-model.yml
- group: operate
  href: https://artifacts.apis.io/workday-business-processes/rate-limits/workday-business-processes-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/workday-business-processes-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/workday-business-processes/plans/workday-business-processes-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/workday-business-processes-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/workday-business-processes/packages/workday-business-processes-packages.yml
  title: ''
  type: Packages
  url: packages/workday-business-processes-packages.yml
- group: build
  href: https://artifacts.apis.io/workday-business-processes/packages/workday-business-processes-packages.yml
  title: ''
  type: SDKs
  url: packages/workday-business-processes-packages.yml
- group: build
  href: https://artifacts.apis.io/workday-business-processes/cli/workday-business-processes-cli.yml
  title: ''
  type: CLI
  url: cli/workday-business-processes-cli.yml
- group: design
  href: https://artifacts.apis.io/workday-business-processes/components/workday-business-processes-components.yml
  title: ''
  type: Components
  url: components/workday-business-processes-components.yml
- group: start
  href: https://artifacts.apis.io/workday-business-processes/sandbox/workday-business-processes-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/workday-business-processes-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/workday-business-processes/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/workday-business-processes/mcp/workday-business-processes-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/workday-business-processes-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/workday-business-processes/agentic-access/workday-business-processes-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/workday-business-processes-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/workday-business-processes/llms/workday-business-processes-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/workday-business-processes-llms.txt
- group: other
  href: https://artifacts.apis.io/workday-business-processes/wsdl/workday-business-processes-integrations-v47.0.wsdl
  title: ''
  type: WSDL
  url: wsdl/workday-business-processes-integrations-v47.0.wsdl
- group: other
  href: https://artifacts.apis.io/workday-business-processes/overlays/workday-business-processes-business-process-overlay.yaml
  title: businessProcess v1 overlay
  type: Overlay
  url: overlays/workday-business-processes-business-process-overlay.yaml
- group: other
  href: https://artifacts.apis.io/workday-business-processes/overlays/workday-business-processes-custom-business-process-config-overlay.yaml
  title: customBusinessProcessConfig v1 overlay
  type: Overlay
  url: overlays/workday-business-processes-custom-business-process-config-overlay.yaml
- group: design
  href: https://artifacts.apis.io/workday-business-processes/json-ld/workday-business-processes-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/workday-business-processes-context.jsonld
- group: design
  href: https://artifacts.apis.io/workday-business-processes/rules/workday-business-processes-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/workday-business-processes-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/workday-business-processes/vocabulary/workday-business-processes-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/workday-business-processes-vocabulary.yml
- group: commercial
  href: https://artifacts.apis.io/workday-business-processes/terms/workday-business-processes-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/workday-business-processes-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/workday-business-processes/privacy/workday-business-processes-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/workday-business-processes-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/workday-business-processes/compliance/workday-business-processes-compliance.yml
  title: ''
  type: Attestations
  url: compliance/workday-business-processes-compliance.yml
- group: other
  href: https://artifacts.apis.io/workday-business-processes/eligibility/workday-business-processes-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/workday-business-processes-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/workday-business-processes/ai-preferences/workday-business-processes-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/workday-business-processes-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/workday-business-processes/data-license/workday-business-processes-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/workday-business-processes-data-license.yml
created: '2024-01-01'
description: 'Workday Business Processes is the workflow engine at the centre of Workday HCM and Financial Management: every hire, job change, expense report, requisition and payment runs as a business process event routed through configured approval, to-do and questionnaire steps. Workday exposes it as a first-party REST service, businessProcess v1, which reads business process types, events and event steps and performs the real actions on them — approve, deny, send back, reassign, cancel and rescind — alongside a Custom Business Process Config v1 service for authoring custom process types and event task definitions, business-process operations inside the Integrations SOAP service, and business process query fields in the Workday Graph API.'
examples:
- key_count: 2
  name: Workday Business Processes Approval Request Example
  slug: workday-business-processes-approval-request-example
- key_count: 7
  name: Workday Business Processes Business Process Definition Example
  slug: workday-business-processes-business-process-definition-example
- key_count: 2
  name: Workday Business Processes Denial Request Example
  slug: workday-business-processes-denial-request-example
- key_count: 8
  name: Workday Business Processes Inbox Item Example
  slug: workday-business-processes-inbox-item-example
- key_count: 4
  name: Workday Business Processes Initiate Process Request Example
  slug: workday-business-processes-initiate-process-request-example
- key_count: 9
  name: Workday Business Processes Process Instance Example
  slug: workday-business-processes-process-instance-example
- key_count: 7
  name: Workday Business Processes Process Step Example
  slug: workday-business-processes-process-step-example
finops:
- has_sources: true
  method: derived
  name: Workday Business Processes Finops
  primary_unit: ''
  service_category: ''
  slug: workday-business-processes-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/workday-business-processes.png
json_schemas:
- name: Approval Request
  property_count: 2
  slug: workday-business-processes-approval-request
- name: Business Process Definition
  property_count: 6
  slug: workday-business-processes-business-process-definition
- name: Denial Request
  property_count: 2
  slug: workday-business-processes-denial-request
- name: Inbox Item
  property_count: 10
  slug: workday-business-processes-inbox-item
- name: Initiate Process Request
  property_count: 4
  slug: workday-business-processes-initiate-process-request
- name: Process Instance
  property_count: 11
  slug: workday-business-processes-process-instance
- name: Process Step
  property_count: 8
  slug: workday-business-processes-process-step
json_structures:
- name: Workday Business Processes Approval Request Structure
  property_count: 2
  slug: workday-business-processes-approval-request-structure
- name: Workday Business Processes Business Process Definition Structure
  property_count: 6
  slug: workday-business-processes-business-process-definition-structure
- name: Workday Business Processes Denial Request Structure
  property_count: 2
  slug: workday-business-processes-denial-request-structure
- name: Workday Business Processes Inbox Item Structure
  property_count: 10
  slug: workday-business-processes-inbox-item-structure
- name: Workday Business Processes Initiate Process Request Structure
  property_count: 4
  slug: workday-business-processes-initiate-process-request-structure
- name: Workday Business Processes Process Instance Structure
  property_count: 11
  slug: workday-business-processes-process-instance-structure
- name: Workday Business Processes Process Step Structure
  property_count: 8
  slug: workday-business-processes-process-step-structure
jsonld:
- class_count: 31
  name: Workday Business Processes Context
  property_count: 11
  slug: workday-business-processes-context
layout: provider
modified: '2026-09-17'
name: Workday Business Processes
nav: Providers
network: true
overview: 'Workday Business Processes publishes 5 API contracts, indexed on the [APIs.io](https://apis.io/) network as 30 APIs, including 03/11/2023 API, 03/15/2021 API, 03/18/2026 API, and 27 more. Tagged areas include Business Processes, Workflows, Approvals, Human Resources, and Enterprise.


  The Workday Business Processes catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Workday Business Processes'' developer surface includes developer portal, documentation, API reference, getting-started guide, support, engineering blog, signup flow, and 43 more developer resources.'
plans:
- name: Workday Business Processes Plans Pricing
  plan_count: 0
  slug: workday-business-processes-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 7
  name: Workday Business Processes Rate Limits
  slug: workday-business-processes-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Workday Business Processes — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: workday-business-processes-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Workday Business Processes API Rules
  rule_count: 44
  severity_counts:
    error: 8
    hint: 0
    info: 9
    warn: 27
  slug: workday-business-processes-spectral-rules
scopes:
- name: Workday Business Processes Scopes
  scope_count: 2
  slug: workday-business-processes-scopes
  summary_line: 2 scopes · implicit
score:
  band: strong
  composite: 63.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.24
      facet: regulatory
      mean: 18.8
      score: 33.7
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 61.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.79
  coverage:
    artifact_dirs: 46
    catalog_earned: 81.0
    catalog_earned_first_party: 12.0
    catalog_gap: 34.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 45.5
    contract_quality: 53.3
    developer_ergonomics: 72.7
    discoverability: 78.6
    operational_transparency: 61.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 63.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 41.2
      derived: 9
      marker_coverage: 26.5
      total: 34
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 33.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/workday-business-processes/workday-business-processes-2026-06-20T201558.png
security:
- kind: authentication
  name: Workday Business Processes Authentication
  slug: workday-business-processes-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Workday Business Processes Domain Security
  slug: workday-business-processes-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Workday Business Processes Trust Center
  slug: workday-business-processes-trust-center
  summary_line: SOC 1, SOC 2, ISO 27001, ISO 22301, CSA STAR, FedRAMP, IRAP, HITRUST, HIPAA, GDPR, C5
skill_count: 3
skills:
- name: Approve or deny a Workday business process step
  slug: workday-business-processes-approve-or-deny-an-inbox-step
  url: https://artifacts.apis.io/workday-business-processes/skills/workday-business-processes-approve-or-deny-an-inbox-step.md
- name: Create and manage custom Workday business process types
  slug: workday-business-processes-manage-custom-bp-types
  url: https://artifacts.apis.io/workday-business-processes/skills/workday-business-processes-manage-custom-bp-types.md
- name: Track a Workday business process event and cancel or rescind it
  slug: workday-business-processes-track-and-reverse-an-event
  url: https://artifacts.apis.io/workday-business-processes/skills/workday-business-processes-track-and-reverse-an-event.md
slug: workday-business-processes
tags:
- Business Processes
- Workflows
- Approvals
- Human Resources
- Enterprise
- Software-as-a-Service
- HCM
- Financial Management
- Process Automation
- Event Steps
- SOAP
- GraphQL
website: https://www.workday.com/
---
