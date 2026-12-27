---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: verified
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
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1731
  human_in_the_loop: 19
  name: Procore Agentic Access
  operation_count: 3462
  slug: procore-agentic-access
  summary_line: 3462 operations · 1731 acting · 19 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The accessible-tools-v-2-controller API from Procore — 1 operation(s) for accessible-tools-v-2-controller.
  name: Procore Accessible Tools V 2 Controller API
  phrasing_intents:
  - id: getAccessibleTools
    intent: List viewer tools a user can act on
    question: Which viewer tools can I act on in a project?
  phrasing_ops: 1
  slug: procore-accessible-tools-v-2-controller-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Accident Logs API from Procore — 2 operation(s) for accident logs.
  name: Procore Accident Logs API
  phrasing_intents:
  - id: listAccidentLogs
    intent: List daily accident logs
    question: What happened on the job site today?
  - id: createAccidentLog
    intent: Log an accident
    question: How do I report an accident on a project?
  - id: showAccidentLogs
    intent: Get an accident log
    question: What details are in a specific accident log?
  - id: updateAccidentLog
    intent: Update an accident log
    question: Can I correct an accident report after it's logged?
  - id: deleteAccidentLog
    intent: Delete an accident log
    question: Can I remove an accident log?
  phrasing_ops: 5
  slug: procore-accident-logs-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Action Plan Approver Signature API from Procore — 1 operation(s) for action plan approver signature.
  name: Procore Action Plan Approver Signature API
  phrasing_intents:
  - id: showActionPlanApproverSignature
    intent: Get an action plan approver's signature
    question: What does an action plan approver's signature record contain?
  - id: deleteActionPlanApproverSignature
    intent: Delete an action plan approver's signature
    question: How do I remove an action plan approver's signature?
  phrasing_ops: 2
  slug: procore-action-plan-approver-signature-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Action Plan Approvers API from Procore — 1 operation(s) for action plan approvers.
  name: Procore Action Plan Approvers API
  phrasing_intents:
  - id: listActionPlanApprovers
    intent: List action plan approvers
    question: Who is approved on an action plan in a project?
  phrasing_ops: 1
  slug: procore-action-plan-approvers-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Action Plan Item Assignee Signatures API from Procore — 1 operation(s) for action plan item assignee signatures.
  name: Procore Action Plan Item Assignee Signatures API
  phrasing_intents:
  - id: showActionPlanItemAssigneeSignature
    intent: Get an assignee's plan signature
    question: Has the assignee signed off on an action plan item?
  - id: createActionPlanItemAssigneeSignature
    intent: Add a signature to an assignee's plan
    question: How do I capture a signature on an action plan item assignee?
  - id: deleteActionPlanItemAssigneeSignature
    intent: Remove an assignee's plan signature
    question: Can I remove a signature a plan assignee gave?
  phrasing_ops: 3
  slug: procore-action-plan-item-assignee-signatures-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Action Plan Item Assignees API from Procore — 7 operation(s) for action plan item assignees.
  name: Procore Action Plan Item Assignees API
  phrasing_intents:
  - id: listActionPlanItemAssignees
    intent: List assignees on action plan items
    question: Who is assigned to a given action plan item?
  - id: createActionPlanItemAssignee
    intent: Assign a party to an action plan item
    question: How do I assign a team member to an action plan item?
  - id: showActionPlanItemAssignee
    intent: Get an action plan item assignee
    question: What party and role is assigned to a specific action plan item assignee?
  - id: updateActionPlanItemAssignee
    intent: Update an action plan item assignee
    question: Can I change the party or role on an existing action plan item assignee?
  - id: deleteActionPlanItemAssignee
    intent: Remove an assignee from an action plan item
    question: How do I unassign someone from an action plan item?
  - id: listRecycledActionPlanItemAssignees
    intent: List recycled action plan item assignees
    question: Which action plan item assignees were deleted and are in the recycle bin?
  - id: showRecycledActionPlanItemAssignee
    intent: Get a recycled action plan item assignee
    question: Can I see who an action plan item was assigned to before it was deleted?
  - id: bulkUpdateActionPlanItemAssignees
    intent: Update many action plan item assignees
    question: Can I change several action plan item assignees in one request?
  phrasing_ops: 10
  slug: procore-action-plan-item-assignees-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Action Plan Items API from Procore — 9 operation(s) for action plan items.
  name: Procore Action Plan Items API
  phrasing_intents:
  - id: listActionPlanItems
    intent: List action plan items (legacy v1)
    question: How do I list action plan items in a project with the older v1 API?
  - id: createActionPlanItem
    intent: Create an action plan item (legacy v1)
    question: How do I create an action plan item in a project with the older v1 API?
  - id: showActionPlanItem
    intent: Get an action plan item (legacy v1)
    question: How do I fetch one action plan item with the older v1 API?
  - id: updateActionPlanItem
    intent: Update an action plan item
    question: How do I change the status of an action plan item in a project?
  - id: deleteActionPlanItem
    intent: Delete an action plan item (legacy v1)
    question: How do I delete an action plan item with the older v1 API?
  - id: bulkUpdateActionPlanItem
    intent: Bulk update action plan items (legacy v1)
    question: How do I update many action plan items at once with the older v1 API?
  - id: moveActionPlanItemWithinOrAcrossSections
    intent: Move an action plan item
    question: How do I move an action plan item within or across sections?
  - id: createACopyOfTheActionPlanItemInTheItemSSection
    intent: Copy an action plan item into its section
    question: How do I copy an action plan item into the same section?
  phrasing_ops: 12
  slug: procore-action-plan-items-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Action Plan Parties API from Procore — 1 operation(s) for action plan parties.
  name: Procore Action Plan Parties API
  phrasing_intents:
  - id: listActionPlanParties
    intent: List parties on a project's action plans
    question: Who are the parties assigned to action plans on a project?
  phrasing_ops: 1
  slug: procore-action-plan-parties-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Action Plan Receivers API from Procore — 1 operation(s) for action plan receivers.
  name: Procore Action Plan Receivers API
  phrasing_intents:
  - id: listActionPlanReceivers
    intent: List action plan receivers
    question: Who is assigned to action plans in a project?
  phrasing_ops: 1
  slug: procore-action-plan-receivers-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Action Plan Reference API from Procore — 1 operation(s) for action plan reference.
  name: Procore Action Plan Reference API
  phrasing_intents:
  - id: createActionPlanReference
    intent: Add a reference to an action plan
    question: How do I attach a reference to an action plan?
  phrasing_ops: 1
  slug: procore-action-plan-reference-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Action Plan References API from Procore — 5 operation(s) for action plan references.
  name: Procore Action Plan References API
  phrasing_intents:
  - id: listActionPlanReferences
    intent: List action plan references
    question: Which action plan references exist in a project?
  - id: showActionPlanReference
    intent: Get an action plan reference
    question: How do I look up one action plan reference by ID?
  - id: deleteActionPlanReference
    intent: Delete an action plan reference
    question: How do I remove an action plan reference from a project?
  - id: listRecycledActionPlanReferences
    intent: List recycled action plan references
    question: Which action plan references were deleted from our project's action plans?
  - id: showRecycledActionPlanReference
    intent: Retrieve a deleted action plan reference from recycle bin
    question: Can I view the details of one action plan reference that is sitting in the recycle bin?
  - id: bulkCreateActionPlanReferences
    intent: Create many action plan references at once
    question: Can I add several action plan references to a plan in one request?
  phrasing_ops: 6
  slug: procore-action-plan-references-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Action Plan Sections API from Procore — 6 operation(s) for action plan sections.
  name: Procore Action Plan Sections API
  phrasing_intents:
  - id: listActionPlanSections
    intent: List action plan sections
    question: What action plan sections exist in a project?
  - id: createActionPlanSection
    intent: Create an action plan section
    question: How do I add a new section to an action plan?
  - id: showActionPlanSection
    intent: Get an action plan section
    question: What does one action plan section contain?
  - id: updateActionPlanSection
    intent: Update an action plan section
    question: Can I rename an action plan section or change its notes?
  - id: deleteActionPlanSection
    intent: Delete an action plan section
    question: Can I remove a section from an action plan?
  - id: moveActionPlanSection
    intent: Move an action plan section
    question: How do I reorder sections in an action plan?
  - id: createACopyOfTheActionPlanSectionInTheActionPlanOfTheSection
    intent: Copy an action plan section
    question: Can I duplicate a section into the action plan it belongs to?
  - id: listRecycledActionPlanSections
    intent: List deleted action plan sections in the recycle bin
    question: Which action plan sections have been deleted from a project and are sitting in the recycle bin?
  phrasing_ops: 9
  slug: procore-action-plan-sections-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Action Plan Signatures API from Procore — 2 operation(s) for action plan signatures.
  name: Procore Action Plan Signatures API
  phrasing_intents:
  - id: createActionPlanApproverSignature
    intent: Sign an action plan as an approver
    question: How does an approver sign an action plan?
  - id: showActionPlanReceiverSignature
    intent: Get an action plan receiver's signature
    question: Has the action plan receiver signed yet?
  - id: createActionPlanReceiverSignature
    intent: Sign an action plan as a receiver
    question: How does a receiver sign an action plan?
  - id: deleteActionPlanReceiverSignature
    intent: Delete an action plan receiver signature
    question: Can I remove a receiver's signature from an action plan?
  phrasing_ops: 4
  slug: procore-action-plan-signatures-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Action Plan Template Item Assignees API from Procore — 4 operation(s) for action plan template item assignees.
  name: Procore Action Plan Template Item Assignees API
  phrasing_intents:
  - id: bulkCreateActionPlanTemplateItemAssignees
    intent: Bulk add assignees to plan template items
    question: How do I add several assignees to action plan template items at once across a company?
  - id: listActionPlanTemplateItemAssignees
    intent: List assignees on a plan template item
    question: Who is assigned to a template action item?
  - id: bulkCreateActionPlanTemplateItemAssignees2
    intent: Bulk add assignees to plan template items in a project
    question: Can I bulk add assignees to action plan template items for one project?
  - id: bulkUpdateActionPlanTemplateItemAssignees
    intent: Bulk update assignees on plan template items
    question: Can I change who a project's action plan template items are assigned to in bulk?
  phrasing_ops: 4
  slug: procore-action-plan-template-item-assignees-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Action Plan Template Items API from Procore — 4 operation(s) for action plan template items.
  name: Procore Action Plan Template Items API
  phrasing_intents:
  - id: listRecycledActionPlanTemplateItems
    intent: List deleted action plan template items
    question: Which action plan template items were deleted from my company?
  - id: showRecycledActionPlanTemplateItems
    intent: Get a recycled action plan template item
    question: How do I restore a single action plan template item from the recycle bin?
  - id: bulkUpdateActionPlanTemplateItem
    intent: Update several action plan template items at once
    question: Can I update many action plan template items in one request?
  - id: bulkUpdateActionPlanTemplateItem2
    intent: Complete action plan template items in a project
    question: How do I mark several action plan template items as complete in a project?
  phrasing_ops: 4
  slug: procore-action-plan-template-items-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Action Plan Template References API from Procore — 1 operation(s) for action plan template references.
  name: Procore Action Plan Template References API
  phrasing_intents:
  - id: bulkCreateActionPlanTemplateReferences
    intent: Create references to an action plan template
    question: How do I attach an action plan template to several items in a project?
  phrasing_ops: 1
  slug: procore-action-plan-template-references-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Action Plan Template Sections API from Procore — 2 operation(s) for action plan template sections.
  name: Procore Action Plan Template Sections API
  phrasing_intents:
  - id: listRecycledActionPlanTemplateSections
    intent: List recycled action plan template sections
    question: Which action plan template sections were deleted in my company?
  - id: showRecycledActionPlanTemplateSection
    intent: Get a recycled action plan template section
    question: Can I restore a single action plan template section from the recycle bin?
  phrasing_ops: 2
  slug: procore-action-plan-template-sections-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Action Plan Test Record Requests API from Procore — 7 operation(s) for action plan test record requests.
  name: Procore Action Plan Test Record Requests API
  phrasing_intents:
  - id: listActionPlanTestRecordRequests
    intent: List action plan test record requests
    question: What test record requests have been issued for an action plan item?
  - id: createActionPlanTestRecordRequest
    intent: Request a test record for an action plan item
    question: How do I request a test record for an action plan item?
  - id: showActionPlanTestRecordRequest
    intent: Get an action plan test record request
    question: What are the details of one action plan test record request?
  - id: deleteActionPlanTestRecordRequest
    intent: Delete an action plan test record request
    question: How do I delete a test record request I no longer need?
  - id: listRecycledActionPlanTestRecordRequests
    intent: List deleted action plan test record requests
    question: Which deleted action plan test record requests are sitting in the recycle bin?
  - id: showRecycledActionPlanTestRecordRequest
    intent: Retrieve a deleted action plan test record request
    question: Can I look up a single test record request that is in the recycle bin?
  - id: bulkCreateActionPlanTestRecordRequests
    intent: Create test record requests for several plan items
    question: Can I create test record requests for many action plan items at once?
  - id: bulkCreateActionPlanTemplateTestRecordRequests
    intent: Create test record requests from a company template
    question: How do I create test record requests from a company template?
  phrasing_ops: 9
  slug: procore-action-plan-test-record-requests-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Action Plan Test Records API from Procore — 4 operation(s) for action plan test records.
  name: Procore Action Plan Test Records API
  phrasing_intents:
  - id: listActionPlanTestRecords
    intent: List action plan test records
    question: Which test records were added to an action plan item?
  - id: createActionPlanTestRecord
    intent: Create an action plan test record
    question: How do I record a test result against an action plan item?
  - id: viewAnActionPlanTestRecord
    intent: View an action plan test record
    question: How do I look up one action plan test record in a project?
  - id: deleteActionPlanTestRecord
    intent: Delete an action plan test record
    question: How do I permanently delete an action plan test record?
  - id: listRecyledActionPlanTestRecords
    intent: List deleted action plan test records in the recycle bin
    question: Which action plan test records have been deleted from a project and are in the recycle bin?
  - id: showRecycledActionPlanTestRecord
    intent: View a deleted action plan test record in the recycle bin
    question: What details are stored for an action plan test record sitting in the recycle bin?
  phrasing_ops: 6
  slug: procore-action-plan-test-records-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Action Plan Verification Methods API from Procore — 2 operation(s) for action plan verification methods.
  name: Procore Action Plan Verification Methods API
  phrasing_intents:
  - id: listActionPlanVerificationMethods
    intent: List action plan verification methods
    question: What verification methods are set up for action plans in my company?
  - id: createActionPlanVerificationMethods
    intent: Create an action plan verification method
    question: How do I add a new verification method to action plans?
  - id: showActionPlanVerificationMethod
    intent: Get an action plan verification method
    question: What are the details of one action plan verification method?
  - id: updateActionPlanVerificationMethod
    intent: Update an action plan verification method
    question: Can I edit an existing action plan verification method?
  - id: deleteActionPlanVerificationMethod
    intent: Delete an action plan verification method
    question: How do I remove a verification method from action plans?
  phrasing_ops: 5
  slug: procore-action-plan-verification-methods-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Action Plans API from Procore — 8 operation(s) for action plans.
  name: Procore Action Plans API
  phrasing_intents:
  - id: listOfChangeHistoryEventsForAnActionPlan
    intent: List an action plan's change history
    question: Who changed what on an action plan and when?
  - id: listActionPlans
    intent: List action plans in a project
    question: What action plans exist in a project?
  - id: createActionPlan
    intent: Create an action plan
    question: How do I create a new action plan in a project?
  - id: showActionPlan
    intent: Get an action plan
    question: What are the details of one action plan?
  - id: updateActionPlan
    intent: Update an action plan
    question: How do I change an action plan's title or assignees?
  - id: deleteActionPlan
    intent: Delete an action plan
    question: How do I delete an action plan?
  - id: moveActionPlanBackIntoDraft
    intent: Move an action plan back to draft
    question: How do I put an action plan back into draft so I can edit it?
  - id: moveActionPlanIntoInProgress
    intent: Move an action plan into in progress
    question: How do I mark an action plan as in progress?
  phrasing_ops: 11
  slug: procore-action-plans-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Action Type API from Procore — 2 operation(s) for action type.
  name: Procore Action Type API
  phrasing_intents:
  - id: deleteIncidentActionType
    intent: Delete an incident action type
    question: How do I remove an action type from the incidents tool?
  - id: bulkUpdateIncidentActionTypes
    intent: Update several incident action types at once
    question: Can I change many incident action types in one request?
  phrasing_ops: 2
  slug: procore-action-type-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Action Types API from Procore — 2 operation(s) for action types.
  name: Procore Action Types API
  phrasing_intents:
  - id: listIncidentActionTypes
    intent: List incident action types
    question: What incident action types are configured for a company?
  - id: createIncidentActionType
    intent: Create an incident action type
    question: How do I add a new action type to incidents?
  - id: showIncidentActionType
    intent: Get an incident action type
    question: What are the details of one incident action type?
  - id: updateIncidentActionType
    intent: Update an incident action type
    question: How do I rename an existing incident action type?
  phrasing_ops: 4
  slug: procore-action-types-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The activities-controller API from Procore — 2 operation(s) for activities-controller.
  name: Procore Activities Controller API
  phrasing_intents:
  - id: listActivities
    intent: List activities on a project schedule
    question: What activities are on a project's schedule?
  - id: getActivityById
    intent: Get one activity on a schedule
    question: How do I fetch a single schedule activity by ID?
  phrasing_ops: 2
  slug: procore-activities-controller-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The activity-links-controller API from Procore — 2 operation(s) for activity-links-controller.
  name: Procore Activity Links Controller API
  phrasing_intents:
  - id: listActivityLinks
    intent: List predecessor-successor links between schedule activities
    question: Which activities are linked to each other as predecessor and successor on a site schedule?
  - id: getActivityLinkById
    intent: Get one predecessor-successor link
    question: What predecessor and successor activities does a specific link connect?
  phrasing_ops: 2
  slug: procore-activity-links-controller-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Actual Production Quantities API from Procore — 5 operation(s) for actual production quantities.
  name: Procore Actual Production Quantities API
  phrasing_intents:
  - id: showActualProductionQuantity
    intent: Get one actual production quantity
    question: How do I see the details of one actual production quantity?
  - id: listOfActualProductionQuantityIds
    intent: List actual production quantity IDs
    question: Which actual production quantity IDs exist in a project?
  - id: bulkCreateActualProductionQuantities
    intent: Create actual production quantities in bulk
    question: How do I import many actual production quantities at once?
  - id: bulkUpdateActualProductionQuantities
    intent: Update actual production quantities in bulk
    question: How do I update many actual production quantities at once?
  - id: bulkDestroyActualProductionQuantities
    intent: Delete actual production quantities in bulk
    question: How do I delete several actual production quantities at once?
  phrasing_ops: 5
  slug: procore-actual-production-quantities-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Actual Production Quantity API from Procore — 2 operation(s) for actual production quantity.
  name: Procore Actual Production Quantity API
  phrasing_intents:
  - id: listAllActualProductionQuantities
    intent: List actual production quantities
    question: How do I pull the actual production quantities for a project?
  - id: createActualProductionQuantity
    intent: Record an actual production quantity
    question: How do I record how much material a crew actually produced?
  - id: updateActualProductionQuantity
    intent: Update an actual production quantity
    question: Can I correct a production quantity after it was recorded?
  - id: deleteActualProductionQuantity
    intent: Delete an actual production quantity
    question: How do I remove a production quantity I recorded by mistake?
  phrasing_ops: 4
  slug: procore-actual-production-quantity-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Adjustments API from Procore — 12 operation(s) for adjustments.
  name: Procore Adjustments API
  phrasing_intents:
  - id: Adjustments_CreateAdjustment
    intent: Create a material adjustment
    question: How do I create a material adjustment document?
  - id: Adjustments_GetPaginatedAdjustments
    intent: List material adjustments
    question: How do I list material adjustments in a project?
  - id: Adjustments_PatchAdjustmentLine
    intent: Update a material adjustment line
    question: How do I change the quantity or storage location of an adjustment line?
  - id: Adjustments_DeleteAdjustmentLineItem
    intent: Remove a line item from an adjustment
    question: How do I remove a line item from a material adjustment?
  - id: Adjustments_AddAdjustmentLineItems
    intent: Add items to an adjustment
    question: How do I add materials back into stock on an adjustment?
  - id: Adjustments_GetLineItemsByAdjustmentId
    intent: List line items on an adjustment
    question: What items are included on a specific materials adjustment?
  - id: Adjustments_DeleteAdjustment
    intent: Recycle an adjustment
    question: How do I delete an adjustment so it can be restored from the recycle bin?
  - id: Adjustments_PatchAdjustment
    intent: Update an adjustment's header
    question: How do I change the name or notes on an adjustment?
  phrasing_ops: 20
  slug: procore-adjustments-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Admin Equipment API from Procore — 1 operation(s) for admin equipment.
  name: Procore Admin Equipment API
  phrasing_intents:
  - id: listEquipment
    intent: List equipment on a project
    question: What equipment is on a project?
  phrasing_ops: 1
  slug: procore-admin-equipment-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Admin Equipment Logs API from Procore — 2 operation(s) for admin equipment logs.
  name: Procore Admin Equipment Logs API
  phrasing_intents:
  - id: listEquipmentLogs
    intent: List equipment logs for a project
    question: What equipment logs were recorded on a specific date?
  - id: createEquipmentLog
    intent: Create an equipment log
    question: How do I record a day's equipment usage as an equipment log?
  - id: showEquipmentLogs
    intent: Get one equipment log
    question: What details are stored on a single equipment log?
  - id: updateEquipmentLog
    intent: Update an equipment log
    question: Can I edit an equipment log after creating it?
  - id: deleteEquipmentLog
    intent: Delete an equipment log
    question: How do I remove an equipment log I recorded by mistake?
  phrasing_ops: 5
  slug: procore-admin-equipment-logs-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Advanced forecasting API from Procore — 1 operation(s) for advanced forecasting.
  name: Procore Advanced forecasting API
  phrasing_intents:
  - id: getAdvancedForecastingRowsOfAProject
    intent: Get a project's advanced forecasting rows
    question: How do I pull the advanced forecasting rows for a project?
  - id: updateAdvancedForecastingRows
    intent: Update a project's advanced forecasting rows
    question: How do I change the forecasted values on a project's budget?
  phrasing_ops: 2
  slug: procore-advanced-forecasting-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Affliction Type API from Procore — 2 operation(s) for affliction type.
  name: Procore Affliction Type API
  phrasing_intents:
  - id: deleteAfflictionType
    intent: Delete an incident affliction type
    question: Can I delete a custom affliction type from my incidents?
  - id: bulkUpdateAfflictionTypes
    intent: Update several incident affliction types at once
    question: Can I change multiple incident affliction types in one request?
  phrasing_ops: 2
  slug: procore-affliction-type-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Affliction Types API from Procore — 2 operation(s) for affliction types.
  name: Procore Affliction Types API
  phrasing_intents:
  - id: listAfflictionTypes
    intent: List incident affliction types
    question: What incident affliction types are configured for a company?
  - id: createAfflictionType
    intent: Create an incident affliction type
    question: How do I add a new affliction type to incidents?
  - id: showAfflictionType
    intent: Get an incident affliction type
    question: What are the details of one affliction type?
  - id: updateAfflictionType
    intent: Update an incident affliction type
    question: Can I rename an existing affliction type?
  phrasing_ops: 4
  slug: procore-affliction-types-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Alert Recipient API from Procore — 1 operation(s) for alert recipient.
  name: Procore Alert Recipient API
  phrasing_intents:
  - id: deleteIncidentAlertRecipient
    intent: Remove an incident alert recipient
    question: How do I stop a user from getting incident alerts for a severity level?
  phrasing_ops: 1
  slug: procore-alert-recipient-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Alert Recipients API from Procore — 2 operation(s) for alert recipients.
  name: Procore Alert Recipients API
  phrasing_intents:
  - id: listIncidentAlertRecipients
    intent: List users alerted on an incident severity level
    question: Who gets notified when a high-severity incident is raised?
  - id: showIncidentAlertRecipient
    intent: Get one incident alert recipient
    question: What are the alert settings for a specific user on a severity level?
  - id: createOrUpdateIncidentAlertRecipient
    intent: Set who gets alerted on an incident severity level
    question: How do I make sure a user gets notified when a critical incident happens?
  phrasing_ops: 3
  slug: procore-alert-recipients-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Alerts API from Procore — 2 operation(s) for alerts.
  name: Procore Alerts API
  phrasing_intents:
  - id: listIncidentAlerts
    intent: List incident alerts on a project
    question: What incident alerts have been raised on a project?
  - id: showIncidentAlert
    intent: Get one incident alert
    question: What injury and recipient are on a specific incident alert?
  phrasing_ops: 2
  slug: procore-alerts-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The App Configurations API from Procore — 2 operation(s) for app configurations.
  name: Procore App Configurations API
  phrasing_intents:
  - id: listAppConfigurations
    intent: List app configurations for a company or project
    question: Which apps are configured for a company or a specific project?
  - id: createAppConfiguration
    intent: Create an app configuration for a project
    question: How do I install an app on a specific project?
  - id: showAppConfiguration
    intent: Get an app configuration
    question: What settings does a particular app configuration have?
  - id: updateAppConfiguration
    intent: Update an app configuration
    question: Can I change the settings of an existing app configuration?
  - id: deleteAppConfiguration
    intent: Delete an app configuration
    question: How do I uninstall an app from a project by removing its configuration?
  phrasing_ops: 5
  slug: procore-app-configurations-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The App Installations API from Procore — 2 operation(s) for app installations.
  name: Procore App Installations API
  phrasing_intents:
  - id: listAppInstallations
    intent: List app installations on a company or project
    question: Which apps are installed on a company or project?
  - id: showAppInstallation
    intent: Get an app installation
    question: What are the details of one app installation?
  phrasing_ops: 2
  slug: procore-app-installations-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The asset-attachment-controller API from Procore — 8 operation(s) for asset-attachment-controller.
  name: Procore Asset Attachment Controller API
  phrasing_intents:
  - id: getAttachmentsForCompanyAsset
    intent: List attachments on a company asset
    question: What documents are attached to an asset in my company?
  - id: addAttachmentToCompanyAsset
    intent: Attach a file to a company asset
    question: How do I attach a document to an asset in my company?
  - id: getAttachment_1
    intent: Get one company asset attachment
    question: How do I view a single attachment on a company asset?
  - id: deleteAttachment2
    intent: Delete a company asset attachment
    question: How do I remove an attachment from a company asset?
  - id: patchAttachment_1
    intent: Update a company asset attachment
    question: Can I change the type of an attachment on a company asset?
  - id: getAllAttachmentsForCompany
    intent: List all attachments across the company
    question: What attachments exist across my whole company?
  - id: bulkDeleteAttachments_1
    intent: Bulk delete company asset attachments
    question: How do I delete many attachments on a company asset at once?
  - id: getAttachmentsForProjectAsset
    intent: List attachments on a project asset
    question: What documents are attached to an asset in a project?
  phrasing_ops: 13
  slug: procore-asset-attachment-controller-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The asset-permissions-controller API from Procore — 2 operation(s) for asset-permissions-controller.
  name: Procore Asset Permissions Controller API
  phrasing_intents:
  - id: getCompanyPermissions
    intent: List my asset permissions for a company
    question: Which asset permissions do I have across my company?
  - id: getProjectPermissions
    intent: List my asset permissions for a project
    question: Which asset permissions do I have on a specific project?
  phrasing_ops: 2
  slug: procore-asset-permissions-controller-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The asset-status-controller API from Procore — 2 operation(s) for asset-status-controller.
  name: Procore Asset Status Controller API
  phrasing_intents:
  - id: getAssetStatus_1
    intent: List asset statuses for a company
    question: What asset statuses are defined for my company?
  - id: getAssetStatus
    intent: List asset statuses for a project
    question: What asset statuses are defined for a project?
  phrasing_ops: 2
  slug: procore-asset-status-controller-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The asset-system-state-controller API from Procore — 1 operation(s) for asset-system-state-controller.
  name: Procore Asset System State Controller API
  phrasing_intents:
  - id: getAssetSystemState
    intent: List asset system states
    question: What asset system states are configured for a company?
  phrasing_ops: 1
  slug: procore-asset-system-state-controller-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The asset-type-attachment-controller API from Procore — 4 operation(s) for asset-type-attachment-controller.
  name: Procore Asset Type Attachment Controller API
  phrasing_intents:
  - id: addAttachmentToProjectAssetType
    intent: Add an attachment to an asset type in a project
    question: How do I attach a file to an asset type within a specific project?
  - id: getAttachmentForProjectAssetType
    intent: Get one attachment on a project asset type
    question: Can I fetch a single attachment linked to an asset type in a project?
  - id: deleteAttachmentForProjectAssetType
    intent: Delete one attachment from a project asset type
    question: How do I remove a single attachment from an asset type in a project?
  - id: patchAttachmentForProjectAssetType
    intent: Update a project asset type attachment
    question: Can I rename or relabel an attachment on an asset type in a project?
  - id: getAttachmentsForProjectAssetType
    intent: List attachments on a project asset type
    question: Which files are attached to an asset type in a project?
  - id: bulkDeleteAttachmentsForProjectAssetType
    intent: Bulk delete attachments from a project asset type
    question: Can I delete many attachments on an asset type in a project at once?
  phrasing_ops: 6
  slug: procore-asset-type-attachment-controller-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The asset-type-controller API from Procore — 2 operation(s) for asset-type-controller.
  name: Procore Asset Type Controller API
  phrasing_intents:
  - id: getCompanyAssetTypes
    intent: List asset types for a company
    question: What asset types are defined for my company?
  - id: getAssetTypes
    intent: List asset types for a project
    question: Which asset types are available on a project?
  phrasing_ops: 2
  slug: procore-asset-type-controller-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The assets-controller API from Procore — 10 operation(s) for assets-controller.
  name: Procore Assets Controller API
  phrasing_intents:
  - id: getAssets_1
    intent: List a company's assets
    question: How do I list every asset in a company?
  - id: createCompanyAsset
    intent: Create a company asset
    question: How do I add a new asset at the company level?
  - id: linkSubAssetsAtCompanyLevel
    intent: Link sub-assets to a parent at company level
    question: How do I attach existing assets as sub-assets of a company asset?
  - id: getAsset_1
    intent: Get a company asset
    question: How do I look up one asset's details in a company?
  - id: deleteCompanyAsset
    intent: Delete a company asset
    question: How do I delete an asset from a company?
  - id: updateAsset_1
    intent: Update a company asset
    question: How do I change the status or notes on a company asset?
  - id: previewDeleteCompanyAsset
    intent: Preview deletion of a company asset
    question: How many descendants would a company asset have if I deleted it?
  - id: getAssetByCode_1
    intent: Look up an asset by its asset code in a company
    question: Can I find an asset by its asset code across the whole company?
  phrasing_ops: 16
  slug: procore-assets-controller-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Async Job API from Procore — 1 operation(s) for async job.
  name: Procore Async Job API
  phrasing_intents:
  - id: showAnAsyncJobForACompany
    intent: Get an asynchronous job
    question: How do I check the status of an async job?
  phrasing_ops: 1
  slug: procore-async-job-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Attachment API from Procore — 6 operation(s) for attachment.
  name: Procore Attachment API
  phrasing_intents:
  - id: createEquipmentAttachment
    intent: Add a file to an equipment record
    question: How do I attach an invoice to an item on the equipment register?
  - id: createEquipmentAttachment_1
    intent: Add a file to an equipment record (company level)
    question: Can I attach documents to equipment at the company level?
  - id: fetchEquipmentAttachmentById
    intent: Get an attachment on equipment
    question: How do I download an attachment on an equipment record?
  - id: deleteEquipmentAttachment
    intent: Delete an attachment from equipment
    question: How do I remove an invoice from an equipment record?
  - id: updateEquipmentAttachment
    intent: Rename or relabel an equipment attachment
    question: Can I rename an attachment on an equipment record?
  - id: fetchEquipmentAttachmentById_1
    intent: Get an equipment attachment (company)
    question: How do I fetch an attachment on equipment at the company level?
  - id: deleteEquipmentAttachment_1
    intent: Delete an equipment attachment (company)
    question: How do I delete an attachment on equipment at the company level?
  - id: updateEquipmentAttachment_1
    intent: Update an equipment attachment (company)
    question: How do I rename an attachment on equipment at the company level?
  phrasing_ops: 10
  slug: procore-attachment-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Authentication API from Procore — 4 operation(s) for authentication.
  name: Procore Authentication API
  phrasing_intents:
  - id: grantAppAuthorization
    intent: Start the OAuth authorization flow
    question: How do I get an authorization code for my Procore app?
  - id: revokeToken
    intent: Revoke an access token
    question: How do I revoke a user's access token?
  - id: getTokenInfo
    intent: Inspect an access token
    question: What scopes and expiry does my current access token have?
  - id: getOrRefreshAnAccessToken
    intent: Get or refresh an access token
    question: How do I exchange an authorization code for an access token?
  phrasing_ops: 4
  slug: procore-authentication-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Available Punch Item Managers API from Procore — 1 operation(s) for available punch item managers.
  name: Procore Available Punch Item Managers API
  phrasing_intents:
  - id: listPunchListManagerOptions
    intent: List users who can be punch list managers
    question: Who can I assign as the punch list manager on a project?
  phrasing_ops: 1
  slug: procore-available-punch-item-managers-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Bid Form Items API from Procore — 1 operation(s) for bid form items.
  name: Procore Bid Form Items API
  phrasing_intents:
  - id: deleteBidFormItem
    intent: Delete a bid form item
    question: How do I remove a single item from a bid package?
  phrasing_ops: 1
  slug: procore-bid-form-items-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Bid Form Sections API from Procore — 1 operation(s) for bid form sections.
  name: Procore Bid Form Sections API
  phrasing_intents:
  - id: deleteBidFormSection
    intent: Delete a bid form section
    question: How do I remove a section from a bid package?
  phrasing_ops: 1
  slug: procore-bid-form-sections-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Bid Forms API from Procore — 9 operation(s) for bid forms.
  name: Procore Bid Forms API
  phrasing_intents:
  - id: indexBidForms
    intent: List bid forms in a bid package
    question: What bid forms are in a bid package?
  - id: createABidForm
    intent: Create a bid form in a bid package (v1.0)
    question: How do I create a bid form so vendors can submit a bid?
  - id: updateBidForm
    intent: Update a bid form in a bid package (v1.0)
    question: How do I rename a bid form in a bid package?
  - id: viewBidForm
    intent: View a bid form in a bid package (v1.0)
    question: What does a bid form in a bid package contain?
  - id: deleteBidForm
    intent: Delete a bid form and its sections and items
    question: Can I delete a bid form along with its sections and items?
  - id: bidLevelAcrossABidForm
    intent: Compare bids across a bid form (v1.0)
    question: How do I compare all bids submitted to one bid form?
  - id: createABidForm2
    intent: Create a bid form in a bid package (v1.1)
    question: How do I create a bid form that locks unit and quantity fields for base and alternate bids?
  - id: updateBidForm2
    intent: Update a bid form in a bid package (v1.1)
    question: How do I change the proposal linked to an existing bid form?
  phrasing_ops: 12
  slug: procore-bid-forms-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Bid Packages API from Procore — 5 operation(s) for bid packages.
  name: Procore Bid Packages API
  phrasing_intents:
  - id: showBidPackage
    intent: Get a bid package by company
    question: How do I see the details of a bid package in a company?
  - id: listBidPackages
    intent: List bid packages for a company
    question: Which bid packages exist across a whole company?
  - id: createBidPackage
    intent: Create a bid package in a project
    question: How do I create a new bid package for a project?
  - id: showBidPackage2
    intent: Get a bid package by project
    question: How do I see a bid package inside a specific project?
  - id: updateBidPackage
    intent: Update a bid package in a project
    question: How do I change an existing bid package in a project?
  - id: listBidPackages2
    intent: List bid packages in a project
    question: What bid packages exist for one project?
  phrasing_ops: 6
  slug: procore-bid-packages-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Bid Uploads API from Procore — 1 operation(s) for bid uploads.
  name: Procore Bid Uploads API
  phrasing_intents:
  - id: listBidUploads
    intent: List uploads for a bid
    question: What documents have been uploaded to a bid?
  phrasing_ops: 1
  slug: procore-bid-uploads-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Bids API from Procore — 15 operation(s) for bids.
  name: Procore Bids API
  phrasing_intents:
  - id: listBidContacts
    intent: List contacts on a bid
    question: Who are the contacts on a bid package?
  - id: getsDocumentsAttachedToBidPackage
    intent: List documents attached to a bid package
    question: Which drawings and documents are attached to a bid package?
  - id: listBidsWithinACompany
    intent: List a company's assigned bids
    question: Which bids have I been assigned across my company?
  - id: showABidWithinACompany
    intent: Show a company-level bid
    question: What details are on a bid I manage at the company level?
  - id: updateABidWithinACompany
    intent: Update a company-level bid
    question: Can I change the details of a bid I manage at the company level?
  - id: listUomCategoriesForProjectBids
    intent: List unit-of-measure categories for project bids
    question: What unit of measure categories can I use for bids on a project?
  - id: listBidsWithinABidPackage
    intent: List bids in a bid package (v1.0)
    question: Which bids are in a bid package using the v1.0 endpoint?
  - id: createBid
    intent: Create a bid in a bid package
    question: How do I add a new bid to a bid package?
  phrasing_ops: 20
  slug: procore-bids-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Billing Period API from Procore — 2 operation(s) for billing period.
  name: Procore Billing Period API
  phrasing_intents:
  - id: createBillingPeriod
    intent: Create a billing period
    question: How do I set up a billing period for a project?
  - id: updateBillingPeriod
    intent: Update a billing period
    question: How do I change the dates of an existing billing period?
  - id: deleteBillingPeriod
    intent: Delete a billing period
    question: How do I remove a billing period from a project?
  phrasing_ops: 3
  slug: procore-billing-period-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Billing Periods API from Procore — 2 operation(s) for billing periods.
  name: Procore Billing Periods API
  phrasing_intents:
  - id: listBillingPeriods
    intent: List a project's billing periods
    question: What billing periods exist in a project?
  - id: showBillingPeriodForProject
    intent: Get one billing period
    question: How do I view a single billing period?
  phrasing_ops: 2
  slug: procore-billing-periods-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The BIM File API from Procore — 1 operation(s) for bim file.
  name: Procore BIM File API
  phrasing_intents:
  - id: deleteBimFile
    intent: Delete a BIM file
    question: How do I remove a BIM file from a project?
  phrasing_ops: 1
  slug: procore-bim-file-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The BIM Files API from Procore — 3 operation(s) for bim files.
  name: Procore BIM Files API
  phrasing_intents:
  - id: listBimFiles
    intent: List BIM files in a project
    question: Which BIM files are attached to a project?
  - id: createBimFile
    intent: Add a BIM file to a project
    question: How do I upload a BIM file into a Procore project?
  - id: showBimFile
    intent: Get a BIM file
    question: How do I look up one BIM file by ID?
  - id: updateBimFile
    intent: Update a BIM file
    question: Can I rename or edit an existing BIM file?
  - id: createBimMintTokens
    intent: Create BIM mint tokens
    question: How do I generate BIM mint tokens for a project?
  phrasing_ops: 5
  slug: procore-bim-files-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The BIM Geometry Files API from Procore — 1 operation(s) for bim geometry files.
  name: Procore BIM Geometry Files API
  phrasing_intents:
  - id: createBimGeometryFileBundle
    intent: Create a BIM geometry file bundle
    question: How do I upload a BIM geometry file bundle to a project?
  phrasing_ops: 1
  slug: procore-bim-geometry-files-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The BIM Levels API from Procore — 2 operation(s) for bim levels.
  name: Procore BIM Levels API
  phrasing_intents:
  - id: listBimLevels
    intent: List BIM levels in a project
    question: What BIM levels exist in a project?
  - id: createBimLevel
    intent: Create a BIM level in a project
    question: How do I add a new level marker to my BIM model?
  - id: showBimLevel
    intent: Get one BIM level
    question: What does a single BIM level contain?
  - id: updateBimLevel
    intent: Update a BIM level
    question: How do I rename an existing BIM level?
  - id: deleteBimLevel
    intent: Delete a BIM level
    question: Can I delete a BIM level that's still linked to published models?
  phrasing_ops: 5
  slug: procore-bim-levels-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The BIM Model Properties API from Procore — 1 operation(s) for bim model properties.
  name: Procore BIM Model Properties API
  phrasing_intents:
  - id: listBimModelRevisionProperties
    intent: List properties of a BIM model revision
    question: What properties are attached to a BIM model revision?
  phrasing_ops: 1
  slug: procore-bim-model-properties-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The BIM Model Revision Objects API from Procore — 1 operation(s) for bim model revision objects.
  name: Procore BIM Model Revision Objects API
  phrasing_intents:
  - id: listBimModelRevisionObjects
    intent: List objects in a BIM model revision
    question: Which objects are in a BIM model revision?
  phrasing_ops: 1
  slug: procore-bim-model-revision-objects-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The BIM Model Revision Plans API from Procore — 2 operation(s) for bim model revision plans.
  name: Procore BIM Model Revision Plans API
  phrasing_intents:
  - id: listBimModelRevisionPlans
    intent: List BIM model revision plans
    question: Which BIM model revision plans are set up for a model revision?
  - id: showBimModelRevisionPlan
    intent: Get a BIM model revision plan
    question: What BIM plan and level does a revision plan link to?
  - id: deleteBimModelRevisionPlan
    intent: Delete a BIM model revision plan
    question: How do I remove a BIM model revision plan?
  phrasing_ops: 3
  slug: procore-bim-model-revision-plans-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The BIM Model Revision Planss API from Procore — 1 operation(s) for bim model revision planss.
  name: Procore BIM Model Revision Planss API
  phrasing_intents:
  - id: createBimModelRevisionPlan
    intent: Link a BIM model revision to a BIM plan
    question: How do I attach a BIM model revision to a BIM plan?
  phrasing_ops: 1
  slug: procore-bim-model-revision-planss-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The BIM Model Revision Viewpoints API from Procore — 2 operation(s) for bim model revision viewpoints.
  name: Procore BIM Model Revision Viewpoints API
  phrasing_intents:
  - id: bulkDeleteBimModelRevisionViewpoints
    intent: Delete several BIM model revision viewpoints at once
    question: How do I remove many BIM model revision viewpoints in one request?
  - id: deleteBimModelRevisionViewpoint
    intent: Delete one BIM model revision viewpoint
    question: How do I delete a single BIM model revision viewpoint?
  phrasing_ops: 2
  slug: procore-bim-model-revision-viewpoints-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The BIM Model Revisions API from Procore — 2 operation(s) for bim model revisions.
  name: Procore BIM Model Revisions API
  phrasing_intents:
  - id: listBimModelRevisions
    intent: List BIM model revisions in a project
    question: Which revisions exist for a BIM model in a project?
  - id: createBimModelRevision
    intent: Create a BIM model revision
    question: How do I add a new revision to a BIM model?
  - id: showBimModelRevision
    intent: Get one BIM model revision
    question: What are the details of a single BIM model revision?
  - id: updateBimModelRevision
    intent: Update a BIM model revision
    question: How do I change the details of a BIM model revision?
  - id: deleteBimModelRevision
    intent: Delete a BIM model revision
    question: How do I remove a BIM model revision?
  phrasing_ops: 5
  slug: procore-bim-model-revisions-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The BIM Models API from Procore — 8 operation(s) for bim models.
  name: Procore BIM Models API
  phrasing_intents:
  - id: showBimGeometryFileBundle
    intent: Get a BIM geometry file bundle
    question: What files are in a BIM geometry file bundle?
  - id: createABatchOfBimLevels
    intent: Create BIM levels in bulk
    question: Can I add several BIM levels to a project at once?
  - id: listBimModelChangeHistory
    intent: List a BIM model's change history
    question: Who changed a BIM model and when?
  - id: createABatchOfBimModelRevisionPlans
    intent: Link BIM model revisions to BIM plans
    question: Can I attach several BIM model revisions to BIM plans in one request?
  - id: createABatchOfBimModelRevisionViewpoints
    intent: Link BIM model revisions to viewpoints
    question: Can I attach several BIM model revisions to viewpoints at once?
  - id: listBimModels
    intent: List BIM models in a project
    question: Which BIM models are in my project?
  - id: createBimModel
    intent: Create a BIM model
    question: How do I add a new BIM model to a project?
  - id: showBimModel
    intent: Get a BIM model
    question: What are the details of one BIM model?
  phrasing_ops: 11
  slug: procore-bim-models-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The BIM Plans API from Procore — 2 operation(s) for bim plans.
  name: Procore BIM Plans API
  phrasing_intents:
  - id: listBimPlans
    intent: List BIM plans in a project
    question: Which BIM plans are attached to a project?
  - id: showBimPlan
    intent: Get one BIM plan
    question: What are the details of a single BIM plan?
  - id: updateBimPlan
    intent: Update a BIM plan
    question: How do I edit a BIM plan's details?
  - id: deleteBimPlan
    intent: Delete a BIM plan
    question: How do I remove a BIM plan from a project?
  phrasing_ops: 4
  slug: procore-bim-plans-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The BIM Planss API from Procore — 1 operation(s) for bim planss.
  name: Procore BIM Planss API
  phrasing_intents:
  - id: createBimPlan
    intent: Create a BIM plan
    question: How do I add a BIM plan to a project?
  phrasing_ops: 1
  slug: procore-bim-planss-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The BIM Property File Objects API from Procore — 1 operation(s) for bim property file objects.
  name: Procore BIM Property File Objects API
  phrasing_intents:
  - id: listBimPropertyFileObjects
    intent: List objects in a BIM property file
    question: What objects are stored in a BIM property file?
  phrasing_ops: 1
  slug: procore-bim-property-file-objects-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The BIM Property File Properties API from Procore — 1 operation(s) for bim property file properties.
  name: Procore BIM Property File Properties API
  phrasing_intents:
  - id: listBimPropertyFileProperties
    intent: List properties of a BIM property file
    question: What properties are defined in a BIM property file?
  phrasing_ops: 1
  slug: procore-bim-property-file-properties-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The BIM View Folders API from Procore — 3 operation(s) for bim view folders.
  name: Procore BIM View Folders API
  phrasing_intents:
  - id: listBimViewFolders
    intent: List BIM view folders in a project
    question: What BIM view folders exist in a project?
  - id: createBimViewFolder
    intent: Create a BIM view folder
    question: How do I create a new BIM view folder in a project?
  - id: createABatchOfBimViewFolderByPath
    intent: Create nested BIM view folders from a path
    question: Can I create a whole hierarchy of BIM view folders from a path?
  - id: createOrFindBimViewFolderByPath
    intent: Create or find a BIM view folder by path
    question: Can I find the last folder of a BIM view folder path?
  phrasing_ops: 4
  slug: procore-bim-view-folders-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The BIM Viewpoints API from Procore — 4 operation(s) for bim viewpoints.
  name: Procore BIM Viewpoints API
  phrasing_intents:
  - id: listBimModelRevisionViewpoints
    intent: List viewpoints on a BIM model revision
    question: Which viewpoints are saved on a BIM model revision?
  - id: createViewpointAndProcoreItemAssociation
    intent: Link a BIM viewpoint to a Procore item
    question: How do I attach a BIM viewpoint to a drawing or item?
  - id: deleteViewpointAndProcoreItemAssociation
    intent: Unlink a BIM viewpoint from a Procore item
    question: How do I unlink a BIM viewpoint from a drawing?
  - id: createABatchOfBimViewpoints
    intent: Create many BIM viewpoints at once
    question: Can I create several BIM model viewpoints in one request?
  - id: createABimViewpoint
    intent: Create a BIM viewpoint
    question: How do I save a new viewpoint in a BIM model?
  phrasing_ops: 5
  slug: procore-bim-viewpoints-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Body Parts API from Procore — 1 operation(s) for body parts.
  name: Procore Body Parts API
  phrasing_intents:
  - id: listBodyParts
    intent: List body parts for incident injuries
    question: Which body parts can I select when recording an employee injury?
  phrasing_ops: 1
  slug: procore-body-parts-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Budget API from Procore — 18 operation(s) for budget.
  name: Procore Budget API
  phrasing_intents:
  - id: getAdvancedForecastingRowsOfAProject
    intent: Get a project's advanced forecasting rows
    question: What are the forecasted costs for each WBS element in a project?
  - id: updateAdvancedForecastingRows
    intent: Update a project's advanced forecasting rows
    question: How do I replace a project's forecasting for next month?
  - id: showBudgetMetaData
    intent: Get a project's budget metadata
    question: What does the budget meta data tell me about a project?
  - id: createABudgetLock
    intent: Lock a project's budget
    question: How do I lock a project's budget so no one can edit it?
  - id: deleteBudgetLock
    intent: Unlock a project's budget
    question: How do I unlock a project's budget?
  - id: getDetailRowsForAProjectSBudget
    intent: List the detail rows of a project's budget
    question: What are the individual line items in a project's budget?
  - id: createsOrUpdatesABudgetNoteForABudgetOrAForecastingRow
    intent: Add or edit a budget note
    question: How do I leave a note on a budget line item?
  - id: fetchesABudgetNote
    intent: Get a budget note for a WBS code
    question: What note did a user leave on a budget line item?
  phrasing_ops: 24
  slug: procore-budget-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Budget Change Adjustment API from Procore — 1 operation(s) for budget change adjustment.
  name: Procore Budget Change Adjustment API
  phrasing_intents:
  - id: getAdjustmentAndAdjustmentLineItemsOfAProject
    intent: List budget change adjustments and lines
    question: Which budget changes and adjustment lines exist in a project?
  phrasing_ops: 1
  slug: procore-budget-change-adjustment-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Budget Change API from Procore — 3 operation(s) for budget change.
  name: Procore Budget Change API
  phrasing_intents:
  - id: listBudgetChangeSummaries
    intent: List budget change summaries
    question: What budget changes have been recorded on a project?
  - id: createABudgetChange
    intent: Create a budget change with adjustments
    question: How do I record a change to a project's budget?
  - id: getInformationOfABudgetChange
    intent: Get a budget change without its adjustments
    question: What is the status and title of a budget change?
  - id: updateInformationOfABudgetChange
    intent: Update a budget change's details
    question: Can I change the status or title of an existing budget change?
  - id: deleteABudgetChange
    intent: Delete a budget change
    question: How do I remove a budget change from a project?
  - id: getAdjustmentAndAdjustmentLineItemsOfAProject
    intent: List adjustment line items across a project
    question: Which line items were adjusted in a project's budget changes?
  phrasing_ops: 6
  slug: procore-budget-change-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Budget Change History API from Procore — 1 operation(s) for budget change history.
  name: Procore Budget Change History API
  phrasing_intents:
  - id: listOfBudgetChangeHistories
    intent: List budget change histories for a project
    question: What budget changes have been made to a project over time?
  phrasing_ops: 1
  slug: procore-budget-change-history-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Budget Columns API from Procore — 1 operation(s) for budget columns.
  name: Procore Budget Columns API
  phrasing_intents:
  - id: addOrUpdateADirectEntryValueForABudgetColumnAndWbsCode
    intent: Set a direct entry value for a WBS code
    question: How do I set the direct entry amount for a WBS code on a budget column in Procore?
  phrasing_ops: 1
  slug: procore-budget-columns-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Budget Import API from Procore — 2 operation(s) for budget import.
  name: Procore Budget Import API
  phrasing_intents:
  - id: downloadDirectEntryImportTemplate
    intent: Download a direct entry import template
    question: How do I get an Excel template for direct entry values on a budget column?
  - id: importDirectEntryColumn
    intent: Import direct entry values into a budget column
    question: How do I import direct entry values from an Excel file into a budget column?
  phrasing_ops: 2
  slug: procore-budget-import-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Budget Line Items API from Procore — 7 operation(s) for budget line items.
  name: Procore Budget Line Items API
  phrasing_intents:
  - id: createBudgetLineItem
    intent: Create a budget line item (v1.0)
    question: How do I add a new line item to a budget using the v1.0 API?
  - id: showBudgetLineItem
    intent: Get a budget line item (v1.0)
    question: What are the details of one budget line item in a project?
  - id: updateBudgetLineItem
    intent: Update a budget line item (v1.0)
    question: How do I edit an existing budget line item with the v1.0 API?
  - id: syncBudgetLineItems
    intent: Create or update many budget line items (v1.0)
    question: How do I bulk create or update budget line items in one v1.0 request?
  - id: createBudgetLineItem2
    intent: Add an item to a project budget
    question: How do I add a new line item to a construction project budget?
  - id: showBudgetLineItem2
    intent: Get a budget line item
    question: How do I read one line item from a project budget?
  - id: updateBudgetLineItem2
    intent: Update a budget line item
    question: How do I change the description or total of a budget line item?
  - id: listBudgetLineItems
    intent: List budget line items (v2.0)
    question: Which line items are in a project's budget?
  phrasing_ops: 9
  slug: procore-budget-line-items-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Budget Modifications API from Procore — 2 operation(s) for budget modifications.
  name: Procore Budget Modifications API
  phrasing_intents:
  - id: listBudgetModifications
    intent: List budget modifications
    question: What budget modifications have been made to a project?
  - id: createBudgetModification
    intent: Create a budget modification
    question: How do I record a budget change before budget changes are enabled?
  - id: showBudgetModification
    intent: Get a budget modification
    question: What details are stored on one budget modification?
  - id: updateBudgetModification
    intent: Update a budget modification
    question: Can I edit a budget modification before budget changes are enabled?
  - id: deleteBudgetModification
    intent: Delete a budget modification
    question: How do I remove a budget modification before budget changes are enabled?
  phrasing_ops: 5
  slug: procore-budget-modifications-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Budget Notes API from Procore — 1 operation(s) for budget notes.
  name: Procore Budget Notes API
  phrasing_intents:
  - id: createsOrUpdatesABudgetNoteForABudgetOrAForecastingRow
    intent: Add or change a budget note
    question: How do I attach a note to a budget or forecasting row?
  - id: fetchesABudgetNote
    intent: Read a budget note for a WBS code
    question: What note is saved for a specific WBS code in a budget?
  phrasing_ops: 2
  slug: procore-budget-notes-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Budget View API from Procore — 1 operation(s) for budget view.
  name: Procore Budget View API
  phrasing_intents:
  - id: getABudgetView
    intent: Get a budget view
    question: What columns are in a budget view?
  phrasing_ops: 1
  slug: procore-budget-view-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Budget View Snapshot API from Procore — 1 operation(s) for budget view snapshot.
  name: Procore Budget View Snapshot API
  phrasing_intents:
  - id: createABudgetViewSnapshot
    intent: Create a budget view snapshot
    question: How do I take a snapshot of a budget view at a point in time?
  phrasing_ops: 1
  slug: procore-budget-view-snapshot-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Budget View Snapshots API from Procore — 3 operation(s) for budget view snapshots.
  name: Procore Budget View Snapshots API
  phrasing_intents:
  - id: listBudgetViewSnapshotDetailRows
    intent: List detail rows of a budget view snapshot (deprecated)
    question: How do I get the line-item detail rows from a budget view snapshot with the old v1.0 API?
  - id: listBudgetViewSnapshotSummaryRows
    intent: List summary rows of a budget view snapshot (deprecated)
    question: How do I get the summary rows of a budget view snapshot with the old v1.0 API?
  - id: listBudgetViewSnapshots
    intent: List project-level budget view snapshots
    question: Which budget view snapshots exist for a project?
  phrasing_ops: 3
  slug: procore-budget-view-snapshots-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Budget Views API from Procore — 6 operation(s) for budget views.
  name: Procore Budget Views API
  phrasing_intents:
  - id: listBudgetDetailColumns
    intent: List columns of a budget detail report
    question: Which columns make up a budget detail report for a budget view?
  - id: listBudgetDetailFilterOptions
    intent: List filter options for a budget detail column
    question: What values can I filter a budget detail column by?
  - id: listBudgetDetails
    intent: List rows of a budget detail report
    question: How do I pull every row from a budget detail report?
  - id: listBudgetViewDetailRows
    intent: List rows of a budget view (deprecated)
    question: Can I still read budget view detail rows with the older endpoint?
  - id: listBudgetViewSummaryRows
    intent: List summary rows of a budget view (deprecated)
    question: Can I still read budget view summary rows with the older endpoint?
  - id: listBudgetViews
    intent: List budget views for a project
    question: What budget views exist for a project?
  phrasing_ops: 6
  slug: procore-budget-views-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Budgeted Production Quantities API from Procore — 1 operation(s) for budgeted production quantities.
  name: Procore Budgeted Production Quantities API
  phrasing_intents:
  - id: listAllProjectBudgetedProductionQuantities
    intent: List budgeted production quantities for a project
    question: What budgeted production quantities are set up for a project?
  phrasing_ops: 1
  slug: procore-budgeted-production-quantities-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Budgeted Production Quantity API from Procore — 3 operation(s) for budgeted production quantity.
  name: Procore Budgeted Production Quantity API
  phrasing_intents:
  - id: createANewBudgetedProductionQuantity
    intent: Create a budgeted production quantity
    question: How do I budget a planned production quantity for a project?
  - id: listAllProjectBudgetedProductionQuantityIds
    intent: List budgeted production quantity IDs
    question: Which budgeted production quantities exist on a project?
  - id: showABudgetedProductionQuantity
    intent: Show a budgeted production quantity
    question: What are the details of one planned production quantity?
  - id: updateABudgetedProductionQuantity
    intent: Update a budgeted production quantity
    question: Can I change a planned production quantity's rules-of-credit scheme?
  - id: deleteABudgetedProductionQuantity
    intent: Delete a budgeted production quantity
    question: How do I remove a planned production quantity from a project?
  phrasing_ops: 5
  slug: procore-budgeted-production-quantity-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Cached Open Items API from Procore — 2 operation(s) for cached open items.
  name: Procore Cached Open Items API
  phrasing_intents:
  - id: getOpenItemsStatistics
    intent: Get open items statistics for a project
    question: How many open items are there across all users on a project?
  - id: getMyOpenItemsStatistics
    intent: Count my open items
    question: How many open items do I have on a project?
  phrasing_ops: 2
  slug: procore-cached-open-items-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Calendar Events API from Procore — 1 operation(s) for calendar events.
  name: Procore Calendar Events API
  phrasing_intents:
  - id: listCalendarEvents
    intent: List calendar events (deprecated)
    question: How do I get the calendar events for a project with the deprecated calendar events endpoint?
  phrasing_ops: 1
  slug: procore-calendar-events-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Calendar Items API from Procore — 3 operation(s) for calendar items.
  name: Procore Calendar Items API
  phrasing_intents:
  - id: createCalendarItem
    intent: Create a calendar item
    question: How do I add a new calendar item to a project?
  - id: listCalendarItems
    intent: List calendar items in a project
    question: What calendar items are scheduled in a Procore project?
  - id: showCalendarItem
    intent: Get a calendar item
    question: What are the details of one calendar item?
  - id: updateCalendarItem
    intent: Update a calendar item
    question: How do I change an existing calendar item?
  - id: deleteCalendarItem
    intent: Delete a calendar item
    question: How do I remove a calendar item from a project?
  - id: syncCalendarItems
    intent: Create or update many calendar items
    question: Can I bulk create or update calendar items in one request?
  phrasing_ops: 6
  slug: procore-calendar-items-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The calendars-controller API from Procore — 2 operation(s) for calendars-controller.
  name: Procore Calendars Controller API
  phrasing_intents:
  - id: listCalendars_1
    intent: List a project's scheduling calendars
    question: Which calendars are set up for a project's scheduling tool?
  - id: getCalendarById_1
    intent: Get a project calendar
    question: How do I read one calendar's details in a project?
  phrasing_ops: 2
  slug: procore-calendars-controller-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The calendars-controller-v-21 API from Procore — 2 operation(s) for calendars-controller-v-21.
  name: Procore Calendars Controller V 21 API
  phrasing_intents:
  - id: listCalendars
    intent: List a project's scheduling calendars
    question: Which calendars are set up to track a project's schedule?
  - id: getCalendarById
    intent: Get one calendar
    question: What dates and availability does one calendar hold?
  phrasing_ops: 2
  slug: procore-calendars-controller-v-21-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Call Logs API from Procore — 2 operation(s) for call logs.
  name: Procore Call Logs API
  phrasing_intents:
  - id: listCallLogs
    intent: List daily call logs
    question: What call logs were recorded on a specific day?
  - id: createCallLog
    intent: Create a call log
    question: How do I record a phone call in a daily log?
  - id: showCallLogs
    intent: Get a call log
    question: Who made a particular call log?
  - id: updateCallLog
    intent: Update a call log
    question: Can I edit an existing call log?
  - id: deleteCallLog
    intent: Delete a call log
    question: How do I remove a call log?
  phrasing_ops: 5
  slug: procore-call-logs-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Capital Planning — Change History API from Procore — 2 operation(s) for capital planning — change history.
  name: Procore Capital Planning — Change History API
  phrasing_intents:
  - id: ChangeHistoryController_listHistory_rest/v1.0
    intent: List capital planning change history
    question: Who changed planned amounts across my company's capital projects?
  - id: ChangeHistoryController_listFilterOptions_rest/v1.0
    intent: Get change history filter options
    question: Which projects and users can still be selected in capital planning change history?
  phrasing_ops: 2
  slug: procore-capital-planning-change-history-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Capital Planning — Line Items API from Procore — 2 operation(s) for capital planning — line items.
  name: Procore Capital Planning — Line Items API
  phrasing_intents:
  - id: LineItemsController_listLineItems_rest/v1.0
    intent: List capital planning line items
    question: What line items are in a capital planning project?
  - id: LineItemsController_createLineItem_rest/v1.0
    intent: Add a line item to a capital plan
    question: How do I add a line item to a capital planning project?
  - id: LineItemsController_updateLineItem_rest/v1.0
    intent: Update a capital planning line item
    question: Can I change the amount or percentage on a capital line item?
  - id: LineItemsController_deleteLineItem_rest/v1.0
    intent: Delete a capital planning line item
    question: How do I remove a line item from a capital plan?
  phrasing_ops: 4
  slug: procore-capital-planning-line-items-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Capital Planning — Onboarding API from Procore — 2 operation(s) for capital planning — onboarding.
  name: Procore Capital Planning — Onboarding API
  phrasing_intents:
  - id: OnboardingController_getOnboarding_rest/v1.0
    intent: Get Capital Planning onboarding status
    question: Is Capital Planning set up for my company yet?
  - id: OnboardingController_dismissBanner_rest/v1.0
    intent: Dismiss the Capital Planning onboarding banner
    question: How do I dismiss the Capital Planning onboarding banner?
  phrasing_ops: 2
  slug: procore-capital-planning-onboarding-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Capital Planning — Portfolio Programs API from Procore — 1 operation(s) for capital planning — portfolio programs.
  name: Procore Capital Planning — Portfolio Programs API
  phrasing_intents:
  - id: PortfolioProgramsController_listPortfolioPrograms_rest/v1.0
    intent: List capital planning portfolio programs
    question: Which capital programs sit under a given portfolio program node?
  phrasing_ops: 1
  slug: procore-capital-planning-portfolio-programs-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Capital Planning — Programs API from Procore — 2 operation(s) for capital planning — programs.
  name: Procore Capital Planning — Programs API
  phrasing_intents:
  - id: ProgramsController_listPrograms_rest/v1.0
    intent: List capital planning programs
    question: Which capital planning programs exist for a company?
  - id: ProgramsController_updateProgram_rest/v1.0
    intent: Update a capital planning program
    question: How do I change the planned amount for a capital planning program?
  phrasing_ops: 2
  slug: procore-capital-planning-programs-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Capital Planning — Projects API from Procore — 3 operation(s) for capital planning — projects.
  name: Procore Capital Planning — Projects API
  phrasing_intents:
  - id: CapitalPlanProjectsController_listProjects_rest/v1.0
    intent: List capital planning projects
    question: Which capital planning projects are in my company?
  - id: CapitalPlanProjectsController_bulkUpdateProjects_rest/v1.0
    intent: Bulk update capital planning forecasting fields
    question: How do I set the same planned start date and curve on many capital projects at once?
  - id: CapitalPlanProjectsController_updateProject_rest/v1.0
    intent: Update a capital planning project
    question: How do I change the planned amount on one capital project?
  phrasing_ops: 3
  slug: procore-capital-planning-projects-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Capital Planning — Settings API from Procore — 1 operation(s) for capital planning — settings.
  name: Procore Capital Planning — Settings API
  phrasing_intents:
  - id: SettingsController_getSettings_rest/v1.0
    intent: Get Capital Planning settings
    question: When does the company's capital planning fiscal year start?
  - id: SettingsController_updateSettings_rest/v1.0
    intent: Change the capital planning fiscal year start
    question: How do I set the capital planning fiscal year to start in a different month?
  phrasing_ops: 2
  slug: procore-capital-planning-settings-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Capital Planning — Snapshots API from Procore — 2 operation(s) for capital planning — snapshots.
  name: Procore Capital Planning — Snapshots API
  phrasing_intents:
  - id: SnapshotsController_list_rest/v1.0
    intent: List capital planning snapshots
    question: Which saved snapshots of our capital plan exist?
  - id: SnapshotsController_create_rest/v1.0
    intent: Save a capital plan snapshot
    question: How do I save a copy of our live capital plan?
  - id: SnapshotsController_get_rest/v1.0
    intent: Get a capital planning snapshot
    question: What table config does a saved capital plan snapshot have?
  - id: SnapshotsController_update_rest/v1.0
    intent: Rename or edit a capital planning snapshot
    question: How do I rename a capital planning snapshot?
  - id: SnapshotsController_remove_rest/v1.0
    intent: Delete a capital planning snapshot
    question: How do I delete a saved capital plan snapshot?
  phrasing_ops: 5
  slug: procore-capital-planning-snapshots-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Catalog API from Procore — 3 operation(s) for catalog.
  name: Procore Catalog API
  phrasing_intents:
  - id: Catalog_GetCatalog
    intent: List cost catalogs
    question: What cost catalogs exist in my company's estimating?
  - id: Catalog_CreateCatalog
    intent: Create a cost catalog
    question: How do I create a new cost catalog?
  - id: Catalog_CreateCatalog2
    intent: Create a sub-catalog
    question: Can I create a sub-catalog under an existing one?
  - id: Catalog_UpdateCatalog
    intent: Rename a cost catalog
    question: Can I rename an existing cost catalog?
  - id: Catalog_DeleteCatalog
    intent: Delete a cost catalog
    question: How do I delete a cost catalog?
  - id: Catalog_MoveCatalog
    intent: Move a cost catalog under another
    question: How do I move a catalog under a different parent catalog?
  phrasing_ops: 6
  slug: procore-catalog-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Category API from Procore — 3 operation(s) for category.
  name: Procore Category API
  phrasing_intents:
  - id: getAllEquipmentCategories
    intent: List equipment categories in a project
    question: What equipment categories are set up for a project?
  - id: createEquipmentCategory
    intent: Create an equipment category in a project
    question: How do I add a new equipment category to a project?
  - id: getAllEquipmentCategories_1
    intent: List equipment categories company-wide
    question: Which equipment categories exist across the whole company?
  - id: createEquipmentCategory_1
    intent: Create a company equipment category
    question: How do I create a company-wide equipment category?
  - id: deleteEquipmentCategory
    intent: Delete a company equipment category
    question: How do I remove an equipment category from the company?
  - id: updateEquipmentCategory
    intent: Update a company equipment category
    question: How do I rename an existing company equipment category?
  phrasing_ops: 6
  slug: procore-category-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Change Event Comments API from Procore — 2 operation(s) for change event comments.
  name: Procore Change Event Comments API
  phrasing_intents:
  - id: listChangeEventComments
    intent: List comments on a change event
    question: What comments have been left on a change event?
  - id: createChangeEventComment
    intent: Comment on a change event
    question: How do I add a comment to a change event?
  - id: deleteChangeEventComment
    intent: Delete a comment on a change event
    question: How do I delete a comment from a change event?
  phrasing_ops: 3
  slug: procore-change-event-comments-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Change Event Production Quantities API from Procore — 2 operation(s) for change event production quantities.
  name: Procore Change Event Production Quantities API
  phrasing_intents:
  - id: listChangeEventProductionQuantities
    intent: List production quantities on a change event
    question: What production quantities have been recorded on a change event?
  - id: createChangeEventProductionQuantity
    intent: Record a production quantity on a change event
    question: How do I record a production quantity on a change event?
  - id: updateChangeEventProductionQuantity
    intent: Update a change event's production quantity
    question: How do I change the quantity reported on a change event?
  - id: deleteChangeEventProductionQuantity
    intent: Delete a production quantity from a change event
    question: How do I remove a production quantity from a change event?
  phrasing_ops: 4
  slug: procore-change-event-production-quantities-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Change Event Statuses API from Procore — 3 operation(s) for change event statuses.
  name: Procore Change Event Statuses API
  phrasing_intents:
  - id: listChangeEventStatuses
    intent: List change event statuses for a project
    question: What change event statuses exist for a project?
  - id: listChangeEventStatuses2
    intent: List all change event statuses for a company
    question: Which change event statuses can a company define?
  - id: updateAChangeEventStatus
    intent: Update a change event status
    question: Can I rename or edit a change event status?
  - id: deleteAChangeEventStatus
    intent: Delete a change event status
    question: Can I delete a change event status a company no longer uses?
  phrasing_ops: 4
  slug: procore-change-event-statuses-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Change Events API from Procore — 8 operation(s) for change events.
  name: Procore Change Events API
  phrasing_intents:
  - id: getChangeEventSettings
    intent: Get a project's change event settings
    question: What change event settings are configured for my project?
  - id: updateTheChangeEventSettingsForTheProject
    intent: Update a project's change event settings
    question: How do I turn on change event notifications for a project?
  - id: listChangeEvents
    intent: List change events (v1.0)
    question: What change events have been logged on a project?
  - id: createChangeEvent
    intent: Create a change event (v1.0)
    question: How do I log a change event on a project?
  - id: showChangeEvent
    intent: Show a change event (v1.0)
    question: What details are stored on a v1.0 change event?
  - id: updateChangeEvent
    intent: Update a change event (v1.0)
    question: How do I edit a v1.0 change event?
  - id: showChangeEvent2
    intent: Show a change event (v1.1)
    question: Can I include deleted line items when viewing a v1.1 change event?
  - id: updateChangeEvent2
    intent: Update a change event (v1.1)
    question: How do I edit a v1.1 change event?
  phrasing_ops: 14
  slug: procore-change-events-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Change History API from Procore — 1 operation(s) for change history.
  name: Procore Change History API
  phrasing_intents:
  - id: changeHistoryOfSpecificationSectionRevision
    intent: Get the change history of a spec section revision
    question: Who changed a specification section revision and when?
  phrasing_ops: 1
  slug: procore-change-history-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The change-history-controller API from Procore — 6 operation(s) for change-history-controller.
  name: Procore Change History Controller API
  phrasing_intents:
  - id: getChangeHistory
    intent: List change history for an asset
    question: Who changed an asset and when?
  - id: getUserFilterOptions
    intent: List users who changed an asset
    question: Which users have edited an asset?
  - id: getChangeTypeFilterOptions
    intent: List change types for an asset
    question: What kinds of changes can I filter an asset's history by?
  - id: getChangeHistoryByProject
    intent: List change history for a project asset
    question: What edits have been made to an asset within a specific project, and by whom?
  - id: getUserFilterOptionsByProject
    intent: List users who changed a project asset
    question: Which people have made changes to an asset inside a given project?
  - id: getChangeTypeFilterOptionsByProject
    intent: List change types for a project asset
    question: What kinds of changes have been recorded for an asset within a project?
  phrasing_ops: 6
  slug: procore-change-history-controller-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Change Order Change Reasons API from Procore — 3 operation(s) for change order change reasons.
  name: Procore Change Order Change Reasons API
  phrasing_intents:
  - id: listChangeOrderChangeReasons
    intent: List change order change reasons (v1)
    question: What change reasons can be used on change orders in the v1 API?
  - id: listChangeOrderChangeReasons2
    intent: List change order change reasons for a company (v2)
    question: Which change order change reasons are available for a company?
  - id: createAChangeOrderChangeReason
    intent: Create a change order change reason
    question: How do I add a new reason for a change order?
  - id: updateAChangeOrderChangeReason
    intent: Update a change order change reason
    question: How do I edit an existing change order change reason?
  - id: deleteAChangeOrderChangeReason
    intent: Delete a change order change reason
    question: How do I remove a change order change reason?
  phrasing_ops: 5
  slug: procore-change-order-change-reasons-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Change Order Packages API from Procore — 2 operation(s) for change order packages.
  name: Procore Change Order Packages API
  phrasing_intents:
  - id: listChangeOrderPackages
    intent: List change order packages
    question: Which change order packages are due on a given date?
  - id: createChangeOrderPackage
    intent: Create a change order package
    question: How do I bundle a change order into a package for a contract?
  - id: showChangeOrderPackage
    intent: Get a change order package
    question: What change order is in a particular package?
  - id: updateChangeOrderPackage
    intent: Update a change order package
    question: Can I change the change order inside an existing package?
  phrasing_ops: 4
  slug: procore-change-order-packages-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Change Order Requests API from Procore — 3 operation(s) for change order requests.
  name: Procore Change Order Requests API
  phrasing_intents:
  - id: syncChangeOrderRequests
    intent: Create or update many change order requests
    question: How do I bulk create or update change order requests for a contract?
  - id: listChangeOrderRequests
    intent: List change order requests on a contract
    question: Which change order requests are open on a contract?
  - id: createChangeOrderRequest
    intent: Create a change order request
    question: How do I submit a new change order request?
  - id: showChangeOrderRequest
    intent: Get a change order request
    question: What are the details of a specific change order request?
  - id: updateChangeOrderRequest
    intent: Update a change order request
    question: How do I edit an existing change order request?
  phrasing_ops: 5
  slug: procore-change-order-requests-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Change Orders API from Procore — 4 operation(s) for change orders.
  name: Procore Change Orders API
  phrasing_intents:
  - id: listChangeOrderStatuses
    intent: List change order statuses
    question: What statuses can a change order be in?
  - id: retrieveAListOfMarkups
    intent: List markups on a contract or potential change order
    question: What markups are set on a contract or potential change order?
  - id: addANewMarkup
    intent: Add a markup to a contract or potential change order
    question: How do I add a markup to a contract?
  - id: retrieveDetailsForTheMarkup
    intent: Get a markup on a contract or potential change order
    question: What are the details of a markup on a contract?
  - id: modifyAnExistingMarkup
    intent: Update a markup on a contract or potential change order
    question: How do I change an existing markup on a contract?
  - id: removeAnExistingMarkup
    intent: Remove a markup from a contract or potential change order
    question: How do I remove a markup from a contract?
  - id: updatePotentialChangeOrderLineItem
    intent: Update a line item on a potential change order
    question: How do I change a line item on a potential change order?
  - id: deletePotentialChangeOrderLineItem
    intent: Delete a line item from a potential change order
    question: How do I remove a line item from a potential change order?
  phrasing_ops: 8
  slug: procore-change-orders-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Change Types API from Procore — 1 operation(s) for change types.
  name: Procore Change Types API
  phrasing_intents:
  - id: listChangeTypes
    intent: List change types
    question: What change types are available for a company?
  phrasing_ops: 1
  slug: procore-change-types-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Checklist List Filter Options API from Procore — 25 operation(s) for checklist list filter options.
  name: Procore Checklist List Filter Options API
  phrasing_intents:
  - id: listChecklistListAssetIdFilterOptions
    intent: List asset IDs linked to inspections
    question: Which asset IDs have been linked to inspections in a project?
  - id: listChecklistListAssetFilterOptions
    intent: List inspection assets for filtering
    question: What assets have been inspected on a project?
  - id: listChecklistListAssignedCompanyFilterOptions
    intent: List companies assigned to inspections
    question: Which companies are assigned to inspections on a project?
  - id: listChecklistListClosedByContactFilterOptions
    intent: List contacts who closed inspections
    question: Who closed inspections on a project?
  - id: listChecklistListCreatedByContactFilterOptions
    intent: List contacts who created inspections
    question: Which contacts created inspections on a project?
  - id: listChecklistListInspectorFilterOptions
    intent: List inspectors for inspections
    question: Which inspectors are assigned to inspections on a project?
  - id: listChecklistListTemplateFilterOptions
    intent: List inspection list templates
    question: What list templates are used for inspections on a project?
  - id: listChecklistListLocationFilterOptions
    intent: List inspection locations
    question: Which locations have inspections on a project?
  phrasing_ops: 25
  slug: procore-checklist-list-filter-options-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Checklist Schedule Attachments API from Procore — 2 operation(s) for checklist schedule attachments.
  name: Procore Checklist Schedule Attachments API
  phrasing_intents:
  - id: listChecklistScheduleAttachments
    intent: List attachments on a checklist schedule
    question: What documents are attached to a checklist schedule?
  - id: createChecklistScheduleAttachment
    intent: Attach a file to a checklist schedule
    question: How do I upload a document to a checklist schedule?
  - id: deleteChecklistScheduleAttachment
    intent: Remove an attachment from a checklist schedule
    question: Can I remove a document from a checklist schedule?
  phrasing_ops: 3
  slug: procore-checklist-schedule-attachments-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Checklist Schedule Change Histories API from Procore — 1 operation(s) for checklist schedule change histories.
  name: Procore Checklist Schedule Change Histories API
  phrasing_intents:
  - id: listChecklistScheduleChangeHistories
    intent: List a checklist schedule's change history
    question: Who changed a checklist schedule and when?
  phrasing_ops: 1
  slug: procore-checklist-schedule-change-histories-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Checklist Schedule Filter Options API from Procore — 8 operation(s) for checklist schedule filter options.
  name: Procore Checklist Schedule Filter Options API
  phrasing_intents:
  - id: checklistScheduleAssigneeFilterOptions
    intent: Get assignees for a checklist schedule
    question: Who is assigned to a checklist schedule in a project?
  - id: checklistScheduleInspectionTemplateFilterOptions
    intent: Get inspection templates for a checklist schedule
    question: Which inspection templates are available for a checklist schedule?
  - id: checklistScheduleLocationFilterOptions
    intent: Get locations for a checklist schedule
    question: Which locations can a checklist schedule be assigned to?
  - id: checklistScheduleInspectionTypeFilterOptions
    intent: Get inspection types for a checklist schedule
    question: What inspection types can a checklist schedule use?
  - id: checklistScheduleEquipmentFilterOptions
    intent: Get equipment for a checklist schedule
    question: Which equipment can a checklist schedule be assigned to?
  - id: listChecklistScheduleAssigneeFilterOptions
    intent: List checklist schedule assignees with search
    question: How do I search checklist schedule assignees by name or email?
  - id: listChecklistScheduleInspectionTemplateFilterOptions
    intent: List checklist schedule inspection templates with search
    question: How do I search checklist schedule inspection templates by name?
  - id: listChecklistScheduleInspectionTypeFilterOptions
    intent: List checklist schedule inspection types with search
    question: How do I search checklist schedule inspection types by name?
  phrasing_ops: 8
  slug: procore-checklist-schedule-filter-options-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Checklists (Inspections) API from Procore — 89 operation(s) for checklists (inspections).
  name: Procore Checklists (Inspections) API
  slug: procore-checklists-inspections-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Clones API from Procore — 1 operation(s) for clones.
  name: Procore Clones API
  phrasing_intents:
  - id: clonesDailyLogsFromOneDateToAnotherDate
    intent: Copy daily logs between dates
    question: How do I copy daily logs from one date to another?
  phrasing_ops: 1
  slug: procore-clones-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Commitment Change Order Batches API from Procore — 3 operation(s) for commitment change order batches.
  name: Procore Commitment Change Order Batches API
  phrasing_intents:
  - id: createPdfExportForACommitmentChangeOrderBatch
    intent: Create a PDF export of a change order batch
    question: How do I print a commitment change order batch as a PDF for a project?
  - id: showAllCommitmentChangeOrderBatches
    intent: List commitment change order batches
    question: Which commitment change order batches exist in a project?
  - id: createCommitmentChangeOrderBatch
    intent: Create a commitment change order batch
    question: How do I create a new commitment change order batch?
  - id: showCommitmentChangeOrderBatch
    intent: Show a commitment change order batch
    question: What are the details of a commitment change order batch?
  - id: updateCommitmentChangeOrderBatch
    intent: Update a commitment change order batch
    question: How do I edit an existing commitment change order batch?
  - id: deleteCommitmentChangeOrderBatch
    intent: Delete a commitment change order batch
    question: How do I delete a commitment change order batch?
  phrasing_ops: 6
  slug: procore-commitment-change-order-batches-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Commitment Change Order Rows API from Procore — 2 operation(s) for commitment change order rows.
  name: Procore Commitment Change Order Rows API
  phrasing_intents:
  - id: createCsvExportForCommitmentChangeOrderRows
    intent: Export commitment change order rows as CSV
    question: How do I export commitment change order rows from a project to CSV?
  - id: checkCsvExportStatusForCommitmentChangeOrderRows
    intent: Check a commitment change order CSV export
    question: Has my commitment change order rows CSV export finished?
  phrasing_ops: 2
  slug: procore-commitment-change-order-rows-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Commitment Change Orders API from Procore — 3 operation(s) for commitment change orders.
  name: Procore Commitment Change Orders API
  phrasing_intents:
  - id: createPdfExportForACommitmentChangeOrder
    intent: Export a commitment change order as a PDF
    question: How do I generate a PDF of a commitment change order for a subcontractor?
  - id: showAllCommitmentChangeOrders
    intent: List commitment change orders in a project
    question: What commitment change orders exist in a project?
  - id: createCommitmentChangeOrder
    intent: Create a commitment change order
    question: How do I create a commitment change order in a project?
  - id: showCommitmentChangeOrder
    intent: Get a commitment change order
    question: What are the details of a commitment change order?
  - id: updateCommitmentChangeOrder
    intent: Update a commitment change order
    question: How do I edit a commitment change order?
  - id: deleteCommitmentChangeOrder
    intent: Delete a commitment change order
    question: How do I delete a commitment change order?
  phrasing_ops: 6
  slug: procore-commitment-change-orders-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Commitment Contract Summary API from Procore — 1 operation(s) for commitment contract summary.
  name: Procore Commitment Contract Summary API
  phrasing_intents:
  - id: showCommitmentContractSummary
    intent: Summarize a commitment contract's change orders and invoices
    question: How much change order work has been approved on a purchase order?
  phrasing_ops: 1
  slug: procore-commitment-contract-summary-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Commitments API from Procore — 32 operation(s) for commitments.
  name: Procore Commitments API
  phrasing_intents:
  - id: showComplianceInformationForAWorkOrderContract
    intent: Get a work order contract's compliance and insurance info
    question: What insurance documents are on file for a work order contract?
  - id: updateTheComplianceInformationForAWorkOrderContract
    intent: Update a work order contract's compliance status
    question: How do I mark a work order contract as compliant?
  - id: showComplianceInformationForAPurchaseOrderContract
    intent: Show insurance and compliance for a purchase order contract
    question: What insurance documents are on file for a purchase order contract?
  - id: updateTheComplianceInformationForAPurchaseOrderContract
    intent: Update a purchase order contract's compliance status
    question: How do I mark a purchase order contract as compliant?
  - id: showComplianceDocumentsForAContract
    intent: List compliance documents on a work order contract
    question: What compliance documents are attached to a work order contract?
  - id: createAComplianceDocument
    intent: Add a compliance document to a work order contract
    question: How do I attach an insurance certificate to a work order contract?
  - id: showAComplianceDocument
    intent: Get one compliance document on a work order contract
    question: What details are on a specific compliance document on a work order contract?
  - id: updateAComplianceDocument
    intent: Edit a compliance document on a work order contract
    question: How do I rename a compliance document on a work order contract?
  phrasing_ops: 64
  slug: procore-commitments-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Communications API from Procore — 6 operation(s) for communications.
  name: Procore Communications API
  phrasing_intents:
  - id: listCommunicationTags
    intent: List communication tags on a project
    question: What communication tags exist on a project?
  - id: createCommunicationTag
    intent: Create a communication tag
    question: How do I add a communication tag to a project?
  - id: showCommunication
    intent: Get a project email communication
    question: How do I read the details of an email communication on a project?
  - id: listCommunicationThreads
    intent: List email threads on a communication
    question: What reply threads exist on a project email?
  - id: showCommunicationThread
    intent: Get one thread of a project email
    question: How do I read a single reply thread on a project email?
  - id: sendEmail
    intent: Email a drawing revision
    question: How do I email a drawing revision to a distribution list?
  - id: sendEmail2
    intent: Email a specification section revision
    question: How do I email a specification section revision to a distribution list?
  phrasing_ops: 7
  slug: procore-communications-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Companies API from Procore — 1 operation(s) for companies.
  name: Procore Companies API
  phrasing_intents:
  - id: listCompanies
    intent: List companies visible to me
    question: Which companies can I see in Procore?
  phrasing_ops: 1
  slug: procore-companies-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Company Action Plan Template Item Assignees API from Procore — 4 operation(s) for company action plan template item assignees.
  name: Procore Company Action Plan Template Item Assignees API
  phrasing_intents:
  - id: listCompanyActionPlanTemplateItemAssignees
    intent: List action plan template item assignees
    question: Who is assigned to an action plan template item?
  - id: createCompanyActionPlanTemplateItemAssignee
    intent: Assign someone to a template item
    question: How do I assign a person to an action plan template item?
  - id: showCompanyActionPlanTemplateItemAssignee
    intent: Get an action plan template item assignee
    question: What are the details of one action plan template item assignee?
  - id: updateCompanyActionPlanTemplateItemAssignee
    intent: Update an action plan template item assignee
    question: Can I change who is assigned to a template item?
  - id: deleteCompanyActionPlanTemplateItemAssignee
    intent: Remove an action plan template item assignee
    question: How do I unassign someone from a template item?
  - id: listRecycledCompanyActionPlanTemplateItemsAssignees
    intent: List recycled action plan item assignees
    question: Which action plan template item assignees were deleted in a company?
  - id: showRecycledCompanyActionPlanTemplateItemsAssignee
    intent: Show one deleted action plan item assignee
    question: Who was the assignee on an action plan template item that ended up in the recycle bin?
  phrasing_ops: 7
  slug: procore-company-action-plan-template-item-assignees-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Company Action Plan Template Items API from Procore — 2 operation(s) for company action plan template items.
  name: Procore Company Action Plan Template Items API
  phrasing_intents:
  - id: listCompanyActionPlanTemplateItems
    intent: List action plan template items
    question: Which items are in my company's action plan template?
  - id: createCompanyActionPlanTemplateItem
    intent: Add an item to an action plan template
    question: How do I add a new item to an action plan template?
  - id: createACopyOfTheActionPlanTemplateItemInTheItemSSection
    intent: Copy an action plan template item into its section
    question: Can I duplicate an existing action plan template item into its section?
  phrasing_ops: 3
  slug: procore-company-action-plan-template-items-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Company Action Plan Template Reference API from Procore — 1 operation(s) for company action plan template reference.
  name: Procore Company Action Plan Template Reference API
  phrasing_intents:
  - id: createCompanyActionPlanTemplateReference
    intent: Create a company action plan template reference
    question: How do I attach a plan template to a company's action plans?
  phrasing_ops: 1
  slug: procore-company-action-plan-template-reference-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Company Action Plan Template References API from Procore — 4 operation(s) for company action plan template references.
  name: Procore Company Action Plan Template References API
  phrasing_intents:
  - id: listCompanyActionPlanTemplateReferences
    intent: List action plan template references
    question: Which action plan template references exist in my company?
  - id: showCompanyActionPlanTemplateReference
    intent: Get a company action plan template reference
    question: How do I look up a company action plan template reference by ID?
  - id: deleteCompanyActionPlanTemplateReference
    intent: Delete an action plan template reference
    question: How do I remove an action plan template reference?
  - id: listRecycledCompanyActionPlanTemplateReferences
    intent: List recycled action plan template references
    question: Which company action plan template references are in the recycle bin?
  - id: showRecycledCompanyActionPlanTemplateReference
    intent: Get a deleted action plan template reference
    question: What are the details of an action plan template reference that was deleted and sits in the recycle bin?
  phrasing_ops: 5
  slug: procore-company-action-plan-template-references-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Company Action Plan Template Sections API from Procore — 2 operation(s) for company action plan template sections.
  name: Procore Company Action Plan Template Sections API
  phrasing_intents:
  - id: createCompanyActionPlanTemplateSection
    intent: Create an action plan template section
    question: How do I add a new section to a company action plan template?
  - id: createACopyOfTheActionPlanTemplateSectionInTheSectionSTemplate
    intent: Copy an action plan template section
    question: Can I duplicate a section from an action plan template?
  phrasing_ops: 2
  slug: procore-company-action-plan-template-sections-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Company Action Plan Template Test Record Requests API from Procore — 4 operation(s) for company action plan template test record requests.
  name: Procore Company Action Plan Template Test Record Requests API
  phrasing_intents:
  - id: listCompanyActionPlanTemplateRequests
    intent: List action plan test record requests
    question: Which test record requests have been made for an action plan template?
  - id: createCompanyActionPlanTemplateTestRecordRequest
    intent: Request a test record for a plan template
    question: How do I request a test record for an action plan template?
  - id: showCompanyActionPlanTemplateTestRecordRequest
    intent: Get a plan test record request
    question: What are the details of one action plan test record request?
  - id: deleteCompanyActionPlanTemplateTestRecordRequest
    intent: Delete a plan test record request
    question: Can I delete a test record request I no longer need?
  - id: listRecycledCompanyActionPlanTemplateTestRecordRequests
    intent: List deleted plan test record requests
    question: Where are the plan test record requests I deleted?
  - id: showRecycledCompanyActionPlanTemplateTestRecordRequest
    intent: Get a recycled action plan test record request
    question: Where is a test record request for action plans that was moved to the recycle bin?
  phrasing_ops: 6
  slug: procore-company-action-plan-template-test-record-requests-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Company Action Plan Templates API from Procore — 8 operation(s) for company action plan templates.
  name: Procore Company Action Plan Templates API
  phrasing_intents:
  - id: listOfCompanyActionPlanTemplates
    intent: List company action plan templates (v1.0)
    question: Which company action plan templates exist in my company?
  - id: createCompanyActionPlanTemplates
    intent: Create a company action plan template (v1.0)
    question: How do I create a new action plan template for my company?
  - id: showCompanyActionPlanTemplate
    intent: Get a company action plan template (v1.0)
    question: What are the details of one action plan template in my company?
  - id: updateACompanyActionPlanTemplate
    intent: Update a company action plan template (v1.0)
    question: How do I edit an existing action plan template?
  - id: deleteACompanyActionPlanTemplates
    intent: Delete a company action plan template (v1.0)
    question: Can I delete an action plan template from my company?
  - id: moveCompanyActionPlanTemplateIntoInRevision
    intent: Put a company action plan template into revision (v1.0)
    question: How do I put an action plan template back into revision?
  - id: moveCompanyActionPlanTemplateIntoPublished
    intent: Publish a company action plan template (v1.0)
    question: How do I publish an action plan template so it can't be changed?
  - id: listOfCompanyActionPlanTemplates2
    intent: List company action plan templates
    question: What action plan templates exist across our company?
  phrasing_ops: 14
  slug: procore-company-action-plan-templates-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Company Action Plan Types API from Procore — 2 operation(s) for company action plan types.
  name: Procore Company Action Plan Types API
  phrasing_intents:
  - id: listCompanyActionPlanTypes
    intent: List action plan types
    question: What action plan types are defined for my company?
  - id: createACompanyActionPlanType
    intent: Create an action plan type
    question: How do I add a new action plan type to my company?
  - id: showCompanyActionPlanType
    intent: Get an action plan type
    question: What are the details of one action plan type?
  - id: updateCompanyActionPlanType
    intent: Update an action plan type
    question: Can I rename or change an existing action plan type?
  - id: deleteCompanyActionPlanType
    intent: Delete an action plan type
    question: How do I remove an action plan type?
  phrasing_ops: 5
  slug: procore-company-action-plan-types-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Company Admin API from Procore — 1 operation(s) for company admin.
  name: Procore Company Admin API
  phrasing_intents:
  - id: listTaskItemCategories
    intent: List task item categories in a project
    question: What task item categories exist in a project?
  phrasing_ops: 1
  slug: procore-company-admin-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Company Checklist Template API from Procore — 3 operation(s) for company checklist template.
  name: Procore Company Checklist Template API
  phrasing_intents:
  - id: deleteCompanyChecklistTemplate
    intent: Delete a company checklist template
    question: How do I permanently delete a checklist template from my company?
  - id: showRecycledCompanyChecklistTemplate
    intent: View a recycled checklist template
    question: What details are stored for a checklist template in the recycle bin?
  - id: restoreARecycledCompanyChecklistTemplate
    intent: Restore a recycled checklist template
    question: How do I bring back a checklist template I deleted by mistake?
  phrasing_ops: 3
  slug: procore-company-checklist-template-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The company-context-controller API from Procore — 4 operation(s) for company-context-controller.
  name: Procore Company Context Controller API
  phrasing_intents:
  - id: getContext_3
    intent: Get a company-level context
    question: Can I look up a company-level context by its ID?
  - id: updateContext_3
    intent: Update a company-level context
    question: Can I rename or change the settings of a company-level context?
  - id: deleteContext_3
    intent: Delete a company-level context
    question: Does deleting a company-level context also remove its layers and markups?
  - id: getLayerStructure_3
    intent: Get a company-level document's layer hierarchy
    question: What contexts, layers and groups make up a company-level document?
  - id: createContext_3
    intent: Create a company-level context
    question: How do I create a new context to organize company-level layers?
  - id: getOrCreateContextHierarchy_3
    intent: Get or create a company-level context hierarchy
    question: Can I get an existing company context hierarchy or create a new one with default layers?
  phrasing_ops: 6
  slug: procore-company-context-controller-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The company-context-v-2-controller API from Procore — 4 operation(s) for company-context-v-2-controller.
  name: Procore Company Context V 2 Controller API
  phrasing_intents:
  - id: getContext_1
    intent: Get a company-level context
    question: How do I look up a company-level context by its ID?
  - id: updateContext_1
    intent: Update a company-level context
    question: Can I rename a company-level context?
  - id: deleteContext_1
    intent: Delete a company-level context
    question: How do I delete a company-level context and its layers?
  - id: getLayerStructure_1
    intent: Get a company-level layer structure
    question: What layers and groups make up a company-level document?
  - id: createContext_1
    intent: Create a company-level context
    question: How do I create a new context to organize company layers?
  - id: getOrCreateContextHierarchy_1
    intent: Get or create a company context with layers
    question: How do I fetch a company context or create it with default layers?
  phrasing_ops: 6
  slug: procore-company-context-v-2-controller-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The company-domain-controller API from Procore — 3 operation(s) for company-domain-controller.
  name: Procore Company Domain Controller API
  phrasing_intents:
  - id: getContexts_1
    intent: List a company's markup contexts
    question: What markup contexts exist at the company level?
  - id: getGroups_1
    intent: List a company's markup groups
    question: Which markup groups are available company-wide?
  - id: getLayers_1
    intent: List a company's markup layers
    question: What markup layers are defined for my company?
  phrasing_ops: 3
  slug: procore-company-domain-controller-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The company-domain-v-2-controller API from Procore — 3 operation(s) for company-domain-v-2-controller.
  name: Procore Company Domain V 2 Controller API
  phrasing_intents:
  - id: getContextIds_1
    intent: List company-level contexts
    question: Which company-level contexts exist in my Procore company?
  - id: getGroupIds_1
    intent: List company-level groups
    question: What company-level groups are available to me?
  - id: getLayerIds_1
    intent: List company-level layers
    question: Which company-level layers exist in my company?
  phrasing_ops: 3
  slug: procore-company-domain-v-2-controller-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Company Folders and Files API from Procore — 7 operation(s) for company folders and files.
  name: Procore Company Folders and Files API
  phrasing_intents:
  - id: createCompanyFileVersion
    intent: Upload a new version of a company file
    question: How do I upload a new version of a file in Company Documents?
  - id: showCompanyFileVersion
    intent: Get a company file version
    question: What details are stored on a specific file version?
  - id: createCompanyFile
    intent: Create a file in a company
    question: How do I create a new file in a company's documents?
  - id: showCompanyFile
    intent: Get a company file
    question: What are the details of a file in a company?
  - id: updateCompanyFile
    intent: Update a company file
    question: How do I rename or update a file in a company?
  - id: deleteCompanyFile
    intent: Move a company file to the recycle bin
    question: How do I delete a file from a company's documents?
  - id: sendEmailForFileSharing
    intent: Email a company file to people
    question: How do I email a file to a distribution list?
  - id: listCompanyFoldersAndFiles
    intent: List a company's root folder and files
    question: What folders and files sit at the root of a company's documents?
  phrasing_ops: 12
  slug: procore-company-folders-and-files-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Company Inactive Users API from Procore — 2 operation(s) for company inactive users.
  name: Procore Company Inactive Users API
  phrasing_intents:
  - id: listCompanyInactiveUsers
    intent: List inactive users in a company
    question: Which users in my company have been inactive?
  - id: reactivateCompanyUser
    intent: Reactivate an inactive company user
    question: How do I bring an inactive user back into my company?
  phrasing_ops: 2
  slug: procore-company-inactive-users-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Company Inactive Vendors API from Procore — 2 operation(s) for company inactive vendors.
  name: Procore Company Inactive Vendors API
  phrasing_intents:
  - id: listCompanyInactiveVendors
    intent: List inactive vendors
    question: Which vendors have been deactivated in my company?
  - id: reactivateCompanyVendor
    intent: Reactivate a deactivated vendor
    question: How do I bring a deactivated vendor back into my company?
  phrasing_ops: 2
  slug: procore-company-inactive-vendors-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Company Insurances API from Procore — 4 operation(s) for company insurances.
  name: Procore Company Insurances API
  phrasing_intents:
  - id: listCompanyInsurances
    intent: List a company's insurance policies
    question: What insurance policies are on file for my company?
  - id: createCompanyInsurance
    intent: Add an insurance policy to a company
    question: How do I add a new insurance policy to a company?
  - id: showCompanyInsurance
    intent: Get one company insurance policy
    question: What are the details of a specific insurance policy on a company?
  - id: updateCompanyInsurance
    intent: Update a company insurance policy
    question: Can I change the details of an existing company insurance policy?
  - id: deleteCompanyInsurance
    intent: Delete a company insurance policy
    question: How do I remove an insurance policy from a company?
  - id: syncCompanyInsurances
    intent: Create or update many company insurance policies
    question: How do I bulk create or update insurance policies for a company?
  - id: syncCompanyInsurancesAlternative
    intent: Sync company insurance policies (alternative endpoint)
    question: Is there another endpoint that creates or updates company insurance policies in bulk?
  phrasing_ops: 7
  slug: procore-company-insurances-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Company Managed Equipment API from Procore — 1 operation(s) for company managed equipment.
  name: Procore Company Managed Equipment API
  phrasing_intents:
  - id: bulkRetrieveManagedEquipment
    intent: Restore several managed equipment records
    question: How do I bring back several pieces of equipment I removed from managed equipment?
  phrasing_ops: 1
  slug: procore-company-managed-equipment-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Company Managed Equipment User Permissions API from Procore — 1 operation(s) for company managed equipment user permissions.
  name: Procore Company Managed Equipment User Permissions API
  phrasing_intents:
  - id: listAllCompanyManagedEquipmentUserPermissions
    intent: List company managed equipment user permissions
    question: Who has managed equipment permissions in my company?
  phrasing_ops: 1
  slug: procore-company-managed-equipment-user-permissions-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Company Observation Templates API from Procore — 1 operation(s) for company observation templates.
  name: Procore Company Observation Templates API
  phrasing_intents:
  - id: bulkUpdateCompanyObservationTemplates
    intent: Set the same trade on several observation templates
    question: How do I assign the same trade to several company observation templates at once?
  phrasing_ops: 1
  slug: procore-company-observation-templates-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Company Observation Types API from Procore — 1 operation(s) for company observation types.
  name: Procore Company Observation Types API
  phrasing_intents:
  - id: listCompanyObservationTypes
    intent: List company observation types
    question: What observation types are defined at the company level?
  phrasing_ops: 1
  slug: procore-company-observation-types-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Company Offices API from Procore — 2 operation(s) for company offices.
  name: Procore Company Offices API
  phrasing_intents:
  - id: listCompanyOffices
    intent: List a company's offices
    question: Which offices are set up for our company?
  - id: createCompanyOffice
    intent: Create a company office
    question: How do I add a new office to our company?
  - id: showCompanyOffice
    intent: Get a company office
    question: What address and phone does a particular office have?
  - id: updateCompanyOffice
    intent: Update a company office
    question: How do I change an office's address or phone?
  - id: deleteACompanyOffice
    intent: Delete a company office
    question: How do I remove an office from our company?
  phrasing_ops: 5
  slug: procore-company-offices-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Company People API from Procore — 4 operation(s) for company people.
  name: Procore Company People API
  phrasing_intents:
  - id: createCompanyPerson
    intent: Add a new company person
    question: How do I add a new employee to my company?
  - id: updateCompanyPerson
    intent: Update a company person
    question: How do I change an employee's job title?
  - id: bulkActivation
    intent: Activate up to 1,000 people at once
    question: Can I activate many inactive employees in one request?
  - id: bulkDeactivation
    intent: Deactivate up to 1,000 people at once
    question: Can I deactivate several employees in a single call?
  phrasing_ops: 4
  slug: procore-company-people-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Company Permission Templates API from Procore — 2 operation(s) for company permission templates.
  name: Procore Company Permission Templates API
  phrasing_intents:
  - id: listPermissionTemplates
    intent: List permission templates
    question: What permission templates exist for our company?
  - id: createPermissionTemplate
    intent: Create a permission template
    question: How do I create a new permission template?
  - id: returnsSpecificTemplate
    intent: Get a permission template
    question: What actions does a specific permission template allow?
  phrasing_ops: 3
  slug: procore-company-permission-templates-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Company Project Tools API from Procore — 1 operation(s) for company project tools.
  name: Procore Company Project Tools API
  phrasing_intents:
  - id: listProjectTools
    intent: List projects with a tool installed
    question: Which projects in my company have a given tool installed?
  phrasing_ops: 1
  slug: procore-company-project-tools-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Company Schedule API from Procore — 1 operation(s) for company schedule.
  name: Procore Company Schedule API
  phrasing_intents:
  - id: returnCompanyScheduleSummary
    intent: Summarize schedule tasks and calendar items by day
    question: How many schedule tasks and calendar items are planned across my company's projects each day?
  phrasing_ops: 1
  slug: procore-company-schedule-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Company Security Settings API from Procore — 1 operation(s) for company security settings.
  name: Procore Company Security Settings API
  phrasing_intents:
  - id: showCompanySecuritySettings
    intent: Get a company's security settings
    question: What security settings are enabled for my company?
  phrasing_ops: 1
  slug: procore-company-security-settings-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Company Users API from Procore — 41 operation(s) for company users.
  name: Procore Company Users API
  phrasing_intents:
  - id: listInactiveCompanyPeople
    intent: List inactive company people
    question: Which people in my company are inactive?
  - id: listCompanyPeople
    intent: List all company people
    question: Who are all the people in my company, employees and reference users?
  - id: listCompanyUsers
    intent: List active company users (v1.0)
    question: Which active users are in my company using the v1.0 API?
  - id: createCompanyUser
    intent: Create a company user (v1.0)
    question: How do I add a new user to my company with the v1.0 API?
  - id: syncCompanyUsers
    intent: Sync company users (v1.0)
    question: Can I bulk create or update company users in one v1.0 call?
  - id: showCompanyUser
    intent: Get a company user (v1.0)
    question: What are the details of a specific company user?
  - id: updateCompanyUser
    intent: Update a company user (v1.0)
    question: How do I edit an existing company user with the v1.0 API?
  - id: listCompanyUsers2
    intent: List company users (v1.0, by company ID)
    question: Can I list company users using the v1.0 endpoint that takes company ID as a query parameter?
  phrasing_ops: 50
  slug: procore-company-users-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Company Vendor Comments API from Procore — 1 operation(s) for company vendor comments.
  name: Procore Company Vendor Comments API
  phrasing_intents:
  - id: listCompanyVendorComments
    intent: List comments on a company vendor
    question: What comments have been left on a vendor in my company?
  phrasing_ops: 1
  slug: procore-company-vendor-comments-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Company Vendor Insurances API from Procore — 3 operation(s) for company vendor insurances.
  name: Procore Company Vendor Insurances API
  phrasing_intents:
  - id: listCompanyVendorInsurances
    intent: List a vendor's insurance records
    question: What insurance policies does a vendor carry on our company's account?
  - id: createCompanyVendorInsurance
    intent: Add an insurance record for a vendor
    question: How do I record a new insurance policy a vendor provided?
  - id: showCompanyVendorInsurance
    intent: Get one vendor insurance record
    question: What details are on a specific vendor insurance record?
  - id: updateCompanyVendorInsurance
    intent: Update a vendor insurance record
    question: Can I correct the expiry date on a vendor's insurance policy?
  - id: deleteCompanyVendorInsurance
    intent: Delete a vendor insurance record
    question: How do I remove an outdated insurance record from a vendor?
  - id: syncCompanyVendorInsurances
    intent: Create or update many vendor insurance records
    question: Can I bulk create or update several vendor insurance policies at once?
  phrasing_ops: 6
  slug: procore-company-vendor-insurances-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Company Vendors API from Procore — 4 operation(s) for company vendors.
  name: Procore Company Vendors API
  phrasing_intents:
  - id: listCompanyVendors
    intent: List vendors in a company (v1.0)
    question: Which vendors are set up in my Procore company?
  - id: createCompanyVendor
    intent: Create a company vendor (v1.0)
    question: How do I add a new vendor to my company?
  - id: syncCompanyVendors
    intent: Create or update vendors in bulk (v1.0)
    question: Can I bulk create or update vendors in one call?
  - id: showCompanyVendor
    intent: Get a vendor's details (v1.0)
    question: What are the details of one vendor in my company?
  - id: updateCompanyVendor
    intent: Update a company vendor
    question: Can I change a vendor's contact details and address?
  - id: listCompanyVendors2
    intent: List vendors with the minimal view (v1.1)
    question: Is there a lightweight vendors list for dropdowns?
  phrasing_ops: 6
  slug: procore-company-vendors-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Company Vendors Business Registers API from Procore — 1 operation(s) for company vendors business registers.
  name: Procore Company Vendors Business Registers API
  phrasing_intents:
  - id: createCompanyVendorBusinessRegister
    intent: Create a vendor's business register
    question: How do I add a business registration to a vendor?
  - id: updateCompanyVendorBusinessRegister
    intent: Update a vendor's business register
    question: How do I change an existing business register on a vendor?
  phrasing_ops: 2
  slug: procore-company-vendors-business-registers-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The CompanyProjects API from Procore — 1 operation(s) for companyprojects.
  name: Procore Company Projects API
  phrasing_intents:
  - id: CompanyProjects_GetProjects
    intent: List estimating projects
    question: What estimating projects exist in my company?
  phrasing_ops: 1
  slug: procore-companyprojects-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Compliance API from Procore — 5 operation(s) for compliance.
  name: Procore Compliance API
  phrasing_intents:
  - id: listContractComplianceDocuments
    intent: List a contract's compliance documents
    question: What compliance documents are attached to a contract?
  - id: createContractComplianceDocument
    intent: Add a compliance document to a contract
    question: How do I attach a license or certificate to a contract?
  - id: getContractComplianceDocument
    intent: Get a contract compliance document
    question: What type and status is a compliance document on a contract?
  - id: updateContractComplianceDocument
    intent: Update a contract compliance document
    question: Can I change the notes or reviewer notes on a contract compliance document?
  - id: deleteContractComplianceDocument
    intent: Delete a contract compliance document
    question: How do I remove a compliance document from a contract?
  - id: listRequisitionComplianceDocuments
    intent: List compliance documents for a requisition
    question: What compliance documents are required for a requisition?
  - id: createComplianceDocument
    intent: Add a compliance document to a requisition
    question: How do I attach a compliance document to a requisition?
  - id: getRequisitionComplianceDocument
    intent: Get a requisition compliance document
    question: What type and status is a compliance document on a requisition?
  phrasing_ops: 11
  slug: procore-compliance-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Configurable Field Sets API from Procore — 15 operation(s) for configurable field sets.
  name: Procore Configurable Field Sets API
  phrasing_intents:
  - id: listConfigurableFieldSets
    intent: List configurable field sets for a company
    question: Which configurable field sets exist company-wide?
  - id: createConfigurableFieldSets
    intent: Create a configurable field set
    question: How do I create a new configurable field set for my company?
  - id: showConfigurableFieldSet
    intent: Get a configurable field set
    question: What fields does a particular configurable field set contain?
  - id: updateConfigurableFieldSet
    intent: Update a configurable field set
    question: Can I rename or change an existing configurable field set?
  - id: deleteConfigurableFieldSet
    intent: Delete a configurable field set
    question: How do I delete a configurable field set?
  - id: findConfigurableFieldSetByIndex
    intent: Find a field set by type and project
    question: How do I find the configurable field set for a specific inspection type?
  - id: listConfigurableFieldSetProjectOptions
    intent: List projects a field set can be assigned to
    question: Which projects can a configurable field set be assigned to?
  - id: validateCustomFieldsValuesWithConfigurableFieldSet
    intent: Validate custom field values against a field set
    question: How do I check that custom field values pass validation for a field set?
  phrasing_ops: 22
  slug: procore-configurable-field-sets-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Construction Volume API from Procore — 1 operation(s) for construction volume.
  name: Procore Construction Volume API
  phrasing_intents:
  - id: sendUrgentError
    intent: Report an urgent construction volume error
    question: How do I report a construction volume error for investigation?
  phrasing_ops: 1
  slug: procore-construction-volume-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Construction Volume Migration API from Procore — 1 operation(s) for construction volume migration.
  name: Procore Construction Volume Migration API
  phrasing_intents:
  - id: sendUrgentError
    intent: Report an urgent construction volume error
    question: How do I report a construction volume error that needs urgent investigation?
  phrasing_ops: 1
  slug: procore-construction-volume-migration-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Contact Options API from Procore — 1 operation(s) for contact options.
  name: Procore Contact Options API
  phrasing_intents:
  - id: listManpowerLogsContactOptions
    intent: List contacts assignable to manpower logs
    question: Which contacts can I assign to a new manpower log on a project?
  phrasing_ops: 1
  slug: procore-contact-options-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The context-controller API from Procore — 4 operation(s) for context-controller.
  name: Procore Context Controller API
  phrasing_intents:
  - id: getContext_2
    intent: Get a document context
    question: What layers and groups belong to a given context?
  - id: updateContext_2
    intent: Update a document context
    question: Can I rename a context or change its settings?
  - id: deleteContext_2
    intent: Delete a document context
    question: How do I delete a context and its layers and markups?
  - id: getLayerStructure_2
    intent: Get a context's layer structure
    question: What layers and groups are in a context of a given type?
  - id: createContext_2
    intent: Create a document context
    question: How do I create a new context to organize layers?
  - id: deleteContextByQuery_1
    intent: Delete a context by query
    question: Can I delete a context by its type and type ID?
  - id: getOrCreateContextHierarchy_2
    intent: Get or create a context hierarchy
    question: Can I get a context hierarchy or create one if it doesn't exist?
  phrasing_ops: 7
  slug: procore-context-controller-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The context-v-2-controller API from Procore — 4 operation(s) for context-v-2-controller.
  name: Procore Context V 2 Controller API
  phrasing_intents:
  - id: getContext
    intent: Get a document context
    question: How do I look up a single context by its ID?
  - id: updateContext
    intent: Update a document context
    question: Can I rename an existing context?
  - id: deleteContext
    intent: Delete a document context and its layers
    question: How do I delete a context along with all its layers and markups?
  - id: getLayerStructure
    intent: Get the layer hierarchy for a context type
    question: What layers and groups exist for a given context type?
  - id: createContext
    intent: Create a document context
    question: How do I create a new context to organize layers?
  - id: deleteContextByQuery
    intent: Delete a context by its type filters
    question: How do I remove a context by giving its context type and sub-type instead of its ID?
  - id: getOrCreateContextHierarchy
    intent: Get or create a context with default layers
    question: Can I get a context hierarchy or create one with default layers?
  phrasing_ops: 7
  slug: procore-context-v-2-controller-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Contract Payments API from Procore — 2 operation(s) for contract payments.
  name: Procore Contract Payments API
  phrasing_intents:
  - id: listContractPayments
    intent: List payments made on a contract
    question: What payments have been made against a contract on a project?
  - id: createContractPayment
    intent: Record a payment on a contract
    question: How do I record a payment made against a contract?
  - id: showContractPayment
    intent: Get a contract payment
    question: What details are on a specific payment made against a contract?
  - id: updateContractPayment
    intent: Update a contract payment
    question: Can I correct a payment I recorded on a contract?
  - id: deleteContractPayment
    intent: Delete a contract payment
    question: How do I remove a payment recorded on a contract?
  phrasing_ops: 5
  slug: procore-contract-payments-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Contracts API from Procore — 2 operation(s) for contracts.
  name: Procore Contracts API
  phrasing_intents:
  - id: retrieveAListOfMarkups
    intent: List markups on a contract or PO
    question: What markups are on a contract or potential change order?
  - id: addANewMarkup
    intent: Add a markup to a contract or PO
    question: How do I add a markup to a contract?
  - id: retrieveDetailsForTheMarkup
    intent: Get one markup on a contract or PO
    question: How do I see the details of one markup?
  - id: modifyAnExistingMarkup
    intent: Update an existing markup
    question: How do I change an existing markup on a contract?
  - id: removeAnExistingMarkup
    intent: Remove a markup from a contract or PO
    question: How do I remove a markup from a contract?
  phrasing_ops: 5
  slug: procore-contracts-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Contributing Behaviors API from Procore — 3 operation(s) for contributing behaviors.
  name: Procore Contributing Behaviors API
  phrasing_intents:
  - id: listContributingBehaviors
    intent: List contributing behaviors
    question: What contributing behaviors exist for a company?
  - id: createContributingBehavior
    intent: Create a contributing behavior
    question: How do I add a new contributing behavior to a company?
  - id: showContributingBehavior
    intent: Get a contributing behavior
    question: What are the details of one contributing behavior?
  - id: updateContributingBehavior
    intent: Update a contributing behavior
    question: How do I edit an existing contributing behavior?
  - id: deleteContributingBehavior
    intent: Delete a contributing behavior
    question: How do I delete a contributing behavior?
  - id: bulkUpdateContributingBehaviors
    intent: Activate or deactivate several contributing behaviors
    question: Can I turn many contributing behaviors on or off in one request?
  phrasing_ops: 6
  slug: procore-contributing-behaviors-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Contributing Conditions API from Procore — 3 operation(s) for contributing conditions.
  name: Procore Contributing Conditions API
  phrasing_intents:
  - id: listContributingConditions
    intent: List contributing conditions
    question: What contributing conditions exist for a company?
  - id: createContributingCondition
    intent: Create a contributing condition
    question: How do I add a new contributing condition?
  - id: showContributingCondition
    intent: Get one contributing condition
    question: What are the details of a single contributing condition?
  - id: updateContributingCondition
    intent: Update a contributing condition
    question: How do I rename a contributing condition?
  - id: deleteContributingCondition
    intent: Delete a contributing condition
    question: Can I delete a contributing condition?
  - id: bulkUpdateContributingConditions
    intent: Activate or deactivate several contributing conditions
    question: Can I turn many contributing conditions on or off at once?
  phrasing_ops: 6
  slug: procore-contributing-conditions-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Coordination Issue Assignment API from Procore — 1 operation(s) for coordination issue assignment.
  name: Procore Coordination Issue Assignment API
  phrasing_intents:
  - id: createCoordinationIssueAssignment
    intent: Assign a coordination issue to a user
    question: How do I assign a coordination issue to a specific user?
  phrasing_ops: 1
  slug: procore-coordination-issue-assignment-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Coordination Issue Attachment API from Procore — 1 operation(s) for coordination issue attachment.
  name: Procore Coordination Issue Attachment API
  phrasing_intents:
  - id: deleteCoordinationIssueAttachment
    intent: Delete a coordination issue attachment
    question: How do I remove an attachment from a coordination issue?
  phrasing_ops: 1
  slug: procore-coordination-issue-attachment-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Coordination Issue Templates API from Procore — 2 operation(s) for coordination issue templates.
  name: Procore Coordination Issue Templates API
  phrasing_intents:
  - id: listCoordinationIssueTemplatePicker
    intent: List coordination issue templates for the picker
    question: Which coordination issue templates are available to create issues from on a project?
  - id: showCoordinationIssueTemplatePickerDetail
    intent: Preview a coordination issue template
    question: What default values does a coordination issue template use?
  phrasing_ops: 2
  slug: procore-coordination-issue-templates-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Coordination Issues API from Procore — 41 operation(s) for coordination issues.
  name: Procore Coordination Issues API
  phrasing_intents:
  - id: listCoordinationIssueActivities
    intent: List activities on coordination issues
    question: What has been logged on the coordination issues in a project?
  - id: listCoordinationIssueActivityFeedItems
    intent: List the activity feed of coordination issues
    question: Where do I see the discussion thread on coordination issues?
  - id: listCoordinationIssueChangeHistory
    intent: List a coordination issue's change history
    question: Who changed a coordination issue and when?
  - id: listGroupedCoordinationIssueStatusCount
    intent: Count coordination issues by status
    question: How many coordination issues are open versus closed?
  - id: listCoordinationIssueDocumentSnapshots
    intent: List document snapshots on a coordination issue
    question: Which document versions are attached to a coordination issue?
  - id: createCoordinationIssueDocumentSnapshot
    intent: Add a document snapshot to a coordination issue
    question: How do I attach a document revision to a coordination issue?
  - id: destroyCoordinationIssueDocumentSnapshot
    intent: Delete a document snapshot from a coordination issue
    question: How do I remove a file snapshot from a coordination issue?
  - id: updateCoordinationIssueDocumentSnapshot
    intent: Replace a document snapshot on a coordination issue
    question: Can I swap the file behind an existing coordination issue snapshot?
  phrasing_ops: 56
  slug: procore-coordination-issues-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Correspondence Type Items API from Procore — 1 operation(s) for correspondence type items.
  name: Procore Correspondence Type Items API
  phrasing_intents:
  - id: listCorrespondenceTypeItems
    intent: List correspondence type items in a project
    question: How do I list correspondence type items in a Procore project?
  - id: batchUpdateCorrespondenceTypeItems
    intent: Update several correspondence type items at once
    question: How do I update many correspondence type items in one request?
  phrasing_ops: 2
  slug: procore-correspondence-type-items-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Correspondence Types Defaults API from Procore — 1 operation(s) for correspondence types defaults.
  name: Procore Correspondence Types Defaults API
  phrasing_intents:
  - id: listCorrespondenceTypeDefaults
    intent: List correspondence type defaults
    question: Which correspondence types are set as defaults on my project?
  phrasing_ops: 1
  slug: procore-correspondence-types-defaults-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Correspondence Types Permissions API from Procore — 1 operation(s) for correspondence types permissions.
  name: Procore Correspondence Types Permissions API
  phrasing_intents:
  - id: listCorrespondenceTypePermissions
    intent: List correspondence type permissions
    question: Which correspondence types can I manage in a project?
  phrasing_ops: 1
  slug: procore-correspondence-types-permissions-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Correspondence Types Users API from Procore — 1 operation(s) for correspondence types users.
  name: Procore Correspondence Types Users API
  phrasing_intents:
  - id: listCorrespondenceTypeUsers
    intent: List correspondence type users for a project
    question: Which users are available for correspondence types on a project?
  phrasing_ops: 1
  slug: procore-correspondence-types-users-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Correspondences API from Procore — 4 operation(s) for correspondences.
  name: Procore Correspondences API
  phrasing_intents:
  - id: listCorrespondences
    intent: List correspondence for a bid package in a company
    question: What correspondence has been exchanged on a bid package in my company?
  - id: showCorrespondence
    intent: Get one correspondence on a company bid package
    question: What are the details of a specific correspondence on a company bid package?
  - id: listCorrespondences2
    intent: List correspondence for a bid package in a project
    question: What correspondence has been exchanged on a bid package in a project?
  - id: showCorrespondence2
    intent: Get a bid package correspondence
    question: How do I read a correspondence on a bid package?
  phrasing_ops: 4
  slug: procore-correspondences-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Cost Codes API from Procore — 10 operation(s) for cost codes.
  name: Procore Cost Codes API
  phrasing_intents:
  - id: listCostCodes
    intent: List cost codes in a project
    question: What cost codes exist in my project?
  - id: createCostCode
    intent: Create a cost code in a project
    question: How do I add a new cost code to a project?
  - id: copyFromStandardCostCodeList
    intent: Copy all cost codes from a standard list
    question: Can I import every cost code from a standard cost code list into a project?
  - id: showCostCode
    intent: Get a cost code in a project
    question: What details are stored for one cost code in a project?
  - id: updateCostCode
    intent: Update a cost code in a project
    question: How do I edit an existing cost code in a project?
  - id: syncCostCodes
    intent: Create or update many cost codes at once
    question: Can I bulk create or update cost codes in a project?
  - id: copySubsetFromStandardCostCodeList
    intent: Copy selected standard cost codes into a project
    question: How do I bring only chosen cost codes from a standard list into a project?
  - id: listStandardCostCodeLists
    intent: List standard cost code lists
    question: What standard cost code lists exist at the company level?
  phrasing_ops: 15
  slug: procore-cost-codes-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The CostItems API from Procore — 4 operation(s) for costitems.
  name: Procore Cost Items API
  phrasing_intents:
  - id: CostItems_GetCostItems
    intent: List cost items in a catalog
    question: What cost items are in a given estimating catalog?
  - id: CostItems_GetCostItem
    intent: Get one cost item
    question: How do I look up a single cost item by its ID?
  - id: CostItems_UpdateCostItem
    intent: Update a cost item
    question: How do I change the unit cost of an existing cost item?
  - id: CostItems_DeleteCostItem
    intent: Delete a cost item
    question: How do I remove one cost item from a catalog?
  - id: CostItems_CreateCostItem
    intent: Create a cost item
    question: How do I add a new material cost item to a catalog?
  - id: CostItems_DeleteCostItems
    intent: Bulk delete cost items from estimating catalogs
    question: Can I remove several estimating catalog items in one request instead of one at a time?
  phrasing_ops: 6
  slug: procore-costitems-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Count API from Procore — 1 operation(s) for count.
  name: Procore Count API
  phrasing_intents:
  - id: listCountsOfDailyLogs2
    intent: Count daily logs by type
    question: How many daily logs are there on a project?
  phrasing_ops: 1
  slug: procore-count-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Counts API from Procore — 1 operation(s) for counts.
  name: Procore Counts API
  phrasing_intents:
  - id: listCountsOfDailyLogs
    intent: Count daily logs by type
    question: How many daily logs exist for each type on a project?
  phrasing_ops: 1
  slug: procore-counts-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Crew API from Procore — 2 operation(s) for crew.
  name: Procore Crew API
  phrasing_intents:
  - id: createANewCrew
    intent: Create a crew on a project
    question: How do I add a new crew to a project?
  - id: updateACrew
    intent: Update a crew on a project
    question: How do I change a crew's details on a project?
  - id: deleteACrew
    intent: Delete a crew from a project
    question: How do I remove a crew from a project?
  phrasing_ops: 3
  slug: procore-crew-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Crews API from Procore — 3 operation(s) for crews.
  name: Procore Crews API
  phrasing_intents:
  - id: listAllProjectCrews
    intent: List crews on a project
    question: What crews are set up on a project?
  - id: listAllProjectCrewIds
    intent: List crew IDs on a project
    question: Which crew IDs exist on a project?
  - id: showACrew
    intent: Get a crew's details
    question: What details are stored for a crew?
  phrasing_ops: 3
  slug: procore-crews-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Currency Configuration API from Procore — 5 operation(s) for currency configuration.
  name: Procore Currency Configuration API
  phrasing_intents:
  - id: getCompanyCurrencyConfiguration
    intent: Get a company's currency settings
    question: What base currency and exchange rates are set for my company?
  - id: updateCompanyCurrencyConfiguration
    intent: Update a company's currency settings
    question: How do I change how currency amounts are displayed company-wide?
  - id: createCompanyCurrencyConfiguration
    intent: Create a company's currency configuration
    question: How do I set the base currency for a company?
  - id: getCompanyExchangeRates
    intent: List a company's exchange rates
    question: Which exchange rates are active for my company?
  - id: createCompanyExchangeRates
    intent: Add exchange rates for a company
    question: How do I add a new exchange rate for a company?
  - id: updateCompanyExchangeRates
    intent: Update a company's exchange rates
    question: How do I change an existing company exchange rate?
  - id: getProjectCurrencyConfiguration
    intent: Get a project's currency settings
    question: What base currency is set for a specific project?
  - id: createProjectCurrencyConfiguration
    intent: Create a project's currency configuration
    question: How do I set a project to use a different currency from its company?
  phrasing_ops: 12
  slug: procore-currency-configuration-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Custom Field Definitions API from Procore — 6 operation(s) for custom field definitions.
  name: Procore Custom Field Definitions API
  phrasing_intents:
  - id: listCustomFieldDefinitions
    intent: List custom field definitions (deprecated v1.0)
    question: Is the old v1.0 custom field definitions list endpoint still supported?
  - id: showCustomFieldDefinition
    intent: Get a v1.0 custom field definition
    question: What type and options does a v1.0 custom field definition have?
  - id: listCustomFieldDefinitionSConfigurableFieldSets
    intent: List field sets using a v1.0 custom field
    question: Which configurable field sets use a given v1.0 custom field definition?
  - id: listCustomFieldDefinitions2
    intent: List custom field definitions (v1.1)
    question: What custom field definitions exist for a company in v1.1?
  - id: listCustomFieldDefinitions3
    intent: List custom field definitions (v2.0)
    question: Which custom field definitions does v2.0 return for a company?
  - id: createCustomFieldDefinitions
    intent: Create a custom field definition (v2.0)
    question: How do I add a new custom field definition to a company?
  - id: showCustomFieldDefinition2
    intent: Get a v2.0 custom field definition
    question: What type and options does a v2.0 custom field definition have?
  - id: updateCustomFieldDefinition
    intent: Update a custom field definition (v2.0)
    question: How do I change an existing custom field definition?
  phrasing_ops: 9
  slug: procore-custom-field-definitions-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Custom Field Lov Entries API from Procore — 4 operation(s) for custom field lov entries.
  name: Procore Custom Field Lov Entries API
  phrasing_intents:
  - id: bulkCreateCustomFieldLovEntries
    intent: Bulk add list-of-values entries to a custom field
    question: How do I add many options to a custom field list in one request?
  - id: listCustomFieldLovEntries
    intent: List a company's list-of-values entries for a custom field
    question: What options are defined for a custom field in my company?
  - id: listCustomFieldLovEntries2
    intent: List custom field LOV entries
    question: What look-up values are defined for a custom field on my company's projects?
  - id: showCustomFieldLovEntry
    intent: Get one list-of-values entry for a custom field
    question: What are the details of a single option in a custom field list?
  phrasing_ops: 4
  slug: procore-custom-field-lov-entries-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Custom Field Metadata API from Procore — 4 operation(s) for custom field metadata.
  name: Procore Custom Field Metadata API
  phrasing_intents:
  - id: listCustomFieldMetadata
    intent: List custom field metadata (v1.0)
    question: Which custom field metadata is defined for my company on the v1.0 API?
  - id: showCustomFieldMetadatum
    intent: Get a v1.0 custom field metadata record
    question: How do I read one custom field metadata record from the v1.0 API?
  - id: listCustomFieldMetadata2
    intent: List custom field metadata for a company
    question: What custom field metadata is defined for my company?
  - id: createCustomFieldMetadata
    intent: Create custom field metadata (v2.0)
    question: How do I create a new custom field metadata record on the v2.0 API?
  - id: showCustomFieldMetadatum2
    intent: Get one custom field metadata record
    question: What details does one custom field metadata entry hold?
  - id: updateCustomFieldMetadatum
    intent: Update custom field metadata (v2.0)
    question: How do I change an existing custom field metadata record on the v2.0 API?
  phrasing_ops: 6
  slug: procore-custom-field-metadata-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Custom Field Sections API from Procore — 1 operation(s) for custom field sections.
  name: Procore Custom Field Sections API
  phrasing_intents:
  - id: listCustomFieldSections
    intent: List custom field sections
    question: What custom field sections exist in my company?
  phrasing_ops: 1
  slug: procore-custom-field-sections-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Custom Fields API from Procore — 1 operation(s) for custom fields.
  name: Procore Custom Fields API
  phrasing_intents:
  - id: getCustomFieldDataTypes
    intent: List custom field data types
    question: What custom field data types can I use in my company?
  phrasing_ops: 1
  slug: procore-custom-fields-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Custom Fields Sections API from Procore — 1 operation(s) for custom fields sections.
  name: Procore Custom Fields Sections API
  phrasing_intents:
  - id: showCustomFieldsSection
    intent: Get a custom fields section
    question: What custom fields are in a section?
  phrasing_ops: 1
  slug: procore-custom-fields-sections-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Custom Fields User Options API from Procore — 2 operation(s) for custom fields user options.
  name: Procore Custom Fields User Options API
  phrasing_intents:
  - id: listCustomFieldsUserOptions
    intent: List who has access to a custom field
    question: Which users have access to a custom field on a project?
  - id: listCustomFieldsUserOptions2
    intent: List who has access to a custom field in a company project
    question: Can I see who has access to a custom field in a company project?
  phrasing_ops: 2
  slug: procore-custom-fields-user-options-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Custom Tools Users API from Procore — 1 operation(s) for custom tools users.
  name: Procore Custom Tools Users API
  phrasing_intents:
  - id: listCustomToolUsers
    intent: List users' custom tool availability
    question: Which users have custom tool access on a project?
  phrasing_ops: 1
  slug: procore-custom-tools-users-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Daily Construction Report Logs API from Procore — 3 operation(s) for daily construction report logs.
  name: Procore Daily Construction Report Logs API
  phrasing_intents:
  - id: listDailyConstructionReportLogs
    intent: List daily construction report logs
    question: What daily logs were approved today on a project?
  - id: createDailyConstructionReportLog
    intent: Create a daily construction report log
    question: How do I add a daily construction report log to a project?
  - id: showDailyConstructionReportLogs
    intent: Get a daily construction report log
    question: How do I view one daily construction report log?
  - id: updateDailyConstructionReportLog
    intent: Update a daily construction report log
    question: How do I edit an existing daily construction report log?
  - id: deleteDailyConstructionReportLog
    intent: Delete a daily construction report log
    question: How do I delete a daily construction report log?
  - id: listDailyConstructionReportLogsVendorOptions
    intent: List vendors for daily logs
    question: Which vendors can I assign to a new daily construction report log?
  phrasing_ops: 6
  slug: procore-daily-construction-report-logs-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Daily Log Header API from Procore — 2 operation(s) for daily log header.
  name: Procore Daily Log Header API
  phrasing_intents:
  - id: getTheDailyLogHeaderViaDateOrId
    intent: Get one daily log header by date or id
    question: How do I get the daily log header for a specific date?
  - id: updateTheStateOfADailyLogHeader
    intent: Mark a daily log header complete or distribute it
    question: How do I mark a daily log header as completed?
  - id: getDailyLogHeadersForTheProject
    intent: List daily log headers for a project
    question: Which daily log headers exist for a project?
  phrasing_ops: 3
  slug: procore-daily-log-header-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Daily Logs API from Procore — 4 operation(s) for daily logs.
  name: Procore Daily Logs API
  phrasing_intents:
  - id: bulkUpdatesForDailyLogs
    intent: Bulk update daily logs
    question: Can I change the status of many daily logs in one request?
  - id: clonesDailyLogsFromOneDateToAnotherDate
    intent: Copy daily logs from one date to another
    question: How do I copy daily logs from a past date to a future date?
  - id: listCountsOfDailyLogs
    intent: Count daily logs by type
    question: How many daily logs of each type are in a project?
  - id: listCountsOfDailyLogs2
    intent: Count daily logs (legacy v1.0)
    question: Is there an older v1.0 endpoint that counts daily logs?
  phrasing_ops: 4
  slug: procore-daily-logs-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The default-field-controller API from Procore — 18 operation(s) for default-field-controller.
  name: Procore Default Field Controller API
  phrasing_intents:
  - id: getDefaultFieldValuesByCodeForCompany
    intent: Get default values for an asset field code
    question: How do I get the default values Procore uses for a field code?
  - id: updateCompanyNamingStandard
    intent: Update a company naming standard rule
    question: How do I deactivate a company naming rule without deleting it?
  - id: deleteCompanyNamingStandard
    intent: Delete a company naming standard rule
    question: How do I permanently remove a company-wide naming standard rule?
  - id: getCompanyNamingStandard
    intent: List a company's naming standard rules
    question: What naming standard rules apply company-wide?
  - id: createCompanyNamingStandard
    intent: Create a company naming standard rule
    question: Can I create a naming rule that applies to a single asset type?
  - id: resetCompanyNamingCounters
    intent: Reset naming sequence counters for a company
    question: How do I reseed asset naming sequence counters after a bulk import?
  - id: getAssetNamingFields
    intent: List fields for the naming standard builder
    question: Which fields can I use in a naming standard expression?
  - id: listLovCodes
    intent: List LOV codes for a field
    question: What dropdown values are available for a field in the naming standard?
  phrasing_ops: 24
  slug: procore-default-field-controller-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Defects API from Procore — 17 operation(s) for defects.
  name: Procore Defects API
  phrasing_intents:
  - id: Defects_BulkTransitionDefects
    intent: Move many defects to a new status
    question: How do I move several defects to a new status at once?
  - id: Defects_PatchLine
    intent: Update resolution and notes on defect line items
    question: How do I set the resolution status and notes on the line items of a defect?
  - id: Defects_PatchLineInBulk
    intent: Resolve many defect lines at once
    question: Can I resolve several defect lines across different defects in one request?
  - id: Defects_UnresolveLines
    intent: Un-resolve resolved defect lines
    question: How do I undo the resolution of a defect line?
  - id: Defects_AddAttachmentsToResource
    intent: Attach files to a defect
    question: How do I attach a photo or document to a defect?
  - id: Defects_DeleteAttachmentsFromResource
    intent: Remove attachments from a defect
    question: How do I remove a file from a defect?
  - id: Defects_UpdateAttachmentOfResource
    intent: Rename or relabel a defect attachment
    question: Can I change the description of an attachment on a defect?
  - id: Defects_GetAllAttachmentsForResource
    intent: List attachments on a defect
    question: What files are attached to a defect?
  phrasing_ops: 21
  slug: procore-defects-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Delay Log Types API from Procore — 2 operation(s) for delay log types.
  name: Procore Delay Log Types API
  phrasing_intents:
  - id: listDelayLogTypes
    intent: List delay log types on a project
    question: What delay log types exist on a project and are they visible?
  - id: createNewDelayLogType
    intent: Create a delay log type
    question: How do I add a new delay log type to a project?
  - id: updateADelayLogType
    intent: Hide or show a delay log type
    question: Can I hide a delay log type so users don't see it?
  phrasing_ops: 3
  slug: procore-delay-log-types-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Delay Logs API from Procore — 2 operation(s) for delay logs.
  name: Procore Delay Logs API
  phrasing_intents:
  - id: listDelayLogs
    intent: List a project's delay logs
    question: How do I see delay logs recorded on a specific day?
  - id: createDelayLog
    intent: Record a delay log
    question: How do I record a delay on a daily log?
  - id: showDelayLogs
    intent: Get one delay log
    question: What details are recorded on a single delay log?
  - id: updateDelayLog
    intent: Update a delay log
    question: How do I correct a delay log after it's recorded?
  - id: deleteDelayLog
    intent: Delete a delay log
    question: How do I remove a delay log?
  phrasing_ops: 5
  slug: procore-delay-logs-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Delivery Logs API from Procore — 2 operation(s) for delivery logs.
  name: Procore Delivery Logs API
  phrasing_intents:
  - id: listDeliveryLogs
    intent: List daily delivery logs
    question: What deliveries were logged on a specific day?
  - id: createDeliveryLog
    intent: Create a delivery log
    question: How do I record deliveries made on a project?
  - id: showDeliveryLog
    intent: Get a delivery log
    question: What does one delivery log contain?
  - id: updateDeliveryLog
    intent: Update a delivery log
    question: Can I edit an existing delivery log?
  - id: deleteDeliveryLog
    intent: Delete a delivery log
    question: Can I remove a delivery log?
  phrasing_ops: 5
  slug: procore-delivery-logs-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Delivery Methods API from Procore — 1 operation(s) for delivery methods.
  name: Procore Delivery Methods API
  phrasing_intents:
  - id: listDeliveryMethods
    intent: List delivery methods for a company
    question: What delivery methods can I send emails through for a company?
  phrasing_ops: 1
  slug: procore-delivery-methods-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Departments API from Procore — 2 operation(s) for departments.
  name: Procore Departments API
  phrasing_intents:
  - id: listDepartments
    intent: List departments
    question: What departments exist in my company?
  - id: createDepartment
    intent: Create a department
    question: How do I add a new department to a company?
  - id: showDepartment
    intent: Get a department
    question: What are the details of one department?
  - id: updateDepartment
    intent: Update a department
    question: Can I rename or edit an existing department?
  - id: deleteDepartment
    intent: Delete a department
    question: How do I remove a department?
  phrasing_ops: 5
  slug: procore-departments-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Direct Costs API from Procore — 9 operation(s) for direct costs.
  name: Procore Direct Costs API
  phrasing_intents:
  - id: listAllDirectCostLineItems
    intent: List every direct cost line item in a project
    question: How do I see every line item across all direct costs in a project?
  - id: listDirectCostLineItems
    intent: List line items under one direct cost
    question: What line items belong to a single direct cost item?
  - id: createDirectCostLineItem
    intent: Add a line item to a direct cost
    question: How do I add a new line item to an existing direct cost?
  - id: syncDirectCostLineItems
    intent: Create or update many direct cost line items at once
    question: Can I bulk create or update direct cost line items in one request?
  - id: showDirectCostLineItem
    intent: Get one direct cost line item
    question: How do I look up a single direct cost line item?
  - id: updateDirectCostLineItem
    intent: Update a direct cost line item
    question: How do I change the details of an existing direct cost line item?
  - id: deleteADirectCostLineItem
    intent: Delete a direct cost line item
    question: How do I remove a single line item from a direct cost?
  - id: listDirectCostItems
    intent: List direct cost items (v1.0)
    question: How do I list direct cost items using the v1.0 API?
  phrasing_ops: 18
  slug: procore-direct-costs-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Direct Entries API from Procore — 1 operation(s) for direct entries.
  name: Procore Direct Entries API
  phrasing_intents:
  - id: addOrUpdateADirectEntryValueForABudgetColumnAndWbsCode
    intent: Set a direct entry value on a budget row
    question: Can I set a direct entry amount for a specific WBS code on a budget column?
  phrasing_ops: 1
  slug: procore-direct-entries-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Document API from Procore — 8 operation(s) for document.
  name: Procore Document API
  phrasing_intents:
  - id: companyFolderAndFileIndex
    intent: List a company's folders and files
    question: What folders and files exist in my company's Documents tool?
  - id: projectFolderAndFileIndex
    intent: List a project's folders and files (v1)
    question: What folders and files are in a project using the v1 endpoint?
  - id: showCompanyFolder2
    intent: List a company folder's immediate children
    question: What files and folders sit directly inside a company folder?
  - id: listCompanyRootFolderChildren
    intent: List a company's root folder children
    question: What sits in the root of my company's Documents tool?
  - id: showProjectFolderCompanyScoped
    intent: Show the contents of a project folder
    question: What is inside a specific folder on a project's Documents tab?
  - id: listProjectRootFolderChildrenCompanyScoped
    intent: List a project's root folder children
    question: What folders and files sit at the top level of a project's Documents tool?
  - id: projectFolderAndFileIndex2
    intent: List a project's folders and files (v2)
    question: What folders and files are in a project using the v2 endpoint?
  - id: projectFolderAndFileIndexCompanyScoped
    intent: List a project's folders and files (company-scoped)
    question: What folders and files are in a project when scoped under a company?
  phrasing_ops: 8
  slug: procore-document-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Document Collections API from Procore — 1 operation(s) for document collections.
  name: Procore Document Collections API
  phrasing_intents:
  - id: DocumentCollectionsV2Controller_getDocumentCollectionsListV2_0
    intent: List a project's document collections
    question: What document collections exist in a Procore project?
  phrasing_ops: 1
  slug: procore-document-collections-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The document-controller API from Procore — 3 operation(s) for document-controller.
  name: Procore Document Controller API
  phrasing_intents:
  - id: getOrCreateDocumentInfo_1
    intent: Get or create lightweight document info for the viewer
    question: How do I get a lightweight document record for the viewer without markups?
  - id: resolveViewerUrl_1
    intent: Resolve a viewer document's viewer URL
    question: Where is the viewer URL for a document in the Procore viewer?
  - id: discoverOrCreateAnnotatedDocument_2
    intent: Find or create an annotated document
    question: How do I get an annotated document where markups can be added?
  phrasing_ops: 3
  slug: procore-document-controller-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The document-controller-v-1-dot-1 API from Procore — 1 operation(s) for document-controller-v-1-dot-1.
  name: Procore Document Controller V 1 Dot 1 API
  phrasing_intents:
  - id: discoverOrCreateAnnotatedDocument_1
    intent: Find or create an annotated document
    question: How do I create a viewer document for markups on a drawing?
  phrasing_ops: 1
  slug: procore-document-controller-v-1-dot-1-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Document Markup API from Procore — 1 operation(s) for document markup.
  name: Procore Document Markup API
  phrasing_intents:
  - id: showOrCreateDocumentMarkupDownloadablePdf
    intent: Start a PDF with document markup
    question: How do I get a downloadable PDF of a marked-up document?
  phrasing_ops: 1
  slug: procore-document-markup-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Document Revisions V2 API from Procore — 11 operation(s) for document revisions v2.
  name: Procore Document Revisions V2 API
  phrasing_intents:
  - id: DocumentRevisionsV2Controller_getDocumentRevisionListV2_0
    intent: List document revisions in a project (v2.0)
    question: How do I list all document revisions in a Procore project?
  - id: DocumentRevisionsV2Controller_createDocumentRevisionFromUploadBatchV2V2_0
    intent: Bulk create document revisions from uploads (v2.0)
    question: How do I upload many documents to a project in one request?
  - id: DocumentRevisionsV2Controller_getDocumentRecycledRevisionsV2_0
    intent: List a project's recycled document revisions
    question: How do I see every document version that was deleted from a project?
  - id: DocumentRevisionsV2Controller_getSelectedDocumentRevisionListV2_0
    intent: Look up document revisions by id (legacy v2.0)
    question: Can I fetch several document revisions by their ids with the older v2.0 endpoint?
  - id: DocumentRevisionsV2Controller_downloadDocumentRevisionBatchV2_0
    intent: Download several document revisions as a ZIP (v2.0)
    question: How do I download a batch of document revisions as one ZIP file?
  - id: DocumentRevisionsV2Controller_getDocumentRevisionDownloadV2_0
    intent: Download a single document revision (v2.0)
    question: How do I download one document revision file?
  - id: DocumentRevisionsV2Controller_getRecycledDocumentRevisionDownloadV2_0
    intent: Download a recycled document revision
    question: How do I download a document version that was deleted from a project?
  - id: DocumentRevisionsV2Controller_getDocumentRevisionListV2_1
    intent: List document revisions in a project (v2.1)
    question: How do I list document revisions in a project using the v2.1 API?
  phrasing_ops: 13
  slug: procore-document-revisions-v2-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Document Uploads V2 API from Procore — 13 operation(s) for document uploads v2.
  name: Procore Document Uploads V2 API
  phrasing_intents:
  - id: DocumentUploadsV2Controller_getDocumentUploadListV2_0
    intent: List document uploads (v2.0)
    question: How do I list the documents uploaded to a project with the v2.0 API?
  - id: DocumentUploadsV2Controller_updateDocumentUploadBatchV2_0
    intent: Bulk update document uploads (v2.0)
    question: How do I update several document uploads in a project with v2.0?
  - id: DocumentUploadsV2Controller_createDocumentUploadBatchV2_0
    intent: Bulk create document uploads (v2.0)
    question: How do I upload many documents to a project at once with v2.0?
  - id: DocumentUploadsV2Controller_getRecycledDocumentUploadsV2_0
    intent: List recycled document uploads and placeholders
    question: Which uploads and placeholders in a project's Recycle Bin have been deleted?
  - id: DocumentUploadsV2Controller_getRecycledDocumentUploadDownloadV2_0
    intent: Download a recycled document (v2.0)
    question: How do I download a document that was moved to the recycle bin with v2.0?
  - id: DocumentUploadsV2Controller_downloadDocumentUploadBatchV2_0
    intent: Bulk download document uploads (v2.0)
    question: How do I download several documents from a project at once with v2.0?
  - id: DocumentUploadsV2Controller_getDocumentUploadDownloadV2_0
    intent: Download a document upload
    question: How do I download a file that was uploaded to Document Management?
  - id: DocumentUploadsV2Controller_getSelectedDocumentUploadListV2_0
    intent: List selected documents (deprecated v2.0)
    question: How do I fetch a list of selected documents with the deprecated v2.0 API?
  phrasing_ops: 15
  slug: procore-document-uploads-v2-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The document-v-2-controller API from Procore — 3 operation(s) for document-v-2-controller.
  name: Procore Document V 2 Controller API
  phrasing_intents:
  - id: getOrCreateDocumentInfo
    intent: Get or create a document for the viewer
    question: How do I get the essential info for a document so I can open it in the viewer?
  - id: resolveViewerUrl
    intent: Open a document in the viewer
    question: How do I open a document in the viewer for a specific issue?
  - id: discoverOrCreateAnnotatedDocument
    intent: Find or create an annotated document
    question: How do I create an annotated document where markups can be added?
  phrasing_ops: 3
  slug: procore-document-v-2-controller-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Documents API from Procore — 3 operation(s) for documents.
  name: Procore Documents API
  phrasing_intents:
  - id: companyFolderAndFileIndex2
    intent: List a company's folders and files
    question: What folders and files exist in my company's document management system?
  - id: listOfDocumentRevisionsCompany
    intent: List a company file's revisions
    question: What are the most recent versions of a file in my company?
  - id: listOfDocumentRevisionsProject
    intent: List a project document's file revisions
    question: What file versions exist for a document in a Procore project?
  phrasing_ops: 3
  slug: procore-documents-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The domain-controller API from Procore — 3 operation(s) for domain-controller.
  name: Procore Domain Controller API
  phrasing_intents:
  - id: getContexts
    intent: List markup contexts in a project
    question: Which markup contexts exist in a project?
  - id: getGroups
    intent: List markup groups in a project
    question: What markup groups can I see in a project?
  - id: getLayers
    intent: List markup layers in a project
    question: Which markup layers are available in a project?
  phrasing_ops: 3
  slug: procore-domain-controller-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The domain-v-2-controller API from Procore — 3 operation(s) for domain-v-2-controller.
  name: Procore Domain V 2 Controller API
  phrasing_intents:
  - id: getContextIds
    intent: List contexts in a project
    question: What contexts exist in a project?
  - id: getGroupIds
    intent: List groups in a project
    question: Which groups can I access in a project?
  - id: getLayerIds
    intent: List layers in a project
    question: Which layers exist in a project?
  phrasing_ops: 3
  slug: procore-domain-v-2-controller-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Drawing Disciplines API from Procore — 4 operation(s) for drawing disciplines.
  name: Procore Drawing Disciplines API
  phrasing_intents:
  - id: listDrawingDisciplines
    intent: List drawing disciplines (v1.0)
    question: What drawing disciplines are set up in my Procore project on v1.0?
  - id: updateDrawingDiscipline
    intent: Rename a drawing discipline (v1.0, full update)
    question: How do I rename a drawing discipline with the v1.0 full update?
  - id: updateDrawingDiscipline2
    intent: Rename a drawing discipline (v1.1, PATCH)
    question: Can I patch a drawing discipline name on the v1.1 API?
  - id: listDrawingDisciplines2
    intent: List drawing disciplines (v1.1)
    question: Which drawing disciplines exist in a project using the v1.1 API?
  - id: updateDrawingDiscipline3
    intent: Rename a drawing discipline
    question: Can I rename a drawing discipline name in a project?
  phrasing_ops: 5
  slug: procore-drawing-disciplines-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Drawing Uploads API from Procore — 1 operation(s) for drawing uploads.
  name: Procore Drawing Uploads API
  phrasing_intents:
  - id: showDrawingUpload
    intent: Get a drawing upload
    question: What details are stored on a drawing upload?
  phrasing_ops: 1
  slug: procore-drawing-uploads-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Drawings API from Procore — 23 operation(s) for drawings.
  name: Procore Drawings API
  phrasing_intents:
  - id: listDrawingAreas
    intent: List drawing areas in a project
    question: What drawing areas are defined in my project, like civil or structural?
  - id: createDrawingArea
    intent: Create a drawing area (v1.0)
    question: How do I create a new drawing area in a project?
  - id: updateADrawingArea
    intent: Update a drawing area (v1.0)
    question: Can I rename an existing drawing area?
  - id: deleteADrawingArea
    intent: Delete a drawing area (v1.0)
    question: Can I delete a drawing area I no longer use?
  - id: listDrawingAreas2
    intent: List drawing areas (v1.1)
    question: Which drawing areas exist in a project using the v1.1 API?
  - id: createDrawingArea2
    intent: Create a drawing area (v1.1)
    question: How do I create a drawing area with the v1.1 API?
  - id: updateADrawingArea2
    intent: Update a drawing area (v1.1)
    question: Can I rename a drawing area with the v1.1 API?
  - id: deleteADrawingArea2
    intent: Delete a drawing area (v1.1)
    question: Can I delete a drawing area with the v1.1 API?
  phrasing_ops: 34
  slug: procore-drawings-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Dumpster Logs API from Procore — 2 operation(s) for dumpster logs.
  name: Procore Dumpster Logs API
  phrasing_intents:
  - id: listDumpsterLogs
    intent: List dumpster logs for a project
    question: What dumpster logs were recorded on a specific day?
  - id: createDumpsterLog
    intent: Add a dumpster log
    question: How do I record a dumpster load for a project?
  - id: showDumpsterLogs
    intent: Get one dumpster log
    question: What details are in a single dumpster log?
  - id: updateDumpsterLog
    intent: Update a dumpster log
    question: Can I edit an existing dumpster log?
  - id: deleteDumpsterLog
    intent: Delete a dumpster log
    question: How do I remove a dumpster log?
  phrasing_ops: 5
  slug: procore-dumpster-logs-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Electronic Signatures API from Procore — 3 operation(s) for electronic signatures.
  name: Procore Electronic Signatures API
  phrasing_intents:
  - id: viewAnElectronicSignature
    intent: View an electronic signature
    question: How do I see the details of an electronic signature?
  - id: createAnElectronicSignature
    intent: Create an electronic signature
    question: How do I create an e-signature for a document?
  - id: withdrawAnElectronicSignature
    intent: Withdraw an electronic signature
    question: How do I withdraw an e-signature?
  phrasing_ops: 3
  slug: procore-electronic-signatures-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Email Communications API from Procore — 12 operation(s) for email communications.
  name: Procore Email Communications API
  phrasing_intents:
  - id: showEmailCommunication
    intent: Get a project email communication
    question: How do I see the details of one email communication on a project?
  - id: updateAPrivateFieldInEmailCommunication
    intent: Mark a project email communication private
    question: How do I mark a project email communication as private?
  - id: createEmailCommunication
    intent: Start a project email communication
    question: How do I start a new email communication on a project?
  - id: exportEmailCommunicationToPdf
    intent: Export a project email communication to PDF
    question: How do I export a project email communication to PDF?
  - id: listOfEmails
    intent: List emails on a project email communication
    question: How do I list the emails in a project email communication?
  - id: createEmail
    intent: Add an email to a project communication
    question: How do I add an email reply to a project email communication?
  - id: downloadAllEmailAttachments
    intent: Download all attachments of a project email
    question: How do I download all attachments from a project email?
  - id: listOfCompanyLevelEmails
    intent: List company-level email communications
    question: How do I list company-level email communications?
  phrasing_ops: 14
  slug: procore-email-communications-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Environmental Types API from Procore — 1 operation(s) for environmental types.
  name: Procore Environmental Types API
  phrasing_intents:
  - id: listEnvironmentalTypes
    intent: List environmental incident types
    question: What environmental incident types are configured for our company?
  phrasing_ops: 1
  slug: procore-environmental-types-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Equipment API from Procore — 29 operation(s) for equipment.
  name: Procore Equipment API
  phrasing_intents:
  - id: setCurrentProject
    intent: Log an equipment item's work project
    question: How do I track an item of equipment against a job site?
  - id: restoreListOfEquipment
    intent: Restore deleted equipment (v2.0)
    question: How do I bring back equipment I deleted in the v2.0 API?
  - id: removeCurrentProject_2
    intent: Clear a piece of equipment's project (project-scoped)
    question: How do I remove the project a piece of equipment is logged on, scoped to a project?
  - id: updateCurrentProject_2
    intent: Change a piece of equipment's project (project-scoped)
    question: How do I move a piece of equipment from one project to another, scoped to a project?
  - id: bulkCreateProjectLogs_2
    intent: Bulk set current project on equipment (v2.0)
    question: How do I set the current project on many equipment records at once?
  - id: removeCurrentProject_3
    intent: Clear equipment's current project (v2.0)
    question: What's the v2.0 way to unassign a piece of equipment from its current project?
  - id: updateCurrentProject_3
    intent: Set a piece of equipment's current project (company-scoped)
    question: How do I log an equipment item against a project company-wide instead of project-scoped?
  - id: bulkCreateProjectLogs_3
    intent: Set current project for several equipment items company-wide
    question: How do I set the current project on many equipment items at once company-wide?
  phrasing_ops: 38
  slug: procore-equipment-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Equipment Category API from Procore — 2 operation(s) for equipment category.
  name: Procore Equipment Category API
  phrasing_intents:
  - id: showAnEquipmentCategory
    intent: Get an equipment category
    question: What details are stored for one equipment category?
  - id: updateEquipmentCategory2
    intent: Update an equipment category
    question: Can I rename an equipment category?
  - id: deleteEquipmentCategory2
    intent: Delete an equipment category
    question: How do I remove an equipment category from a company?
  - id: listAllEquipmentCategories
    intent: List equipment categories
    question: Which equipment categories exist in my company?
  - id: createEquipmentCategory2
    intent: Create an equipment category
    question: How do I add a new equipment category?
  phrasing_ops: 5
  slug: procore-equipment-category-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Equipment Log API from Procore — 5 operation(s) for equipment log.
  name: Procore Equipment Log API
  phrasing_intents:
  - id: createMaintenanceLogAttachment
    intent: Attach a file to a maintenance log
    question: How do I attach a photo to a piece of equipment's maintenance log?
  - id: listAllEquipmentLogs
    intent: List equipment logs across projects
    question: What equipment logs exist across all projects I can see?
  - id: createEquipmentLog2
    intent: Create an equipment log entry
    question: How do I record a new equipment log entry for a project?
  - id: showAnEquipmentLog
    intent: Get a company equipment log
    question: What details are in a company equipment log entry?
  - id: listProjectEquipmentLogs
    intent: List equipment logs for one project
    question: What equipment logs are recorded on a single project?
  - id: createAnProjectEquipmentLog
    intent: Create an equipment log on a project
    question: How do I record equipment usage on a specific project?
  - id: showAnProjectEquipmentLog
    intent: Get an equipment log on a project
    question: What does a specific equipment log on a project contain?
  - id: updateAnProjectEquipmentLog
    intent: Update an equipment log on a project
    question: How do I edit an equipment log entry on a project?
  phrasing_ops: 9
  slug: procore-equipment-log-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Equipment Maintenance API from Procore — 4 operation(s) for equipment maintenance.
  name: Procore Equipment Maintenance API
  phrasing_intents:
  - id: getAllEquipmentMaintenance
    intent: List maintenance records for equipment (project)
    question: What maintenance records have been logged for a piece of equipment on a project?
  - id: createMaintenanceRecord
    intent: Log maintenance for project equipment
    question: How do I record a service scheduled on a project?
  - id: getAllEquipmentMaintenance_1
    intent: List company-level equipment maintenance records
    question: What maintenance has been logged on equipment across my company?
  - id: createMaintenanceRecord_1
    intent: Log company-level equipment maintenance
    question: Can I log maintenance for equipment at the company level instead of a project?
  - id: getMaintenanceRecordById
    intent: Get a project equipment maintenance record
    question: How do I pull up one maintenance record for equipment on a project?
  - id: deleteMaintenanceRecord
    intent: Delete a project equipment maintenance record
    question: Can I remove an incorrect maintenance record logged on a project?
  - id: updateMaintenanceRecord
    intent: Update a project equipment maintenance record
    question: Can I correct the notes on a maintenance record logged on a project?
  - id: getMaintenanceRecordById_1
    intent: Get a company equipment maintenance record
    question: What are the details of a maintenance record on equipment at the company level?
  phrasing_ops: 10
  slug: procore-equipment-maintenance-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Equipment Maintenance Log API from Procore — 4 operation(s) for equipment maintenance log.
  name: Procore Equipment Maintenance Log API
  phrasing_intents:
  - id: listEquipmentMaintenanceLogs
    intent: List a company's equipment maintenance logs
    question: What maintenance logs have been recorded for our equipment across the company?
  - id: createEquipmentMaintenanceLog
    intent: Create a company equipment maintenance log
    question: How do I record a maintenance log for a piece of equipment at our company?
  - id: showEquipmentMaintenanceLog
    intent: Get one company equipment maintenance log
    question: What details are stored on a specific equipment maintenance log at our company?
  - id: updateEquipmentMaintenanceLog
    intent: Update a company equipment maintenance log
    question: How do I correct a mistake on an equipment maintenance log at our company?
  - id: deleteEquipmentMaintenanceLog
    intent: Delete a company equipment maintenance log
    question: How do I remove an equipment maintenance log from our company?
  - id: listProjectEquipmentMaintenanceLogs
    intent: List a project's equipment maintenance logs
    question: Which equipment maintenance logs exist for a particular project?
  - id: createProjectEquipmentMaintenanceLog
    intent: Create a project equipment maintenance log
    question: How do I record a maintenance log for equipment on a specific project?
  - id: showProjectEquipmentMaintenanceLog
    intent: Get one project equipment maintenance log
    question: What details are stored on a specific equipment maintenance log for a project?
  phrasing_ops: 10
  slug: procore-equipment-maintenance-log-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Equipment Make API from Procore — 1 operation(s) for equipment make.
  name: Procore Equipment Make API
  phrasing_intents:
  - id: showAnEquipmentMake
    intent: Get an equipment make
    question: What details are stored for one equipment make?
  - id: updateAnEquipmentMake
    intent: Update an equipment make
    question: Can I rename a manufacturer make?
  - id: deleteAnEquipmentMake
    intent: Delete an equipment make
    question: How do I remove a manufacturer make from equipment?
  phrasing_ops: 3
  slug: procore-equipment-make-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Equipment Model API from Procore — 2 operation(s) for equipment model.
  name: Procore Equipment Model API
  phrasing_intents:
  - id: listAllEquipmentModels
    intent: List equipment models
    question: What equipment models are in my company's equipment library?
  - id: createAnEquipmentModel
    intent: Add an equipment model
    question: How do I add a new equipment model to the library?
  - id: showAnEquipmentModel
    intent: Get an equipment model
    question: What details are stored for one equipment model?
  - id: updateAnEquipmentModel
    intent: Update an equipment model
    question: Can I change the manufacturer or model name of an equipment model?
  - id: deleteAnEquipmentModel
    intent: Delete an equipment model
    question: How do I remove an equipment model from the library?
  phrasing_ops: 5
  slug: procore-equipment-model-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Equipment Models Bulk Update API from Procore — 1 operation(s) for equipment models bulk update.
  name: Procore Equipment Models Bulk Update API
  phrasing_intents:
  - id: bulkUpdateManagedEquipmentModels
    intent: Activate or deactivate several managed equipment models
    question: Can I turn many equipment models on or off at once?
  phrasing_ops: 1
  slug: procore-equipment-models-bulk-update-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Equipment Timecard Entries API from Procore — 1 operation(s) for equipment timecard entries.
  name: Procore Equipment Timecard Entries API
  phrasing_intents:
  - id: updateEquipmentTimecardEntryApprovalStatus
    intent: Approve or reject equipment timecard entries
    question: How do I approve several equipment timecard entries at once on a project?
  phrasing_ops: 1
  slug: procore-equipment-timecard-entries-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Equipment Timecard (Project) API from Procore — 3 operation(s) for equipment timecard (project).
  name: Procore Equipment Timecard (Project) API
  phrasing_intents:
  - id: listEquipmentTimecardEntriesProject
    intent: List equipment timecard entries for a date range
    question: How do I pull equipment timecard entries from a project for a date range?
  - id: showEquipmentTimecardEntryProject
    intent: Get one equipment timecard entry
    question: What are the details of one equipment timecard entry?
  - id: updateEquipmentTimecardEntryProject
    intent: Edit an equipment timecard entry
    question: How do I correct hours recorded on an equipment timecard entry?
  - id: deleteEquipmentTimecardEntryProject
    intent: Delete an equipment timecard entry
    question: How do I remove a wrong equipment timecard entry?
  - id: bulkCreate
    intent: Create equipment timecard entries in bulk
    question: Can I post equipment timecard entries for several days in one request?
  phrasing_ops: 5
  slug: procore-equipment-timecard-project-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Equipment Type API from Procore — 2 operation(s) for equipment type.
  name: Procore Equipment Type API
  phrasing_intents:
  - id: listAllEquipmentTypes
    intent: List equipment types
    question: What equipment types are defined for my company?
  - id: createAnEquipmentType
    intent: Create an equipment type
    question: How do I add a new equipment type to my company?
  - id: showAnEquipmentType
    intent: Get an equipment type
    question: What details are stored for one equipment type?
  - id: updateAnEquipmentType
    intent: Update an equipment type
    question: How do I change an existing equipment type?
  - id: deleteAEquipmentType
    intent: Delete an equipment type
    question: How do I remove an equipment type from my company?
  phrasing_ops: 5
  slug: procore-equipment-type-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Equipment Types Bulk Update API from Procore — 1 operation(s) for equipment types bulk update.
  name: Procore Equipment Types Bulk Update API
  phrasing_intents:
  - id: bulkUpdateManagedEquipmentTypes
    intent: Turn managed equipment types on or off
    question: How do I deactivate several equipment types at once?
  phrasing_ops: 1
  slug: procore-equipment-types-bulk-update-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The EstimatingProject API from Procore — 1 operation(s) for estimatingproject.
  name: Procore Estimating Project API
  phrasing_intents:
  - id: EstimatingProject_GetProject
    intent: Get a project's estimating data
    question: What estimating data is stored for a project?
  phrasing_ops: 1
  slug: procore-estimatingproject-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The EstimatingSettings API from Procore — 1 operation(s) for estimatingsettings.
  name: Procore Estimating Settings API
  phrasing_intents:
  - id: EstimatingSettings_GetSettings
    intent: Get a company's estimating settings
    question: What project status and stage names are mapped in a company's estimating settings?
  - id: EstimatingSettings_UpdateSettings
    intent: Update a company's estimating settings
    question: Can I change the currency symbol used for estimating?
  phrasing_ops: 2
  slug: procore-estimatingsettings-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Export API from Procore — 1 operation(s) for export.
  name: Procore Export API
  phrasing_intents:
  - id: exportFormsWithBids
    intent: Export bid forms with bids
    question: How do I download a summary of every bid form and its bids in a bid package?
  phrasing_ops: 1
  slug: procore-export-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The External RFIs API from Procore — 5 operation(s) for external rfis.
  name: Procore External RFIs API
  phrasing_intents:
  - id: listExternalRfis
    intent: List external RFIs on a project
    question: How do I see all external RFIs sent to a project?
  - id: showAdvancedExportOptionsForExternalRfi
    intent: See export options for an external RFI
    question: What cover sheet and attachment options exist for an external RFI export?
  - id: downloadExternalRfiAndResponsesAttachments
    intent: Download an external RFI and its responses as a zip
    question: How do I download an external RFI and all its responses together?
  - id: downloadExternalRfiPdfExport
    intent: Download a generated PDF export of an external RFI
    question: How do I download the PDF export of an external RFI?
  - id: updateLinkedLocalRfisForAnExternalRfi
    intent: Link or unlink local RFIs on an external RFI
    question: How do I link local RFIs to an external RFI?
  phrasing_ops: 5
  slug: procore-external-rfis-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Field Production Report API from Procore — 1 operation(s) for field production report.
  name: Procore Field Production Report API
  phrasing_intents:
  - id: listFieldProductionReportSummary
    intent: Summarize production rates by cost code
    question: How do I get calculated production rates across cost codes with a budgeted quantity?
  phrasing_ops: 1
  slug: procore-field-production-report-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The field-rule-controller API from Procore — 14 operation(s) for field-rule-controller.
  name: Procore Field Rule Controller API
  phrasing_intents:
  - id: getAvailableFields
    intent: List fields eligible for asset type rules
    question: Which fields can I set defaults on for an asset type?
  - id: listFieldRulesForAssetType
    intent: List field rules for an asset type
    question: What default values are set on an asset type's fields?
  - id: getAvailableFieldsForAssetTypes
    intent: List fields eligible for an asset field rule
    question: Which fields across asset types can be made mandatory or warning in a field rule?
  - id: bulkUpdateFieldRules
    intent: Update many asset type field rules at once
    question: Can I change several asset type field rules in one request?
  - id: bulkCreateFieldRules
    intent: Create many asset type field rules at once
    question: Can I create several asset type field rules in one request?
  - id: updateFieldRule
    intent: Update an existing asset type field rule
    question: Can I change the conditions on an existing field rule?
  - id: deleteFieldRule
    intent: Delete an asset type field rule
    question: How do I permanently remove a field rule?
  - id: createFieldRule
    intent: Create an asset type field rule
    question: How do I set a default value on a field for an asset type?
  phrasing_ops: 20
  slug: procore-field-rule-controller-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Field Sets API from Procore — 1 operation(s) for field sets.
  name: Procore Field Sets API
  phrasing_intents:
  - id: getFieldSets
    intent: List configurable field sets for equipment
    question: Which configurable field sets are set up for equipment in my company?
  phrasing_ops: 1
  slug: procore-field-sets-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Fields API from Procore — 2 operation(s) for fields.
  name: Procore Fields API
  phrasing_intents:
  - id: ProjectFieldsV2Controller_getProjectFieldListV2_0
    intent: List a project's document management fields (v2.0)
    question: What custom fields are set up on a project's document management tab?
  - id: ProjectMetadataValuesV2Controller_getProjectMetadataValueListV2_0
    intent: List values for a project document field (v2.0)
    question: What values are set on a custom field in a project's document management tab?
  - id: ProjectFieldsV2Controller_getProjectFieldListV2_1
    intent: List a project's document management fields (v2.1)
    question: Which v2.1 document management fields on a project are eligible for routing?
  phrasing_ops: 3
  slug: procore-fields-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The fieldset-controller API from Procore — 1 operation(s) for fieldset-controller.
  name: Procore Fieldset Controller API
  phrasing_intents:
  - id: getProjectLevelFieldset
    intent: Get a project-level fieldset
    question: What fields are defined on a project-level fieldset?
  phrasing_ops: 1
  slug: procore-fieldset-controller-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The file-uploads API from Procore — 8 operation(s) for file-uploads.
  name: Procore File Uploads API
  phrasing_intents:
  - id: unifiedCompanyFileUpload
    intent: Create a company-level file upload
    question: How do I upload a file to a company-level folder without a project?
  - id: unifiedFileUpload
    intent: Create a file upload for a project
    question: Can I upload large files to a Procore project in parts?
  - id: getCompanyUploadDetails
    intent: Get a company-level upload's status
    question: Has my company-level file upload finished scanning for malware?
  - id: completeCompanyUpload
    intent: Complete a company-level file upload
    question: How do I mark a company-level upload as finished after uploading its parts?
  - id: getUploadDetails
    intent: Get a project-level upload's status
    question: Has my file upload to a project finished scanning?
  - id: completeProjectUpload
    intent: Complete or update a file upload
    question: What do I send to finish a multi-part file upload?
  - id: getCompanyUploadUrl
    intent: Get a company-level upload URL for a user
    question: How do I get the upload URL for a company-level file for a specific user?
  - id: getCompanyPartUrl
    intent: Get a part upload URL for a company-level upload
    question: How do I get an upload link for one part of a company-level file upload?
  phrasing_ops: 10
  slug: procore-file-uploads-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Files API from Procore — 8 operation(s) for files.
  name: Procore Files API
  phrasing_intents:
  - id: createCompanyUpload
    intent: Start a file upload to a company
    question: How do I upload a file to a company's storage before v1.1?
  - id: showCompanyUpload
    intent: Check a company upload's status
    question: Has my company upload finished yet?
  - id: updateCompanyUpload
    intent: Record segments of a company upload
    question: How do I finish a segmented company upload?
  - id: createProjectUpload
    intent: Get upload instructions for a file
    question: How do I upload a file to a project before v1.1?
  - id: showProjectUpload
    intent: Check a project upload's status
    question: Has my project upload finished yet?
  - id: updateProjectUpload
    intent: Record uploaded segments on a v1.0 upload
    question: How do I tell Procore each part of a segmented file upload is stored?
  - id: createCompanyUpload2
    intent: Start a file upload to a company (v1.1)
    question: How do I upload a file to a company using the v1.1 API?
  - id: showCompanyUpload2
    intent: Check a company upload's status (v1.1)
    question: Has my company upload finished yet, v1.1?
  phrasing_ops: 12
  slug: procore-files-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Filing Types API from Procore — 2 operation(s) for filing types.
  name: Procore Filing Types API
  phrasing_intents:
  - id: listIncidentFilingTypes
    intent: List injury severity filing types
    question: What severity classifications can I assign to injury records?
  - id: showFilingType
    intent: Get one injury filing type
    question: What severity level does a specific injury filing type have?
  - id: updateFilingType
    intent: Change a filing type's severity level
    question: How do I change the severity level of an injury filing type?
  phrasing_ops: 3
  slug: procore-filing-types-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Filters API from Procore — 4 operation(s) for filters.
  name: Procore Filters API
  phrasing_intents:
  - id: listFilters
    intent: List a company's saved filters
    question: What saved filters are available in my company?
  - id: returnAFilter
    intent: Get a saved filter by name
    question: How do I fetch the saved filter settings for one named filter?
  - id: listFilters2
    intent: List a tool's filters in a project
    question: Which filters can I apply to a project's schedule tab?
  - id: listPossibleToolFilterValues
    intent: List values a filter allows in a project
    question: What values can I set on a schedule filter in a project?
  phrasing_ops: 4
  slug: procore-filters-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Financial Markups API from Procore — 2 operation(s) for financial markups.
  name: Procore Financial Markups API
  phrasing_intents:
  - id: retrieveAListOfMarkups
    intent: List markups on a contract or change order
    question: What markups are set on a contract or potential change order?
  - id: addANewMarkup
    intent: Add a markup to a contract or change order
    question: How do I add a markup to a contract?
  - id: retrieveDetailsForTheMarkup
    intent: Get a markup on a contract or change order
    question: What are the details of one markup on a contract?
  - id: modifyAnExistingMarkup
    intent: Update a markup on a contract or change order
    question: How do I change an existing markup on a contract?
  - id: removeAnExistingMarkup
    intent: Remove a markup from a contract or change order
    question: How do I remove a markup from a contract?
  phrasing_ops: 5
  slug: procore-financial-markups-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Forecasting API from Procore — 2 operation(s) for forecasting.
  name: Procore Forecasting API
  phrasing_intents:
  - id: getAdvancedForecastingRowsOfAProject
    intent: Get advanced forecasting rows for a project
    question: How do I pull the spread forecast rows for each budget line item in a project?
  - id: updateAdvancedForecastingRows
    intent: Update advanced forecasting rows
    question: How do I change the forecasted amounts on budget line rows for a project?
  - id: createsOrUpdatesABudgetNoteForABudgetOrAForecastingRow
    intent: Add or replace a budget note
    question: How do I add a note explaining a change to a budget line?
  - id: fetchesABudgetNote
    intent: Read a budget note
    question: What notes exist for a specific budget line item in a project?
  phrasing_ops: 4
  slug: procore-forecasting-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Forms API from Procore — 12 operation(s) for forms.
  name: Procore Forms API
  phrasing_intents:
  - id: listCompanyFormTemplatesFromProject
    intent: List company form templates assigned to a project
    question: Which company form templates are assigned to a specific project?
  - id: showCompanyFormTemplateFromProject
    intent: Get a company form template assigned to a project
    question: What are the details of a form template assigned to a project?
  - id: listCompanyFormTemplates
    intent: List a company's form templates
    question: What form templates does my company have?
  - id: createCompanyFormTemplate
    intent: Create a company form template
    question: How do I create a new form template for my company?
  - id: showCompanyFormTemplate
    intent: Get a company form template
    question: What are the details of a company form template?
  - id: updateCompanyFormTemplate
    intent: Update a company form template
    question: Can I edit an existing form template?
  - id: deleteCompanyFormTemplate
    intent: Delete a company form template
    question: How do I delete a form template from my company?
  - id: listRecycledCompanyFormTemplates
    intent: List a company's recycled form templates
    question: What form templates were deleted from our company?
  phrasing_ops: 18
  slug: procore-forms-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Generic Tool API from Procore — 2 operation(s) for generic tool.
  name: Procore Generic Tool API
  phrasing_intents:
  - id: createGenericTool
    intent: Create a generic tool
    question: How do I add a new generic tool to a company?
  - id: updateGenericTool
    intent: Update a generic tool
    question: How do I edit an existing generic tool?
  phrasing_ops: 2
  slug: procore-generic-tool-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Generic Tool Item API from Procore — 1 operation(s) for generic tool item.
  name: Procore Generic Tool Item API
  phrasing_intents:
  - id: deleteGenericToolItem
    intent: Delete a generic tool item
    question: How do I remove an item from a generic tool on a project?
  phrasing_ops: 1
  slug: procore-generic-tool-item-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Generic Tool Item Responses API from Procore — 4 operation(s) for generic tool item responses.
  name: Procore Generic Tool Item Responses API
  phrasing_intents:
  - id: listResponsesForAGenericToolItem
    intent: List responses to a generic tool item
    question: What responses have been recorded for a generic tool item?
  - id: createGenericToolItemResponse
    intent: Respond to a generic tool item
    question: How do I record a response to a generic tool item?
  - id: downloadAllResponseAttachments
    intent: Download all attachments of a generic tool item response
    question: Can I download every attachment on a generic tool item response as one zip?
  - id: updateGenericToolItemResponse
    intent: Update a generic tool item response
    question: How do I edit a response on a generic tool item?
  - id: listChangeHistoryForAGenericToolItem
    intent: List change history of a generic tool item
    question: Who changed a generic tool item and when?
  phrasing_ops: 5
  slug: procore-generic-tool-item-responses-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Generic Tool Items API from Procore — 8 operation(s) for generic tool items.
  name: Procore Generic Tool Items API
  phrasing_intents:
  - id: listGenericToolItems
    intent: List items in a generic tool
    question: What items are in a generic tool on a project?
  - id: createGenericToolItem
    intent: Create an item in a generic tool
    question: How do I add a new item to a generic tool?
  - id: batchUpdateGenericToolItems
    intent: Update many generic tool items at once
    question: Can I update several generic tool items in one request?
  - id: listStatusesAvailableForAGenericTool
    intent: List statuses a generic tool can have
    question: Which statuses can a generic tool item be set to?
  - id: listUsersWithAccessToAGenericTool
    intent: List users who can read a generic tool
    question: Who has read access to a generic tool?
  - id: downloadAllGenericToolItemAttachments
    intent: Download all attachments of a generic tool item
    question: How do I download every attachment on a generic tool item?
  - id: showGenericToolItem
    intent: Get one generic tool item
    question: What are the details of a single generic tool item?
  - id: updateGenericToolItem
    intent: Update a generic tool item
    question: How do I change the details of a generic tool item?
  phrasing_ops: 11
  slug: procore-generic-tool-items-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Generic Tool Status API from Procore — 1 operation(s) for generic tool status.
  name: Procore Generic Tool Status API
  phrasing_intents:
  - id: createGenericToolStatus
    intent: Create a status for a generic tool
    question: How do I add a status to a generic tool?
  phrasing_ops: 1
  slug: procore-generic-tool-status-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Generic Tool Statuses API from Procore — 2 operation(s) for generic tool statuses.
  name: Procore Generic Tool Statuses API
  phrasing_intents:
  - id: listStatusesForAGenericTool
    intent: List statuses of a generic tool
    question: What statuses are defined for a generic tool?
  - id: deleteGenericToolStatus
    intent: Delete a generic tool status
    question: How do I remove a status from a generic tool?
  phrasing_ops: 2
  slug: procore-generic-tool-statuses-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Generic Tools API from Procore — 2 operation(s) for generic tools.
  name: Procore Generic Tools API
  phrasing_intents:
  - id: listGenericTools
    intent: List generic tools in a company
    question: What generic tools are set up in my company?
  - id: listDefaultCorrespondenceTypes
    intent: List default correspondence types
    question: Which correspondence types can I use when creating a generic tool?
  phrasing_ops: 2
  slug: procore-generic-tools-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Gps Positions API from Procore — 2 operation(s) for gps positions.
  name: Procore Gps Positions API
  phrasing_intents:
  - id: listGpsPositions
    intent: List GPS positions on a site
    question: What GPS positions have been recorded on a site?
  - id: createGpsPosition
    intent: Record a GPS position on a site
    question: How do I record a GPS position from a site?
  - id: showGpsPosition
    intent: Get a GPS position
    question: What coordinates are stored for one GPS position?
  phrasing_ops: 3
  slug: procore-gps-positions-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The group-controller API from Procore — 6 operation(s) for group-controller.
  name: Procore Group Controller API
  phrasing_intents:
  - id: getGroup_1
    intent: Get a project group by ID
    question: How do I fetch one group by its ID in a Procore project?
  - id: updateGroup_1
    intent: Update a markup group
    question: How do I rename a markup group?
  - id: deleteGroup_1
    intent: Delete a markup group
    question: How do I delete a markup group?
  - id: bulkCreateGroups
    intent: Create many groups in a layer at once
    question: Can I create several markup groups in one layer in a single request?
  - id: createGroup_1
    intent: Create a markup group
    question: How do I add a new markup group to a layer?
  - id: repositionGroup_1
    intent: Reposition a markup group
    question: How do I move a markup group to a new position?
  - id: getLayerGroups_1
    intent: List groups in a layer
    question: Which markup groups are in a given layer?
  - id: getUserAccessibleGroups_1
    intent: List groups a user can access
    question: Which markup groups can the logged-in user see for a project?
  phrasing_ops: 8
  slug: procore-group-controller-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The group-v-2-controller API from Procore — 5 operation(s) for group-v-2-controller.
  name: Procore Group V 2 Controller API
  phrasing_intents:
  - id: getGroup
    intent: Get a group in a project
    question: How do I look up one group's details in a project?
  - id: updateGroup
    intent: Update a group's name, layer or order
    question: Can I rename a group or change which layer it belongs to?
  - id: deleteGroup
    intent: Delete a group and its markups
    question: What happens to markups when I delete a group?
  - id: createGroup
    intent: Create a group in a layer
    question: How do I create a new group in a layer?
  - id: repositionGroup
    intent: Reorder a group using midpoint ranking
    question: Can I move a group to a new position using midpoint ranking?
  - id: getLayerGroups
    intent: List groups in a layer
    question: Which groups are in a given layer?
  - id: getUserAccessibleGroups
    intent: List groups a user can access
    question: Which groups can the signed-in user see for a document or user?
  phrasing_ops: 7
  slug: procore-group-v-2-controller-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Harm Source API from Procore — 2 operation(s) for harm source.
  name: Procore Harm Source API
  phrasing_intents:
  - id: deleteHarmSource
    intent: Delete a custom harm source
    question: How do I delete a custom harm source?
  - id: bulkUpdateHarmSources
    intent: Activate or deactivate several harm sources
    question: Can I deactivate many harm sources at once?
  phrasing_ops: 2
  slug: procore-harm-source-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Harm Sources API from Procore — 2 operation(s) for harm sources.
  name: Procore Harm Sources API
  phrasing_intents:
  - id: listHarmSources
    intent: List harm sources in a company
    question: Which materials or substances could cause harm in a company's incidents?
  - id: createHarmSource
    intent: Create a harm source
    question: How do I add a custom substance as a harm source?
  - id: showHarmSource
    intent: Get a harm source
    question: What details are stored for one harm source?
  - id: updateHarmSource
    intent: Update a harm source
    question: Can I rename a harm source I created?
  phrasing_ops: 4
  slug: procore-harm-sources-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Hazards API from Procore — 3 operation(s) for hazards.
  name: Procore Hazards API
  phrasing_intents:
  - id: listHazards
    intent: List hazards in a company
    question: What hazards are recorded for a company?
  - id: createHazard
    intent: Create a custom hazard
    question: How do I add a new custom hazard to a company?
  - id: showHazard
    intent: Get a hazard
    question: What is the name of a hazard?
  - id: updateHazard
    intent: Update a hazard
    question: Can I rename a Procore-provided hazard?
  - id: deleteHazard
    intent: Delete a custom hazard
    question: How do I remove a custom hazard?
  - id: bulkUpdateHazards
    intent: Activate or deactivate many hazards
    question: Can I deactivate several hazards at once?
  phrasing_ops: 6
  slug: procore-hazards-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Image Categories API from Procore — 3 operation(s) for image categories.
  name: Procore Image Categories API
  phrasing_intents:
  - id: listImageCategories
    intent: List image categories in a project
    question: What photo albums exist in a Procore project?
  - id: createImageCategory
    intent: Create an image category
    question: How do I create a new photo album for images?
  - id: listImageCategoryIdsThatContainImages
    intent: List image category IDs that contain images
    question: Which image categories in a project actually hold photos?
  - id: showImageCategory
    intent: Get an image category
    question: What are the details of one image category?
  - id: updateImageCategory
    intent: Update an image category
    question: Can I rename or reconfigure an existing image category?
  - id: deleteImageCategory
    intent: Delete an image category
    question: How do I delete a photo album from a project?
  phrasing_ops: 6
  slug: procore-image-categories-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Images API from Procore — 2 operation(s) for images.
  name: Procore Images API
  phrasing_intents:
  - id: listImages
    intent: List images in a project's photo album
    question: How do I pull the photos from a project's photo album?
  - id: createImage
    intent: Upload a photo to a project's album
    question: How do I upload a new photo to a project's photo album?
  - id: showImage
    intent: Get one image from a project's album
    question: What are the details of a specific photo in a project's album?
  - id: updateImage
    intent: Update a photo in a project's album
    question: How do I rename or retag an existing photo in a project's album?
  - id: deleteImage
    intent: Delete a photo from a project
    question: How do I remove a photo from a project's album?
  phrasing_ops: 5
  slug: procore-images-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Imports API from Procore — 1 operation(s) for imports.
  name: Procore Imports API
  phrasing_intents:
  - id: getScheduleImportProcessingState
    intent: Check whether a schedule import is processing
    question: Is my schedule import still running?
  phrasing_ops: 1
  slug: procore-imports-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Incident API from Procore — 1 operation(s) for incident.
  name: Procore Incident API
  phrasing_intents:
  - id: getProjectIncidentsConfiguration
    intent: Get a project's incident settings
    question: What privacy defaults and default recipients does the Incidents tool use on a project?
  - id: updateProjectIncidentsConfiguration
    intent: Update a project's incident settings
    question: How do I change who gets notified by default when a new incident is logged?
  phrasing_ops: 2
  slug: procore-incident-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Incidents API from Procore — 77 operation(s) for incidents.
  name: Procore Incidents API
  phrasing_intents:
  - id: createAttachment
    intent: Attach a file to an incident action
    question: How do I attach a photo to an incident action?
  - id: listActions
    intent: List incident actions
    question: What actions have been assigned on an incident?
  - id: createAction
    intent: Create an action on an incident
    question: How do I log a corrective action against an incident?
  - id: showAction
    intent: Get an incident action
    question: What is the status and attachments of one incident action?
  - id: updateAction
    intent: Update an incident action
    question: How do I change the description of an incident action?
  - id: destroyAction
    intent: Delete an incident action
    question: How do I delete an action from an incident?
  - id: listRecycledActions
    intent: List recycled incident actions (v1.0)
    question: Which incident actions were deleted in the v1.0 recycle bin?
  - id: showRecycledAction
    intent: Get a recycled incident action (v1.0)
    question: What does a deleted incident action look like in the v1.0 recycle bin?
  phrasing_ops: 98
  slug: procore-incidents-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Inspection Item References API from Procore — 1 operation(s) for inspection item references.
  name: Procore Inspection Item References API
  phrasing_intents:
  - id: listInspectionItemReferences
    intent: List references on an inspection item
    question: Which references are attached to an inspection item?
  phrasing_ops: 1
  slug: procore-inspection-item-references-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Inspection Logs API from Procore — 2 operation(s) for inspection logs.
  name: Procore Inspection Logs API
  phrasing_intents:
  - id: listInspectionLogs
    intent: List inspection logs for a project
    question: How do I pull inspection logs for a project?
  - id: createInspectionLog
    intent: Create an inspection log
    question: How do I add an inspection log to a project?
  - id: showInspectionLogs
    intent: Get one inspection log
    question: How do I view a single inspection log?
  - id: updateInspectionLog
    intent: Update an inspection log
    question: How do I edit an inspection log?
  - id: deleteInspectionLog
    intent: Delete an inspection log
    question: How do I delete an inspection log?
  phrasing_ops: 5
  slug: procore-inspection-logs-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Inspection Schedules API from Procore — 2 operation(s) for inspection schedules.
  name: Procore Inspection Schedules API
  phrasing_intents:
  - id: calculateWhenTheFirstInspectionOfAnInspectionScheduleWillBeCreated
    intent: Estimate when the first inspection will be created
    question: When will the first inspection of this inspection schedule be created?
  - id: calculateNumberOfInspectionsToCreateBasedOnSchedule
    intent: Count how many inspections a schedule will generate
    question: How many inspections does a schedule generate?
  phrasing_ops: 2
  slug: procore-inspection-schedules-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Inspections API from Procore — 14 operation(s) for inspections.
  name: Procore Inspections API
  phrasing_intents:
  - id: createChecklistInspection
    intent: Create an inspection from a checklist template
    question: How do I create an inspection in a project from a checklist template?
  - id: createChecklistInspection2
    intent: Create an inspection from a checklist template (v1.1)
    question: Is there a v1.1 endpoint for creating an inspection from a checklist template?
  - id: showACompanyInspectionTemplateItemEvidenceConfiguration
    intent: Get a company inspection template item's evidence config
    question: What evidence is required for a company inspection template item?
  - id: updatesACompanyInspectionTemplateItemEvidenceConfiguration
    intent: Update a company inspection template item's evidence config
    question: How do I require a photo for a company inspection template item?
  - id: deleteAnInspectionItemAttachment
    intent: Delete an attachment from an inspection item
    question: How do I remove a photo attached to an inspection item?
  - id: createsAnInspectionItemComment
    intent: Add a comment to an inspection item
    question: How do I comment on an inspection item?
  - id: getAListOfInspectionItemEvidenceConfigurations
    intent: List evidence configurations for an inspection item
    question: Which evidence configurations exist for an inspection item?
  - id: getAListOfInspectionItemSignatureRequests
    intent: List signature requests for an inspection item
    question: Who is being asked to sign an inspection item?
  phrasing_ops: 19
  slug: procore-inspections-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Installation Requests API from Procore — 1 operation(s) for installation requests.
  name: Procore Installation Requests API
  phrasing_intents:
  - id: listAppInstallations2
    intent: List app installation requests
    question: Which apps have requested installation on our company?
  - id: createInstallationRequest
    intent: Request to install an app
    question: How do I request to install an app on a company?
  phrasing_ops: 2
  slug: procore-installation-requests-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Instruction Types API from Procore — 2 operation(s) for instruction types.
  name: Procore Instruction Types API
  phrasing_intents:
  - id: createInstructionTypes
    intent: Create an instruction type on a project
    question: How do I add a new instruction type to a project?
  - id: listInstructionTypesOnAProject
    intent: List instruction types on a project
    question: What instruction types exist on a project?
  - id: showInstructionType
    intent: Get an instruction type on a project
    question: What are the details of one instruction type on a project?
  - id: updateInstructionType
    intent: Update an instruction type on a project
    question: How do I rename or edit an existing instruction type?
  phrasing_ops: 4
  slug: procore-instruction-types-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Instructions API from Procore — 3 operation(s) for instructions.
  name: Procore Instructions API
  phrasing_intents:
  - id: deleteInstructionType
    intent: Delete an instruction type
    question: How do I delete an instruction type from a project?
  - id: createInstructions
    intent: Create instructions on a project
    question: How do I post new instructions on a project?
  - id: listInstructionsOnAProject
    intent: List instructions on a project
    question: What instructions have been posted on a project?
  - id: showInstruction
    intent: Get one instruction on a project
    question: What does a specific instruction on a project say?
  - id: updateInstruction
    intent: Update an instruction
    question: How do I edit an instruction on a project?
  - id: deleteInstruction
    intent: Delete an instruction from a project
    question: Can I remove an instruction from a project so it's no longer on the job site?
  phrasing_ops: 6
  slug: procore-instructions-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The InterProjectTransfers API from Procore — 12 operation(s) for interprojecttransfers.
  name: Procore Inter Project Transfers API
  phrasing_intents:
  - id: InterProjectTransfers_CreateInterProjectTransfer
    intent: Start a new inter-project transfer
    question: How do I create a transfer of materials from one project to another?
  - id: InterProjectTransfers_GetPaginatedInterProjectTransfers
    intent: List inter-project transfers
    question: Which material transfers between projects are currently in transit?
  - id: InterProjectTransfers_PatchInterProjectTransfer
    intent: Edit an inter-project transfer header
    question: How do I change the notes or destination project of an existing transfer?
  - id: InterProjectTransfers_RecycleInterProjectTransfer
    intent: Move an inter-project transfer to the recycle bin
    question: How do I get rid of a draft inter-project transfer I no longer need?
  - id: InterProjectTransfers_GetDetails
    intent: Get an inter-project transfer's header
    question: What is the status and estimated delivery date of one inter-project transfer?
  - id: InterProjectTransfers_DeleteInterProjectTransferLine
    intent: Delete a line from an inter-project transfer
    question: How do I remove a single line item from a draft material transfer?
  - id: InterProjectTransfers_PatchInterProjectTransferLineItem
    intent: Edit a line on an inter-project transfer
    question: How do I change the quantity of an item on a transfer?
  - id: InterProjectTransfers_AddInterProjectTransferLineItem
    intent: Add an item to an inter-project transfer
    question: How do I add a material to a draft transfer?
  phrasing_ops: 20
  slug: procore-interprojecttransfers-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Invoice Configuration API from Procore — 1 operation(s) for invoice configuration.
  name: Procore Invoice Configuration API
  phrasing_intents:
  - id: getContractSInvoiceConfiguration
    intent: Get a contract's invoice configuration
    question: What invoice configuration is set on a contract?
  - id: updateContractSInvoiceConfiguration
    intent: Update a contract's invoice configuration
    question: Can I change the payment terms on a contract?
  phrasing_ops: 2
  slug: procore-invoice-configuration-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Invoice Management API from Procore — 2 operation(s) for invoice management.
  name: Procore Invoice Management API
  phrasing_intents:
  - id: listManualHoldsForAGivenInvoice
    intent: List manual holds on an invoice
    question: Which manual holds are on a specific invoice?
  - id: createAManualHoldForAGivenInvoice
    intent: Put a manual hold on an invoice
    question: How do I put a hold on an invoice so it can't be paid?
  - id: updateAManualHold
    intent: Update a manual hold on an invoice
    question: Can I change the details of an existing manual hold?
  phrasing_ops: 3
  slug: procore-invoice-management-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Invoice Payment Terms API from Procore — 1 operation(s) for invoice payment terms.
  name: Procore Invoice Payment Terms API
  phrasing_intents:
  - id: showTheInvoicePaymentTermForARequisitionSubcontractorInvoice
    intent: Get a subcontractor invoice's payment term
    question: What payment term is set on a subcontractor invoice?
  phrasing_ops: 1
  slug: procore-invoice-payment-terms-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Invoicing API from Procore — 2 operation(s) for invoicing.
  name: Procore Invoicing API
  phrasing_intents:
  - id: showAnAsyncJobForACompany
    intent: Check an invoice async job
    question: Has my invoice batch job finished?
  - id: listRequisitionLineItemPaymentApplicationAssociations
    intent: List payment applications for a subcontractor invoice
    question: Which payment applications were prefilled into a subcontractor invoice?
  phrasing_ops: 2
  slug: procore-invoicing-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Issuing API from Procore — 14 operation(s) for issuing.
  name: Procore Issuing API
  phrasing_intents:
  - id: Issuing_CreateDirectIssue
    intent: Create a direct issue document
    question: How do I issue materials to a trade on a project?
  - id: Issuing_GetAll
    intent: List direct issue records in a project
    question: Which material issues have been raised on a project?
  - id: Issuing_AddLineItem
    intent: Add a line item to an existing issue
    question: How do I add another material to an issue that already exists?
  - id: Issuing_GetIssuingLineItems
    intent: List line items on a direct issue
    question: What materials and quantities are on a specific issue?
  - id: Issuing_PatchDirectIssueHeader
    intent: Update header fields of an issue
    question: How do I change the name or notes on an issue?
  - id: Issuing_RecycleDirectIssue
    intent: Recycle a direct issue (soft delete)
    question: How do I move an issue to the recycle bin?
  - id: Issuing_GetById
    intent: Get a direct issue record
    question: What are the full details of one direct issue?
  - id: Issuing_PatchLineItem
    intent: Update notes on an issue line item
    question: How do I add notes to a single line on an issue?
  phrasing_ops: 22
  slug: procore-issuing-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The item-permission-v-2-controller API from Procore — 1 operation(s) for item-permission-v-2-controller.
  name: Procore Item Permission V 2 Controller API
  phrasing_intents:
  - id: getPermissions
    intent: Check my permissions on a document item
    question: What permissions do I have on a specific document revision in a project?
  phrasing_ops: 1
  slug: procore-item-permission-v-2-controller-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Labels API from Procore — 2 operation(s) for labels.
  name: Procore Labels API
  phrasing_intents:
  - id: Labels_CreateNewLabels
    intent: Create new labels in a project
    question: How do I add brand new labels to a project for categorizing materials?
  - id: Labels_GetLabelList
    intent: List labels in a project
    question: What labels are available for materials and documents on my project?
  - id: Labels_AddLabelsToResources
    intent: Apply existing labels to materials or documents
    question: Can I attach labels that already exist to a material or document?
  - id: Labels_RemoveLabelsFromResources
    intent: Remove labels from materials or documents
    question: Can I take a label off a material without deleting the label itself?
  phrasing_ops: 4
  slug: procore-labels-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Layer API from Procore — 4 operation(s) for layer.
  name: Procore Layer API
  phrasing_intents:
  - id: Layer_GetLayers2
    intent: List takeoff line items of a BidBoard proposal
    question: What materials and quantities were entered into a BidBoard proposal for takeoffs?
  - id: Layer_CreateLayer2
    intent: Add a takeoff line item to a BidBoard proposal
    question: How do I add a line item to a BidBoard proposal using the older v2.0 endpoint?
  - id: Layer_GetLayer2
    intent: Get one takeoff line item of a BidBoard proposal
    question: Can I fetch a single line item from a BidBoard proposal?
  - id: Layer_UpdateLayer2
    intent: Update a takeoff line item in a BidBoard proposal
    question: Can I change the quantity or tag of a line item in a BidBoard proposal?
  - id: Layer_DeleteLayer2
    intent: Delete a takeoff line item from a BidBoard proposal
    question: Can I remove an item from a BidBoard proposal?
  - id: Layer_GetLayers
    intent: List all line items of a project proposal
    question: Which line items are included in a proposal on one of my projects?
  - id: Layer_CreateLayer
    intent: Add a line item to a proposal in a construction project
    question: How do I add a material or labor line item to a proposal for a construction project?
  - id: Layer_GetLayer
    intent: Get one line item of a proposal in a construction project
    question: Can I fetch a single line item from a proposal in a construction project?
  phrasing_ops: 10
  slug: procore-layer-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The LayerGroup API from Procore — 4 operation(s) for layergroup.
  name: Procore Layer Group API
  phrasing_intents:
  - id: LayerGroup_GetLayerGroup2
    intent: Get a bid-board proposal line item group
    question: Can I look up one line item group of a bid-board proposal by its Id?
  - id: LayerGroup_DeleteLayerGroup2
    intent: Delete a bid-board proposal line item group
    question: Can I remove a line item group from a bid-board proposal by its Id?
  - id: LayerGroup_UpdateLayerGroup2
    intent: Update a bid-board proposal line item group
    question: Can I rename or change the pricing of a bid-board proposal line item group?
  - id: LayerGroup_GetLayerGroups2
    intent: List a bid-board proposal's line item groups
    question: Can I page through the line item groups of a bid-board project proposal?
  - id: LayerGroup_CreateLayerGroup2
    intent: Create a bid-board proposal line item group
    question: How do I add a line item group to a bid-board project proposal?
  - id: LayerGroup_GetLayerGroup
    intent: Get a project proposal line item group
    question: Can I fetch one proposal line item group from a project's estimating tab?
  - id: LayerGroup_DeleteLayerGroup
    intent: Delete a project proposal line item group
    question: Can I delete a line item group from a project's estimating proposal?
  - id: LayerGroup_UpdateLayerGroup
    intent: Update a project proposal line item group
    question: Can I update a line item group on a project's estimating proposal?
  phrasing_ops: 10
  slug: procore-layergroup-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The layers-controller API from Procore — 6 operation(s) for layers-controller.
  name: Procore Layers Controller API
  phrasing_intents:
  - id: getLayer_1
    intent: Get a drawing layer
    question: How do I look up one drawing layer by its ID?
  - id: updateLayer_1
    intent: Update a drawing layer
    question: Can I rename a drawing layer or change its visibility?
  - id: deleteLayer_1
    intent: Delete a drawing layer and its groups
    question: What happens to the groups when I delete a drawing layer?
  - id: createLayer_1
    intent: Create a drawing layer
    question: How do I add a new drawing layer to a project?
  - id: repositionLayer_1
    intent: Reorder a drawing layer
    question: Can I move a drawing layer to a new position using a midpoint rank?
  - id: convertLayerToPublic_1
    intent: Make a drawing layer public
    question: How do I share a private drawing layer with everyone on the project?
  - id: getContextLayers_1
    intent: List drawing layers in a context
    question: Which drawing layers belong to a given context?
  - id: getUserAccessibleLayers_1
    intent: List layers a user can access
    question: What drawing layers can the logged-in user see for a given context?
  phrasing_ops: 8
  slug: procore-layers-controller-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The layers-v-2-controller API from Procore — 6 operation(s) for layers-v-2-controller.
  name: Procore Layers V 2 Controller API
  phrasing_intents:
  - id: getLayer
    intent: Get a drawing layer
    question: How do I look up one drawing layer by its ID?
  - id: updateLayer
    intent: Update a drawing layer
    question: Can I rename a drawing layer or change its visibility?
  - id: deleteLayer
    intent: Delete a drawing layer and its groups
    question: Does deleting a drawing layer also remove its groups?
  - id: createLayer
    intent: Create a drawing layer
    question: How do I add a new drawing layer to a project context?
  - id: repositionLayer
    intent: Move a layer to an order index
    question: Can I change a layer's position by its midpoint rank?
  - id: convertLayerToPublic
    intent: Make a private layer public
    question: How do I share a private drawing layer with all project users?
  - id: getContextLayers
    intent: List layers in a context
    question: Which drawing layers belong to a given context?
  - id: getUserAccessibleLayers
    intent: List layers a user can access for a context
    question: What drawing layers can the signed-in user see for a document revision?
  phrasing_ops: 8
  slug: procore-layers-v-2-controller-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Line Item API from Procore — 4 operation(s) for line item.
  name: Procore Line Item API
  phrasing_intents:
  - id: deleteCommitmentChangeOrderLineItem
    intent: Delete a commitment change order line item
    question: How do I remove a line item from a commitment change order?
  - id: showCommitmentChangeOrderLineItem
    intent: Get a commitment change order line item
    question: How do I see the details of one line item on a commitment change order?
  - id: updateCommitmentChangeOrderLineItem
    intent: Update a commitment change order line item
    question: How do I change the amount or quantity on a commitment change order line item?
  - id: deleteCommitmentContractLineItem
    intent: Delete a commitment contract line item
    question: How do I remove a line item from a commitment contract?
  - id: showCommitmentContractLineItem
    intent: Get a commitment contract line item
    question: How do I read one line item on a commitment contract?
  - id: updateCommitmentContractLineItem
    intent: Change a line item on a commitment contract
    question: Can I change the amount or description of a line item on a commitment contract?
  - id: deletePrimeChangeOrderLineItem
    intent: Delete a prime change order line item
    question: How do I remove a line item from a prime change order?
  - id: showPrimeChangeOrderLineItem
    intent: View a line item on a prime change order
    question: What amount and quantity is assigned to one line item on a prime change order?
  phrasing_ops: 12
  slug: procore-line-item-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Line Item Type Categories API from Procore — 1 operation(s) for line item type categories.
  name: Procore Line Item Type Categories API
  phrasing_intents:
  - id: listLineItemTypeCategories
    intent: List cost type categories
    question: What cost type categories exist in my company?
  phrasing_ops: 1
  slug: procore-line-item-type-categories-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Line Item Types API from Procore — 3 operation(s) for line item types.
  name: Procore Line Item Types API
  phrasing_intents:
  - id: listLineItemTypes
    intent: List line item types
    question: What line item types are defined in my Procore project?
  - id: createLineItemType
    intent: Create a line item type
    question: How do I add a new L2 labor line item type?
  - id: showLineItemType
    intent: Get a line item type
    question: What details are stored for one line item type?
  - id: updateLineItemType
    intent: Update a line item type
    question: How do I rename an existing line item type?
  - id: syncLineItemTypes
    intent: Create or update many line item types
    question: Can I bulk create or update line item types in one call?
  phrasing_ops: 5
  slug: procore-line-item-types-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Line Items API from Procore — 5 operation(s) for line items.
  name: Procore Line Items API
  phrasing_intents:
  - id: createCommitmentChangeOrderLineItem
    intent: Add a line item to a commitment change order
    question: How do I add a line item to a commitment change order?
  - id: listCommitmentChangeOrderLineItems
    intent: List line items on a commitment change order
    question: What line items are on a commitment change order?
  - id: createCommitmentContractLineItem
    intent: Add a line item to a commitment contract
    question: How do I add a line item to a commitment contract?
  - id: listCommitmentContractLineItems
    intent: List line items on a commitment contract
    question: What line items are on a commitment contract?
  - id: createPrimeChangeOrderLineItem
    intent: Add a line item to a prime change order
    question: How do I add a line item to a prime change order so it can be paid on?
  - id: listPrimeChangeOrderLineItems
    intent: List line items on a prime change order
    question: What line items are on a prime change order?
  - id: createPrimeContractLineItem2
    intent: Add a line item to a prime contract
    question: How do I add a line item to a prime contract that is billable?
  - id: listPrimeContractLineItems2
    intent: List line items on a prime contract
    question: What line items are on a prime contract?
  phrasing_ops: 9
  slug: procore-line-items-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Links API from Procore — 7 operation(s) for links.
  name: Procore Links API
  phrasing_intents:
  - id: listLinks
    intent: List the old Project Home Links (deprecated)
    question: How do I list the Project Home Links on a project with the deprecated v1.0 endpoint?
  - id: createLink
    intent: Create a Project Home Link (deprecated)
    question: How do I add a new Project Home Link to a project with the deprecated v1.0 endpoint?
  - id: showLink
    intent: Get a Project Home Link (deprecated)
    question: How do I view one Project Home Link on a project with the deprecated v1.0 endpoint?
  - id: updateLink
    intent: Update a Project Home Link (deprecated)
    question: How do I change an existing Project Home Link with the deprecated v1.0 endpoint?
  - id: deleteLink
    intent: Delete a Project Home Link to the recycle bin (deprecated)
    question: How do I send a Project Home Link to the recycle bin with the deprecated v1.0 endpoint?
  - id: listRecycledLinks
    intent: List recycled Project Home Links (deprecated)
    question: How do I list Project Home Links in the recycle bin with the deprecated v1.0 endpoint?
  - id: retrieveRecycledLink
    intent: Restore a recycled Project Home Link (deprecated)
    question: How do I restore a Project Home Link from the recycle bin with the deprecated v1.0 endpoint?
  - id: listProjectLinks
    intent: List a project's Home Links (v2.0)
    question: How do I list the Home Links on a project with the v2.0 endpoint?
  phrasing_ops: 10
  slug: procore-links-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Locations API from Procore — 6 operation(s) for locations.
  name: Procore Locations API
  phrasing_intents:
  - id: listLocations
    intent: List a project's locations
    question: What locations are set up on a project?
  - id: createLocation
    intent: Create a location on a project
    question: How do I add a new location to a project?
  - id: showLocation
    intent: Get a location's details
    question: What are the details of a specific location?
  - id: updateLocation
    intent: Update a location
    question: How do I rename or change a location's details?
  - id: deleteLocation
    intent: Delete a location
    question: How do I delete a location from a project?
  - id: listProjectLocations
    intent: List a project's locations with filters
    question: Can I find a location by its code or name?
  - id: createLocationAdmin
    intent: Create a location as a project admin
    question: Can an admin create a location bypassing the disable dynamic creation setting?
  - id: showProjectLocation
    intent: Get one location by ID
    question: How do I fetch a single location by its ID?
  phrasing_ops: 12
  slug: procore-locations-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Lookaheads API from Procore — 6 operation(s) for lookaheads.
  name: Procore Lookaheads API
  phrasing_intents:
  - id: createLookaheadTask
    intent: Add a lookahead task to the schedule
    question: How do I add a task to a project's lookahead schedule?
  - id: updateLookaheadTask
    intent: Update a lookahead task
    question: How do I edit an existing lookahead task?
  - id: deleteLookaheadTask
    intent: Delete a lookahead task from the schedule
    question: How do I remove a task from a project's lookahead schedule?
  - id: listLookaheads
    intent: List lookahead tasks in a project
    question: What lookahead tasks are on a project's schedule?
  - id: createLookahead
    intent: Create a lookahead for a project
    question: How do I create a lookahead for a project?
  - id: showLookahead
    intent: Get a lookahead
    question: What are the details of one lookahead?
  - id: deleteLookahead
    intent: Delete a lookahead
    question: How do I delete a lookahead from a project?
  - id: listLookaheads2
    intent: List lookaheads (v1.1)
    question: Which lookaheads exist on a project's schedule (v1.1)?
  phrasing_ops: 11
  slug: procore-lookaheads-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Maintenance Logs Attachments API from Procore — 1 operation(s) for maintenance logs attachments.
  name: Procore Maintenance Logs Attachments API
  phrasing_intents:
  - id: listAllMaintenanceLogsAttachment
    intent: List attachments on a maintenance log
    question: What documents are attached to a piece of equipment's maintenance log?
  phrasing_ops: 1
  slug: procore-maintenance-logs-attachments-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Make API from Procore — 3 operation(s) for make.
  name: Procore Make API
  phrasing_intents:
  - id: getAllEquipmentMakes
    intent: List equipment makes in a project
    question: What makes of equipment are registered on a project?
  - id: createEquipmentMake
    intent: Add an equipment make to a project
    question: How do I add a new equipment make to a project?
  - id: getAllEquipmentMakes_1
    intent: List equipment makes for a company
    question: Which equipment makes exist company-wide?
  - id: createEquipmentMake_1
    intent: Add a company-wide equipment make
    question: How do I add a make that applies across all projects?
  - id: deleteEquipmentMake
    intent: Remove an equipment make from a company
    question: How do I remove an equipment make from a company?
  - id: updateEquipmentMake
    intent: Update a company equipment make
    question: Can I rename an existing equipment make or deactivate it?
  phrasing_ops: 6
  slug: procore-make-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Managed Equipment API from Procore — 13 operation(s) for managed equipment.
  name: Procore Managed Equipment API
  phrasing_intents:
  - id: listAllEquipment
    intent: List company-owned managed equipment
    question: What equipment does my company own, and where is each piece?
  - id: createEquipment2
    intent: Add a piece of company-owned equipment
    question: How do I add a new piece of equipment to my company's managed equipment list?
  - id: searchAllEquipment
    intent: Search company-owned equipment
    question: Can I search company equipment by keyword?
  - id: setupManagedEquipmentTaxonomy
    intent: Import equipment taxonomy dependents
    question: How do I import equipment categories, types and makes for company equipment?
  - id: showEquipment
    intent: Get a company-owned equipment record
    question: What are the details of one piece of company equipment?
  - id: updateEquipment2
    intent: Update a company-owned equipment record
    question: Can I change the details of a company-owned machine?
  - id: deleteEquipment
    intent: Delete a company-owned equipment record
    question: How do I remove a piece of equipment from my company's managed equipment list?
  - id: retrieveEquipment
    intent: Restore a deleted company-owned equipment record
    question: How do I bring back a piece of equipment I deleted from my company's list?
  phrasing_ops: 19
  slug: procore-managed-equipment-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Managed Equipment Attachment API from Procore — 2 operation(s) for managed equipment attachment.
  name: Procore Managed Equipment Attachment API
  phrasing_intents:
  - id: deleteManagedEquipmentAttachment
    intent: Delete an attachment from managed equipment
    question: How do I remove a photo from a tracked piece of equipment?
  - id: bulkDeleteManagedEquipmentAttachment
    intent: Bulk delete managed equipment attachments
    question: Can I delete several attachments on a managed equipment in one request?
  phrasing_ops: 2
  slug: procore-managed-equipment-attachment-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Managed Equipment Maintenance Log Attachment API from Procore — 2 operation(s) for managed equipment maintenance log attachment.
  name: Procore Managed Equipment Maintenance Log Attachment API
  phrasing_intents:
  - id: showAnIndividualManagedEquipmentMaintenanceLogAttachment
    intent: Get one maintenance log attachment
    question: Can I fetch a single photo attached to a managed equipment maintenance log?
  - id: deleteManagedEquipmentMaintenanceLogAttachment
    intent: Delete one maintenance log attachment
    question: How do I remove a single photo from a managed equipment maintenance log?
  - id: bulkDeleteManagedEquipmentMaintenanceLogAttachments
    intent: Delete several maintenance log attachments at once
    question: Can I delete many photos from a maintenance log in one request?
  phrasing_ops: 3
  slug: procore-managed-equipment-maintenance-log-attachment-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Managed Equipment Make API from Procore — 1 operation(s) for managed equipment make.
  name: Procore Managed Equipment Make API
  phrasing_intents:
  - id: listAllEquipmentMakes
    intent: List equipment makes
    question: What equipment makes are configured for my company?
  - id: createAnEquipmentMake
    intent: Create an equipment make
    question: How do I add a new equipment make to my company?
  phrasing_ops: 2
  slug: procore-managed-equipment-make-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Managed Equipment User Permissions API from Procore — 1 operation(s) for managed equipment user permissions.
  name: Procore Managed Equipment User Permissions API
  phrasing_intents:
  - id: updateUserPermission
    intent: Update a managed equipment user permission
    question: How do I change a user's access level to managed equipment?
  phrasing_ops: 1
  slug: procore-managed-equipment-user-permissions-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Manpower Logs API from Procore — 5 operation(s) for manpower logs.
  name: Procore Manpower Logs API
  phrasing_intents:
  - id: listManpowerLogsContactOptions
    intent: List contacts assignable to manpower logs
    question: Which contacts can I assign to a new manpower log on this project?
  - id: getTotalWorkersAndManHours
    intent: Get total workers and man hours for a date range
    question: How many workers and man hours were logged on a project between two dates?
  - id: listManpowerLogs
    intent: List manpower logs for a project
    question: What manpower logs were approved on the current date?
  - id: createManpowerLog
    intent: Create a manpower log
    question: How do I record the number of workers and hours on a construction site each day?
  - id: showManpowerLogs
    intent: Get a manpower log
    question: What does one manpower log contain?
  - id: updateManpowerLog
    intent: Update a manpower log
    question: Can I correct the number of workers on a manpower log after creating it?
  - id: deleteManpowerLog
    intent: Delete a manpower log
    question: How do I remove a manpower log I recorded by mistake?
  - id: listManpowerLogsVendorOptions
    intent: List vendors assignable to manpower logs
    question: Which vendors can I assign to a new manpower log?
  phrasing_ops: 8
  slug: procore-manpower-logs-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Manual Forecast Line Items API from Procore — 2 operation(s) for manual forecast line items.
  name: Procore Manual Forecast Line Items API
  phrasing_intents:
  - id: listManualForecastLineItems
    intent: List manual forecast line items
    question: What labor and material forecast line items have been entered manually on a project?
  - id: createAManualForecastLineItem
    intent: Create a manual forecast line item
    question: How do I add a manual forecast line item to a budget line item?
  - id: updateAManualForecastLineItem
    intent: Update a manual forecast line item
    question: Can I change the quantity or unit cost on a manual forecast line item?
  - id: deleteAManualForecastLineItem
    intent: Delete a manual forecast line item
    question: How do I remove a manual forecast line item from a budget line item?
  phrasing_ops: 4
  slug: procore-manual-forecast-line-items-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The markup-copy-controller API from Procore — 1 operation(s) for markup-copy-controller.
  name: Procore Markup Copy Controller API
  phrasing_intents:
  - id: copyMarkups
    intent: Copy markups from one document to another
    question: How do I copy all public markups from a source document to a target document?
  phrasing_ops: 1
  slug: procore-markup-copy-controller-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The markup-indicator-v-2-controller API from Procore — 2 operation(s) for markup-indicator-v-2-controller.
  name: Procore Markup Indicator V 2 Controller API
  phrasing_intents:
  - id: getCompanyMarkupIndicator
    intent: Get markup indicators for company items
    question: Which items in my company have public markup?
  - id: getProjectMarkupIndicator
    intent: Get markup indicators for project items
    question: Can I get markup indicators for items in one project?
  phrasing_ops: 2
  slug: procore-markup-indicator-v-2-controller-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The markup-retrieval-v-2-controller API from Procore — 1 operation(s) for markup-retrieval-v-2-controller.
  name: Procore Markup Retrieval V 2 Controller API
  phrasing_intents:
  - id: getMarkupsByGroups
    intent: Get markups for viewer document groups
    question: How do I pull markups for specific group IDs on a viewer document?
  phrasing_ops: 1
  slug: procore-markup-retrieval-v-2-controller-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The markup-save-controller API from Procore — 3 operation(s) for markup-save-controller.
  name: Procore Markup Save Controller API
  phrasing_intents:
  - id: moveMarkupsToNewGroup_1
    intent: Move markups into a new group
    question: Can I move markups from one group to a new group on the same layer?
  - id: getStamp_1
    intent: Get a markup's stamp
    question: What stamp is applied to a specific markup on a drawing?
  - id: modifyMarkups_1
    intent: Edit markups on a document
    question: How do I update existing markups on a drawing in Procore?
  - id: saveMarkups_1
    intent: Save new or update markups
    question: How do I draw a new markups on a drawing and save it?
  - id: deleteMarkups_1
    intent: Delete markups from a document
    question: How do I remove markups from a drawing?
  phrasing_ops: 5
  slug: procore-markup-save-controller-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The markup-stamp-controller API from Procore — 2 operation(s) for markup-stamp-controller.
  name: Procore Markup Stamp Controller API
  phrasing_intents:
  - id: getStamps_2
    intent: List stamps on viewer documents
    question: What stamps have been placed on viewer documents in a project?
  - id: saveStamp_2
    intent: Place a stamp on a viewer document
    question: How do I stamp a drawing or document in the viewer?
  - id: deleteStamp_2
    intent: Remove a stamp from a viewer document
    question: Can I remove a stamp I placed on a viewer document?
  phrasing_ops: 3
  slug: procore-markup-stamp-controller-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The markup-stamp-v-2-controller API from Procore — 2 operation(s) for markup-stamp-v-2-controller.
  name: Procore Markup Stamp V 2 Controller API
  phrasing_intents:
  - id: updateStamp_1
    intent: Update a stamp on a viewer document
    question: How do I change the text or background color on a stamp in a drawing?
  - id: deleteStamp_1
    intent: Delete a stamp from a viewer document
    question: How do I remove a stamp from a drawing?
  - id: getStamps_1
    intent: List stamps on viewer documents
    question: What stamps have been saved on a project's drawings?
  - id: saveStamp_1
    intent: Save a new stamp on a viewer document
    question: How do I save a reusable red X stamp for drawings?
  phrasing_ops: 4
  slug: procore-markup-stamp-v-2-controller-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The markup-stamp-v-2-dot-1-controller API from Procore — 2 operation(s) for markup-stamp-v-2-dot-1-controller.
  name: Procore Markup Stamp V 2 Dot 1 Controller API
  phrasing_intents:
  - id: updateStamp
    intent: Update a stamp on a viewer document
    question: How do I change the text or color of an existing stamp on a viewer document?
  - id: deleteStamp
    intent: Delete a stamp from a viewer document
    question: How do I remove a stamp from a viewer document?
  - id: getStamps
    intent: List stamps on a viewer document
    question: What stamps are saved on a viewer document?
  - id: saveStamp
    intent: Save a new stamp on a viewer document
    question: How do I add a new stamp to a viewer document?
  phrasing_ops: 4
  slug: procore-markup-stamp-v-2-dot-1-controller-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The markup-v-2-controller API from Procore — 3 operation(s) for markup-v-2-controller.
  name: Procore Markup V 2 Controller API
  phrasing_intents:
  - id: moveMarkupsToNewGroup
    intent: Create a markups group and move markups into it
    question: How do I group marked-up items on a drawing together?
  - id: getStamp
    intent: Get a markup's stamp image
    question: Where do I download the stamp image of a markup?
  - id: modifyMarkups
    intent: Edit existing markups on a viewer document
    question: How do I update the details of markups already on a drawing?
  - id: saveMarkups
    intent: Save new markups on a viewer document
    question: How do I draw new markups on a viewer document?
  - id: deleteMarkups
    intent: Delete markups from a viewer document
    question: How do I remove markups from a viewer document?
  phrasing_ops: 5
  slug: procore-markup-v-2-controller-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Material API from Procore — 5 operation(s) for material.
  name: Procore Material API
  phrasing_intents:
  - id: listMaterials
    intent: List materials in a project
    question: What materials are on my project?
  - id: createMaterial
    intent: Create a material entry
    question: How do I add a new material to a project?
  - id: bulkDeleteMaterials
    intent: Delete several materials at once
    question: Can I delete multiple materials in one request?
  - id: bulkCreateMaterials
    intent: Create many materials at once
    question: Can I add a batch of materials to a project in one call?
  - id: bulkUpdateMaterials
    intent: Update many materials at once
    question: Can I edit several materials in a single request?
  - id: showMaterial
    intent: Get one material's details
    question: What are the details of a specific material?
  - id: updateMaterial
    intent: Update a material
    question: Can I change an existing material entry?
  - id: deleteMaterial
    intent: Delete a material
    question: How do I remove a single material from a project?
  phrasing_ops: 8
  slug: procore-material-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The MaterialRequirements API from Procore — 16 operation(s) for materialrequirements.
  name: Procore Material Requirements API
  phrasing_intents:
  - id: MaterialRequirements_PatchNeeds
    intent: Update a material requirements header
    question: How do I change the title or notes on a material requirements document?
  - id: MaterialRequirements_RecycleMaterialRequirement
    intent: Recycle a material requirements document
    question: How do I recycle a material requirements document?
  - id: MaterialRequirements_GetNeedsHeaderDetails
    intent: Get a material requirements header
    question: How do I see the title, notes and status of one material requirements document?
  - id: MaterialRequirements_AddAttachmentsToResource
    intent: Attach a file to a material requirement
    question: How do I attach a file to a material requirements document?
  - id: MaterialRequirements_DeleteAttachmentsFromResource
    intent: Remove attachments from a material requirement
    question: How do I remove files from a material requirements document?
  - id: MaterialRequirements_UpdateAttachmentOfResource
    intent: Rename or relabel an attachment on a material requirement
    question: How do I rename the file attached to a material requirements document?
  - id: MaterialRequirements_GetAllAttachmentsForResource
    intent: List attachments on a material requirement
    question: Which attachments are attached to a material requirements document?
  - id: MaterialRequirements_AddComment
    intent: Comment on a material requirements document
    question: How do I add a comment to a material requirements document?
  phrasing_ops: 22
  slug: procore-materialrequirements-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Materials API from Procore — 19 operation(s) for materials.
  name: Procore Materials API
  phrasing_intents:
  - id: Materials_UnassignSensors
    intent: Remove sensors from materials
    question: How do I stop sensor readings from reporting on certain materials?
  - id: Materials_RestoreMaterials
    intent: Restore materials from the recycle bin
    question: How do I bring back materials from the recycle bin?
  - id: Materials_SyncMaterials
    intent: Create or update materials from a list
    question: How do I bulk create or update materials from my own system?
  - id: Materials_RecycleMaterial
    intent: Recycle a single material
    question: How do I soft delete one material?
  - id: Materials_UpdateMaterialHeader
    intent: Update a material's name, description or category
    question: How do I rename a material or change its category?
  - id: Materials_GetMaterialDetails
    intent: Get a material's details
    question: What is the name, description and category of a material?
  - id: Materials_RecycleMaterials
    intent: Recycle many materials at once
    question: Can I soft delete several materials in one request?
  - id: Materials_AddAttachmentsToResource
    intent: Attach files to a material
    question: How do I attach a file to a material?
  phrasing_ops: 24
  slug: procore-materials-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Me API from Procore — 1 operation(s) for me.
  name: Procore Me API
  phrasing_intents:
  - id: showUserInfo
    intent: Get the authenticated user's profile
    question: Who am I logged in as in Procore?
  phrasing_ops: 1
  slug: procore-me-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Meeting Templates API from Procore — 2 operation(s) for meeting templates.
  name: Procore Meeting Templates API
  phrasing_intents:
  - id: listMeetingTemplates
    intent: List a company's meeting templates
    question: Which meeting templates are configured for my company?
  - id: showAMeetingTemplate
    intent: Get a meeting template with its agendas and attachments
    question: How do I fetch one meeting template along with its agendas and attachments?
  phrasing_ops: 2
  slug: procore-meeting-templates-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Meeting Topics API from Procore — 2 operation(s) for meeting topics.
  name: Procore Meeting Topics API
  phrasing_intents:
  - id: getTheMinutesAndDateCreatedForAllParentTopics
    intent: Get the minutes and creation date of a meeting topic
    question: What minutes were recorded for a meeting topic?
  - id: getTheMinutesAndDateCreatedForAllParentTopics2
    intent: List minutes and dates of a topic's parent topics
    question: What minutes were recorded on the parent topics of a meeting topic?
  phrasing_ops: 2
  slug: procore-meeting-topics-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Meetings API from Procore — 20 operation(s) for meetings.
  name: Procore Meetings API
  phrasing_intents:
  - id: createMeetingAttendeeRecord
    intent: Add a user to a meeting
    question: How do I add a specific user to a meeting?
  - id: updateMeetingAttendeeRecord
    intent: Update a meeting attendee record
    question: How do I change an attendee's status on a meeting?
  - id: deleteMeetingAttendeeRecord
    intent: Remove a user from a meeting
    question: How do I remove someone from a meeting?
  - id: listMeetingCategories
    intent: List categories of a meeting
    question: What categories are set up for a meeting?
  - id: createMeetingCategory
    intent: Create a meeting category
    question: How do I add a new category to a meeting?
  - id: updateMeetingCategory
    intent: Update a meeting category
    question: How do I rename a meeting category?
  - id: getTheMinutesAndDateCreatedForAllParentTopics
    intent: Get meeting topic minutes and created date
    question: When were the minutes written for a meeting topic's parent topics?
  - id: createMeetingTopic
    intent: Create a meeting topic
    question: How do I add a new topic to a meeting?
  phrasing_ops: 29
  slug: procore-meetings-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Minutes API from Procore — 2 operation(s) for minutes.
  name: Procore Minutes API
  phrasing_intents:
  - id: getTheMinutesAndDateCreatedForAllParentTopics
    intent: Get minutes for a meeting topic
    question: What did the attendees write down for a meeting topic?
  - id: getTheMinutesAndDateCreatedForAllParentTopics2
    intent: Get minutes for a topic in a project
    question: Can I get the minutes of a meeting topic within a project?
  phrasing_ops: 2
  slug: procore-minutes-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Model API from Procore — 3 operation(s) for model.
  name: Procore Model API
  phrasing_intents:
  - id: getAllEquipmentModels
    intent: List a project's equipment register models
    question: What equipment models are in a project's equipment register?
  - id: createEquipmentModel
    intent: Add an equipment model to a project
    question: How do I add a new equipment model to a project's register?
  - id: getAllEquipmentModels_1
    intent: List company-wide equipment models
    question: What equipment models exist across the whole company?
  - id: createEquipmentModel_1
    intent: Add a company equipment model
    question: How do I add a company-wide equipment model?
  - id: deleteEquipmentModel
    intent: Delete a company equipment model
    question: How do I remove an equipment model from the company?
  - id: updateEquipmentModel
    intent: Update a company equipment model
    question: How do I rename an equipment model company-wide?
  phrasing_ops: 6
  slug: procore-model-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Monitoring Resources API from Procore — 2 operation(s) for monitoring resources.
  name: Procore Monitoring Resources API
  phrasing_intents:
  - id: listMonitoringResources
    intent: List monitoring resources on a budget line
    question: What monitoring resources are set up on a project's budget line?
  - id: createMonitoringResource
    intent: Add a monitoring resource to a budget line
    question: How do I add a monitoring resource to a budget line item?
  - id: updateMonitoringResource
    intent: Update a monitoring resource
    question: How do I change an existing monitoring resource on a budget line?
  - id: deleteMonitoringResource
    intent: Delete a monitoring resource
    question: How do I remove a monitoring resource from a budget line?
  phrasing_ops: 4
  slug: procore-monitoring-resources-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  conformant_ops: 1
  description: The MPZ API from Procore — 1 operation(s) for mpz.
  name: Procore MPZ API
  phrasing_intents:
  - id: checkCompanyZone
    intent: Check the zone routing for a company
    question: Which zone is my company routed to and what URL should I use?
  phrasing_ops: 1
  slug: procore-mpz-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Note API from Procore — 4 operation(s) for note.
  name: Procore Note API
  phrasing_intents:
  - id: Note_CreateNote2
    intent: Add a note to a BidBoard project
    question: How do I add a note to a BidBoard project?
  - id: Note_GetNotes2
    intent: List notes on a BidBoard project
    question: What notes have been added to a BidBoard project?
  - id: Note_UpdateNote2
    intent: Edit a note on a BidBoard project
    question: Can I edit a note on a BidBoard project?
  - id: Note_DeleteNote2
    intent: Delete a note from a BidBoard project
    question: How do I remove a note from a BidBoard project?
  - id: Note_GetNote2
    intent: Get a note on a BidBoard project
    question: Can I read one note from a BidBoard project?
  - id: Note_CreateNote
    intent: Add an estimating note to a project
    question: How do I add an estimate note to a project?
  - id: Note_GetNotes
    intent: List estimating notes in a project
    question: What estimating notes have been added to a project?
  - id: Note_UpdateNote
    intent: Edit an estimating note on a project
    question: How do I edit the text of an estimating note?
  phrasing_ops: 10
  slug: procore-note-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Notes Logs API from Procore — 2 operation(s) for notes logs.
  name: Procore Notes Logs API
  phrasing_intents:
  - id: listNotesLogs
    intent: List daily notes logs
    question: What notes logs were approved today on a project?
  - id: createNotesLog
    intent: Create a notes log
    question: How do I add a notes log to a project?
  - id: showNotesLogs
    intent: Get a notes log
    question: What does one notes log on a project contain?
  - id: updateNotesLog
    intent: Update a notes log
    question: How do I edit an existing notes log?
  - id: deleteNotesLog
    intent: Delete a notes log
    question: How do I delete a notes log from a project?
  phrasing_ops: 5
  slug: procore-notes-logs-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Observation Assignee Options API from Procore — 1 operation(s) for observation assignee options.
  name: Procore Observation Assignee Options API
  phrasing_intents:
  - id: listObservationAssigneeOptions
    intent: List users I can assign to observations
    question: Who can I assign to an observation on my project?
  phrasing_ops: 1
  slug: procore-observation-assignee-options-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Observations API from Procore — 17 operation(s) for observations.
  name: Procore Observations API
  phrasing_intents:
  - id: listObservationCategoryConfigurableFieldSets
    intent: List configurable field sets for observations
    question: What configurable fields can I attach to observations in a project?
  - id: listObservationDefaultDistributionMembers
    intent: List users on the default observation distribution list
    question: Who is on the default distribution list for observations?
  - id: getObservationItemPdfUrl
    intent: Generate a PDF download link for an observation item
    question: How do I get a PDF of an observation item?
  - id: listObservationItemResponseLogs
    intent: List response logs for an observation item
    question: What comments and status changes have been logged on an observation?
  - id: createObservationItemResponseLog
    intent: Add a comment or status change to an observation
    question: How do I comment on an observation and notify its distribution list?
  - id: listObservationItems
    intent: List observations in a project
    question: What observations exist on a construction project?
  - id: createObservationItem
    intent: Create an observation item
    question: How do I create a new observation on a project?
  - id: sendUnsentObservationItems
    intent: Send pending observation notifications
    question: How do I send the observation notifications that haven't gone out yet?
  phrasing_ops: 20
  slug: procore-observations-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Open Items API from Procore — 2 operation(s) for open items.
  name: Procore Open Items API
  phrasing_intents:
  - id: getOpenItemsStatistics
    intent: Get open items statistics for a project
    question: How many open items are there across all users on a project?
  - id: getMyOpenItemsStatistics
    intent: Get my open items for a project
    question: How many open items do I have on a project?
  phrasing_ops: 2
  slug: procore-open-items-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Operations API from Procore — 2 operation(s) for operations.
  name: Procore Operations API
  phrasing_intents:
  - id: listOperations
    intent: List a company's asynchronous operations
    question: How do I see all the background operations my company is running?
  - id: getOperationDetails
    intent: Get details of an asynchronous operation
    question: How do I check the status of one background operation?
  phrasing_ops: 2
  slug: procore-operations-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The pages-edit-v-2-controller API from Procore — 3 operation(s) for pages-edit-v-2-controller.
  name: Procore Pages Edit V 2 Controller API
  phrasing_intents:
  - id: editPages
    intent: Apply page edits to a document
    question: How do I rotate, insert or delete pages in a drawing through the API?
  - id: editStatus
    intent: Check a page edit operation
    question: Has my page edit finished?
  - id: editVersion
    intent: Get the edit version of a document
    question: What is the current document_edit_version for a file?
  phrasing_ops: 3
  slug: procore-pages-edit-v-2-controller-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Payment Application (Owner Invoice) API from Procore — 3 operation(s) for payment application (owner invoice).
  name: Procore Payment Application (Owner Invoice) API
  phrasing_intents:
  - id: updatePaymentApplicationOwnerInvoiceLineItemForPrimeContract
    intent: Update a line item on an owner invoice
    question: How do I change a line item on a prime contract owner invoice?
  - id: updatePaymentApplicationOwnerInvoiceMarkupLineItemForPrimeContract
    intent: Edit a prime contract owner invoice markup line
    question: Can I change the markup percentage on a prime contract owner invoice line?
  - id: updatePaymentApplicationOwnerInvoiceForPrimeContract
    intent: Update a prime contract owner invoice
    question: How do I update an owner invoice on a prime contract?
  phrasing_ops: 3
  slug: procore-payment-application-owner-invoice-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Payment Applications (Owner Invoices) API from Procore — 3 operation(s) for payment applications (owner invoices).
  name: Procore Payment Applications (Owner Invoices) API
  phrasing_intents:
  - id: listPaymentApplicationsOwnerInvoicesForAProject
    intent: List owner invoices on a project
    question: What owner invoices have been issued on a project?
  - id: showPaymentApplicationOwnerInvoice
    intent: Get an owner invoice
    question: How do I view one owner invoice on a project?
  - id: deleteAPaymentApplicationOwnerInvoice
    intent: Delete an owner invoice
    question: Can I delete an owner invoice from a project?
  - id: createPaymentApplicationOwnerInvoiceForPrimeContract
    intent: Create an owner invoice on a prime contract
    question: How do I issue a new owner invoice on a prime contract?
  - id: listPaymentApplicationsOwnerInvoicesForPrimeContract
    intent: List owner invoices on a prime contract
    question: Which owner invoices are on a prime contract?
  phrasing_ops: 5
  slug: procore-payment-applications-owner-invoices-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Payment Readiness API from Procore — 2 operation(s) for payment readiness.
  name: Procore Payment Readiness API
  phrasing_intents:
  - id: listManualHoldsForAGivenInvoice
    intent: List manual holds on an invoice
    question: Which manual holds are on a specific invoice?
  - id: createAManualHoldForAGivenInvoice
    intent: Place a manual hold on an invoice
    question: How do I put a hold on an invoice until a dispute is resolved?
  - id: updateAManualHold
    intent: Update a manual hold
    question: Can I change the reason on a hold I already placed?
  phrasing_ops: 3
  slug: procore-payment-readiness-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Payment Terms API from Procore — 2 operation(s) for payment terms.
  name: Procore Payment Terms API
  phrasing_intents:
  - id: listPaymentTerms
    intent: List company payment terms
    question: What payment terms are set up for my company?
  - id: showAPaymentTerm
    intent: Get one company payment term
    question: How do I look up a single payment term by id?
  phrasing_ops: 2
  slug: procore-payment-terms-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Payments API from Procore — 3 operation(s) for payments.
  name: Procore Payments API
  phrasing_intents:
  - id: listPaymentsSubtierWaivers
    intent: List waivers on a subcontractor's payment
    question: What waivers have been issued on a subcontractor's payment?
  - id: listPaymentsSubtiersForTheRequisition
    intent: List payment subtiers on a requisition
    question: Which payment subtiers are on a given requisition?
  - id: listPaymentsSubtiersForTheCommitment
    intent: List payment subtiers on a commitment
    question: What payment subtiers are attached to a commitment?
  phrasing_ops: 3
  slug: procore-payments-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The PDF Template Configs API from Procore — 2 operation(s) for pdf template configs.
  name: Procore PDF Template Configs API
  phrasing_intents:
  - id: listPdfTemplateConfigs
    intent: List PDF template configurations
    question: Which PDF templates are configured for my company?
  - id: returnAPdfTemplateConfig
    intent: Get one PDF template configuration
    question: What settings does a specific PDF template config have?
  - id: deletePdfTemplateConfig
    intent: Delete a PDF template configuration
    question: How do I delete a PDF template config?
  phrasing_ops: 3
  slug: procore-pdf-template-configs-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The permission-controller API from Procore — 1 operation(s) for permission-controller.
  name: Procore Permission Controller API
  phrasing_intents:
  - id: getPermissions_2
    intent: Get document markup permissions
    question: Who has permission to mark up a document in a project?
  phrasing_ops: 1
  slug: procore-permission-controller-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The permission-v-2-controller API from Procore — 1 operation(s) for permission-v-2-controller.
  name: Procore Permission V 2 Controller API
  phrasing_intents:
  - id: getPermissions_1
    intent: Get viewer document permissions
    question: Who has permission to view a document in a project?
  phrasing_ops: 1
  slug: procore-permission-v-2-controller-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Permissions API from Procore — 1 operation(s) for permissions.
  name: Procore Permissions API
  phrasing_intents:
  - id: showPermissionManifest
    intent: Get the permission manifest for a company or project
    question: What permissions does the current user have in a company or project?
  phrasing_ops: 1
  slug: procore-permissions-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The permissions-controller API from Procore — 1 operation(s) for permissions-controller.
  name: Procore Permissions Controller API
  phrasing_intents:
  - id: getPermissions2
    intent: List a user's App and Tool permissions
    question: Which App and Tool permissions does a user have in a company?
  phrasing_ops: 1
  slug: procore-permissions-controller-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Plan Revision Logs API from Procore — 2 operation(s) for plan revision logs.
  name: Procore Plan Revision Logs API
  phrasing_intents:
  - id: listPlanRevisionLogs
    intent: List daily plan revision logs
    question: What plan revisions were logged on a specific day?
  - id: createPlanRevisionLog
    intent: Log a plan revision
    question: How do I record that a plan was revised?
  - id: showPlanRevisionLogs
    intent: Get one plan revision log
    question: What does a single plan revision log contain?
  - id: updatePlanRevisionLog
    intent: Update a plan revision log
    question: Can I edit an existing plan revision log?
  - id: deletePlanRevisionLog
    intent: Delete a plan revision log
    question: How do I remove a plan revision log?
  phrasing_ops: 5
  slug: procore-plan-revision-logs-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Plan Template References API from Procore — 1 operation(s) for plan template references.
  name: Procore Plan Template References API
  phrasing_intents:
  - id: bulkCreatePlanTemplateReferences
    intent: Create plan template references in bulk
    question: Can I create several plan template references at once?
  phrasing_ops: 1
  slug: procore-plan-template-references-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Potential Change Orders API from Procore — 3 operation(s) for potential change orders.
  name: Procore Potential Change Orders API
  phrasing_intents:
  - id: syncPotentialChangeOrders
    intent: Create or update many potential change orders
    question: How do I bulk create or update potential change orders in a contract?
  - id: listPotentialChangeOrders
    intent: List potential change orders
    question: How do I find potential change orders on a project?
  - id: createPotentialChangeOrder
    intent: Create a potential change order
    question: How do I create a new potential change order?
  - id: showPotentialChangeOrders
    intent: Get a potential change order
    question: What are the details of one potential change order?
  - id: updatePotentialChangeOrder
    intent: Update a potential change order
    question: How do I edit an existing potential change order?
  phrasing_ops: 5
  slug: procore-potential-change-orders-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The pre-processing-v-2-controller API from Procore — 2 operation(s) for pre-processing-v-2-controller.
  name: Procore Pre Processing V 2 Controller API
  phrasing_intents:
  - id: getPreProcessedFileCompany
    intent: Get pre-processed file metadata for a company
    question: What does a company-level file pre-processor return for a document revision?
  - id: preProcessFileCompany
    intent: Pre-process a file at company scope
    question: Can I trigger pre-processing for a file without a project ID?
  - id: getPreProcessedFileProject
    intent: Get a file's pre-processed metadata
    question: Can I see the pre-processed metadata for a document in a project?
  - id: preProcessFileProject
    intent: Pre-process a file in a project
    question: How do I pre-process a file inside a project?
  phrasing_ops: 4
  slug: procore-pre-processing-v-2-controller-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Prime Change Order Batches API from Procore — 2 operation(s) for prime change order batches.
  name: Procore Prime Change Order Batches API
  phrasing_intents:
  - id: showAllPrimeChangeOrderBatches
    intent: List prime change order batches
    question: Which prime change order batches exist in a project?
  - id: createPrimeChangeOrderBatch
    intent: Create a prime change order batch
    question: How do I create a prime change order batch?
  - id: showPrimeChangeOrderBatch
    intent: Get a prime change order batch
    question: What are the details of one prime change order batch?
  - id: updatePrimeChangeOrderBatch
    intent: Update a prime change order batch
    question: How do I edit an existing prime change order batch?
  - id: deletePrimeChangeOrderBatch
    intent: Delete a prime change order batch
    question: How do I delete a prime change order batch?
  phrasing_ops: 5
  slug: procore-prime-change-order-batches-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Prime Change Order Rows API from Procore — 2 operation(s) for prime change order rows.
  name: Procore Prime Change Order Rows API
  phrasing_intents:
  - id: createCsvExportForPrimeChangeOrderRows
    intent: Export prime change order rows as CSV
    question: How do I export prime change order rows from a project to CSV?
  - id: checkCsvExportStatusForPrimeChangeOrderRows
    intent: Check a prime change order rows CSV export
    question: Has my prime change order rows CSV export finished?
  phrasing_ops: 2
  slug: procore-prime-change-order-rows-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Prime Change Orders API from Procore — 3 operation(s) for prime change orders.
  name: Procore Prime Change Orders API
  phrasing_intents:
  - id: showAllPrimeChangeOrders
    intent: List prime change orders
    question: What prime change orders exist in a project?
  - id: createPrimeChangeOrder
    intent: Create a prime change order
    question: How do I create a prime change order for a subcontractor?
  - id: showPrimeChangeOrder
    intent: Get a prime change order
    question: What are the details of one prime change order?
  - id: updatePrimeChangeOrder
    intent: Update a prime change order
    question: How do I edit an existing prime change order?
  - id: deletePrimeChangeOrder
    intent: Delete a prime change order
    question: How do I delete a prime change order?
  - id: createPdfExportForAPrimeChangeOrder
    intent: Export a prime change order as a PDF
    question: How do I generate a PDF of a prime change order?
  - id: checkPdfGenerationStatus5
    intent: Check a prime change order PDF export
    question: Has the PDF for a prime change order finished generating?
  phrasing_ops: 7
  slug: procore-prime-change-orders-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Prime Change Orders Batches API from Procore — 1 operation(s) for prime change orders batches.
  name: Procore Prime Change Orders Batches API
  phrasing_intents:
  - id: createPdfExportForAPrimeChangeOrderBatch
    intent: Export a prime change order batch as PDF
    question: How do I export a prime change order batch as a PDF?
  - id: checkPdfGenerationStatus4
    intent: Check a prime change order batch PDF
    question: Has the PDF for my prime change order batch finished generating?
  phrasing_ops: 2
  slug: procore-prime-change-orders-batches-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Prime Contract API from Procore — 4 operation(s) for prime contract.
  name: Procore Prime Contract API
  phrasing_intents:
  - id: updatePotentialChangeOrderLineItem
    intent: Update a potential change order line item
    question: Can I change the amount on a potential change order line item?
  - id: listPrimeContractLineItems
    intent: List a prime contract's line items
    question: Which line items are in a prime contract?
  - id: createPrimeContractLineItem
    intent: Add a line item to a prime contract
    question: How do I add a new line item to a prime contract?
  - id: showPrimeContractLineItem
    intent: Get a prime contract line item
    question: What are the details of one line item on a prime contract?
  - id: updatePrimeContractLineItem
    intent: Update a prime contract line item
    question: Can I change an existing line item on a prime contract?
  - id: deleteAPrimeContractLineItem
    intent: Delete a prime contract line item
    question: Can I remove a line item from a prime contract?
  - id: syncPrimeContractLineItems
    intent: Sync prime contract line items
    question: Can I sync prime contract line items with a project in one request?
  phrasing_ops: 7
  slug: procore-prime-contract-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Prime Contract Summary API from Procore — 1 operation(s) for prime contract summary.
  name: Procore Prime Contract Summary API
  phrasing_intents:
  - id: showPrimeContractSummary
    intent: Summarize a prime contract's change orders and invoicing
    question: How much has been invoiced and paid on a prime contract?
  phrasing_ops: 1
  slug: procore-prime-contract-summary-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Prime Contracts API from Procore — 8 operation(s) for prime contracts.
  name: Procore Prime Contracts API
  phrasing_intents:
  - id: showPotentialChangeOrderLineItem
    intent: Get a line item on a potential change order
    question: How do I see the line items on a potential change order?
  - id: deletePotentialChangeOrderLineItem
    intent: Delete a line item from a potential change order
    question: How do I remove a line item from a potential change order?
  - id: listPrimeContractAttachments
    intent: List attachments on a prime contract
    question: Which attachments are attached to a prime contract?
  - id: listAllPrimeContracts
    intent: List prime contracts (legacy v1.0)
    question: What prime contracts exist for a project using the legacy v1.0 endpoint?
  - id: showFirstPrimeContract
    intent: Get the first prime contract for a project
    question: What is the first prime contract created for a project?
  - id: createPrimeContract
    intent: Create a prime contract for a project
    question: How do I create a prime contract for a project?
  - id: showPrimeContract
    intent: Get a prime contract (legacy v1.0)
    question: What are the details of a prime contract using the legacy v1.0 endpoint?
  - id: updatePrimeContract
    intent: Update an existing prime contract
    question: How do I edit an existing prime contract using the v1.0 endpoint?
  phrasing_ops: 16
  slug: procore-prime-contracts-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Productivity Logs API from Procore — 2 operation(s) for productivity logs.
  name: Procore Productivity Logs API
  phrasing_intents:
  - id: listProductivityLogs
    intent: List daily productivity logs
    question: How do I pull daily productivity logs for a project?
  - id: createProductivityLog
    intent: Create a daily productivity log
    question: How do I record daily productivity hours on a project?
  - id: showProductivityLogs
    intent: Get one daily productivity log
    question: How do I view a single productivity log?
  - id: updateProductivityLog
    intent: Update a daily productivity log
    question: How do I edit an existing productivity log?
  - id: deleteProductivityLog
    intent: Delete a daily productivity log
    question: How do I delete a productivity log?
  phrasing_ops: 5
  slug: procore-productivity-logs-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Programs API from Procore — 2 operation(s) for programs.
  name: Procore Programs API
  phrasing_intents:
  - id: listPrograms
    intent: List a company's programs
    question: What programs exist for a company?
  - id: createProgram
    intent: Create a program
    question: How do I create a new program for a company?
  - id: showProgram
    intent: Get a program
    question: What are the details of a specific program?
  - id: updateProgram
    intent: Update a program
    question: How do I change a program's details?
  - id: deleteProgram
    intent: Delete a program
    question: How do I delete a program?
  phrasing_ops: 5
  slug: procore-programs-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Project Action Plan Template Approvers API from Procore — 6 operation(s) for project action plan template approvers.
  name: Procore Project Action Plan Template Approvers API
  phrasing_intents:
  - id: listActionPlanTemplateApprovers
    intent: List action plan template approvers
    question: Who is set up as an approver on a project's action plan template?
  - id: createActionPlanTemplateApprover
    intent: Add an approver to an action plan template
    question: How do I add a new approver to an action plan template?
  - id: showActionPlanTemplateApprover
    intent: Get an action plan template approver
    question: What role and user does a specific action plan template approver have?
  - id: deleteActionPlanTemplateApprover
    intent: Remove an action plan template approver
    question: How do I remove an approver from an action plan template?
  - id: bulkCreateActionPlanTemplateApprovers
    intent: Add several approvers to an action plan template
    question: Can I add many approvers to an action plan template in one call?
  - id: bulkDestroyActionPlanTemplateApprovers
    intent: Remove several action plan template approvers
    question: Can I remove multiple action plan template approvers at once?
  - id: listRecycledActionPlanTemplateApprovers
    intent: List recycled action plan template approvers
    question: Which template approvers were deleted from an action plan template?
  - id: showRecycledActionPlanTemplateApprover
    intent: Get a deleted action plan template approver
    question: Can I retrieve one approver from the recycle bin by its ID?
  phrasing_ops: 8
  slug: procore-project-action-plan-template-approvers-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Project Action Plan Template Items API from Procore — 2 operation(s) for project action plan template items.
  name: Procore Project Action Plan Template Items API
  phrasing_intents:
  - id: listProjectActionPlanTemplateItems
    intent: List action plan template items
    question: What action plan items are in a project's action plan template?
  - id: createACopyOfTheActionPlanTemplateItemInTheItemSSection2
    intent: Copy an action plan template item into its section
    question: How do I duplicate an action plan template item into the section it belongs to?
  phrasing_ops: 2
  slug: procore-project-action-plan-template-items-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Project Action Plan Template Receivers API from Procore — 6 operation(s) for project action plan template receivers.
  name: Procore Project Action Plan Template Receivers API
  phrasing_intents:
  - id: listActionPlanTemplateReceivers
    intent: List action plan template receivers
    question: Which users are set up as receivers for an action plan template?
  - id: createActionPlanTemplateReceiver
    intent: Add a receiver to an action plan template
    question: How do I add someone as a receiver on an action plan template?
  - id: showActionPlanTemplateReceiver
    intent: Get an action plan template receiver
    question: Who is a specific action plan template receiver?
  - id: deleteActionPlanTemplateReceiver
    intent: Remove an action plan template receiver
    question: How do I remove a receiver from an action plan template?
  - id: bulkCreateActionPlanTemplateReceivers
    intent: Add several receivers to an action plan template
    question: Can I add many receivers to an action plan template at once?
  - id: bulkDestroyActionPlanTemplateReceivers
    intent: Remove several action plan template receivers
    question: Can I delete several action plan template receivers at once?
  - id: listRecycledActionPlanTemplateReceivers
    intent: List deleted action plan template receivers
    question: Which action plan template receivers were deleted from a project?
  - id: showRecycledActionPlanTemplateReceiver
    intent: Get a plan template receiver from the recycle bin
    question: Can I view an action plan template receiver I deleted and moved to the recycle bin?
  phrasing_ops: 8
  slug: procore-project-action-plan-template-receivers-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Project Action Plan Template Reference API from Procore — 1 operation(s) for project action plan template reference.
  name: Procore Project Action Plan Template Reference API
  phrasing_intents:
  - id: deleteProjectActionPlanTemplateReference
    intent: Delete an action plan template reference
    question: How do I remove a template reference from a project's action plans?
  phrasing_ops: 1
  slug: procore-project-action-plan-template-reference-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Project Action Plan Template References API from Procore — 4 operation(s) for project action plan template references.
  name: Procore Project Action Plan Template References API
  phrasing_intents:
  - id: listProjectActionPlanTemplateReferences
    intent: List a project's action plan template references
    question: Which action plan template references are attached to a project?
  - id: createProjectActionPlanTemplateReference
    intent: Attach an action plan template reference to a project
    question: How do I add an action plan template reference to a project?
  - id: showProjectActionPlanTemplateReference
    intent: View an action plan template reference
    question: What does one action plan template reference on a project contain?
  - id: listRecycledProjectActionPlanTemplateReferences
    intent: List recycled action plan template references
    question: Which action plan template references have been deleted from a Procore project and are sitting in the recycle bin?
  - id: showRecycledProjectActionPlanTemplateReference
    intent: Get a recycled action plan template reference
    question: What does a single recycled action plan item in my project contain?
  phrasing_ops: 5
  slug: procore-project-action-plan-template-references-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Project Action Plan Template Sections API from Procore — 2 operation(s) for project action plan template sections.
  name: Procore Project Action Plan Template Sections API
  phrasing_intents:
  - id: listProjectActionPlanTemplateSections
    intent: List action plan sections in a template
    question: What action plan sections are in a template?
  - id: createACopyOfTheActionPlanTemplateSectionInTheSectionSTemplate2
    intent: Copy a section into a template
    question: How do I copy an action plan section into a template?
  phrasing_ops: 2
  slug: procore-project-action-plan-template-sections-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Project Action Plan Template Test Record Requests API from Procore — 1 operation(s) for project action plan template test record requests.
  name: Procore Project Action Plan Template Test Record Requests API
  phrasing_intents:
  - id: listProjectActionPlanTemplateTestRecordRequests
    intent: List action plan test record requests
    question: Which test record requests have been made for an action plan template item?
  phrasing_ops: 1
  slug: procore-project-action-plan-template-test-record-requests-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Project Action Plan Templates API from Procore — 1 operation(s) for project action plan templates.
  name: Procore Project Action Plan Templates API
  phrasing_intents:
  - id: listOfProjectActionPlanTemplates
    intent: List action plan templates
    question: What action plan templates are available for a project?
  phrasing_ops: 1
  slug: procore-project-action-plan-templates-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Project API from Procore — 5 operation(s) for project.
  name: Procore Project API
  phrasing_intents:
  - id: Project_GetProject
    intent: Get a Bid Board project
    question: How do I look up one estimating bid board project by its ID?
  - id: Project_UpdateProject
    intent: Update a Bid Board project
    question: How do I change the due date or status of a Bid Board project?
  - id: Project_DeleteProject
    intent: Delete a Bid Board project
    question: How do I delete an estimating bid board project?
  - id: Project_GetProjectCustomFields
    intent: Get custom fields on a Bid Board project
    question: What custom fields are set on a Bid Board project?
  - id: Project_UpdateProjectCustomField
    intent: Update a custom field on a Bid Board project
    question: How do I change one custom field value on a Bid Board project?
  - id: Project_GetProjects
    intent: List Bid Board projects
    question: Which estimating bid board projects does my company have?
  - id: Project_CreateProject
    intent: Create a Bid Board project
    question: How do I create a new estimating bid board project?
  - id: Project_CloneProject
    intent: Clone a Bid Board project
    question: How do I copy an estimating bid board project?
  phrasing_ops: 8
  slug: procore-project-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Project Area Bids API from Procore — 1 operation(s) for project area bids.
  name: Procore Project Area Bids API
  phrasing_intents:
  - id: listBidsWithinAProject2
    intent: List bids in a project
    question: What bids have been issued on a project?
  phrasing_ops: 1
  slug: procore-project-area-bids-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Project Assignable Users API from Procore — 1 operation(s) for project assignable users.
  name: Procore Project Assignable Users API
  phrasing_intents:
  - id: listAssignableUsers
    intent: List users assignable to a project
    question: Which users can be assigned to a project?
  phrasing_ops: 1
  slug: procore-project-assignable-users-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Project Assignments Filter Options - Names API from Procore — 1 operation(s) for project assignments filter options - names.
  name: Procore Project Assignments Filter Options - Names API
  phrasing_intents:
  - id: listProjectNamesForACompanyUser
    intent: List project names a user can assign to
    question: Which project names can a user assign to in their company?
  phrasing_ops: 1
  slug: procore-project-assignments-filter-options-names-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Project Assignments Filter Options - Permission Templates API from Procore — 1 operation(s) for project assignments filter options - permission templates.
  name: Procore Project Assignments Filter Options - Permission Templates API
  phrasing_intents:
  - id: listPermissionTemplatesForACompanyUser
    intent: List permission templates a user can filter by
    question: Which permission templates can a user choose from when filtering project assignments?
  phrasing_ops: 1
  slug: procore-project-assignments-filter-options-permission-templates-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Project Assignments Filter Options - Programs API from Procore — 1 operation(s) for project assignments filter options - programs.
  name: Procore Project Assignments Filter Options - Programs API
  phrasing_intents:
  - id: listProgramsForACompanyUser
    intent: List programs a user can assign projects to
    question: Which programs can a given user assign projects to?
  phrasing_ops: 1
  slug: procore-project-assignments-filter-options-programs-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Project Assignments Filter Options - Project Numbers API from Procore — 1 operation(s) for project assignments filter options - project numbers.
  name: Procore Project Assignments Filter Options - Project Numbers API
  phrasing_intents:
  - id: listProjectNumbersForACompanyUser
    intent: List project numbers a user can assign to
    question: Which project numbers can a user assign to in their company?
  phrasing_ops: 1
  slug: procore-project-assignments-filter-options-project-numbers-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Project Assignments Filter Options - Project Types API from Procore — 1 operation(s) for project assignments filter options - project types.
  name: Procore Project Assignments Filter Options - Project Types API
  phrasing_intents:
  - id: listProjectTypesForACompanyUser
    intent: List project types a user can assign projects to
    question: Which project types can a user assign projects to in their company?
  phrasing_ops: 1
  slug: procore-project-assignments-filter-options-project-types-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Project Assignments Filter Options - Regions API from Procore — 1 operation(s) for project assignments filter options - regions.
  name: Procore Project Assignments Filter Options - Regions API
  phrasing_intents:
  - id: listRegionsForACompanyUser
    intent: List regions a user can assign projects to
    question: Which regions can a user assign projects to?
  phrasing_ops: 1
  slug: procore-project-assignments-filter-options-regions-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Project Assignments Filter Options - Roles API from Procore — 1 operation(s) for project assignments filter options - roles.
  name: Procore Project Assignments Filter Options - Roles API
  phrasing_intents:
  - id: listRolesForACompanyUser
    intent: List project roles a company user holds
    question: Which project roles is a user assigned to across the company?
  phrasing_ops: 1
  slug: procore-project-assignments-filter-options-roles-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Project Assignments Filter Options - Stages API from Procore — 1 operation(s) for project assignments filter options - stages.
  name: Procore Project Assignments Filter Options - Stages API
  phrasing_intents:
  - id: listProjectStagesForACompanyUser
    intent: List project stages a user can assign to projects
    question: Which project stages can a user assign to projects in their company?
  phrasing_ops: 1
  slug: procore-project-assignments-filter-options-stages-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Project Association API from Procore — 2 operation(s) for project association.
  name: Procore Project Association API
  phrasing_intents:
  - id: associateEquipmentWithProject
    intent: Associate equipment with a project
    question: How do I add equipment to a specific project?
  - id: disassociateEquipmentWithProject
    intent: Remove equipment from a project
    question: How do I unlink equipment from a project?
  - id: associateEquipmentWithProject_1
    intent: Associate equipment across a company
    question: Can I associate equipment with every project in a company at once?
  - id: disassociateEquipmentWithProject_1
    intent: Remove equipment from all projects company-wide
    question: How do I unlink equipment from every project in a company?
  phrasing_ops: 4
  slug: procore-project-association-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Project Bid Types API from Procore — 2 operation(s) for project bid types.
  name: Procore Project Bid Types API
  phrasing_intents:
  - id: listProjectBidTypes
    intent: List project bid types
    question: What bid types are defined for a company?
  - id: createProjectBidType
    intent: Create a project bid type
    question: How do I add a new bid type to a company?
  - id: showProjectBidType
    intent: Get a project bid type
    question: What are the details of one project bid type?
  - id: updateProjectBidType
    intent: Update a project bid type
    question: Can I rename or edit an existing bid type?
  - id: deleteProjectBidType
    intent: Delete a project bid type
    question: How do I remove a bid type from a company?
  phrasing_ops: 5
  slug: procore-project-bid-types-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Project Dates API from Procore — 5 operation(s) for project dates.
  name: Procore Project Dates API
  phrasing_intents:
  - id: createsOrUpdatesProjectDate
    intent: Set or update a project date
    question: How do I set a project date like the project close date?
  - id: listProjectDates
    intent: List a project's project dates (v1)
    question: How do I see the start and end dates set on a project?
  - id: showProjectDate
    intent: Get one project date (v1)
    question: What are the details of a single project date?
  - id: listProjectDates2
    intent: List project dates across a project
    question: What are the milestone dates across a Procore project?
  - id: showProjectDate2
    intent: Get one project date (v1, by project id)
    question: Can I fetch a project date by id when I pass the project id as a query parameter?
  - id: listProjectDates3
    intent: List project dates for a company (v2)
    question: How do I list project dates for a company's projects?
  phrasing_ops: 6
  slug: procore-project-dates-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Project Distribution Groups API from Procore — 4 operation(s) for project distribution groups.
  name: Procore Project Distribution Groups API
  phrasing_intents:
  - id: listProjectDistributionGroups
    intent: List a project's distribution groups
    question: Which distribution groups are set up on a project?
  - id: createProjectDistributionGroup
    intent: Create a project distribution group
    question: How do I add a new distribution group to a project?
  - id: showProjectDistributionGroup
    intent: Get a project distribution group
    question: Who is on a specific distribution group for a project?
  - id: deleteProjectDistributionGroup
    intent: Delete a project distribution group
    question: How do I remove a distribution group from a project?
  - id: updateProjectDistributionGroup
    intent: Update a project distribution group
    question: How do I change the members of a distribution group on a project?
  - id: listProjectDistributionGroups2
    intent: List distribution groups with ancestors
    question: Which distribution groups include their ancestor groups?
  - id: showProjectDistributionGroup2
    intent: Get a distribution group with its ancestors
    question: How do I look up one distribution group through the ancestor-aware endpoint in Procore?
  phrasing_ops: 7
  slug: procore-project-distribution-groups-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Project Filter Options - Cost Codes API from Procore — 1 operation(s) for project filter options - cost codes.
  name: Procore Project Filter Options - Cost Codes API
  phrasing_intents:
  - id: listProjectCostCodes
    intent: List cost codes used on a project
    question: Which cost codes are in use on a project's vendor invoices?
  phrasing_ops: 1
  slug: procore-project-filter-options-cost-codes-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Project Filter Options - Country Codes API from Procore — 1 operation(s) for project filter options - country codes.
  name: Procore Project Filter Options - Country Codes API
  phrasing_intents:
  - id: listProjectCountryCodes
    intent: List country codes available for a project
    question: Which country codes can I filter projects by in a project?
  phrasing_ops: 1
  slug: procore-project-filter-options-country-codes-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Project Filter Options - Job Titles API from Procore — 1 operation(s) for project filter options - job titles.
  name: Procore Project Filter Options - Job Titles API
  phrasing_intents:
  - id: listProjectJobTitles
    intent: List job titles used on a project
    question: Which job titles have been used on a project?
  phrasing_ops: 1
  slug: procore-project-filter-options-job-titles-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Project Filter Options - Permission Templates API from Procore — 1 operation(s) for project filter options - permission templates.
  name: Procore Project Filter Options - Permission Templates API
  phrasing_intents:
  - id: listProjectPermissionTemplates
    intent: List permission templates used on a project
    question: Which permission templates are in use on a project?
  phrasing_ops: 1
  slug: procore-project-filter-options-permission-templates-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Project Filter Options - State Codes API from Procore — 1 operation(s) for project filter options - state codes.
  name: Procore Project Filter Options - State Codes API
  phrasing_intents:
  - id: listProjectStateCodes
    intent: List state codes for a country
    question: What state codes are available for a country on a project?
  phrasing_ops: 1
  slug: procore-project-filter-options-state-codes-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Project Filter Options - Trades API from Procore — 1 operation(s) for project filter options - trades.
  name: Procore Project Filter Options - Trades API
  phrasing_intents:
  - id: listProjectTrades
    intent: List trades used on a project
    question: Which trades are in use on a project's vendors?
  phrasing_ops: 1
  slug: procore-project-filter-options-trades-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Project Folders and Files API from Procore — 8 operation(s) for project folders and files.
  name: Procore Project Folders and Files API
  phrasing_intents:
  - id: listProjectDocumentCustomTags
    intent: List custom tags on project files and folders
    question: Which custom tags are applied to a file or folder in my project?
  - id: createDocumentCustomTag
    intent: Tag a project file or folder
    question: How do I apply a custom tag to a file or folder?
  - id: deleteDocumentCustomTag
    intent: Remove a custom tag from a file or folder
    question: How do I take a custom tag off a file without deleting the tag itself?
  - id: createProjectFileVersion
    intent: Upload a new version of a project file
    question: How do I upload a revised version of a file in Project Documents?
  - id: showProjectFileVersion
    intent: Get a project file version
    question: What details are stored on a specific file version?
  - id: createProjectFile
    intent: Create a file in a project
    question: How do I add a new file to a project?
  - id: showProjectFile
    intent: Get a project file
    question: What are the details of a file in my project?
  - id: updateProjectFile
    intent: Update a project file
    question: How do I update a file and create a new version?
  phrasing_ops: 14
  slug: procore-project-folders-and-files-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Project Inactive Users API from Procore — 2 operation(s) for project inactive users.
  name: Procore Project Inactive Users API
  phrasing_intents:
  - id: listProjectInactiveUsers
    intent: List users who left a project
    question: Which users have left a project?
  - id: reactivateProjectUser
    intent: Reactivate a user who left a project
    question: How do I bring a former user back onto a project?
  phrasing_ops: 2
  slug: procore-project-inactive-users-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Project Inactive Vendors API from Procore — 2 operation(s) for project inactive vendors.
  name: Procore Project Inactive Vendors API
  phrasing_intents:
  - id: listProjectInactiveVendors
    intent: List vendors inactive on a project
    question: Which vendors on a project have been marked inactive?
  - id: reactivateProjectVendor
    intent: Reactivate an inactive vendor on a project
    question: How do I bring an inactive vendor back on a project?
  phrasing_ops: 2
  slug: procore-project-inactive-vendors-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Project Inspection Template Item References API from Procore — 2 operation(s) for project inspection template item references.
  name: Procore Project Inspection Template Item References API
  phrasing_intents:
  - id: createProjectInspectionTemplateItemReference
    intent: Attach a reference to an inspection template item
    question: How do I attach a reference to an inspection template item?
  - id: listProjectInspectionTemplateItemReference
    intent: List references on an inspection template
    question: Which references are attached to an inspection template item?
  - id: deleteProjectInspectionTemplateItemReference
    intent: Remove a reference from an inspection template
    question: How do I remove a reference from an inspection template?
  - id: showProjectInspectionTemplateItemReference
    intent: Get an inspection template item reference
    question: What does one inspection template item reference contain?
  phrasing_ops: 4
  slug: procore-project-inspection-template-item-references-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Project Insurances API from Procore — 3 operation(s) for project insurances.
  name: Procore Project Insurances API
  phrasing_intents:
  - id: listProjectInsurances
    intent: List insurance policies on a project
    question: What insurance policies are on file for a project?
  - id: createProjectInsurance
    intent: Add an insurance policy to a project
    question: How do I add a new insurance policy to a project?
  - id: showProjectInsurance
    intent: Get one project insurance policy
    question: What details are on a specific project insurance policy?
  - id: updateProjectInsurance
    intent: Update a project insurance policy
    question: Can I edit an existing insurance policy on a project?
  - id: deleteProjectInsurance
    intent: Delete a project insurance policy
    question: How do I remove an insurance policy from a project?
  - id: syncProjectInsurances
    intent: Create or update many project insurances
    question: How do I bulk create or update insurance policies on a project?
  phrasing_ops: 6
  slug: procore-project-insurances-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Project Memberships API from Procore — 4 operation(s) for project memberships.
  name: Procore Project Memberships API
  phrasing_intents:
  - id: listProjectMemberships
    intent: List parties on a project
    question: Who are the parties, including inactive ones, on a project?
  - id: createProjectMembership
    intent: Add a reference user to a project
    question: How do I add a reference user to a project?
  - id: bulkCreateProjectMemberships
    intent: Add many reference users to a project
    question: Can I add several reference users to a project at once?
  - id: deleteProjectMembership
    intent: Remove a reference user from a project
    question: How do I remove a reference user from a project?
  - id: bulkRemoveProjectMemberships
    intent: Remove many reference users from a project
    question: Can I remove up to 1,000 reference users from a project in one request?
  phrasing_ops: 5
  slug: procore-project-memberships-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Project Observation Templates API from Procore — 1 operation(s) for project observation templates.
  name: Procore Project Observation Templates API
  phrasing_intents:
  - id: bulkUpdateProjectObservationTemplates
    intent: Apply the same changes to several observation templates
    question: Can I update several project observation templates with the same changes in one request?
  phrasing_ops: 1
  slug: procore-project-observation-templates-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Project Observation Types API from Procore — 2 operation(s) for project observation types.
  name: Procore Project Observation Types API
  phrasing_intents:
  - id: listProjectObservationTypes
    intent: List a project's observation types
    question: What observation types are available on a project?
  - id: createProjectObservationType
    intent: Create an observation type on a project
    question: How do I add a new observation type to a project?
  - id: updateProjectObservationType
    intent: Update a project observation type
    question: Can I deactivate an observation type without deleting it?
  - id: deleteProjectObservationType
    intent: Delete a project observation type
    question: How do I remove an observation type from a project?
  phrasing_ops: 4
  slug: procore-project-observation-types-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Project Owner Types API from Procore — 2 operation(s) for project owner types.
  name: Procore Project Owner Types API
  phrasing_intents:
  - id: listProjectOwnerTypes
    intent: List project owner types
    question: What project owner types are defined for a company?
  - id: createProjectOwnerType
    intent: Create a project owner type
    question: How do I add a new project owner type to a company?
  - id: showProjectOwnerType
    intent: Get a project owner type
    question: What details are stored for one project owner type?
  - id: updateProjectOwnerType
    intent: Update a project owner type
    question: Can I rename or change a project owner type?
  - id: deleteProjectOwnerType
    intent: Delete a project owner type
    question: How do I remove a project owner type from a company?
  phrasing_ops: 5
  slug: procore-project-owner-types-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Project People API from Procore — 2 operation(s) for project people.
  name: Procore Project People API
  phrasing_intents:
  - id: createProjectPerson
    intent: Add a reference user to a project
    question: How do I add a reference user to a project?
  - id: updateProjectPerson
    intent: Update a project user
    question: How do I change a user's role on a project?
  phrasing_ops: 2
  slug: procore-project-people-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Project Permission Template Assignments API from Procore — 1 operation(s) for project permission template assignments.
  name: Procore Project Permission Template Assignments API
  phrasing_intents:
  - id: updateAPermissionTemplateAssignmentForAUserOnAProject
    intent: Assign a permission template to a user on a project
    question: How do I give a user a permission template on a project?
  phrasing_ops: 1
  slug: procore-project-permission-template-assignments-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Project Permission Templates API from Procore — 1 operation(s) for project permission templates.
  name: Procore Project Permission Templates API
  phrasing_intents:
  - id: listAllAvailablePermissionTemplatesForAProject
    intent: List permission templates available to a project
    question: Which permission templates can I assign to a project?
  phrasing_ops: 1
  slug: procore-project-permission-templates-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Project Punch Item Templates API from Procore — 1 operation(s) for project punch item templates.
  name: Procore Project Punch Item Templates API
  phrasing_intents:
  - id: listProjectPunchItemTemplates
    intent: List a project's punch item templates
    question: What punch item templates are defined for a project?
  phrasing_ops: 1
  slug: procore-project-punch-item-templates-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Project Regions API from Procore — 2 operation(s) for project regions.
  name: Procore Project Regions API
  phrasing_intents:
  - id: listProjectRegions
    intent: List project regions
    question: Which project regions are set up for my company?
  - id: createProjectRegion
    intent: Create a project region
    question: How do I add a new project region to a company?
  - id: showProjectRegion
    intent: Get a project region
    question: What are the details of one project region?
  - id: updateProjectRegion
    intent: Update a project region
    question: Can I rename or edit an existing project region?
  - id: deleteProjectRegion
    intent: Delete a project region
    question: How do I remove a project region?
  phrasing_ops: 5
  slug: procore-project-regions-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Project Roles API from Procore — 4 operation(s) for project roles.
  name: Procore Project Roles API
  phrasing_intents:
  - id: listProjectRoles
    intent: List users and roles on a project
    question: Who has which roles on a project?
  - id: createProjectRole
    intent: Add a user to a project role
    question: How do I give a user a role on a project?
  - id: deleteProjectRole
    intent: Remove a user from a project role
    question: How do I take a user off a role on a project?
  - id: updateUserProjectRoles
    intent: Set users on a project role
    question: How do I change which users hold a role on a project?
  - id: updateVendorProjectRoles
    intent: Set vendors on a project role
    question: How do I assign vendors to a role on a project?
  phrasing_ops: 5
  slug: procore-project-roles-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Project Stages API from Procore — 2 operation(s) for project stages.
  name: Procore Project Stages API
  phrasing_intents:
  - id: listProjectStages
    intent: List a company's project stages
    question: What project stages are defined for our company?
  - id: createProjectStage
    intent: Create a stage in a project
    question: How do I add a new stage to a project?
  - id: showProjectStage
    intent: Get a project stage
    question: What are the details of one project stage?
  - id: updateProjectStage
    intent: Update a project stage
    question: Can I rename or edit an existing project stage?
  - id: deleteProjectStage
    intent: Delete a project stage
    question: How do I remove a stage from our project workflow?
  phrasing_ops: 5
  slug: procore-project-stages-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Project Status Snapshots API from Procore — 5 operation(s) for project status snapshots.
  name: Procore Project Status Snapshots API
  phrasing_intents:
  - id: listProjectStatusSnapshots
    intent: List project-level project status snapshots
    question: How do I see project status snapshots taken for one project?
  - id: listCompanyProjectStatusSnapshots
    intent: List company-wide project status snapshots
    question: What project status snapshots exist across all projects in my company?
  - id: getCompanySnapshotsSummary
    intent: Summarize selected project status snapshots
    question: Can I get summary totals across project status snapshots instead of listing each one?
  - id: getBudgetViewOptions
    intent: List budget views for company status snapshots
    question: Which budget views can I use for company project status snapshots?
  - id: getProjectBudgetViewOptions
    intent: List budget views for a project's status snapshots
    question: Which budget views exist for one project's status snapshots?
  phrasing_ops: 5
  slug: procore-project-status-snapshots-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Project Templates API from Procore — 1 operation(s) for project templates.
  name: Procore Project Templates API
  phrasing_intents:
  - id: listProjectTemplates
    intent: List project templates available for projects
    question: Which project templates can I use to create a new project?
  phrasing_ops: 1
  slug: procore-project-templates-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Project Tools API from Procore — 2 operation(s) for project tools.
  name: Procore Project Tools API
  phrasing_intents:
  - id: listProjectTools2
    intent: List tools available to a project
    question: Which tools are available to a project?
  - id: updateProjectTools
    intent: Reorder or activate project tools
    question: How do I change the order of tools on a project?
  - id: listProjectTools3
    intent: List tools available to a project
    question: Which tools can users access on a project?
  phrasing_ops: 3
  slug: procore-project-tools-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Project Types API from Procore — 2 operation(s) for project types.
  name: Procore Project Types API
  phrasing_intents:
  - id: listProjectTypes
    intent: List project types
    question: What project types exist in my company?
  - id: createProjectType
    intent: Create a project type
    question: How do I add a new project type to a company?
  - id: showProjectType
    intent: Get a project type
    question: What details are stored for one project type?
  - id: updateProjectType
    intent: Update a project type
    question: Can I rename or edit an existing project type?
  - id: deleteProjectType
    intent: Delete a project type
    question: How do I remove a project type from a company?
  phrasing_ops: 5
  slug: procore-project-types-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Project Users API from Procore — 7 operation(s) for project users.
  name: Procore Project Users API
  phrasing_intents:
  - id: listInactiveProjectPeople
    intent: List inactive people on a project
    question: Who are the inactive people on a project, including reference users?
  - id: listProjectPeople
    intent: List all people on a project
    question: Which people are associated with a project, including both directory users and reference users?
  - id: listProjectUsers
    intent: List active project users
    question: Which active users are on a project?
  - id: createProjectUser
    intent: Add a new user to a project
    question: How do I add a new user to a project?
  - id: showProjectUser
    intent: Show a project user
    question: What details are stored for a project user?
  - id: updateProjectUser
    intent: Update a project user
    question: How do I change a project user's details?
  - id: addCompanyUserToProject
    intent: Add a company user to a project
    question: How do I add a user from the company directory to a project?
  - id: removeAUserFromTheProject
    intent: Remove a user from a project
    question: How do I remove a user from a project?
  phrasing_ops: 9
  slug: procore-project-users-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Project Vendor Insurances API from Procore — 3 operation(s) for project vendor insurances.
  name: Procore Project Vendor Insurances API
  phrasing_intents:
  - id: listProjectVendorInsurances
    intent: List a vendor's insurance records
    question: What insurance records does a vendor have on a project?
  - id: createProjectVendorInsurance
    intent: Add an insurance record for a vendor
    question: How do I add a new insurance record for a vendor on a project?
  - id: showProjectVendorInsurance
    intent: Get one vendor insurance record
    question: What details are on a specific vendor insurance record?
  - id: updateProjectVendorInsurance
    intent: Update a vendor insurance record
    question: Can I edit an existing insurance record for a vendor?
  - id: deleteProjectVendorInsurance
    intent: Delete a vendor insurance record
    question: How do I remove an insurance record from a vendor?
  - id: syncProjectVendorInsurances
    intent: Create or update many vendor insurance records
    question: Can I bulk create or update several vendor insurance records at once?
  phrasing_ops: 6
  slug: procore-project-vendor-insurances-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Project Vendors API from Procore — 8 operation(s) for project vendors.
  name: Procore Project Vendors API
  phrasing_intents:
  - id: listProjectVendors
    intent: List vendors on a project (v1.0)
    question: Which subcontractors are on my project?
  - id: createProjectVendor
    intent: Add a vendor to a project (v1.0)
    question: How do I add a new subcontractor to a project?
  - id: showProjectVendor
    intent: Get a project vendor (v1.0)
    question: What details are stored for one vendor on a project?
  - id: updateProjectVendor
    intent: Update a project vendor (v1.0)
    question: Can I change a subcontractor's address on a project?
  - id: addToProject
    intent: Add a vendor to a project via v1
    question: How do I add a company from the vendor directory to a project using the older v1 API?
  - id: deleteFromProject
    intent: Remove a vendor from a project (v1.0)
    question: How do I take a subcontractor off a project?
  - id: listProjectVendors2
    intent: List vendors on a project (v1.1)
    question: Which vendors are on my project in the v1.1 API?
  - id: createProjectVendor2
    intent: Create a new vendor on a project
    question: How can I create a brand new vendor record directly on a project?
  phrasing_ops: 12
  slug: procore-project-vendors-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Projects API from Procore — 8 operation(s) for projects.
  name: Procore Projects API
  phrasing_intents:
  - id: listCompanySProjects
    intent: List a company's projects
    question: Which projects does my company have in Procore?
  - id: listProjects
    intent: List projects in a company
    question: What projects exist in my company?
  - id: createProject
    intent: Create a project
    question: How do I create a new project in Procore?
  - id: syncProjects
    intent: Create or update projects in bulk
    question: Can I create or update many projects at once?
  - id: showProject
    intent: Get a project's details
    question: What are the details of a specific project?
  - id: updateProject
    intent: Update a project's details
    question: How do I rename or change the details of a project?
  - id: listFilters2
    intent: List filters for a project tool
    question: What filters can I use on a project's tool?
  - id: listPossibleToolFilterValues
    intent: List values a project filter can take
    question: What values can a project filter accept?
  phrasing_ops: 11
  slug: procore-projects-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The ProjectTask API from Procore — 6 operation(s) for projecttask.
  name: Procore Project Task API
  phrasing_intents:
  - id: ProjectTask_GetProjectTasks2
    intent: List tasks on a BidBoard project
    question: What tasks are on a BidBoard project?
  - id: ProjectTask_CreateProjectTask2
    intent: Add a task to a BidBoard project
    question: How do I add a task to a BidBoard project?
  - id: ProjectTask_GetProjectTask2
    intent: Get a BidBoard project task
    question: What is the description of a BidBoard task?
  - id: ProjectTask_UpdateProjectTask2
    intent: Update a BidBoard project task
    question: Can I change the due date of a BidBoard task?
  - id: ProjectTask_DeleteProjectTask2
    intent: Delete a BidBoard project task
    question: How do I remove a task from a BidBoard project?
  - id: ProjectTask_DeleteProjectTasks2
    intent: Bulk delete bid board estimating tasks
    question: Can I delete several estimating tasks from a BidBoard project at once?
  - id: ProjectTask_GetProjectTasks
    intent: List estimating tasks in a project
    question: What estimating tasks are set up for a project?
  - id: ProjectTask_CreateProjectTask
    intent: Create an estimating task in a project
    question: How do I add a new estimating task to a project?
  phrasing_ops: 12
  slug: procore-projecttask-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Proposal API from Procore — 12 operation(s) for proposal.
  name: Procore Proposal API
  phrasing_intents:
  - id: Proposal_GetProposal2
    intent: Get a bid board proposal
    question: How do I pull the details of a proposal on a bid board project?
  - id: Proposal_DeleteProposal2
    intent: Delete a bid board proposal
    question: How do I remove a proposal from a bid board project?
  - id: Proposal_UpdateProposal2
    intent: Update a bid board proposal
    question: Can I change the notes on a bid board proposal?
  - id: Proposal_GetEstimateSummary2
    intent: Get a bid board proposal's estimate summary
    question: What margin and labor factor does a bid board proposal have?
  - id: Proposal_UpdateEstimateSummary2
    intent: Update a bid board proposal's estimate summary
    question: Can I change the labor factor on a bid board proposal?
  - id: Proposal_GetProposals2
    intent: List bid board proposals
    question: Which proposals exist on a bid board project?
  - id: Proposal_CreateProposal2
    intent: Create a bid board proposal
    question: How do I add a new proposal to a bid board project?
  - id: Proposal_BulkImport2
    intent: Import line items into a bid board project
    question: Can I bulk import line item groups into a bid board project?
  phrasing_ops: 26
  slug: procore-proposal-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Punch Item Assignments API from Procore — 1 operation(s) for punch item assignments.
  name: Procore Punch Item Assignments API
  phrasing_intents:
  - id: showPunchAssignment
    intent: Get one punch item assignment
    question: Who is assigned to a specific punch item?
  - id: updatePunchItemAssignment
    intent: Update a punch item assignment
    question: How do I reassign a punch item to someone else?
  phrasing_ops: 2
  slug: procore-punch-item-assignments-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Punch Item Filter Options API from Procore — 11 operation(s) for punch item filter options.
  name: Procore Punch Item Filter Options API
  phrasing_intents:
  - id: listPunchItemAssigneeFilterOptions
    intent: List users assigned to punch items
    question: Which users have been assigned punch items on a project?
  - id: listPunchItemAssigneeCompanyFilterOptions
    intent: List vendor companies of punch item assignees
    question: Which vendor companies have punch items assigned to them?
  - id: listPunchItemBallInCourtFilterOptions
    intent: List users who have the ball in court on punch items
    question: Who currently holds the ball in court on punch items?
  - id: listPunchItemClosedByContactFilterOptions
    intent: List users who closed punch items
    question: Which users have closed punch items on a project?
  - id: listPunchItemCreatorFilterOptions
    intent: List users who created punch items
    question: Who created punch items on a project?
  - id: listPunchItemFinalApproverFilterOptions
    intent: List users assigned as final approvers on punch items
    question: Who are the final approvers on punch items?
  - id: listPunchItemManagerFilterOptions
    intent: List punch item managers
    question: Which users are assigned as punch item managers?
  - id: listPunchItemTradeFilterOptions
    intent: List trades on punch items
    question: Which trades are associated with punch items?
  phrasing_ops: 11
  slug: procore-punch-item-filter-options-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Punch Item Types API from Procore — 2 operation(s) for punch item types.
  name: Procore Punch Item Types API
  phrasing_intents:
  - id: listPunchItemTypes
    intent: List punch item types on a project
    question: What punch item types are defined on a project?
  - id: createPunchItemType
    intent: Create a punch item type
    question: How do I add a new punch item type to a project?
  - id: showPunchItemType
    intent: Get a punch item type
    question: What are the details of one punch item type?
  - id: updatePunchItemType
    intent: Update a punch item type
    question: How do I rename an existing punch item type?
  - id: deletePunchItemType
    intent: Delete a punch item type
    question: How do I remove a punch item type from a project?
  phrasing_ops: 5
  slug: procore-punch-item-types-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Punch Items API from Procore — 17 operation(s) for punch items.
  name: Procore Punch Items API
  phrasing_intents:
  - id: listPunchItems
    intent: List punch items in a project (v1.0)
    question: How do I list all punch items on a v1.0 project?
  - id: createPunchItem
    intent: Create a punch item (v1.0)
    question: How do I log a punch list item in a project with the v1.0 API?
  - id: addAttachmentsToPunchItem
    intent: Add attachments to a punch item (v1.0)
    question: How do I attach photos to an existing v1.0 punch item?
  - id: sendAllUnsentPunchItemEmails
    intent: Send all unsent punch item emails (v1.0)
    question: How do I send every unsent punch item email on a v1.0 project?
  - id: showPunchItem
    intent: Get a punch item (v1.0)
    question: How do I view one punch item on a v1.0 project?
  - id: updatePunchItem
    intent: Update a punch item (v1.0)
    question: How do I edit a punch list item I already created with v1.0?
  - id: deletePunchItem
    intent: Delete a punch item (v1.0)
    question: How do I delete a punch item from a v1.0 project?
  - id: listPunchItemActivities
    intent: List a punch item's activities (v1.0)
    question: How do I see the history of changes made to a v1.0 punch item?
  phrasing_ops: 23
  slug: procore-punch-items-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Punch List Assignee Options API from Procore — 1 operation(s) for punch list assignee options.
  name: Procore Punch List Assignee Options API
  phrasing_intents:
  - id: listPunchListAssigneeOptions
    intent: List users who can be assigned to punch items
    question: Who can I assign a punch item to on a project?
  phrasing_ops: 1
  slug: procore-punch-list-assignee-options-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Punch List Available Final Approvers API from Procore — 1 operation(s) for punch list available final approvers.
  name: Procore Punch List Available Final Approvers API
  phrasing_intents:
  - id: punchListAvailableFinalApprovers
    intent: List users who can approve punch lists
    question: Who are the final approvers available for punch lists on a project?
  phrasing_ops: 1
  slug: procore-punch-list-available-final-approvers-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Punch List Filter Options API from Procore — 2 operation(s) for punch list filter options.
  name: Procore Punch List Filter Options API
  phrasing_intents:
  - id: listOfPunchListAssigneeFilterOptions
    intent: List assignees for punch list filters
    question: Which team members can be assigned to punch list items on a project?
  - id: listOfPunchListVendorFilterOptions
    intent: List vendors for punch list filters
    question: Which vendors can be assigned to punch list items?
  phrasing_ops: 2
  slug: procore-punch-list-filter-options-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Punch List Read User Options API from Procore — 1 operation(s) for punch list read user options.
  name: Procore Punch List Read User Options API
  phrasing_intents:
  - id: listPunchListReadUserOptions
    intent: List users with Punch List access
    question: Who has access to the Punch List tool on a project?
  phrasing_ops: 1
  slug: procore-punch-list-read-user-options-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Quantity Logs API from Procore — 2 operation(s) for quantity logs.
  name: Procore Quantity Logs API
  phrasing_intents:
  - id: listQuantityLogs
    intent: List daily quantity logs
    question: How do I see the quantity logs recorded on a specific day?
  - id: createQuantityLog
    intent: Record a quantity log
    question: How do I record the amount of material used on a daily log?
  - id: showQuantityLogs
    intent: Get a quantity log
    question: How do I view one quantity log?
  - id: updateQuantityLog
    intent: Update a quantity log
    question: How do I edit an existing quantity log?
  - id: deleteQuantityLog
    intent: Delete a quantity log
    question: How do I remove a quantity log?
  phrasing_ops: 5
  slug: procore-quantity-logs-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Receipts API from Procore — 18 operation(s) for receipts.
  name: Procore Receipts API
  phrasing_intents:
  - id: Receipts_PatchLineItem
    intent: Update a receipt line item
    question: Can I change the quantity or status of a line item on a receipt?
  - id: Receipts_DeleteReceiptLineItem
    intent: Delete a line item from a receipt
    question: Can I delete a single line item from a receipt?
  - id: Receipts_AddComment
    intent: Add comments to a receipt
    question: Can I add notes to a receipt document?
  - id: Receipts_AddAttachmentsToResource
    intent: Attach files to a receipt
    question: Can I attach a file to a receipt?
  - id: Receipts_DeleteAttachmentsFromResource
    intent: Remove attachments from a receipt
    question: Can I remove files from a receipt?
  - id: Receipts_UpdateAttachmentOfResource
    intent: Rename or relabel a receipt attachment
    question: Can I rename a file attached to a receipt?
  - id: Receipts_GetAllAttachmentsForResource
    intent: List attachments on a receipt
    question: Which files are attached to a receipt?
  - id: Receipts_AddAttachmentToResource
    intent: Attach a file to a receipt
    question: How do I attach a photo or document to a material receipt in Procore?
  phrasing_ops: 27
  slug: procore-receipts-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Recent Activity API from Procore — 1 operation(s) for recent activity.
  name: Procore Recent Activity API
  phrasing_intents:
  - id: listRecentActivityItems
    intent: List recent activity items in a project
    question: What has been updated recently in a project?
  phrasing_ops: 1
  slug: procore-recent-activity-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Recycle Bin Company Action Plan Templates API from Procore — 6 operation(s) for recycle bin company action plan templates.
  name: Procore Recycle Bin Company Action Plan Templates API
  phrasing_intents:
  - id: listRecycledCompanyActionPlanTemplates
    intent: List recycled company action plan templates (v1.0)
    question: Which company action plan templates are in the recycle bin?
  - id: showRecycledCompanyActionPlanTemplate
    intent: Get a recycled company action plan template (v1.0)
    question: What does one recycled company action plan template contain?
  - id: restoreRecycledCompanyActionPlanTemplate
    intent: Restore a recycled company action plan template (v1.0)
    question: How do I recover an action plan template I moved to the recycle bin?
  - id: listRecycledCompanyActionPlanTemplates2
    intent: List recycled company action plan templates (v1.1)
    question: Which company action plan templates are in the recycle bin under v1.1?
  - id: showRecycledCompanyActionPlanTemplate2
    intent: Get a recycled company action plan template (v1.1)
    question: What does one recycled company action plan template contain under v1.1?
  - id: restoreRecycledCompanyActionPlanTemplate2
    intent: Restore a recycled company action plan template (v1.1)
    question: Can I restore a company action plan template using the v1.1 endpoint?
  phrasing_ops: 6
  slug: procore-recycle-bin-company-action-plan-templates-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Recycle Bin Forms API from Procore — 1 operation(s) for recycle bin forms.
  name: Procore Recycle Bin Forms API
  phrasing_intents:
  - id: listRecycledProjectForms
    intent: List forms in a project's recycle bin
    question: Which forms were deleted from a project and are in the recycle bin?
  phrasing_ops: 1
  slug: procore-recycle-bin-forms-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The RecycleBin API from Procore — 1 operation(s) for recyclebin.
  name: Procore Recycle Bin API
  phrasing_intents:
  - id: RecycleBin_GetRecycledItems
    intent: List items in a project's recycle bin
    question: Which materials were deleted from a project's recycle bin?
  phrasing_ops: 1
  slug: procore-recyclebin-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Recycled Action Plans API from Procore — 3 operation(s) for recycled action plans.
  name: Procore Recycled Action Plans API
  phrasing_intents:
  - id: listRecycledActionPlan
    intent: List action plans in the recycle bin
    question: Which action plans were deleted from a project and are sitting in the recycle bin?
  - id: showRecycledActionPlan
    intent: Get a recycled action plan
    question: What are the details of one action plan that was moved to the recycle bin?
  - id: restoreRecycledActionPlan
    intent: Restore a recycled action plan
    question: Can I bring an action plan back from the recycle bin?
  phrasing_ops: 3
  slug: procore-recycled-action-plans-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Request for Quotes API from Procore — 6 operation(s) for request for quotes.
  name: Procore Request for Quotes API
  phrasing_intents:
  - id: listRfqQuotes
    intent: List quotes in an RFQ
    question: Which quotes have been submitted in a request for quote?
  - id: createRfqQuote
    intent: Submit a quote in an RFQ
    question: How do I submit a quote in response to a request for quote?
  - id: showRfqQuote
    intent: Get one quote in an RFQ
    question: What did a specific contractor quote for an RFQ item?
  - id: updateRfqQuote
    intent: Update a quote in an RFQ
    question: Can I edit a quote that was already submitted in an RFQ?
  - id: listRfqResponses
    intent: List responses to an RFQ
    question: Which responses have been received for a request for quote?
  - id: createRfqResponse
    intent: Submit a response to an RFQ
    question: How do I respond to a request for quote?
  - id: showRfqResponse
    intent: Get one response to an RFQ
    question: What did a specific contractor say in their RFQ response?
  - id: updateRfqResponse
    intent: Update a response to an RFQ
    question: Can I edit a response I already submitted to an RFQ?
  phrasing_ops: 13
  slug: procore-request-for-quotes-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Requested Change API from Procore — 2 operation(s) for requested change.
  name: Procore Requested Change API
  phrasing_intents:
  - id: listRequestedChangesForAScheduleOrATask
    intent: List requested changes on a schedule or task
    question: What changes have been requested on a schedule or task?
  - id: createRequestedChange
    intent: Request a change on a task
    question: How do I request a change to a task?
  phrasing_ops: 2
  slug: procore-requested-change-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Requested Changes API from Procore — 3 operation(s) for requested changes.
  name: Procore Requested Changes API
  phrasing_intents:
  - id: listRequestedChanges
    intent: List requested changes on a task
    question: What changes have been requested on a task?
  - id: createsRequestedChange
    intent: Request changes on a task
    question: How do I ask a subcontractor to change a task?
  - id: reviewRequestedChanges
    intent: Review requested changes (v1.0)
    question: How do I approve or reject several requested changes at once?
  - id: reviewRequestedChanges2
    intent: Review requested changes (v1.1)
    question: Can I review requested changes for a project using the v1.1 schedule path?
  phrasing_ops: 4
  slug: procore-requested-changes-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Requisitions API from Procore — 1 operation(s) for requisitions.
  name: Procore Requisitions API
  phrasing_intents:
  - id: bulkUpdateSubcontractorInvoiceRequisitionsItems
    intent: Update subcontractor invoice requisition items
    question: How do I update several subcontractor invoice items on a requisition at once?
  phrasing_ops: 1
  slug: procore-requisitions-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Requisitions (Subcontractor Invoice) API from Procore — 2 operation(s) for requisitions (subcontractor invoice).
  name: Procore Requisitions (Subcontractor Invoice) API
  phrasing_intents:
  - id: updateRequisitionSubcontractorInvoice
    intent: Update a subcontractor invoice requisition (v1.0)
    question: How do I edit a subcontractor invoice requisition with the v1.0 API?
  - id: updateRequisitionSubcontractorInvoice2
    intent: Update a subcontractor invoice requisition (v1.1)
    question: Can I update a subcontractor invoice requisition with v1.1?
  phrasing_ops: 2
  slug: procore-requisitions-subcontractor-invoice-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Requisitions (Subcontractor Invoices) API from Procore — 17 operation(s) for requisitions (subcontractor invoices).
  name: Procore Requisitions (Subcontractor Invoices) API
  phrasing_intents:
  - id: listRequisitionSubcontractorInvoiceChangeHistories
    intent: List a subcontractor invoice's change history
    question: What has changed on a subcontractor invoice over time?
  - id: listRequisitionSubcontractorInvoiceChangeOrderItems
    intent: List change order items on a subcontractor invoice
    question: Which change order items are on a subcontractor invoice?
  - id: showRequisitionSubcontractorInvoiceChangeOrderItem
    intent: Get one change order item on a subcontractor invoice
    question: How do I read a single change order item on a subcontractor invoice?
  - id: updateRequisitionSubcontractorInvoiceChangeOrderItem
    intent: Update a change order item on a subcontractor invoice
    question: Can I update a change order item on a subcontractor invoice?
  - id: listRequisitionSubcontractorInvoiceContractDetailItems
    intent: List contract detail items on a subcontractor invoice
    question: Which contract detail items are on a subcontractor invoice?
  - id: showRequisitionSubcontractorInvoiceContractDetailItem
    intent: Get one contract detail item on a subcontractor invoice
    question: How do I read a single contract detail item on a subcontractor invoice?
  - id: updateRequisitionSubcontractorInvoiceContractDetailItem
    intent: Update a contract detail item on a subcontractor invoice
    question: Can I update a contract detail item on a subcontractor invoice?
  - id: listRequisitionSubcontractorInvoiceContractItems
    intent: List contract items on a subcontractor invoice
    question: What line items are on a subcontractor invoice?
  phrasing_ops: 24
  slug: procore-requisitions-subcontractor-invoices-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Resource Assignments API from Procore — 1 operation(s) for resource assignments.
  name: Procore Resource Assignments API
  phrasing_intents:
  - id: showResourceAssignment
    intent: Get a resource assignment on the schedule
    question: How do I see the details of a resource assigned to a schedule activity?
  phrasing_ops: 1
  slug: procore-resource-assignments-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Resource Planning API from Procore — 54 operation(s) for resource planning.
  name: Procore Resource Planning API
  phrasing_intents:
  - id: getCompanyAssignments
    intent: Get Resource Planning assignments for a company
    question: What assignments are planned across my whole company?
  - id: getCurrentCompanyAssignments
    intent: Get current Resource Planning assignments for a company
    question: Which assignments are currently active across my company?
  - id: getGroupAssignments
    intent: Get group workforce assignments
    question: Which workers are assigned to a crew group each day over a date range?
  - id: getProjectAssignments
    intent: Get project workforce assignments
    question: Which workers are assigned to a project each day over a date range?
  - id: getPersonAssignments
    intent: Get a person's workforce assignments
    question: Which projects and groups is a worker assigned to each day over a date range?
  - id: getAllCompanyGroups
    intent: List all crew groups in a company
    question: What crew groups exist in our company?
  - id: createASingleGroup
    intent: Create a Resource Planning group
    question: How do I add a new group to Resource Planning?
  - id: getASingleGroup
    intent: Get a Resource Planning group
    question: What are the details of one Resource Planning group?
  phrasing_ops: 82
  slug: procore-resource-planning-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Resources API from Procore — 4 operation(s) for resources.
  name: Procore Resources API
  phrasing_intents:
  - id: listResources
    intent: List schedule resources in a project
    question: Which labor and equipment resources are scheduled in a project?
  - id: createResource
    intent: Create a resource in a project (v1)
    question: How do I add a new resource to a project with the v1 API?
  - id: showResource
    intent: Get a resource in a project (v1)
    question: What details are stored for a resource in a project via v1?
  - id: updateResource
    intent: Update a resource in a project (v1)
    question: How do I edit an existing resource in a project with v1?
  - id: deleteResource
    intent: Delete a resource from a project (v1)
    question: What happens to task assignments when I delete a resource in v1?
  - id: listResources2
    intent: List schedule resources in a project (v1.1)
    question: Which resources are assigned to a project's schedule in v1.1?
  - id: createResource2
    intent: Create a schedule resource in a project (v1.1)
    question: How do I add a resource to a project's schedule with v1.1?
  - id: showResource2
    intent: Get a schedule resource by ID
    question: How do I see the details of one resource in a schedule?
  phrasing_ops: 10
  slug: procore-resources-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Rest API from Procore — 20 operation(s) for rest.
  name: Procore Rest API
  phrasing_intents:
  - id: createAdvancedExportForExistingRfi
    intent: Print an RFI as a PDF or ZIP
    question: How do I print an existing RFI as a PDF?
  - id: listBimFileExtractions
    intent: List BIM file extractions
    question: Which BIM file extractions have failed and why?
  - id: showBimFileExtraction
    intent: Get a BIM file extraction
    question: What was the result of a specific BIM file extraction?
  - id: showBimViewpoint
    intent: Get a BIM viewpoint
    question: How do I retrieve a saved BIM viewpoint?
  - id: showCompanyConfiguration
    intent: Get company currency and timesheet settings
    question: What currency and timesheet settings does my company use?
  - id: updateConciergeParameters
    intent: Update a company's concierge settings
    question: How do I change the concierge settings for a company?
  - id: listDistributionGroups
    intent: List a company's distribution groups
    question: Who belongs to each distribution group in my company?
  - id: listWorkflowActivityHistories
    intent: List workflow activity histories
    question: What activities have been performed on a workflow instance?
  phrasing_ops: 21
  slug: procore-rest-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The RFIs API from Procore — 40 operation(s) for rfis.
  name: Procore RFIs API
  phrasing_intents:
  - id: getExportOptionsForExistingRfi
    intent: Get export options for an RFI
    question: Which export formats are available for an existing RFI?
  - id: showExternalRfi
    intent: Get an external RFI
    question: How do I look up an RFI that came in from an external source?
  - id: listExternalRfiRevisions
    intent: List revisions of an external RFI
    question: What changes have been made to an external RFI over time?
  - id: listAvailableExternalRfiFilterOptions
    intent: List filter options for external RFIs
    question: What filter fields exist for external RFIs on a project?
  - id: listExistingRfiManagersForExternalRfisFilterOptions
    intent: List external RFI managers
    question: Who are the RFI managers I can filter external RFIs by?
  - id: listExistingReceivedFromLoginInformationForExternalRfisFilterOptions
    intent: List external RFI received-from options
    question: Which login information can I filter external RFIs by?
  - id: listExistingResponsibleContractorsForExternalRfisFilterOptions
    intent: List external RFI responsible contractors
    question: Which contractors are responsible for external RFIs?
  - id: listExistingSyncStatusesForExternalRfisFilterOptions
    intent: List external RFI sync statuses
    question: What sync statuses can external RFIs have?
  phrasing_ops: 46
  slug: procore-rfis-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Roles API from Procore — 4 operation(s) for roles.
  name: Procore Roles API
  phrasing_intents:
  - id: listCompanyRoles
    intent: List project roles (v1.0)
    question: What project roles exist in my company?
  - id: listCompanyRoles2
    intent: List project roles (v2.0)
    question: Which roles are set up for my company?
  - id: postCompanyRole
    intent: Create a project role
    question: How do I add a new role to my company?
  - id: patchCompanyRole
    intent: Update a project role
    question: How do I rename or change an existing role?
  - id: deleteCompanyRole
    intent: Delete a project role
    question: How do I remove a role from my company?
  - id: reorderCompanyRole
    intent: Reorder project roles
    question: How do I change the display order of roles?
  phrasing_ops: 6
  slug: procore-roles-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Safety Violation Logs API from Procore — 2 operation(s) for safety violation logs.
  name: Procore Safety Violation Logs API
  phrasing_intents:
  - id: listSafetyViolationLogs
    intent: List safety violation logs
    question: What safety violations were logged on a specific day?
  - id: createSafetyViolationLog
    intent: Log a safety violation
    question: How do I record a safety violation on a daily log?
  - id: showSafetyViolationLogs
    intent: Get a safety violation log
    question: What details are on one safety violation log?
  - id: updateSafetyViolationLog
    intent: Update a safety violation log
    question: Can I correct a safety violation log after it's created?
  - id: deleteSafetyViolationLog
    intent: Delete a safety violation log
    question: How do I remove a safety violation log?
  phrasing_ops: 5
  slug: procore-safety-violation-logs-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Saved Views V2 API from Procore — 1 operation(s) for saved views v2.
  name: Procore Saved Views V2 API
  phrasing_intents:
  - id: SavedViewsV2Controller_getSavedViewsListV2_0
    intent: List saved views in document management
    question: Which saved views can I see in a Procore project?
  phrasing_ops: 1
  slug: procore-saved-views-v2-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Schedule API from Procore — 12 operation(s) for schedule.
  name: Procore Schedule API
  phrasing_intents:
  - id: createCalendarItem
    intent: Create a schedule calendar item
    question: How do I add a new calendar item to my schedule?
  - id: listCalendarItems
    intent: List schedule calendar items
    question: What calendar items are scheduled on my project?
  - id: showCalendarItem
    intent: Get a schedule calendar item
    question: What are the details of one calendar item?
  - id: updateCalendarItem
    intent: Update a schedule calendar item
    question: How do I change an existing calendar item?
  - id: deleteCalendarItem
    intent: Delete a schedule calendar item
    question: How do I remove a calendar item from my schedule?
  - id: syncCalendarItems
    intent: Create or update many schedule items at once
    question: Can I bulk create or update calendar items in one call?
  - id: createLookaheadTask
    intent: Create a lookahead task
    question: How do I create a lookahead task for a schedule?
  - id: updateLookaheadTask
    intent: Update a lookahead task
    question: How do I edit an existing lookahead task?
  phrasing_ops: 21
  slug: procore-schedule-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The schedule-import-controller API from Procore — 3 operation(s) for schedule-import-controller.
  name: Procore Schedule Import Controller API
  phrasing_intents:
  - id: getImportLogs
    intent: Get logs for a schedule import
    question: What did the latest failed schedule import report find wrong?
  - id: getImportStatus
    intent: Check a schedule import's status
    question: Has my uploaded schedule import finished?
  - id: initiateImport
    intent: Upload a schedule file for import
    question: How do I import a Microsoft Project or Primavera file into a Procore schedule?
  phrasing_ops: 3
  slug: procore-schedule-import-controller-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Schedule Integration API from Procore — 2 operation(s) for schedule integration.
  name: Procore Schedule Integration API
  phrasing_intents:
  - id: listScheduleImports
    intent: List schedule imports for a project
    question: Which schedule files have been imported into my project?
  - id: uploadScheduleFile
    intent: Upload a schedule file (deprecated)
    question: Is the older PATCH schedule upload still supported?
  - id: uploadScheduleFile2
    intent: Upload a new schedule file
    question: How do I import a new schedule file into Procore?
  - id: downloadScheduleFile
    intent: Download the most recently uploaded schedule file
    question: What is the most recently uploaded schedule file for my project?
  phrasing_ops: 4
  slug: procore-schedule-integration-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Schedule Resources API from Procore — 1 operation(s) for schedule resources.
  name: Procore Schedule Resources API
  phrasing_intents:
  - id: listScheduleResources
    intent: List resources on a schedule
    question: Which resources are on a company's schedule?
  phrasing_ops: 1
  slug: procore-schedule-resources-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Schedule Type API from Procore — 1 operation(s) for schedule type.
  name: Procore Schedule Type API
  phrasing_intents:
  - id: showTheScheduleIntegrationTypeForAProject
    intent: Show a project's schedule integration type
    question: Which schedule integration type is set up for my project?
  - id: updateScheduleIntegrationType
    intent: Change a project's schedule integration type
    question: How do I switch a project's schedule integration type?
  phrasing_ops: 2
  slug: procore-schedule-type-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The schedules-controller API from Procore — 2 operation(s) for schedules-controller.
  name: Procore Schedules Controller API
  phrasing_intents:
  - id: listSchedules
    intent: List a project's schedules
    question: What schedules exist in a project?
  - id: getScheduleById
    intent: Get one schedule
    question: How do I look up a single schedule by ID?
  phrasing_ops: 2
  slug: procore-schedules-controller-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Segment Item API from Procore — 2 operation(s) for segment item.
  name: Procore Segment Item API
  phrasing_intents:
  - id: updateCompanySegmentItem
    intent: Update a company-level segment item
    question: How do I rename a cost code at the company level?
  - id: updateProjectSegmentItem
    intent: Update a project-level segment item
    question: How do I change a cost code on a project?
  phrasing_ops: 2
  slug: procore-segment-item-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Segment Items API from Procore — 8 operation(s) for segment items.
  name: Procore Segment Items API
  phrasing_intents:
  - id: listCompanySegmentItems
    intent: List segment items in a company segment
    question: What cost codes exist in my company's cost code segment?
  - id: createCompanySegmentItem
    intent: Create a segment item in a company segment
    question: How do I add a new cost code to my company's cost code segment?
  - id: updateAllCompanySegmentItems
    intent: Reactivate or deactivate company segment items
    question: How do I deactivate several cost codes in my company segment at once?
  - id: bulkDeleteCompanySegmentItems
    intent: Delete several company segment items
    question: How do I delete multiple cost codes from my company segment?
  - id: showCompanySegmentItem
    intent: Get one company segment item
    question: What code and name does a specific company segment item have?
  - id: deleteCompanySegmentItem
    intent: Delete one company segment item
    question: How do I delete a single cost code from my company segment?
  - id: listProjectSegmentItems
    intent: List segment items in a project segment
    question: What cost codes are available in a project's cost code segment?
  - id: createProjectSegmentItem
    intent: Create a segment item in a project segment
    question: How do I add a cost code to a project's cost code segment?
  phrasing_ops: 11
  slug: procore-segment-items-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Settings API from Procore — 3 operation(s) for settings.
  name: Procore Settings API
  phrasing_intents:
  - id: updateCompanySLogo
    intent: Upload a company logo
    question: How do I upload a company logo?
  - id: deleteCompanyLogo
    intent: Remove a company logo
    question: How do I remove the company logo?
  - id: returnsAvatarOfTheCurrentUser
    intent: Get the current user's avatar
    question: What is the current user's avatar URL?
  - id: uploadAvatarForTheCurrentUser
    intent: Upload a user profile picture
    question: How do I upload a profile picture for the current user?
  - id: showProjectScheduleSettings
    intent: Get a project's Schedule tool settings
    question: What Schedule tool settings does a project have?
  phrasing_ops: 5
  slug: procore-settings-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Severity Levels API from Procore — 2 operation(s) for severity levels.
  name: Procore Severity Levels API
  phrasing_intents:
  - id: listIncidentSeverityLevels
    intent: List incident severity levels
    question: What severity levels are configured for incidents in my company?
  - id: showIncidentSeverityLevel
    intent: Get an incident severity level
    question: What notification triggers and recipients does one severity level have?
  - id: updateIncidentSeverityLevel
    intent: Update an incident severity level
    question: How do I change who gets notified when an incident reaches a certain severity?
  phrasing_ops: 3
  slug: procore-severity-levels-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Shipments API from Procore — 20 operation(s) for shipments.
  name: Procore Shipments API
  phrasing_intents:
  - id: Shipments_CreateContainerFromLineItems
    intent: Package line items into a new container
    question: How do I pack selected shipment line items into a container?
  - id: Shipments_SetLineItemModifier
    intent: Set a warning or identifier on line items
    question: How do I tag a shipment line item with a warning?
  - id: Shipments_PatchShipment
    intent: Update a shipment's header fields
    question: How do I change a shipment's delivery date or notes?
  - id: Shipments_RecycleShipment
    intent: Recycle a shipment
    question: How do I soft-delete a shipment that hasn't been posted yet?
  - id: Shipments_GetShipmentHeaderDetails
    intent: Get a shipment's header details
    question: What is the status and delivery date of a shipment?
  - id: Shipments_PatchLines
    intent: Bulk-update line items on a shipment
    question: Can I change the delivery date on many shipment lines in one request?
  - id: Shipments_GetAllPaginatedLineItemsForShipment
    intent: List a shipment's line items
    question: What line items are on a particular shipment?
  - id: Shipments_PatchLine
    intent: Update one shipment line item
    question: Can I change the quantity on a single shipment line?
  phrasing_ops: 28
  slug: procore-shipments-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Signature API from Procore — 6 operation(s) for signature.
  name: Procore Signature API
  phrasing_intents:
  - id: listSignatures
    intent: List signatures on time and material entries
    question: Which signatures exist on a project's time and material entries?
  - id: showASignature
    intent: Get a time and material entry signature
    question: Who signed a time and material entry?
  - id: deleteSignature
    intent: Delete a time and material entry signature
    question: How do I remove a signature from a time and material entry?
  - id: deleteMultipleSignatures
    intent: Bulk delete time and material entry signatures
    question: Can I delete several signatures on time and material entries at once?
  - id: showASignature2
    intent: Get a timesheet signature
    question: Who signed a timesheet?
  - id: deleteASignature
    intent: Delete a timesheet signature
    question: How do I remove a signature from a timesheet?
  - id: listSignatures2
    intent: List signatures on a project's timesheets
    question: Which signatures exist on a project's timesheets?
  - id: showASignature3
    intent: Get a timesheet signature
    question: Who signed the timesheets on a given project?
  phrasing_ops: 9
  slug: procore-signature-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Specifications API from Procore — 43 operation(s) for specifications.
  name: Procore Specifications API
  phrasing_intents:
  - id: deleteSpecificationAreaTransfer
    intent: Delete a specification area transfer
    question: How do I remove a specification area transfer from a project?
  - id: createSpecificationArea
    intent: Create a specification area
    question: How do I add a new specification area to a project?
  - id: listSpecificationAreasForAProject
    intent: List specification areas in a project
    question: What specification areas exist in a Procore project?
  - id: updateSpecificationArea
    intent: Update a specification area
    question: How do I rename or edit an existing specification area?
  - id: deleteSpecificationArea
    intent: Delete a specification area
    question: How do I delete a specification area from a project?
  - id: listSpecificationSectionDivisionsForAProject
    intent: List section divisions for a project
    question: Which section divisions exist in a project?
  - id: createSpecificationSectionDivisionForAProject
    intent: Create a section division for a project
    question: How do I add a new section division to a project?
  - id: listSpecificationSectionsDivisions
    intent: List section divisions for a project (v2.0)
    question: What section divisions are in a project using the v2.0 endpoint?
  phrasing_ops: 56
  slug: procore-specifications-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Specifications User Permissions API from Procore — 2 operation(s) for specifications user permissions.
  name: Procore Specifications User Permissions API
  phrasing_intents:
  - id: getTheSpecificationsUserPermissions
    intent: Get specifications user permissions
    question: Who has access to the specifications in a project?
  - id: updateTheSpecificationsUserPermissions
    intent: Change a user's specifications access
    question: How do I give a user admin access to specifications?
  phrasing_ops: 2
  slug: procore-specifications-user-permissions-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Standard Cost Codes API from Procore — 1 operation(s) for standard cost codes.
  name: Procore Standard Cost Codes API
  phrasing_intents:
  - id: updateStandardCostCode
    intent: Update a standard cost code
    question: How do I change the name of a standard cost code?
  - id: deleteStandardCostCode
    intent: Delete a standard cost code
    question: How do I remove a standard cost code from an ERP-integrated company?
  phrasing_ops: 2
  slug: procore-standard-cost-codes-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Status API from Procore — 3 operation(s) for status.
  name: Procore Status API
  phrasing_intents:
  - id: getAllEquipmentStatuses
    intent: List equipment statuses for a company
    question: What equipment statuses are defined for my company?
  - id: createEquipmentStatus
    intent: Create an equipment status for a company
    question: How do I add a new equipment status to my company?
  - id: deleteEquipmentStatus
    intent: Delete an equipment status from a company
    question: How do I remove an equipment status from my company?
  - id: updateEquipmentStatus
    intent: Update an equipment status for a company
    question: Can I rename or deactivate an existing equipment status?
  - id: getAllEquipmentStatuses_1
    intent: List equipment statuses for a project
    question: What equipment statuses are defined for a project?
  phrasing_ops: 5
  slug: procore-status-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Sub Jobs API from Procore — 3 operation(s) for sub jobs.
  name: Procore Sub Jobs API
  phrasing_intents:
  - id: listSubJobs
    intent: List sub jobs in a project
    question: What sub jobs are set up in a project?
  - id: createSubJob
    intent: Create a sub job
    question: How do I add a new sub job to a project?
  - id: showSubJob
    intent: Get a sub job
    question: What are the details of one sub job?
  - id: updateSubJob
    intent: Update a sub job
    question: How do I edit an existing sub job?
  - id: deleteSubJob
    intent: Delete a sub job (deprecated)
    question: Is there still a deprecated endpoint for deleting a sub job?
  - id: syncSubJobs
    intent: Bulk update sub jobs
    question: Can I update many sub jobs in one call?
  phrasing_ops: 6
  slug: procore-sub-jobs-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The submittal_logs API from Procore — 3 operation(s) for submittal_logs.
  name: Procore Submittal Logs API
  phrasing_intents:
  - id: closeAndDistributeASubmittalLog
    intent: Close and distribute a submittal log
    question: How do I mark a submittal log as closed and send it to recipients?
  - id: listSubmittals
    intent: List submittals (deprecated)
    question: Is the old submittal logs list endpoint still supported?
  - id: showSubmittal
    intent: Get a submittal (deprecated)
    question: Is the old submittal show endpoint deprecated?
  phrasing_ops: 3
  slug: procore-submittal-logs-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Submittal Packages API from Procore — 1 operation(s) for submittal packages.
  name: Procore Submittal Packages API
  phrasing_intents:
  - id: listSubmittalPackagesOnAProject
    intent: List submittal packages on a project
    question: Which submittal packages are set up on a project?
  phrasing_ops: 1
  slug: procore-submittal-packages-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Submittal Statuses API from Procore — 1 operation(s) for submittal statuses.
  name: Procore Submittal Statuses API
  phrasing_intents:
  - id: listSubmittalStatuses
    intent: List submittal statuses
    question: What submittal statuses exist for a company's submittals?
  phrasing_ops: 1
  slug: procore-submittal-statuses-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Submittal Types API from Procore — 1 operation(s) for submittal types.
  name: Procore Submittal Types API
  phrasing_intents:
  - id: listSubmittalTypes
    intent: List submittal types
    question: What submittal types are defined for a company?
  phrasing_ops: 1
  slug: procore-submittal-types-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Submittals API from Procore — 76 operation(s) for submittals.
  name: Procore Submittals API
  phrasing_intents:
  - id: returnAListOfAllExternalSubmittals
    intent: List external submittals in a project
    question: Which submittals were imported from upstream projects on this project?
  - id: returnAnExternalSubmittal
    intent: Get one external submittal
    question: How do I look up a single submittal imported from another project?
  - id: updateLinkedLocalSubmittalsForAnExternalSubmittal
    intent: Link or unlink local submittals to an external submittal
    question: Can I link local submittals to an external submittal so it's tracked on this project?
  - id: downloadAListOfExternalSubmittals
    intent: Download the external submittals list
    question: Can I export the list of external submittals as a CSV or PDF?
  - id: listRevisionsForAnExternalSubmittal
    intent: List revisions of an external submittal
    question: What revisions exist for an external submittal?
  - id: showAdvancedExportOptionsForAnExternalSubmittal
    intent: Get advanced export options for an external submittal
    question: What cover sheet and attachment options exist when exporting an external submittal?
  - id: createAnAdvancedExportForAnExternalSubmittal
    intent: Start an advanced export of an external submittal
    question: Can I export an external submittal as a PDF or ZIP with its attachments?
  - id: listAvailableExternalSubmittalFilterOptions
    intent: List filter options for external submittals
    question: What filter values can I use to search external submittals?
  phrasing_ops: 83
  slug: procore-submittals-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Support Pins API from Procore — 1 operation(s) for support pins.
  name: Procore Support Pins API
  phrasing_intents:
  - id: fetchActiveSupportPin
    intent: Get the active support pin for a company
    question: Is there an active support pin set for my company?
  - id: createSupportPin
    intent: Create a support pin for a company
    question: How do I set a support pin for a company?
  phrasing_ops: 2
  slug: procore-support-pins-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Task Item Assignee Options API from Procore — 1 operation(s) for task item assignee options.
  name: Procore Task Item Assignee Options API
  phrasing_intents:
  - id: listTaskItemsAssigneeOptions
    intent: List users who can be assigned to task items
    question: Which users can I assign to task items on a project?
  phrasing_ops: 1
  slug: procore-task-item-assignee-options-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Task Item Categories API from Procore — 1 operation(s) for task item categories.
  name: Procore Task Item Categories API
  phrasing_intents:
  - id: listTaskItemCategories
    intent: List task item categories in a project
    question: What task item categories exist in a project?
  phrasing_ops: 1
  slug: procore-task-item-categories-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Task Item Comments API from Procore — 2 operation(s) for task item comments.
  name: Procore Task Item Comments API
  phrasing_intents:
  - id: listTaskItemComments
    intent: List comments on task items
    question: What comments have been left on a task item in a project?
  - id: createATaskItemComment
    intent: Comment on a task item
    question: How do I add a comment to a task item?
  - id: updateATaskItemComment
    intent: Edit a task item comment
    question: Can I edit a comment I already left on a task item?
  - id: deleteATaskItemComment
    intent: Delete a task item comment
    question: How do I delete a comment left on a task item?
  phrasing_ops: 4
  slug: procore-task-item-comments-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Task Items API from Procore — 6 operation(s) for task items.
  name: Procore Task Items API
  phrasing_intents:
  - id: listTaskItemCategories
    intent: List task item categories
    question: What task item categories are created on this project?
  - id: listTaskItemComments
    intent: List comments on task items
    question: What comments have been left on a task item in a project?
  - id: createATaskItemComment
    intent: Comment on a task item
    question: How do I leave a comment on a task item?
  - id: updateATaskItemComment
    intent: Edit an existing task item comment
    question: Can I edit a comment I already left on a task item?
  - id: deleteATaskItemComment
    intent: Delete a task item comment
    question: How do I remove a comment from a task item?
  - id: sendUnsentTaskItems
    intent: Send unsent task items
    question: How do I email people who haven't received a task item yet?
  - id: listTaskItems
    intent: List task items
    question: What tasks are assigned to a specific employee?
  - id: createTaskItem
    intent: Add a task item
    question: How do I add a new item to the to-do list?
  phrasing_ops: 11
  slug: procore-task-items-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Task Items Distribution Members API from Procore — 2 operation(s) for task items distribution members.
  name: Procore Task Items Distribution Members API
  phrasing_intents:
  - id: listTaskItemsDistributionMemberOptions
    intent: List task item distribution options
    question: Who can be added as a distribution member for task items?
  - id: listDefaultTaskItemsProjectDistributionMembers
    intent: List default task item distribution members
    question: Which users are the default task item distribution members for a project?
  phrasing_ops: 2
  slug: procore-task-items-distribution-members-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Tasks API from Procore — 3 operation(s) for tasks.
  name: Procore Tasks API
  phrasing_intents:
  - id: listTasks
    intent: List tasks in a project
    question: What tasks are on a project?
  - id: createTask
    intent: Create a task
    question: How do I add a new task to a project?
  - id: syncTasks
    intent: Create or update many tasks at once
    question: Can I bulk create or update tasks in a project?
  - id: showTask
    intent: Get a task
    question: How do I see the details of one task?
  - id: updateTask
    intent: Update a task
    question: How do I change a task's description or assignee?
  - id: deleteTask
    intent: Delete a task
    question: How do I delete a task?
  phrasing_ops: 6
  slug: procore-tasks-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Tax API from Procore — 6 operation(s) for tax.
  name: Procore Tax API
  phrasing_intents:
  - id: listTaxCodes
    intent: List tax codes for a company
    question: What tax codes are defined for my company?
  - id: createTaxCode
    intent: Create a tax code
    question: How do I add a new tax code for a company?
  - id: showTaxCode
    intent: Get a tax code
    question: What rate is set on a specific tax code?
  - id: updateTaxCode
    intent: Update a tax code
    question: Can I change the rate on an existing tax code?
  - id: syncTaxCodes
    intent: Create or update many tax codes at once
    question: Can I bulk create or update tax codes from a spreadsheet?
  - id: listTaxTypes
    intent: List tax types for a company
    question: Which tax types are set up for my company?
  - id: createTaxType
    intent: Create a tax type
    question: How do I add a new tax type like VAT or GST?
  - id: showTaxType
    intent: Get a tax type
    question: What details are stored on a tax type?
  phrasing_ops: 11
  slug: procore-tax-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Tax Codes API from Procore — 4 operation(s) for tax codes.
  name: Procore Tax Codes API
  phrasing_intents:
  - id: createTaxCode2
    intent: Create a tax code
    question: How do I add a new tax code for a company?
  - id: getTaxCodes
    intent: List tax codes for a company
    question: What tax codes are set up for our company?
  - id: bulkCreateTaxCodes
    intent: Create tax codes in bulk
    question: Can I import many tax codes into a company at once?
  - id: bulkUpdateTaxCodes
    intent: Update tax codes in bulk
    question: Can I update several tax codes across a company in one request?
  - id: updateTaxCode2
    intent: Update a tax code
    question: How do I change the rate on an existing tax code?
  phrasing_ops: 5
  slug: procore-tax-codes-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Tax Project Codes API from Procore — 2 operation(s) for tax project codes.
  name: Procore Tax Project Codes API
  phrasing_intents:
  - id: getTaxProjectCodes
    intent: List tax project codes for a project
    question: What tax project codes are set up on my project?
  - id: getEligibleTaxProjectCodes
    intent: List tax codes eligible for a project
    question: Which tax codes are eligible to be applied on a specific Procore project?
  phrasing_ops: 2
  slug: procore-tax-project-codes-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Tax Project Configuration API from Procore — 1 operation(s) for tax project configuration.
  name: Procore Tax Project Configuration API
  phrasing_intents:
  - id: getTaxProjectConfiguration
    intent: Get a project's tax configuration
    question: Is tax enabled on a project and which tax codes are allowed?
  - id: updateTaxProjectConfiguration
    intent: Update a project's tax configuration
    question: How do I turn tax on or off for a project?
  phrasing_ops: 2
  slug: procore-tax-project-configuration-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Tax Rates API from Procore — 3 operation(s) for tax rates.
  name: Procore Tax Rates API
  phrasing_intents:
  - id: getTaxRates
    intent: Get tax rates for a tax code
    question: What tax rates apply to a particular tax code in my company?
  - id: createTaxRate
    intent: Add a tax rate to a tax code
    question: How do I add a new tax rate to a tax code?
  - id: updateTaxRate
    intent: Change an existing tax rate
    question: How do I change the percentage of an existing tax rate?
  - id: deleteTaxRate
    intent: Delete a future tax rate
    question: Can I remove a tax rate that hasn't started yet?
  - id: getTaxRatesStatusSummary
    intent: Check the status of tax rates
    question: Which tax rates are currently in effect for a set of codes?
  phrasing_ops: 5
  slug: procore-tax-rates-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The TBD API from Procore — 3 operation(s) for tbd.
  name: Procore TBD API
  phrasing_intents:
  - id: checkPdfGenerationStatus
    intent: Check a commitment change order batch PDF
    question: Has the PDF for my commitment change order batch finished generating?
  - id: checkPdfGenerationStatus2
    intent: Check a Commitment CO PDF generation status
    question: Has the PDF for this commitment change order finished generating?
  - id: createPdfExportForCommitmentContracts
    intent: Generate a PDF for a commitment contract
    question: How do I generate a PDF of a commitment contract?
  - id: checkPdfGenerationStatus3
    intent: Check a commitment contract PDF
    question: Has the PDF for my commitment contract finished generating?
  phrasing_ops: 4
  slug: procore-tbd-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Telematics API from Procore — 4 operation(s) for telematics.
  name: Procore Telematics API
  phrasing_intents:
  - id: saveDiagnosticsData
    intent: Save raw telematics diagnostic data
    question: How do I post GPS and engine diagnostic readings from a connected machine?
  - id: receiveAempData_1
    intent: Save AEMP 2.0 data for linked equipment
    question: How do I send AEMP 2.0 telematics data for machines already linked to a provider?
  - id: getDiagnosticsFields
    intent: List supported telematics fields
    question: What diagnostic keys and units does telematics support?
  - id: receiveAempDataForEquipmentSync_1
    intent: Save AEMP 2.0 data and link new equipment
    question: How do I link a new machine to my telematics provider account while posting diagnostics?
  phrasing_ops: 4
  slug: procore-telematics-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The thumbnail-controller API from Procore — 4 operation(s) for thumbnail-controller.
  name: Procore Thumbnail Controller API
  phrasing_intents:
  - id: getThumbnailsProject
    intent: Get thumbnail URLs for a project file
    question: Can I get the thumbnail URLs for one file inside a project?
  - id: getThumbnailsCompany
    intent: Get thumbnail URLs for a company-level file
    question: Can I fetch thumbnails for a single file at the company level without going through a project?
  - id: getBulkThumbnailsProject
    intent: Get thumbnails for many files in a project
    question: How do I fetch thumbnail URLs for several files in one project at once?
  - id: getBulkThumbnailsCompany
    intent: Get thumbnails for many company-level files
    question: Can I fetch thumbnails for a batch of company-level files in one request?
  phrasing_ops: 4
  slug: procore-thumbnail-controller-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Time And Material Attachment API from Procore — 2 operation(s) for time and material attachment.
  name: Procore Time And Material Attachment API
  phrasing_intents:
  - id: deleteATimeAndMaterialAttachment
    intent: Delete a time and material attachment
    question: How do I remove one time and material attachment?
  - id: showAnIndividualTimeAndMaterialAttachment
    intent: Get a time and material attachment
    question: What does one time and material attachment record contain?
  - id: bulkDeleteTimeAndMaterialAttachments
    intent: Delete many time and material attachments
    question: Can I delete several time and material attachments at once?
  phrasing_ops: 3
  slug: procore-time-and-material-attachment-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Time and Material Attachments API from Procore — 1 operation(s) for time and material attachments.
  name: Procore Time and Material Attachments API
  phrasing_intents:
  - id: listAllAttachments
    intent: List time and material attachments
    question: Which time and material attachments exist on a project?
  - id: createAttachment4
    intent: Attach files to a time and material entry
    question: How do I attach files to a time and material entry?
  phrasing_ops: 2
  slug: procore-time-and-material-attachments-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Time And Material Entry API from Procore — 8 operation(s) for time and material entry.
  name: Procore Time And Material Entry API
  phrasing_intents:
  - id: updateMultipleTimeAndMaterialEntries
    intent: Update several time and material entries at once
    question: How do I correct multiple time and material entries in one request?
  - id: showTimeAndMaterialEntry
    intent: Get one time and material entry
    question: What details are stored on a single time and material entry?
  - id: updateATimeAndMaterialEntry
    intent: Update one time and material entry
    question: How do I edit a single time and material entry?
  - id: deleteATimeAndMaterialEntry
    intent: Delete a time and material entry
    question: How do I remove a time and material entry from a project?
  - id: showChangeHistory
    intent: Show changes to a time and material entry
    question: Who changed a time and material entry and when?
  - id: emailATimeAndMaterialEntry
    intent: Email a time and material entry
    question: How do I email a time and material entry to someone?
  - id: createAPieceOfEquipment
    intent: Add equipment to a time and material entry
    question: How do I record equipment hours on a time and material entry?
  - id: restoreATimeAndMaterialEntry
    intent: Restore a deleted time and material entry
    question: How do I bring back a time and material entry I deleted?
  phrasing_ops: 11
  slug: procore-time-and-material-entry-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Time and Material Entry Configurable Field Sets API from Procore — 1 operation(s) for time and material entry configurable field sets.
  name: Procore Time and Material Entry Configurable Field Sets API
  phrasing_intents:
  - id: listAllTimeAndMaterialEntryConfigurableFieldSets
    intent: List configurable field sets for time and material entries
    question: Which configurable field sets are available for time and material entries on a project?
  phrasing_ops: 1
  slug: procore-time-and-material-entry-configurable-field-sets-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Time And Material Equipment Log API from Procore — 5 operation(s) for time and material equipment log.
  name: Procore Time And Material Equipment Log API
  phrasing_intents:
  - id: showTimeAndMaterialEquipmentLog
    intent: Get a time and material equipment log
    question: How do I see the details of one equipment log on a project?
  - id: updateATimeAndMaterialEquipmentLog
    intent: Update a time and material equipment log
    question: How do I correct an equipment log entry?
  - id: deleteATimeAndMaterialEquipmentLog
    intent: Delete a time and material equipment log
    question: How do I remove an equipment log from a project?
  - id: createANewTimeAndMaterialEquipmentLog
    intent: Create an equipment log entry
    question: How do I record a new piece of equipment used on a project?
  - id: listOfAllTimeAndMaterialEquipmentLogs
    intent: List equipment logs on a project
    question: Which equipment logs have been recorded on a project?
  - id: bulkDeleteTimeAndMaterialEquipmentLogs
    intent: Delete many equipment logs at once
    question: Can I delete several equipment logs in one request?
  - id: bulkCreateTimeAndMaterialEquipmentLogs
    intent: Create many equipment logs at once
    question: Can I add a batch of equipment logs to a project in one call?
  - id: bulkUpdateTimeAndMaterialEquipmentLogs
    intent: Update many equipment logs at once
    question: Can I edit several equipment logs in one request?
  phrasing_ops: 8
  slug: procore-time-and-material-equipment-log-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Time And Material Notification API from Procore — 1 operation(s) for time and material notification.
  name: Procore Time And Material Notification API
  phrasing_intents:
  - id: showTimeAndMaterialNotification
    intent: Get a project's time and material notification
    question: What does the time and material notification on a project contain?
  - id: updateATimeAndMaterialNotification
    intent: Update a time and material notification
    question: How do I edit an existing time and material notification?
  - id: deleteATimeAndMaterialNotification
    intent: Delete a time and material notification
    question: How do I delete the time and material notification from a project?
  - id: createANewTimeAndMaterialNotification
    intent: Create a time and material notification
    question: How do I create a time and material notification for a project?
  phrasing_ops: 4
  slug: procore-time-and-material-notification-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Time and Material Signature API from Procore — 1 operation(s) for time and material signature.
  name: Procore Time and Material Signature API
  phrasing_intents:
  - id: createSignatureForTimeAndMaterialEntry
    intent: Sign a time and material entry
    question: How do I sign a time and material entry for a project?
  phrasing_ops: 1
  slug: procore-time-and-material-signature-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Time And Material Timecard API from Procore — 5 operation(s) for time and material timecard.
  name: Procore Time And Material Timecard API
  phrasing_intents:
  - id: listTimeAndMaterialTimecards
    intent: List time and material timecards
    question: What time and material timecards have been entered on a project?
  - id: createTimeAndMaterialTimecard
    intent: Create a time and material timecard
    question: How do I record a day's work on a time and material contract?
  - id: showTimeAndMaterialTimecard
    intent: Get a time and material timecard
    question: What hours and materials are on a specific time and material timecard?
  - id: updateTimeAndMaterialTimecard
    intent: Update a time and material timecard
    question: How do I correct hours on a time and material timecard?
  - id: deleteTimeAndMaterialTimecard
    intent: Delete a time and material timecard
    question: How do I remove a time and material timecard?
  - id: bulkDeleteTimeAndMaterialTimecards
    intent: Bulk delete time and material timecards
    question: Can I delete several time and material timecards at once?
  - id: bulkCreateTimeAndMaterialTimecards
    intent: Bulk create time and material timecards
    question: How do I add many time and material entries in one request?
  - id: bulkUpdateTimeAndMaterialTimecards
    intent: Bulk update time and material timecards
    question: Can I update many time and material entries in a single request?
  phrasing_ops: 8
  slug: procore-time-and-material-timecard-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Timecard Entries API from Procore — 1 operation(s) for timecard entries.
  name: Procore Timecard Entries API
  phrasing_intents:
  - id: listTimecardTimeTypes
    intent: List timecard time types
    question: What time types can workers record on timecards in a project?
  phrasing_ops: 1
  slug: procore-timecard-entries-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Timecards API from Procore — 2 operation(s) for timecards.
  name: Procore Timecards API
  phrasing_intents:
  - id: listTimecardEntries
    intent: List timecard entries for a date range
    question: How do I pull all timecard entries from a project for a given week?
  - id: createTimecardEntry
    intent: Add a timecard entry
    question: How do I record a worker's hours on a timecard?
  - id: showTimecardEntry
    intent: Get a timecard entry
    question: What hours and notes are on one timecard entry?
  - id: updateTimecardEntry
    intent: Update a timecard entry
    question: How do I correct a mistake on a timecard entry?
  - id: deleteTimecardEntry
    intent: Delete a timecard entry
    question: How do I remove a timecard entry?
  phrasing_ops: 5
  slug: procore-timecards-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Timecards (Company) API from Procore — 5 operation(s) for timecards (company).
  name: Procore Timecards (Company) API
  phrasing_intents:
  - id: listTimecardEntriesCompany
    intent: List timecard entries for a company
    question: How do I pull all timecard entries for a company?
  - id: createTimecardEntryCompany
    intent: Create a timecard entry for a company
    question: How do I add a new timecard entry for a company?
  - id: showTimecardEntryCompany
    intent: Get a company timecard entry
    question: How do I view one timecard entry in a company?
  - id: updateTimecardEntryCompany
    intent: Update a company timecard entry
    question: How do I edit an existing timecard entry in a company?
  - id: deleteTimecardEntryCompany
    intent: Delete a company timecard entry
    question: How do I delete a timecard entry from a company?
  - id: showTimecardEntryChangeHistoryCompany
    intent: Get change history of a company timecard entry
    question: How do I see who changed a company timecard entry and when?
  - id: listTimecardTimeTypes2
    intent: List timecard time types for a company
    question: What time types are available for timecard entries in a company?
  - id: updateTimecardTimeType
    intent: Update a company timecard time type
    question: How do I rename or edit a time type used on company timecards?
  phrasing_ops: 8
  slug: procore-timecards-company-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Timecards (Project) API from Procore — 5 operation(s) for timecards (project).
  name: Procore Timecards (Project) API
  phrasing_intents:
  - id: listTimecardEntriesProject
    intent: List daily log entries for a project
    question: How do I pull the daily timecard entries for a project?
  - id: createTimecardEntryProject
    intent: Enter a day's hours on a project timecard
    question: How do I add hours a worker clocked in on a project?
  - id: showTimecardEntryProject
    intent: Get a daily log entry
    question: How do I view one daily log entry on a project?
  - id: updateTimecardEntryProject
    intent: Update a daily log entry
    question: How do I edit an existing daily log entry?
  - id: deleteTimecardEntryProject
    intent: Delete a daily log entry
    question: How do I delete a daily log entry from a project?
  - id: updateTimecardEntrySignatureProject
    intent: Sign a daily log entry
    question: How do I sign a daily log entry with a signature?
  - id: removeSignatureFromTimecardEntryProject
    intent: Remove a signature from a daily log entry
    question: How do I remove a signature from a daily log entry?
  - id: bulkCreate2
    intent: Create many daily log entries at once
    question: How do I create several daily log entries in one request?
  phrasing_ops: 8
  slug: procore-timecards-project-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The timeline-events-controller API from Procore — 2 operation(s) for timeline-events-controller.
  name: Procore Timeline Events Controller API
  phrasing_intents:
  - id: listTimelineEvents
    intent: List timeline events in a schedule
    question: What timeline events are in a schedule?
  - id: createTimelineEvents
    intent: Create a timeline event
    question: How do I add a new milestone to a schedule?
  - id: getTimelineEventsById
    intent: Get a timeline event
    question: What are the dates and type of one timeline event?
  - id: deleteTimelineEvents
    intent: Delete a timeline event
    question: How do I remove a timeline event from a schedule?
  - id: updateTimelineEvents
    intent: Update a timeline event
    question: Can I change the dates of an existing timeline event?
  phrasing_ops: 5
  slug: procore-timeline-events-controller-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Timesheet API from Procore — 11 operation(s) for timesheet.
  name: Procore Timesheet API
  phrasing_intents:
  - id: createSignatureForTimesheet
    intent: Create a company timesheet signature
    question: How do I add a signature to a timesheet for my company?
  - id: exportCompanyTimeIndexToCsv
    intent: Export company timesheets as CSV (deprecated)
    question: Is there a deprecated way to export all company timesheets to CSV?
  - id: createSignatureForTimesheet2
    intent: Create a project timesheet signature
    question: How do I add a signature to a timesheet for a project?
  - id: showATimesheet
    intent: Get a project timesheet
    question: How do I view one timesheet in a project?
  - id: updateTimesheet
    intent: Update a project timesheet
    question: How do I edit the hours on a timesheet?
  - id: deleteTimesheet
    intent: Delete a project timesheet
    question: How do I delete a timesheet from a project?
  - id: createTimesheet
    intent: Create a project timesheet
    question: How do I create a new timesheet for a project?
  - id: updateTimecardEntries
    intent: Update timesheet entry dates
    question: How do I change the dates of timesheet entries?
  phrasing_ops: 15
  slug: procore-timesheet-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Timesheets API from Procore — 25 operation(s) for timesheets.
  name: Procore Timesheets API
  phrasing_intents:
  - id: showRoundingConfiguration
    intent: Get a company's timecard rounding rules
    question: What time increments and rounding rules does our company use for timesheets?
  - id: createRoundingConfiguration
    intent: Set a company's timecard rounding rules
    question: How do I change how hours are rounded on our company's timesheets?
  - id: updateRoundingConfiguration
    intent: Change a company's timecard rounding rules
    question: Can I change the rounding increment on our company's timesheets?
  - id: deleteRoundingConfiguration
    intent: Remove a company's timecard rounding rules
    question: Can I clear the rounding rules from our company's timesheets?
  - id: showTimesheetToBudgetConfiguration
    intent: Get a company's timesheet-to-budget mapping
    question: Which budget cost code does each labor timesheet entry default to?
  - id: createTimesheetToBudgetConfiguration
    intent: Set a company's timesheet-to-budget mapping
    question: How do I map labor timesheet entries to a budget cost code?
  - id: updateTimesheetToBudgetConfiguration
    intent: Change a company's timesheet-to-budget mapping
    question: Can I change the budget cost code used for labor timecard entries?
  - id: deleteTimesheetToBudgetConfiguration
    intent: Remove a company's timesheet-to-budget mapping
    question: Can I clear the timesheet-to-budget mapping for our company?
  phrasing_ops: 33
  slug: procore-timesheets-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The ToDos API from Procore — 3 operation(s) for todos.
  name: Procore To Dos API
  phrasing_intents:
  - id: createTodo
    intent: Create a todo item for a project
    question: How do I create a todo item for a project?
  - id: syncTodos
    intent: Create or update todos in bulk
    question: Can I create or update many todos at once?
  - id: showTodo
    intent: Get a todo item
    question: What are the details of a todo item?
  - id: updateTodo
    intent: Update a todo item
    question: Can I edit an existing todo item?
  - id: deleteTodo
    intent: Delete a todo item
    question: How do I delete a todo item?
  phrasing_ops: 5
  slug: procore-todos-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Trades API from Procore — 2 operation(s) for trades.
  name: Procore Trades API
  phrasing_intents:
  - id: listTrades
    intent: List trades
    question: What trades are set up in my Procore company?
  - id: createTrade
    intent: Create a trade
    question: How do I add a new trade to a company?
  - id: showTrade
    intent: Get a trade
    question: What are the details of one trade?
  phrasing_ops: 3
  slug: procore-trades-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Transfers API from Procore — 14 operation(s) for transfers.
  name: Procore Transfers API
  phrasing_intents:
  - id: Transfers_PatchTransfer
    intent: Update a materials transfer header
    question: How do I change the notes on a materials transfer?
  - id: Transfers_DeleteTransfer
    intent: Recycle a materials transfer
    question: How do I recycle a materials transfer?
  - id: Transfers_GetDetails
    intent: Get a materials transfer document
    question: What are the header details of a materials transfer?
  - id: Transfers_CreateTransfer
    intent: Create a materials transfer
    question: How do I create a stand-alone materials transfer?
  - id: Transfers_GetPaginatedTransfers
    intent: List materials transfers in a project
    question: Which materials transfers exist in my project?
  - id: Transfers_AddTransferLineItem
    intent: Add a material line item to a transfer
    question: How do I put a material onto a transfer document in a project?
  - id: Transfers_GetLineItemsForResource
    intent: List line items on a materials transfer
    question: What materials were moved in a transfer?
  - id: Transfers_ConsolidateTransfer
    intent: Consolidate a material from multiple locations
    question: How do I move all acceptable-status inventory of a material into one location?
  phrasing_ops: 22
  slug: procore-transfers-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Type API from Procore — 3 operation(s) for type.
  name: Procore Type API
  phrasing_intents:
  - id: getAllEquipmentTypes
    intent: List equipment types on a project
    question: Which equipment types are registered on a project?
  - id: createEquipmentType
    intent: Add an equipment type to a project
    question: How do I add a new equipment type to a project?
  - id: getAllEquipmentTypes_1
    intent: List company-level equipment types
    question: What equipment types exist company-wide?
  - id: createEquipmentType_1
    intent: Add a company equipment type
    question: How do I add an equipment type at the company level?
  - id: deleteEquipmentType
    intent: Delete an equipment type from a company
    question: Can I delete an equipment type from a company?
  - id: updateEquipmentType
    intent: Update an equipment type on a company
    question: How do I rename a company equipment type?
  phrasing_ops: 6
  slug: procore-type-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Unit of Measure API from Procore — 1 operation(s) for unit of measure.
  name: Procore Unit of Measure API
  phrasing_intents:
  - id: getConfigurationForUomMasterList
    intent: Get unit of measure constraints
    question: What is the maximum length allowed for unit of measure names on commitment line items?
  phrasing_ops: 1
  slug: procore-unit-of-measure-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Unit of Measure Categories API from Procore — 1 operation(s) for unit of measure categories.
  name: Procore Unit of Measure Categories API
  phrasing_intents:
  - id: listUnitOfMeasureCategories
    intent: List unit of measure categories
    question: What are the standard unit of measure categories like time, length and volume?
  phrasing_ops: 1
  slug: procore-unit-of-measure-categories-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Units of Measure API from Procore — 3 operation(s) for units of measure.
  name: Procore Units of Measure API
  phrasing_intents:
  - id: listUnitsOfMeasure
    intent: List units of measure
    question: What units of measure are configured for my company?
  - id: createUnitOfMeasure
    intent: Create a custom unit of measure
    question: How do I add a new custom unit of measure?
  - id: showUnitOfMeasure
    intent: Get a unit of measure
    question: What name and category does a unit of measure have?
  - id: updateUnitOfMeasure
    intent: Rename or reassign a unit of measure
    question: Can I rename a unit of measure?
  - id: deleteUnitOfMeasure
    intent: Delete a custom unit of measure
    question: How do I remove a custom unit of measure?
  - id: syncUnitsOfMeasure
    intent: Create, update and delete units of measure in one call
    question: Can I sync a batch of units of measure in one request?
  phrasing_ops: 6
  slug: procore-units-of-measure-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Unmanaged Equipment API from Procore — 2 operation(s) for unmanaged equipment.
  name: Procore Unmanaged Equipment API
  phrasing_intents:
  - id: getEquipmentUnmanaged
    intent: List unmanaged equipment on a project
    question: What unmanaged equipment is on a project?
  - id: createEquipmentUnmanaged
    intent: Add unmanaged equipment to a project
    question: How do I add equipment a project doesn't manage?
  - id: updateEquipmentUnmanaged
    intent: Activate or deactivate unmanaged equipment
    question: Can I mark unmanaged equipment as inactive?
  phrasing_ops: 3
  slug: procore-unmanaged-equipment-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Upload Requirements API from Procore — 1 operation(s) for upload requirements.
  name: Procore Upload Requirements API
  phrasing_intents:
  - id: ProjectUploadRequirementsV2Controller_getProjectUploadRequirementListV2_0
    intent: List upload requirements for a project (v2.0)
    question: What upload requirements are set for a project on the v2.0 API?
  - id: ProjectUploadRequirementsV2Controller_getProjectUploadRequirementListV2_1
    intent: List upload requirements for a project (v2.1)
    question: What upload requirements does a project have on the v2.1 API?
  phrasing_ops: 2
  slug: procore-upload-requirements-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The User API from Procore — 1 operation(s) for user.
  name: Procore User API
  phrasing_intents:
  - id: showUserInfo
    intent: Get the current user's profile
    question: Who am I logged in as in Procore?
  phrasing_ops: 1
  slug: procore-user-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Vendor Options API from Procore — 2 operation(s) for vendor options.
  name: Procore Vendor Options API
  phrasing_intents:
  - id: listDailyConstructionReportLogsVendorOptions
    intent: List vendors for daily report logs
    question: Which vendors can I assign to a new daily construction report log?
  - id: listManpowerLogsVendorOptions
    intent: List vendors for a manpower log
    question: Which vendors can I assign to a new manpower log on a project?
  phrasing_ops: 2
  slug: procore-vendor-options-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Visitor Logs API from Procore — 2 operation(s) for visitor logs.
  name: Procore Visitor Logs API
  phrasing_intents:
  - id: listVisitorLogs
    intent: List daily visitor logs
    question: How do I list visitor logs for a project today?
  - id: createVisitorLog
    intent: Log a visitor's site visit
    question: How do I record a visitor's arrival at a jobsite?
  - id: showVisitorLogs
    intent: Get one visitor log
    question: What details are recorded in a single visitor log?
  - id: updateVisitorLog
    intent: Update a visitor log
    question: Can I edit a visitor log after it's created?
  - id: deleteVisitorLog
    intent: Delete a visitor log
    question: How do I remove a visitor log?
  phrasing_ops: 5
  slug: procore-visitor-logs-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Waste Logs API from Procore — 2 operation(s) for waste logs.
  name: Procore Waste Logs API
  phrasing_intents:
  - id: listWasteLogs
    intent: List waste disposal logs for a day
    question: What waste was disposed of on a specific day on the project?
  - id: createWasteLog
    intent: Create a waste disposal log
    question: How do I record a load of waste hauled off the site?
  - id: showWasteLogs
    intent: Get one waste disposal log
    question: What details are on a specific waste log?
  - id: updateWasteLog
    intent: Update a waste disposal log
    question: Can I correct the details on a waste log?
  - id: deleteWasteLog
    intent: Delete a waste disposal log
    question: How do I remove a waste log I recorded by mistake?
  phrasing_ops: 5
  slug: procore-waste-logs-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Wbs Attribute Items API from Procore — 4 operation(s) for wbs attribute items.
  name: Procore Wbs Attribute Items API
  phrasing_intents:
  - id: listWbsAttributeItems
    intent: List WBS attribute items in a project
    question: What items are defined for a WBS attribute in my project?
  - id: createWbsAttributeItem
    intent: Create a WBS attribute item
    question: How do I add a new item to a WBS attribute?
  - id: createWbsAttributeItemsInBulk
    intent: Create many WBS attribute items at once
    question: Can I create several WBS attribute items in one request?
  - id: deleteWbsAttributeItem
    intent: Delete a WBS attribute item
    question: How do I remove an item from a WBS attribute?
  - id: updateWbsAttributeItem
    intent: Rename a WBS attribute item
    question: Can I rename an item on a WBS attribute?
  - id: unassignTheAttributeItemsFromTheWbsCodes
    intent: Unassign WBS attribute items from WBS codes
    question: How do I stop WBS codes from carrying certain attribute items?
  - id: assignTheAttributeItemsToTheWbsCodes
    intent: Assign WBS attribute items to WBS codes
    question: How do I attach attribute items to WBS codes?
  phrasing_ops: 7
  slug: procore-wbs-attribute-items-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Wbs Attributes API from Procore — 2 operation(s) for wbs attributes.
  name: Procore Wbs Attributes API
  phrasing_intents:
  - id: listWbsAttributes
    intent: List WBS attributes in a project
    question: What WBS attributes exist in my project?
  - id: createWbsAttributes
    intent: Create a WBS attribute on a project
    question: How do I add a new WBS attribute to a project?
  - id: deleteWbsAttributes
    intent: Delete a WBS attribute from a project
    question: Can I remove a WBS attribute from a project?
  - id: updateWbsAttributes
    intent: Rename a WBS attribute on a project
    question: Can I rename an existing WBS attribute?
  phrasing_ops: 4
  slug: procore-wbs-attributes-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The WBS Codes API from Procore — 9 operation(s) for wbs codes.
  name: Procore WBS Codes API
  phrasing_intents:
  - id: listProjectWbsCodes
    intent: List WBS codes for a project
    question: What work breakdown structure codes exist for a project?
  - id: createAWbsCode
    intent: Create a WBS code
    question: How do I add a new work breakdown structure code to a project?
  - id: bulkCreateWbsCodes
    intent: Create many WBS codes at once
    question: Can I create several WBS codes in one request?
  - id: bulkUpdateWbsCodes
    intent: Update many WBS codes at once
    question: Can I change the status of several WBS codes in one request?
  - id: updateAWbsCode
    intent: Update a WBS code
    question: How do I rename a single work breakdown structure code?
  - id: listWbsCodes
    intent: List WBS codes for a project (v2)
    question: What WBS codes are available in a project using the v2 API?
  - id: unassignTheAttributeItemsFromTheWbsCodes
    intent: Unassign attribute items from WBS codes
    question: How do I remove attribute items from WBS codes?
  - id: assignTheAttributeItemsToTheWbsCodes
    intent: Assign attribute items to WBS codes
    question: How do I attach attribute items to WBS codes?
  phrasing_ops: 11
  slug: procore-wbs-codes-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The WBS Patterns API from Procore — 6 operation(s) for wbs patterns.
  name: Procore WBS Patterns API
  phrasing_intents:
  - id: listCompanyWbsPatterns
    intent: List a company's WBS patterns
    question: What work breakdown structure patterns are defined for my company?
  - id: updateCompanyPatternSSegmentOrder
    intent: Reorder segments in a company pattern
    question: How do I change the segment order on a company's WBS pattern?
  - id: listProjectWbsPatterns
    intent: List a project's WBS patterns
    question: Which work breakdown structure patterns does a project use?
  - id: addSegmentToTheProjectPattern
    intent: Add a segment to a project pattern
    question: How do I add a WBS segment to a project's pattern?
  - id: removeSegmentFromTheProjectPattern
    intent: Remove a segment from a project pattern
    question: How do I remove a WBS segment from a project's pattern?
  - id: updateProjectPatternSSegmentOrder
    intent: Reorder segments on a project pattern
    question: How do I change the order of segments on a WBS pattern in Procore?
  phrasing_ops: 6
  slug: procore-wbs-patterns-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The WBS Segment API from Procore — 1 operation(s) for wbs segment.
  name: Procore WBS Segment API
  phrasing_intents:
  - id: showCompanyWbsSegment
    intent: Get a company work breakdown structure segment
    question: How do I see a company-level WBS segment?
  phrasing_ops: 1
  slug: procore-wbs-segment-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The WBS Segment Item Lists API from Procore — 1 operation(s) for wbs segment item lists.
  name: Procore WBS Segment Item Lists API
  phrasing_intents:
  - id: listCompanyWbsSegmentItemLists
    intent: List item lists for a WBS segment
    question: What item lists are defined for a WBS segment?
  phrasing_ops: 1
  slug: procore-wbs-segment-item-lists-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The WBS Segments API from Procore — 4 operation(s) for wbs segments.
  name: Procore WBS Segments API
  phrasing_intents:
  - id: listCompanyWbsSegments
    intent: List a company's WBS segments
    question: What work breakdown structure segments exist at the company level?
  - id: createACompanyWbsSegment
    intent: Create a company WBS segment
    question: How do I add a new work breakdown structure segment at the company level?
  - id: updateCompanyWbsSegment
    intent: Update a company WBS segment
    question: How do I rename or edit a company-level WBS segment?
  - id: deleteWbsSegment
    intent: Delete a company WBS segment
    question: How do I remove a work breakdown structure segment from a company?
  - id: listProjectWbsSegments
    intent: List a project's WBS segments
    question: What work breakdown structure segments are defined for a project?
  - id: showProjectWbsSegment
    intent: Show a project WBS segment
    question: How do I view one work breakdown structure segment on a project?
  phrasing_ops: 6
  slug: procore-wbs-segments-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The WBS Task Codes API from Procore — 1 operation(s) for wbs task codes.
  name: Procore WBS Task Codes API
  phrasing_intents:
  - id: listProjectWbsTaskCodes
    intent: List a project's WBS task codes
    question: What task codes are set up for a project's Work Breakdown Structure?
  phrasing_ops: 1
  slug: procore-wbs-task-codes-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Weather Logs API from Procore — 6 operation(s) for weather logs.
  name: Procore Weather Logs API
  phrasing_intents:
  - id: listAcceptedWeatherConditions
    intent: List weather conditions for daily logs (legacy)
    question: What sky, ground, temperature, calamity and wind conditions can I record on a weather log?
  - id: listAcceptedWeatherConditions2
    intent: List deprecated weather conditions
    question: What sky, ground, temperature, calamity and wind conditions were accepted in the weather log schema?
  - id: listWeatherLogs
    intent: List weather logs for a date (legacy)
    question: What weather conditions were recorded on a given day for a project?
  - id: createWeatherLog
    intent: Record a weather log (legacy)
    question: How do I record the weather conditions for a day on a project?
  - id: showWeatherLogs
    intent: Get a weather log by date (legacy)
    question: What weather was recorded on a specific day for a project?
  - id: updateWeatherLog
    intent: Update weather log (deprecated path)
    question: Can I edit a weather log through the older daily log weather log path?
  - id: deleteWeatherLog
    intent: Delete a weather log (legacy)
    question: How do I delete a weather log from a project?
  - id: listWeatherLogs2
    intent: List weather logs via the older daily log route
    question: Can I read weather logs from the older daily log weather log endpoint?
  phrasing_ops: 12
  slug: procore-weather-logs-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Webhooks API from Procore — 22 operation(s) for webhooks.
  name: Procore Webhooks API
  phrasing_intents:
  - id: listWebhooksDeliveries
    intent: List deliveries for a legacy webhook hook
    question: Which events has a legacy webhook hook delivered?
  - id: listCompanyWebhooksDeliveries
    intent: List a company's webhook deliveries
    question: What has a company-level webhook delivered?
  - id: listProjectWebhooksDeliveries
    intent: List deliveries of a project's webhook
    question: How do I see which events my project webhook successfully delivered?
  - id: listWebhooksHooks
    intent: List legacy webhook hooks
    question: What legacy webhook hooks exist in a company or project?
  - id: createWebhooksHook
    intent: Create a platform or project webhook hook
    question: How do I create a new webhook hook to receive events for my company?
  - id: updateWebhooksHook
    intent: Update a legacy webhook hook
    question: How do I change a legacy webhook hook's destination?
  - id: deleteWebhooksHook
    intent: Delete a legacy webhook hook
    question: How do I delete a legacy webhook hook?
  - id: listCompanyWebhooksHooks
    intent: List a company's webhook hooks
    question: What webhook hooks exist at the company level?
  phrasing_ops: 36
  slug: procore-webhooks-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Work Activities API from Procore — 2 operation(s) for work activities.
  name: Procore Work Activities API
  phrasing_intents:
  - id: listWorkActivities
    intent: List incident work activities
    question: What work activities are recorded for an incident?
  - id: createWorkActivity
    intent: Create an incident work activity
    question: How do I add a new work activity to an incident?
  - id: showWorkActivity
    intent: Get an incident work activity
    question: What details are stored for one incident work activity?
  - id: updateWorkActivity
    intent: Update an incident work activity
    question: Can I edit an existing incident work activity?
  phrasing_ops: 4
  slug: procore-work-activities-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Work Activity API from Procore — 2 operation(s) for work activity.
  name: Procore Work Activity API
  phrasing_intents:
  - id: deleteWorkActivity
    intent: Delete a work activity
    question: Can I delete a work activity on a project?
  - id: bulkUpdateWorkActivities
    intent: Update many work activities at once
    question: Can I update several work activities in one request?
  phrasing_ops: 2
  slug: procore-work-activity-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Work Classification API from Procore — 6 operation(s) for work classification.
  name: Procore Work Classification API
  phrasing_intents:
  - id: listAllClassification
    intent: List a company's work classifications
    question: What work classifications exist for my company?
  - id: createClassification
    intent: Create a company work classification
    question: How do I add a new work classification to my company?
  - id: showClassification
    intent: Get a company work classification
    question: What details are stored for one company classification?
  - id: updateClassification
    intent: Update a company work classification
    question: Can I edit an existing classification in my company?
  - id: deleteClassification
    intent: Delete a company work classification
    question: How do I delete a classification from my company?
  - id: listAllClassifications
    intent: List a project's work classifications
    question: What work classifications are set up on a project?
  - id: createANewClassification
    intent: Create a project work classification
    question: How do I add a classification to a project?
  - id: showClassification2
    intent: Show a work classification
    question: What details are stored on a classification?
  phrasing_ops: 12
  slug: procore-work-classification-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Work Logs API from Procore — 2 operation(s) for work logs.
  name: Procore Work Logs API
  phrasing_intents:
  - id: listWorkLogs
    intent: List daily work logs
    question: How do I pull the daily work logs for a project?
  - id: createWorkLog
    intent: Create a daily work log
    question: How do I record a day's work on a project?
  - id: showWorkLogs
    intent: Get a daily work log
    question: How do I view one work log?
  - id: updateWorkLog
    intent: Update a daily work log
    question: How do I edit a work log?
  - id: deleteWorkLog
    intent: Delete a daily work log
    question: How do I remove a work log?
  phrasing_ops: 5
  slug: procore-work-logs-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Work Scopes API from Procore — 1 operation(s) for work scopes.
  name: Procore Work Scopes API
  phrasing_intents:
  - id: listWorkScopes
    intent: List predefined work scopes
    question: What work scopes are available for a project?
  phrasing_ops: 1
  slug: procore-work-scopes-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Workflow Bulk Replace Requests API from Procore — 3 operation(s) for workflow bulk replace requests.
  name: Procore Workflow Bulk Replace Requests API
  phrasing_intents:
  - id: createWorkflowBulkReplaceRequest
    intent: Replace assignees across workflows
    question: How do I temporarily replace an assignee across many workflow instances?
  - id: listWorkflowBulkReplaceRequests
    intent: List bulk assignee replacement requests
    question: Which bulk replacement requests have been run across our workflows?
  - id: showWorkflowBulkReplaceRequest
    intent: Get a bulk replace request
    question: What are the details of one bulk assignee replacement request?
  - id: updateWorkflowBulkReplaceRequest
    intent: Change a temporary bulk replace request
    question: Can I extend the end date of a temporary bulk replace request?
  - id: stopTemporaryWorkflowBulkReplaceRequest
    intent: Stop a temporary bulk replace request
    question: How do I cancel a temporary assignee replacement before it ends?
  - id: downloadBulkReplaceRequestErrorsCsv
    intent: Download errors from a bulk replace request
    question: Where do I find the projects and tools that failed a bulk assignee replacement?
  phrasing_ops: 6
  slug: procore-workflow-bulk-replace-requests-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Workflow Instances API from Procore — 14 operation(s) for workflow instances.
  name: Procore Workflow Instances API
  phrasing_intents:
  - id: createAWorkflowInstanceProjectPublic
    intent: Create a workflow instance on a project
    question: How do I start a new workflow instance on a project?
  - id: listWorkflowInstancesProject
    intent: List workflow instances on a project
    question: Which workflow instances are open on a specific project?
  - id: createAWorkflowInstanceCompanyPublic
    intent: Create a workflow instance company-wide
    question: How do I create a workflow instance for a company-wide item?
  - id: listWorkflowInstancesCompany
    intent: List workflow instances company-wide
    question: What workflow instances exist across my whole company?
  - id: getAWorkflowInstanceProject
    intent: Get a workflow instance on a project
    question: Is there a way to get a workflow instance by its ID on a project?
  - id: getAWorkflowInstanceCompany
    intent: Get a workflow instance company-wide
    question: What is the status of one workflow instance company-wide?
  - id: respondToAWorkflowInstanceProject
    intent: Respond to a workflow instance on a project
    question: How do I respond to the current step of a workflow instance on a project?
  - id: respondToAWorkflowInstanceCompany
    intent: Respond to a workflow instance company-wide
    question: How do I respond to a workflow instance company-wide?
  phrasing_ops: 16
  slug: procore-workflow-instances-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Workflow Instances (Bulk) API from Procore — 2 operation(s) for workflow instances (bulk).
  name: Procore Workflow Instances (Bulk) API
  phrasing_intents:
  - id: bulkCreateWorkflowInstancesProjectPublic
    intent: Bulk create workflow instances for project items
    question: Can I create workflow instances for many items in a single request?
  - id: bulkCreateWorkflowInstancesCompanyPublic
    intent: Bulk create company-level workflow instances
    question: Can I start workflow instances for several company-level items, not project items, in one call?
  phrasing_ops: 2
  slug: procore-workflow-instances-bulk-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Workflow Instances (Flow Control) API from Procore — 6 operation(s) for workflow instances (flow control).
  name: Procore Workflow Instances (Flow Control) API
  phrasing_intents:
  - id: restartAWorkflowInstanceProject
    intent: Restart a project workflow instance
    question: How do I restart a workflow instance on a specific project?
  - id: restartAWorkflowInstanceCompany
    intent: Restart a company workflow instance
    question: How do I restart a company-wide workflow instance?
  - id: refreshAWorkflowInstanceProject
    intent: Refresh a blocked project workflow
    question: How do I retry a workflow instance on a project that is stuck?
  - id: refreshAWorkflowInstanceCompany
    intent: Refresh a blocked company workflow
    question: How do I retry a company-wide workflow that is blocked?
  - id: terminateAWorkflowInstanceProjectPublic
    intent: Terminate a project workflow instance
    question: How do I end a workflow instance on a project?
  - id: terminateAWorkflowInstanceCompanyPublic
    intent: Terminate a company workflow instance
    question: How do I end a company-wide workflow instance?
  phrasing_ops: 6
  slug: procore-workflow-instances-flow-control-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Workflow Managers API from Procore — 2 operation(s) for workflow managers.
  name: Procore Workflow Managers API
  phrasing_intents:
  - id: listWorkflowManagersProject
    intent: List workflow managers on a project
    question: Who are the workflow managers set up on a project for a given tool?
  - id: listWorkflowManagersCompany
    intent: List workflow managers company-wide
    question: Which workflow managers exist across my company for a tool?
  phrasing_ops: 2
  slug: procore-workflow-managers-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Workflow Possible Assignees API from Procore — 2 operation(s) for workflow possible assignees.
  name: Procore Workflow Possible Assignees API
  phrasing_intents:
  - id: listPossibleAssigneesProject
    intent: List users who can be assigned to a workflow step
    question: Who can be assigned to a workflow step on a project?
  - id: listPossibleAssigneesCompany
    intent: List who can be assigned in a workflow
    question: Who can be assigned as a participant on a workflow in my company?
  phrasing_ops: 2
  slug: procore-workflow-possible-assignees-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Workflow Presets API from Procore — 6 operation(s) for workflow presets.
  name: Procore Workflow Presets API
  phrasing_intents:
  - id: listWorkflowPresetsProject
    intent: List a project's workflow presets
    question: What workflow presets are configured on a project?
  - id: listWorkflowPresetsCompany
    intent: List a company's workflow presets
    question: Which workflow presets exist company-wide?
  - id: getWorkflowPresetProject
    intent: Get a project workflow preset
    question: What steps and settings does a project workflow preset have?
  - id: updateWorkflowPresetProject
    intent: Set the default for a project preset
    question: How do I make a workflow preset the default on a project?
  - id: getWorkflowPresetCompany
    intent: Get a company workflow preset
    question: What steps are in a company-wide workflow preset?
  - id: updateWorkflowPresetCompany
    intent: Set the default for a company preset
    question: How do I make a company workflow preset the default?
  - id: updateAssigneesAndWorkflowManagerProject
    intent: Update assignees and manager on a project workflow preset
    question: How do I assign a new workflow manager to a project's workflow preset?
  - id: updateAssigneesAndWorkflowManagerCompany
    intent: Set assignees and workflow manager on a company preset
    question: How do I assign people to a company workflow preset?
  phrasing_ops: 8
  slug: procore-workflow-presets-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Workflow Template Versions API from Procore — 1 operation(s) for workflow template versions.
  name: Procore Workflow Template Versions API
  phrasing_intents:
  - id: getAWorkflowTemplateVersion
    intent: Get a workflow template version
    question: What are the details of a specific workflow template version?
  phrasing_ops: 1
  slug: procore-workflow-template-versions-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Workflow Templates API from Procore — 1 operation(s) for workflow templates.
  name: Procore Workflow Templates API
  phrasing_intents:
  - id: listWorkflowTemplates
    intent: List workflow templates
    question: What workflow templates are available in my company?
  phrasing_ops: 1
  slug: procore-workflow-templates-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Workflow Tools API from Procore — 1 operation(s) for workflow tools.
  name: Procore Workflow Tools API
  phrasing_intents:
  - id: listToolsEnabledForWorkflows
    intent: List tools available for workflows
    question: Which tools can I enable in workflows for my company?
  phrasing_ops: 1
  slug: procore-workflow-tools-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Project Funding Sources API from Procore (REST v2.0) — 2 operation(s), published on the Procore developer portal.
  name: Procore Project Funding Sources API
  phrasing_intents:
  - id: getRestV20CompaniesByCompanyIdProjectsByProjectIdFundingSources
    intent: List a project's funding sources
    question: Which funding sources are entitled to a project?
  - id: getRestV20CompaniesByCompanyIdProjectsByProjectIdFundingSourcesTotals
    intent: Get a project's funding source totals
    question: What is the total balance across a project's funding sources?
  phrasing_ops: 2
  slug: procore-project-funding-sources-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Project Entitlements API from Procore (REST v2.0) — 5 operation(s), published on the Procore developer portal.
  name: Procore Project Entitlements API
  phrasing_intents:
  - id: getRestV20CompaniesByCompanyIdFundingSourcesByFundingSourceIdProjectEntitlements
    intent: List a funding source's project entitlements
    question: Which projects have budget allocated from a funding source?
  - id: postRestV20CompaniesByCompanyIdFundingSourcesByFundingSourceIdProjectEntitlements
    intent: Allocate funds from a funding source to a project
    question: How do I allocate money from a fund to a specific project?
  - id: getRestV20CompaniesByCompanyIdFundingSourcesByFundingSourceIdProjectUsage
    intent: Show project-level fund usage for a funding source
    question: What have projects spent out of a funding source?
  - id: getRestV20CompaniesByCompanyIdFundingSourcesByFundingSourceIdProjectEntitlementsByProjectId
    intent: Get one project's entitlement from a funding source
    question: What is the allocation balance of a single project under a funding source?
  - id: patchRestV20CompaniesByCompanyIdFundingSourcesByFundingSourceIdProjectEntitlementsByProjectId
    intent: Change a project's allocation from a funding source
    question: How do I increase or decrease a project's allocation from a funding source?
  phrasing_ops: 5
  slug: procore-project-entitlements-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Funding Sources API from Procore (REST v2.0) — 5 operation(s), published on the Procore developer portal.
  name: Procore Funding Sources API
  phrasing_intents:
  - id: getRestV20CompaniesByCompanyIdFundingSources
    intent: List a company's funding sources
    question: Which funding sources are set up for a company?
  - id: postRestV20CompaniesByCompanyIdFundingSources
    intent: Create a funding source
    question: How do I add a new funding source to a company?
  - id: getRestV20CompaniesByCompanyIdFundingSourcesTotals
    intent: Get total balances across funding sources
    question: What is the combined balance of all funding sources?
  - id: getRestV20CompaniesByCompanyIdFundingSourcesById
    intent: Show one funding source
    question: What are the details of a specific funding source?
  - id: patchRestV20CompaniesByCompanyIdFundingSourcesById
    intent: Update a funding source
    question: How do I change the balance of an existing funding source?
  - id: getRestV20CompaniesByCompanyIdFundingSourcesSettings
    intent: Get funding sources settings
    question: What funding sources settings are enabled for a company?
  - id: patchRestV20CompaniesByCompanyIdFundingSourcesSettings
    intent: Update funding sources settings
    question: How do I turn project-level allocations on for funding sources?
  phrasing_ops: 7
  slug: procore-funding-sources-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Funding Rules API from Procore (REST v2.0) — 4 operation(s), published on the Procore developer portal.
  name: Procore Funding Rules API
  phrasing_intents:
  - id: getRestV20CompaniesByCompanyIdProjectsByProjectIdFundingSourcesRules
    intent: List a project's funding rules
    question: Which funding rules are set up on a project?
  - id: postRestV20CompaniesByCompanyIdProjectsByProjectIdFundingSourcesRules
    intent: Create a funding rule on a project
    question: How do I set up a new funding rule for a project?
  - id: getRestV20CompaniesByCompanyIdProjectsByProjectIdFundingSourcesRulesByRuleId
    intent: Get a project funding rule
    question: How do I view one funding rule on a project?
  - id: patchRestV20CompaniesByCompanyIdProjectsByProjectIdFundingSourcesRulesByRuleId
    intent: Update a project funding rule
    question: How do I change the funding allocations on an existing project rule?
  phrasing_ops: 4
  slug: procore-funding-rules-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Rate Values API from Procore (REST v2.0) — 14 operation(s), published on the Procore developer portal.
  name: Procore Rate Values API
  phrasing_intents:
  - id: RateValuesCompanyController_findAllGroupedByCondition_rest/v2.0
    intent: List a company's rate values grouped by condition
    question: How do I see all the labor or equipment rates set company-wide, grouped by condition?
  - id: RateValuesCompanyController_createRateValue_rest/v2.0
    intent: Add a rate value to a company rate table
    question: How do I add a new hourly rate for a labor classification in a company-level table?
  - id: RateValuesCompanyController_bulkCreateRateValues_rest/v2.0
    intent: Bulk add rate values to a company rate table
    question: Can I load many labor or equipment rates into a company table in one request?
  - id: RateValuesCompanyController_bulkDestroyConditions_rest/v2.0
    intent: Remove conditions from a company rate table
    question: How do I delete a labor classification from a company-level rate table?
  - id: RateValuesProjectController_createRateValue_rest/v2.0
    intent: Create a rate value on a project rate table
    question: How do I set a project-level rate for a work classification?
  - id: RateValuesProjectController_findAllGroupedByCondition_rest/v2.0
    intent: List active rate values for a project rate table
    question: How do I see the rates in a project's rate table, grouped by condition?
  - id: RateValuesProjectController_bulkCreateRateValues_rest/v2.0
    intent: Create several rate values on a project table
    question: Can I load many project-level rate values into a rate table at once?
  - id: RateValuesProjectController_removeOverride_rest/v2.0
    intent: Stop overriding one rate column on a project
    question: How do I remove a project-level override from a single rate column?
  phrasing_ops: 14
  slug: procore-rate-values-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Rate Columns API from Procore (REST v2.0) — 6 operation(s), published on the Procore developer portal.
  name: Procore Rate Columns API
  phrasing_intents:
  - id: RateColumnsController_createRateColumn_rest/v2.0
    intent: Create a rate column
    question: How do I add a new labor or equipment rate column?
  - id: RateColumnsController_findAll_rest/v2.0
    intent: List a company's rate columns
    question: What rate columns are set up in my company?
  - id: RateColumnsController_findOne_rest/v2.0
    intent: Get a rate column
    question: What category and unit of measure does a specific rate column have?
  - id: RateColumnsController_updateRateColumn_rest/v2.0
    intent: Update a rate column
    question: Can I change the expression on an existing calculated rate column?
  phrasing_ops: 4
  slug: procore-rate-columns-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Audit Logs (Company) API from Procore — 1 operation(s) for audit logs (company).
  name: Procore Audit Logs (Company) API
  phrasing_intents:
  - id: AuditLogsCompanyController_getChangeHistory_rest/v2.0
    intent: Get the change history of a rate table
    question: Who changed a rate table and when?
  phrasing_ops: 1
  slug: procore-audit-logs-company-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Audit Logs (Project) API from Procore — 1 operation(s) for audit logs (project).
  name: Procore Audit Logs (Project) API
  phrasing_intents:
  - id: AuditLogsProjectController_getChangeHistory_rest/v2.0
    intent: Get a rate table's change history
    question: Who changed a rate table in a project and when?
  phrasing_ops: 1
  slug: procore-audit-logs-project-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Rate Columns (Project) API from Procore — 2 operation(s) for rate columns (project).
  name: Procore Rate Columns (Project) API
  phrasing_intents:
  - id: RateColumnsProjectController_findAll_rest/v2.0
    intent: List a project's rate columns
    question: What cost and billable rate columns exist on a project?
  - id: RateColumnsProjectController_findOne_rest/v2.0
    intent: Get one project rate column
    question: How do I look up a single rate column on a project?
  phrasing_ops: 2
  slug: procore-rate-columns-project-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Rate Tables (Company) API from Procore — 6 operation(s) for rate tables (company).
  name: Procore Rate Tables (Company) API
  phrasing_intents:
  - id: RateTablesCompanyController_createRateTable_rest/v2.0
    intent: Create a company rate table
    question: How do I create a new labor or equipment rate table for a company?
  - id: RateTablesCompanyController_findAll_rest/v2.0
    intent: List a company's rate tables
    question: What rate tables exist for a company's labor, equipment and material rates?
  - id: RateTablesCompanyController_cloneRateTable_rest/v2.0
    intent: Clone a company rate table
    question: Can I copy an existing company rate table with a new name and dates?
  - id: RateTablesCompanyController_updateRateTable_rest/v2.0
    intent: Update a company rate table
    question: Can I change the effective date of an existing company rate table?
  - id: RateTablesCompanyController_findOne_rest/v2.0
    intent: Get a company rate table
    question: What columns are in a specific company rate table?
  - id: RateTablesCompanyController_addRateColumnsToTable_rest/v2.0
    intent: Add columns to a company rate table
    question: How do I add new rate columns to an existing company rate table?
  - id: RateTablesCompanyController_removeRateColumnsFromTable_rest/v2.0
    intent: Remove columns from a company rate table
    question: Can I detach rate columns from a company rate table without deleting the table?
  - id: RateTablesCompanyController_assignRateTableToProjects_rest/v2.0
    intent: Assign a company rate table to projects
    question: How do I copy a company rate table into specific projects?
  phrasing_ops: 9
  slug: procore-rate-tables-company-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Rate Tables (Project) API from Procore — 7 operation(s) for rate tables (project).
  name: Procore Rate Tables (Project) API
  phrasing_intents:
  - id: RateTablesProjectController_createRateTableAtProject_rest/v2.0
    intent: Create a project-level material rate table
    question: How do I create a material rate table at the project level?
  - id: RateTablesProjectController_findAll_rest/v2.0
    intent: List a project's rate tables
    question: What material and labor rate tables exist at my project level?
  - id: RateTablesProjectController_cloneRateTableAtProject_rest/v2.0
    intent: Clone a project material rate table
    question: Can I copy an existing material rate table into a project?
  - id: RateTablesProjectController_assignRateTablesToProject_rest/v2.0
    intent: Copy company rate tables to a project
    question: How do I bring company-level rate tables into a project?
  - id: RateTablesProjectController_unassignRateTablesFromProject_rest/v2.0
    intent: Remove company rate tables from a project
    question: Can I take company rate tables out of a project without deleting the company ones?
  - id: RateTablesProjectController_findOne_rest/v2.0
    intent: Get a project rate table with its columns
    question: What columns belong to a specific project rate table?
  - id: RateTablesProjectController_updateRateTableAtProject_rest/v2.0
    intent: Update a project material rate table
    question: Can I change the name or columns of a project material rate table?
  - id: RateTablesProjectController_deactivateRateTableAtProject_rest/v2.0
    intent: Expire a project material rate table
    question: How do I stop a project material rate table from being used?
  phrasing_ops: 10
  slug: procore-rate-tables-project-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The requirement-controller API from Procore — 2 operation(s) for requirement-controller.
  name: Procore Requirement Controller API
  phrasing_intents:
  - id: listRequirements
    intent: List closeout requirements for a project
    question: What closeout requirements does a project need before closeout?
  - id: bulkCreateRequirements
    intent: Create closeout requirements in bulk
    question: How do I add many closeout requirements to a project at once?
  phrasing_ops: 2
  slug: procore-requirement-controller-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Time And Material Subcontractor API from Procore — 5 operation(s) for time and material subcontractor.
  name: Procore Time And Material Subcontractor API
  phrasing_intents:
  - id: getRestV10ProjectsByProjectIdTimeAndMaterialSubcontractors
    intent: List time and material subcontractors
    question: Which subcontractors are set up for time and material billing on a project?
  - id: postRestV10ProjectsByProjectIdTimeAndMaterialSubcontractors
    intent: Create a time and material subcontractor
    question: How do I add a subcontractor who bills by the hour or per material?
  - id: getRestV10ProjectsByProjectIdTimeAndMaterialSubcontractorsById
    intent: Show a time and material subcontractor
    question: What details are stored for one T&M subcontractor?
  - id: patchRestV10ProjectsByProjectIdTimeAndMaterialSubcontractorsById
    intent: Update a time and material subcontractor
    question: Can I change the details of an existing T&M subcontractor?
  - id: deleteRestV10ProjectsByProjectIdTimeAndMaterialSubcontractorsById
    intent: Delete a time and material subcontractor
    question: How do I remove a subcontractor from a time and material project?
  - id: deleteRestV10ProjectsByProjectIdTimeAndMaterialSubcontractorsBulkDestroy
    intent: Bulk delete time and material subcontractors
    question: Can I delete several T&M subcontractors in one request?
  - id: postRestV10ProjectsByProjectIdTimeAndMaterialSubcontractorsBulkCreate
    intent: Bulk create time and material subcontractors
    question: Can I add many subcontractors who bill by the hour or per material at once?
  - id: patchRestV10ProjectsByProjectIdTimeAndMaterialSubcontractorsBulkUpdate
    intent: Bulk update time and material subcontractors
    question: Can I update several T&M subcontractors in one request?
  phrasing_ops: 8
  slug: procore-time-and-material-subcontractor-api
- baseURL: https://api.procore.com
  baseurl_source: declared
  description: The Purchase Orders API from Procore — 19 operation(s) for purchase orders.
  name: Procore Purchase Orders API
  phrasing_intents:
  - id: PurchaseOrders_PatchLineItem
    intent: Update a purchase order line item
    question: Can I change the quantity on a purchase order line item?
  - id: PurchaseOrders_PatchLineInBulk
    intent: Update many purchase order lines at once
    question: Can I change quantities on several PO lines in one request?
  - id: PurchaseOrders_PatchPO
    intent: Update a purchase order's header
    question: How do I change the vendor or notes on a purchase order?
  - id: PurchaseOrders_DeletePurchaseOrder
    intent: Delete a purchase order
    question: How do I delete a purchase order that's still open?
  - id: PurchaseOrders_GetPurchaseOrderHeaderDetails
    intent: Get a purchase order's header
    question: What vendor, status and dates are on a purchase order?
  - id: PurchaseOrders_SyncPurchaseOrderHeaders
    intent: Create or update PO headers from a list
    question: Can I sync purchase order headers from my ERP in bulk?
  - id: PurchaseOrders_SyncPurchaseOrderLines
    intent: Create or update PO lines from a list
    question: Can I sync the line items of a purchase order from my system?
  - id: PurchaseOrders_VerifyDeletion
    intent: Check if a purchase order can be deleted
    question: Is it safe to delete a purchase order?
  phrasing_ops: 24
  slug: procore-purchase-orders-api
artifact_total: 559
common:
- group: agent
  href: https://artifacts.apis.io/procore/agentic-access/procore-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/procore-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/procore/components/procore-components.yml
  title: ''
  type: Components
  url: components/procore-components.yml
- group: other
  href: https://artifacts.apis.io/procore/capabilities/procore-capability-edges.yml
  title: Procore Business Capability Map
  type: CapabilityMap
  url: capabilities/procore-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/procore/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/procore/overlays/procore-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/procore-openapi-overlay.yaml
- group: design
  href: https://artifacts.apis.io/procore/rules/procore-rules.yml
  title: ''
  type: Spectral
  url: rules/procore-rules.yml
- group: design
  href: https://artifacts.apis.io/procore/vocabulary/procore-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/procore-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/procore/changelog/procore-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/procore-changelog.yml
- group: design
  href: https://artifacts.apis.io/procore/conventions/procore-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/procore-conventions.yml
- group: design
  href: https://artifacts.apis.io/procore/conventions/procore-conventions.yml
  title: ''
  type: Conventions
  url: conventions/procore-conventions.yml
- group: start
  href: https://artifacts.apis.io/procore/sandbox/procore-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/procore-sandbox.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.procore.com/
- group: operate
  title: ''
  type: Deprecation
  url: https://developers.procore.com/reference/rest/docs/rest-api-lifecycle
- group: design
  href: https://artifacts.apis.io/procore/lifecycle/procore-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/procore-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/procore/errors/procore-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/procore-problem-types.yml
- group: design
  href: https://artifacts.apis.io/procore/conformance/procore-conformance.yml
  title: ''
  type: Conformance
  url: conformance/procore-conformance.yml
- group: auth
  href: https://artifacts.apis.io/procore/well-known/procore-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/procore-support-security.txt
- group: auth
  href: https://artifacts.apis.io/procore/well-known/procore-en-au-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/procore-en-au-security.txt
- group: auth
  href: https://artifacts.apis.io/procore/well-known/procore-de-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/procore-de-security.txt
- group: agent
  href: https://artifacts.apis.io/procore/well-known/procore-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/procore-well-known.yml
- group: other
  href: https://artifacts.apis.io/procore/hosts/procore-hosts.yml
  title: ''
  type: Hosts
  url: hosts/procore-hosts.yml
- group: build
  href: https://artifacts.apis.io/procore/integrations/procore-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/procore-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/procore/vendors/procore-vendors.yml
  title: ''
  type: Vendors
  url: vendors/procore-vendors.yml
- group: build
  href: https://artifacts.apis.io/procore/packages/procore-packages.yml
  title: ''
  type: SDKs
  url: packages/procore-packages.yml
- group: build
  href: https://artifacts.apis.io/procore/packages/procore-packages.yml
  title: ''
  type: Packages
  url: packages/procore-packages.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.procore.com/press
- group: auth
  href: https://artifacts.apis.io/procore/authentication/procore-authentication.yml
  title: ''
  type: Authentication
  url: authentication/procore-authentication.yml
- group: commercial
  href: https://artifacts.apis.io/procore/plans/procore-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/procore-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/procore/rate-limits/procore-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/procore-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/procore/finops/procore-finops.yml
  title: ''
  type: FinOps
  url: finops/procore-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.procore.com/
- group: auth
  href: https://artifacts.apis.io/procore/security/procore-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/procore-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/procore/security/procore-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/procore-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/procore
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/procore-technologies
- group: build
  title: ''
  type: Integrations
  url: https://www.procore.com/partners
- group: company
  title: ''
  type: Blog
  url: https://www.procore.com/blog
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.procore.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.procore.com/documentation/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://developers.procore.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.procore.com/reference/rest/docs/quick-start-guide
- group: commercial
  title: ''
  type: Pricing
  url: https://www.procore.com/pricing
- group: start
  title: ''
  type: Login
  url: https://login.procore.com
- group: start
  title: ''
  type: SignUp
  url: https://developers.procore.com/signup
- group: operate
  title: ''
  type: Support
  url: https://support.procore.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.procore.com/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.procore.com/legal/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.procore.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://developers.procore.com/changelog
- group: other
  title: ''
  type: Marketplace
  url: https://marketplace.procore.com/
- group: operate
  title: ''
  type: Community
  url: https://community.procore.com/s/
- group: operate
  title: ''
  type: Support
  url: https://developers.procore.com/support
created: '2025-03-01'
description: Procore is a leading construction management platform that connects people, applications, and devices across a single source of truth. The Procore API enables developers to build custom apps and integrations, extract meaningful insights, integrate with other industry-leading construction solutions, and use Procore as a primary system of record. The platform supports the entire construction lifecycle including project management, financials, quality and safety, field productivity, and resource management.
finops:
- has_sources: true
  method: derived
  name: Procore Finops
  primary_unit: ''
  service_category: ''
  slug: procore-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/procore.png
layout: provider
modified: '2026-11-11'
name: Procore
nav: Providers
network: true
overview: 'Procore publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 547 APIs, including Accessible Tools V 2 Controller API, Accident Logs API, Action Plan Approver Signature API, and 544 more. Tagged areas include Construction, Project Management, Construction Management, Field Productivity, and Financial Management.


  The Procore catalog on APIs.io includes 1 Spectral governance ruleset.


  Procore''s developer surface includes changelog, sandbox, authentication, engineering blog, documentation, API reference, getting-started guide, and 45 more developer resources.'
plans:
- name: Procore Plans Pricing
  plan_count: 0
  slug: procore-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 4
  name: Procore Rate Limits
  slug: procore-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Procore API Rules
  rule_count: 55
  severity_counts:
    error: 32
    hint: 0
    info: 5
    warn: 18
  slug: procore-rules
score:
  band: exemplar
  composite: 68.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.4
      facet: regulatory
      mean: 15.1
      score: 31.1
      weight: 0.15
    - against: peer mean
      contribution: 6.51
      facet: upsert
      mean: 7.06
      score: 72.2
      weight: 0.1
    base: 59.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 68.09
  coverage:
    artifact_dirs: 37
    catalog_earned: 54.8
    catalog_earned_first_party: 12.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 22.0
    contract_quality: 57.5
    developer_ergonomics: 71.5
    discoverability: 78.6
    operational_transparency: 78.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 68.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 547
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 72.2
screenshot: https://apis.io/screenshots/procore/procore-2026-06-20T192130.png
security:
- kind: authentication
  name: Procore Authentication
  slug: procore-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Procore Domain Security
  slug: procore-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Procore Trust Center
  slug: procore-trust-center
  summary_line: SOC 2, ISO 27001, FedRAMP
skill_count: 4
skills:
- name: procore-log-observations
  slug: procore-log-observations
  url: https://artifacts.apis.io/procore/skills/procore-log-observations.md
- name: procore-manage-punch-list
  slug: procore-manage-punch-list
  url: https://artifacts.apis.io/procore/skills/procore-manage-punch-list.md
- name: procore-manage-rfis
  slug: procore-manage-rfis
  url: https://artifacts.apis.io/procore/skills/procore-manage-rfis.md
- name: procore-submit-submittals
  slug: procore-submit-submittals
  url: https://artifacts.apis.io/procore/skills/procore-submit-submittals.md
slug: procore
tags:
- Construction
- Project Management
- Construction Management
- Field Productivity
- Financial Management
- Construction Technology
website: https://www.procore.com/
---
