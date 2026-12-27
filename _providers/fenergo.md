---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 42.6
  scored_at: '2026-12-26'
api_count: 145
apis:
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The AcceptableDocument API from Fenergo — 19 operation(s) for acceptabledocument.
  name: Fenergo Acceptable Document API
  phrasing_intents:
  - id: CreateAcceptableDocumentSet
    intent: Create an acceptable document set
    question: How do I create a new acceptable document set with a draft version?
  - id: GetDefaultAcceptableDocumentSet
    intent: Get the tenant's default acceptable document set
    question: What is the default acceptable document set for my tenant?
  - id: CreateAcceptableDocumentSetVersionByVersionNumber
    intent: Copy a version of an acceptable document set
    question: Can I copy an older version of an acceptable document set to keep the current one?
  - id: UpdateAcceptableDocumentSetVersion
    intent: Update an acceptable document set version
    question: Can I edit an existing acceptable document set version?
  - id: DeleteAcceptableDocumentSetVersion
    intent: Delete an acceptable document set version
    question: How do I delete a version of an acceptable document set?
  - id: GetAcceptableDocumentSetVersion
    intent: Get an acceptable document set version
    question: How do I view one version of an acceptable document set?
  - id: CreateAcceptableDocumentSetVersion
    intent: Create a new version of an acceptable document set
    question: How do I add a new version to an existing acceptable document set?
  - id: DeleteAcceptableDocumentSet
    intent: Delete an acceptable document set and all its versions
    question: How do I delete an acceptable document set along with every version?
  phrasing_ops: 30
  slug: fenergo-acceptabledocument-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The AccessLayer API from Fenergo — 14 operation(s) for accesslayer.
  name: Fenergo Access Layer API
  phrasing_intents:
  - id: CreateAccessLayer
    intent: Create an access layer (v1)
    question: How do I create a new access layer for a tenant?
  - id: GetAllAccessLayers
    intent: List all access layers (v1)
    question: Which access layers exist in my Fenergo tenant?
  - id: UpdateAccessLayer
    intent: Update an access layer (v1)
    question: How do I edit an existing access layer with the v1 endpoint?
  - id: DeleteAccessLayer
    intent: Delete an access layer (v1)
    question: How do I delete an access layer with the v1 endpoint?
  - id: GetAccessLayer
    intent: Get an access layer by ID
    question: What permissions are configured on a given access layer?
  - id: AssignUserToAccessLayer
    intent: Assign a user to an access layer (v1)
    question: How do I add a user to an access layer with the v1 endpoint?
  - id: UnassignUserFromAccessLayer
    intent: Remove a user from an access layer (v1)
    question: How do I take a user off an access layer with the v1 endpoint?
  - id: BatchUpdateUserAccessLayers
    intent: Replace a user's access layers (v1)
    question: How do I replace a user's access layers in one v1 call?
  phrasing_ops: 19
  slug: fenergo-accesslayer-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The AdapterMock API from Fenergo — 5 operation(s) for adaptermock.
  name: Fenergo Adapter Mock API
  slug: fenergo-adaptermock-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The AdvancedDashboard API from Fenergo — 1 operation(s) for advanceddashboard.
  name: Fenergo Advanced Dashboard API
  phrasing_intents:
  - id: GetAdvancedDashboardConfigurationAuditEvents
    intent: List audit events for an advanced dashboard config
    question: What changes were made to an advanced dashboard configuration?
  phrasing_ops: 1
  slug: fenergo-advanceddashboard-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The Agency API from Fenergo — 16 operation(s) for agency.
  name: Fenergo Agency API
  phrasing_intents:
  - id: GetAgencyAssociationsByTargetAndJourney
    intent: List agency associations for a target in a journey
    question: Which agents are assigned to a particular entity in a journey?
  - id: GetAgencyAssociationsByTargetIdListAndJourney
    intent: List agency associations for several targets in a journey
    question: Can I look up agency associations for a list of targets in one journey?
  - id: GetAgencyAssociationsBySourceAndJourney
    intent: List fund-to-agent associations in a journey
    question: Which agents are linked to a fund in a specific journey?
  - id: GetAgencyAssociationsInJourney
    intent: List all agency associations in a journey
    question: What agency associations exist across the whole journey?
  - id: GetVerifiedAgencyAssociations
    intent: Get verified associations from an agent to a source
    question: Which associations are verified between one agent and a source?
  - id: GetVerifiedAssociationHierarchyWithProduct
    intent: Get verified agency and product associations from a source
    question: What products and agencies are verified for a source in a journey?
  - id: GetAgencyMrAssociationsBySourceAndJourney
    intent: List a fund's MR associations in a journey
    question: Which MR associations does a fund have within a specific journey?
  - id: GetMrAgentAssociationsBySourceId
    intent: List MR and agent associations from a fund
    question: What agents and MR associations exist for a fund?
  phrasing_ops: 16
  slug: fenergo-agency-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The Agent API from Fenergo — 13 operation(s) for agent.
  name: Fenergo Agent API
  phrasing_intents:
  - id: CreateAgent
    intent: Register a new agent
    question: How do I register a new agent in the central registry?
  - id: GetAgents
    intent: List registered agents
    question: Which agents are registered in my tenant?
  - id: UpdateAgent
    intent: Update an agent's base configuration
    question: How do I change the base configuration of an existing agent?
  - id: DeleteAgent
    intent: Delete an agent from the registry
    question: How do I remove an agent from the central agent registry?
  - id: GetAgentById
    intent: Get a registered agent
    question: What configuration does a specific registered agent have?
  - id: CreateScreeningAgentConfig
    intent: Create a screening agent config (v2)
    question: How do I create a screening agent configuration using the v2 endpoint?
  - id: CreateAgentInstruction
    intent: Create a v2 screening agent instruction
    question: How do I create a new screening agent instruction on v2?
  - id: UpdateAgentInstructions
    intent: Replace v2 screening agent instructions
    question: How do I replace several screening agent instructions at once on v2?
  phrasing_ops: 21
  slug: fenergo-agent-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The AgentSlos API from Fenergo — 1 operation(s) for agentslos.
  name: Fenergo Agent Slos API
  phrasing_intents:
  - id: UpdateAgentSlos
    intent: Replace an agent's SLO definitions
    question: How do I change the service level objectives an agent is measured against?
  - id: GetAgentSlos
    intent: Get an agent's SLO definitions
    question: What service level objectives are set for an agent?
  phrasing_ops: 2
  slug: fenergo-agentslos-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The AgentValueStory API from Fenergo — 1 operation(s) for agentvaluestory.
  name: Fenergo Agent Value Story API
  phrasing_intents:
  - id: GetAgentValueStory
    intent: Get the agent value story for a date range
    question: How much time did my agents save in a given month?
  phrasing_ops: 1
  slug: fenergo-agentvaluestory-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The Aggregation API from Fenergo — 2 operation(s) for aggregation.
  name: Fenergo Aggregation API
  phrasing_intents:
  - id: postApiAggregationSaveDataAggregationResults
    intent: Save aggregated data aggregation results
    question: How do I save the results of a data aggregation run?
  - id: GetAggregatedDataByTaskId
    intent: Get aggregated company data by import request
    question: How do I retrieve the aggregated company data for an import request?
  phrasing_ops: 2
  slug: fenergo-aggregation-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The Allocation API from Fenergo — 9 operation(s) for allocation.
  name: Fenergo Allocation API
  phrasing_intents:
  - id: CreateAllocationSet
    intent: Create a Capacity to Service Set
    question: How do I create a new capacity-to-service set for a journey?
  - id: CreateAllocationVersion
    intent: Create a capacity-to-service version
    question: How do I create a new capacity-to-service version from the previous one?
  - id: UpdateAllocationVersion
    intent: Update a capacity-to-service version
    question: Can I edit a capacity-to-service version that is still a draft?
  - id: UpdateAllocationStatus
    intent: Complete or reject a capacity-to-service version
    question: How do I mark a capacity-to-service version as completed?
  - id: UpdateAllocationSchema
    intent: Generate or update a capacity-to-service schema
    question: How do I generate a capacity-to-service schema from input?
  - id: GetAllocationSetByJourneyTaskId
    intent: Get a capacity-to-service set for a journey task
    question: Which capacity-to-service set does a journey task use?
  - id: GetAllocationSetById
    intent: Get a capacity-to-service set with all versions
    question: How do I see every version of a capacity-to-service set?
  - id: GetAllocationVersionById
    intent: Get a capacity-to-service version
    question: How do I look up one capacity-to-service version by id?
  phrasing_ops: 9
  slug: fenergo-allocation-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The AllocationConfiguration API from Fenergo — 7 operation(s) for allocationconfiguration.
  name: Fenergo Allocation Configuration API
  phrasing_intents:
  - id: CreateAllocationConfiguration
    intent: Create a capacity-to-service allocation configuration
    question: How do I set up a new capacity-to-service allocation configuration?
  - id: GetAllAllocationConfigurations
    intent: List capacity-to-service allocation configurations
    question: Which capacity-to-service allocation configurations exist for my tenant?
  - id: DeleteAllocationConfiguration
    intent: Delete an allocation configuration and all its versions
    question: Can I delete an entire allocation configuration with all its versions?
  - id: CreateAllocationConfigurationVersion
    intent: Add a new version to an allocation configuration
    question: How do I add a draft version to an existing allocation configuration?
  - id: GetAllocationConfigurationById
    intent: Get an allocation configuration's active version
    question: What is the active capacity-to-service allocation configuration for a given ID?
  - id: CloneAllocationConfiguration
    intent: Clone a version of an allocation configuration
    question: How do I copy an existing allocation configuration version into a new configuration?
  - id: UpdateAllocationConfigurationVersion
    intent: Edit a draft or rejected allocation version
    question: Can I edit an allocation configuration version that is still a draft?
  - id: GetAllocationConfigurationVersionByVersionNumber
    intent: Get a specific version of an allocation configuration
    question: Can I fetch a particular version of an allocation configuration by number?
  phrasing_ops: 11
  slug: fenergo-allocationconfiguration-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The Asset API from Fenergo — 4 operation(s) for asset.
  name: Fenergo Asset API
  phrasing_intents:
  - id: postApiAsset
    intent: Create an asset
    question: How do I add a new asset to a collateral?
  - id: deleteApiAssetById
    intent: Delete an asset draft
    question: Can I delete an asset that hasn't been finalized?
  - id: GetAssetById
    intent: Get an asset
    question: Can I look up an asset by its id?
  - id: GetAssetsList
    intent: Find assets by attributes
    question: How do I find assets that match certain attributes?
  - id: GetAssetsSnapShot
    intent: Get collateral task assets snapshot
    question: What assets and drafts exist for a collateral task?
  phrasing_ops: 5
  slug: fenergo-asset-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The AssetDraft API from Fenergo — 7 operation(s) for assetdraft.
  name: Fenergo Asset Draft API
  phrasing_intents:
  - id: postApiAssetByAssetIdDraftJourneyByJourneyId
    intent: Start a new asset draft journey
    question: How do I kick off a new asset draft for an asset?
  - id: putApiAssetByAssetIdDraftById
    intent: Update an existing asset draft
    question: Can I edit the metadata of an asset draft I already created?
  - id: deleteApiAssetByAssetIdDraftById
    intent: Delete an asset draft
    question: How do I remove an asset draft I no longer need?
  - id: putApiAssetByAssetIdDraftByIdVerify
    intent: Verify an asset draft
    question: How do I verify an asset draft so it can move forward?
  - id: GetAssetDraftById
    intent: Get an asset draft by id
    question: How do I fetch one asset draft by its id?
  - id: GetAssetDraftByAssetId
    intent: Get an asset draft by id and asset
    question: How do I fetch an asset draft that belongs to a specific asset?
  - id: GetAssetDraftByIds
    intent: Get several asset drafts by id
    question: How do I fetch multiple asset drafts at once by id?
  - id: GetAssetDraftsByJourney
    intent: Get all asset drafts for a journey
    question: Which asset drafts belong to a given journey?
  phrasing_ops: 8
  slug: fenergo-assetdraft-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The Association API from Fenergo — 65 operation(s) for association.
  name: Fenergo Association API
  phrasing_intents:
  - id: CreateAssociation
    intent: Create an entity association
    question: How do I link two entities together in a journey?
  - id: UpdateAssociation
    intent: Update an unverified association
    question: Can I edit an association that hasn't been verified yet?
  - id: DeleteAssociation
    intent: Delete an unverified association
    question: How do I permanently remove an unverified association?
  - id: GetAssociationById
    intent: Get an entity association
    question: What does a specific association record contain?
  - id: VerifyAssociation
    intent: Verify a single association
    question: How do I mark one association as verified?
  - id: VerifyAllAssociations
    intent: Verify all associations in a journey
    question: Can I verify every association an entity has in one journey at once?
  - id: VerifyAllGroupManagementAssociations
    intent: Verify all group management associations in a journey
    question: How do I verify only the group management associations in a journey?
  - id: DeleteVerifiedAssociation
    intent: Mark a verified association for deletion
    question: How do I delete an association that is already verified?
  phrasing_ops: 69
  slug: fenergo-association-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The AssociationAudit v3 API from Fenergo — 1 operation(s) for associationaudit v3.
  name: Fenergo AssociationAudit v3 API
  phrasing_intents:
  - id: GetAssociationRelatedParties
    intent: List parties related to an entity
    question: Which parties are associated with a given entity?
  phrasing_ops: 1
  slug: fenergo-associationaudit-v3-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The AssociationBusinessProcess API from Fenergo — 1 operation(s) for associationbusinessprocess.
  name: Fenergo Association Business Process API
  phrasing_intents:
  - id: GetMeasureCompletenessBusinessProcess
    intent: Check a measure-completeness calculation
    question: Has my measure-completeness calculation finished?
  phrasing_ops: 1
  slug: fenergo-associationbusinessprocess-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The Assumptions API from Fenergo — 1 operation(s) for assumptions.
  name: Fenergo Assumptions API
  phrasing_intents:
  - id: putApiAssumptions
    intent: Save a tenant's ROI assumptions
    question: How do I set the ROI assumptions for a tenant?
  - id: GetTenantAssumptions
    intent: Get a tenant's ROI assumptions
    question: What ROI assumptions does the agent use for this tenant?
  phrasing_ops: 2
  slug: fenergo-assumptions-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The AuditEvent API from Fenergo — 10 operation(s) for auditevent.
  name: Fenergo Audit Event API
  phrasing_intents:
  - id: GetAuditEventsForMultipleResources
    intent: Get audit events for a list of resource IDs
    question: How do I pull audit events for several entities or journeys at once?
  - id: SearchByTerm
    intent: Search audit events by term across resources
    question: Can I find audit events where a field name or value matches a search term?
  - id: postApiV2AuditeventResources
    intent: Get audit events for resources
    question: Can I pull audit events for a list of customer entities or journeys in one page?
  - id: postApiV2AuditeventSearchterm
    intent: Search audit events by term with paging
    question: Can I page through audit events found by a search term?
  - id: GetGroupedEntityAuditEvents
    intent: Group audit events by field for entities
    question: Can I see what fields changed on an entity, grouped by field name?
  - id: GetEntityAuditEventsByFieldName
    intent: Get audit events for one field on an entity
    question: Can I see every change made to a single field on an entity?
  - id: GetScreeningAuditEvents
    intent: Get audit events for screening tasks in journeys
    question: Can I see the audit trail for screening tasks within journeys?
  - id: GetJourneyAuditEvents
    intent: List audit events for a journey
    question: Can I see the audit history for a specific journey, one page at a time?
  phrasing_ops: 10
  slug: fenergo-auditevent-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The AuditEvent v3 API from Fenergo — 7 operation(s) for auditevent v3.
  name: Fenergo AuditEvent v3 API
  phrasing_intents:
  - id: GetAuditEventsForMultipleResourcesV3
    intent: Get audit events for several resources
    question: How do I see the audit trail for a batch of entities, journeys or records?
  - id: SearchByTermV3
    intent: Search audit events by term
    question: Can I find audit events by a field name or field value?
  - id: GetGroupedEntityAuditEventsV3
    intent: Summarize audit events by field
    question: How do I see what changed on an entity, grouped by field?
  - id: GetEntityAuditEventsByFieldNameV3
    intent: Get audit events for one field on an entity
    question: How do I see every change made to a single field on an entity?
  - id: GetScreeningAuditEventsV3
    intent: Get audit events for screening tasks
    question: How do I audit the screening tasks in a journey?
  - id: GetJourneyAuditEventsV3
    intent: Get audit events for a journey
    question: Where can I see who edited a customer journey?
  - id: GetFinancialAnalysisAuditEventsV3
    intent: Search financial analysis audit events
    question: Who changed a customer's financial analysis, and when?
  phrasing_ops: 7
  slug: fenergo-auditevent-v3-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The Auth0 API from Fenergo — 1 operation(s) for auth0.
  name: Fenergo Auth0 API
  phrasing_intents:
  - id: GetPasswordResetTicket
    intent: Get a password reset ticket for a user
    question: Can I get a password reset link for a portal user?
  phrasing_ops: 1
  slug: fenergo-auth0-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The AuthConfiguration API from Fenergo — 2 operation(s) for authconfiguration.
  name: Fenergo Auth Configuration API
  phrasing_intents:
  - id: GetAllAuthConfigurations
    intent: List auth configurations for a flow
    question: Which authentication configurations exist for my integration flows?
  - id: GetAuthConfigByFlowId
    intent: Get an auth configuration for a flow
    question: What authentication settings does a specific integration flow use?
  - id: SaveAuthConfiguration
    intent: Create or update a flow's auth configuration
    question: How do I set up authentication for a new integration flow?
  - id: DeleteAuthConfiguration
    intent: Delete a flow's auth configuration
    question: Can I remove the authentication configuration from a flow?
  phrasing_ops: 4
  slug: fenergo-authconfiguration-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The Authorization API from Fenergo — 2 operation(s) for authorization.
  name: Fenergo Authorization API
  phrasing_intents:
  - id: GetUsersAuditEvents
    intent: Get audit events for users
    question: Who changed team membership or access layer permissions for a user?
  - id: GetTeamsAuditEvents
    intent: Get audit events for teams
    question: Which users were added to or removed from a team?
  phrasing_ops: 2
  slug: fenergo-authorization-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The AutomatedCreditAssessment API from Fenergo — 5 operation(s) for automatedcreditassessment.
  name: Fenergo Automated Credit Assessment API
  phrasing_intents:
  - id: AutomatedCreditAssessment
    intent: Start an automated credit assessment
    question: How do I trigger an automated credit assessment for a customer?
  - id: GetAutomatedCreditAssessments
    intent: List automated credit assessment enquiries
    question: Which automated credit assessments have been raised in my tenant?
  - id: DeleteAutomatedCreditAssessment
    intent: Delete an automated credit assessment enquiry
    question: Can I delete an automated credit assessment enquiry?
  - id: GetAutomatedCreditAssessmentById
    intent: Get an automated credit assessment enquiry
    question: What is the status of one automated credit assessment?
  - id: GetAutomatedCreditAssessmentSnapshotById
    intent: Get a snapshot of an automated credit assessment
    question: Can I see the snapshot of a credit assessment at a point in time?
  - id: GetAutomatedCreditAssessmentByEntityJourneyTaskId
    intent: Get a credit assessment from an entity journey task
    question: Which automated credit assessment belongs to a specific entity journey task?
  - id: GetAutomatedCreditAssessmentByJourneyId
    intent: Get a credit assessment for a journey
    question: Can I find the automated credit assessment for a whole journey?
  phrasing_ops: 7
  slug: fenergo-automatedcreditassessment-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The Backtest API from Fenergo — 1 operation(s) for backtest.
  name: Fenergo Backtest API
  phrasing_intents:
  - id: handle_backtest_event_post_backtest_post
    intent: Run a transaction backtest
    question: Can I replay transactions against a rule for a backtest?
  phrasing_ops: 1
  slug: fenergo-backtest-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The Backtest Overview API from Fenergo — 1 operation(s) for backtest overview.
  name: Fenergo Backtest Overview API
  phrasing_intents:
  - id: handle_backtest_request_overview_backtest_overview_get
    intent: Get a backtest by ID
    question: How do I look up a single backtest result by its ID?
  phrasing_ops: 1
  slug: fenergo-backtest-overview-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The Backtests API from Fenergo — 1 operation(s) for backtests.
  name: Fenergo Backtests API
  phrasing_intents:
  - id: handle_backtests_request_backtests_get
    intent: List backtests
    question: Which transaction backtests have I run?
  phrasing_ops: 1
  slug: fenergo-backtests-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The Baseline API from Fenergo — 3 operation(s) for baseline.
  name: Fenergo Baseline API
  phrasing_intents:
  - id: GetLatest
    intent: Get the latest configuration baselines
    question: What is the most recent configuration baseline for my tenant?
  - id: GetByReference
    intent: Get baselines for a reference
    question: Which baselines are stored under a given baselines reference?
  - id: GetByJourney
    intent: Get baselines linked to a journey
    question: What baselines are linked to a specific journey?
  phrasing_ops: 3
  slug: fenergo-baseline-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The BaselineReference API from Fenergo — 1 operation(s) for baselinereference.
  name: Fenergo Baseline Reference API
  phrasing_intents:
  - id: CreateBaselinesReference
    intent: Create a baselines reference for a journey instance
    question: How do I create a baselines reference for a journey instance?
  phrasing_ops: 1
  slug: fenergo-baselinereference-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The Batch API from Fenergo — 39 operation(s) for batch.
  name: Fenergo Batch API
  phrasing_intents:
  - id: CreateBatch
    intent: Create a screening batch for entities
    question: How do I start a screening batch for several individuals or companies?
  - id: CompleteBatch
    intent: Complete a screening batch
    question: How do I mark a screening batch as complete once all matches are resolved?
  - id: UpdateMatches
    intent: Update match statuses in a batch
    question: How do I resolve matches in a screening batch by setting their status and reason?
  - id: UpdateMaterialityAssessment
    intent: Assess materiality of a related party
    question: How do I set the materiality assessment for a related party in a screening batch?
  - id: postApiV2Batch
    intent: Create a screening batch (v2)
    question: Is there a v2 endpoint for creating a screening batch?
  - id: putApiV2BatchByIdComplete
    intent: Complete a screening batch (v2)
    question: Can I complete a screening batch using the v2 path?
  - id: putApiV2BatchByIdMatches
    intent: Update match statuses in a batch (v2)
    question: Is there a v2 call to update match statuses in a batch?
  - id: putApiV2BatchByIdEntityByEntityIdUpdatemateriality
    intent: Assess related-party materiality (v2)
    question: Is there a v2 call to assess materiality of a related party?
  phrasing_ops: 39
  slug: fenergo-batch-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The Batch Transactions endpoints provide monitoring for bulk transaction file. They allow you to track the ingestion lifecycle of submitted batch files. You can monitor batch metrics such as total rec
  name: Fenergo Batch Transactions API
  phrasing_intents:
  - id: batch_transactions_batches_api_v1_batch_transactions_batches_get
    intent: Get batch transaction information
    question: How do I look up batch transaction details by ID?
  phrasing_ops: 1
  slug: fenergo-batch-transactions-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The Bulk API from Fenergo — 1 operation(s) for bulk.
  name: Fenergo Bulk API
  phrasing_intents:
  - id: Bulk
    intent: Run a bulk SCIM job
    question: How do I run several SCIM operations in one request?
  phrasing_ops: 1
  slug: fenergo-bulk-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The Bundle API from Fenergo — 6 operation(s) for bundle.
  name: Fenergo Bundle API
  phrasing_intents:
  - id: CreateBundle
    intent: Create a configuration bundle
    question: How do I create a new configuration bundle for a tenant?
  - id: CreateBundleVersionDraft
    intent: Start a draft version of a bundle
    question: Can I start a draft version of an existing configuration bundle?
  - id: DeleteBundleVersionDraft
    intent: Delete a bundle version draft
    question: How do I delete a draft version of a configuration bundle?
  - id: SaveBundleVersion
    intent: Save a configuration bundle version
    question: How do I save changes to an existing bundle version?
  - id: AddConfigToTheBundle
    intent: Add configuration items to a bundle version
    question: How do I add configuration items to a bundle version?
  - id: RemoveConfigFromBundle
    intent: Remove a configuration item from a bundle
    question: How do I remove a configuration item from a bundle version?
  - id: SubmitBundleVersion
    intent: Submit a configuration bundle version
    question: How do I submit a completed bundle version for review?
  phrasing_ops: 7
  slug: fenergo-bundle-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The BusinessNarrative API from Fenergo — 2 operation(s) for businessnarrative.
  name: Fenergo Business Narrative API
  phrasing_intents:
  - id: CreateBusinessNarrative
    intent: Create a business narrative
    question: How do I create a narrative for a business entity?
  - id: UpdateBusinessNarrative
    intent: Update a business narrative
    question: How do I edit an existing business narrative?
  - id: DeleteBusinessNarrative
    intent: Delete a business narrative
    question: How do I delete a business narrative?
  phrasing_ops: 3
  slug: fenergo-businessnarrative-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The BusinessNarratives API from Fenergo — 3 operation(s) for businessnarratives.
  name: Fenergo Business Narratives API
  phrasing_intents:
  - id: SearchBusinessNarrative
    intent: Search business narratives
    question: Can I search the narratives stored for a business entity?
  - id: GetBusinessNarrativeById
    intent: Get a business narrative
    question: Can I fetch one business narrative by its ID?
  - id: GetPreSignBusinessUrlForFileIdentifiers
    intent: Get pre-signed URLs for narrative files
    question: Can I get download URLs for files attached to a business narrative?
  phrasing_ops: 3
  slug: fenergo-businessnarratives-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The Cache API from Fenergo — 3 operation(s) for cache.
  name: Fenergo Cache API
  phrasing_intents:
  - id: deleteApiCacheFlush
    intent: Clear the Logic Engine API cache (v1)
    question: How do I clear the Logic Engine API cache in the v1 API?
  - id: deleteApiV2CacheFlush
    intent: Flush the v2 Logic Engine cache
    question: Can I wipe the cached data held by the v2 Logic Engine API?
  - id: deleteApiV3CacheFlush
    intent: Clear the Logic Engine API cache (v3)
    question: How do I flush only the Requirements cache in the v3 API?
  phrasing_ops: 3
  slug: fenergo-cache-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The Callback API from Fenergo — 1 operation(s) for callback.
  name: Fenergo Callback API
  phrasing_intents:
  - id: CallbackExecution
    intent: Resume an integration flow execution
    question: How do I resume an integration flow execution after a callback?
  phrasing_ops: 1
  slug: fenergo-callback-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The Categories API from Fenergo — 2 operation(s) for categories.
  name: Fenergo Categories API
  phrasing_intents:
  - id: CreateCategory
    intent: Create a query category
    question: How do I add a new category for saving queries?
  - id: GetAllCategories
    intent: List query categories
    question: What query categories exist in my tenant?
  - id: UpdateCategory
    intent: Update a query category
    question: How do I change a description in an existing query category?
  - id: DeleteCategory
    intent: Delete a query category
    question: How do I remove a category I no longer use?
  phrasing_ops: 4
  slug: fenergo-categories-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The Clients API from Fenergo — 5 operation(s) for clients.
  name: Fenergo Clients API
  phrasing_intents:
  - id: CreateClient
    intent: Add a new client to the tenant
    question: How do I add a new client to my tenant?
  - id: GetClients
    intent: List clients in the tenant
    question: Which clients exist in my Fenergo tenant?
  - id: DeleteClient
    intent: Delete a client from the tenant
    question: How do I remove a client from my tenant?
  - id: PatchClient
    intent: Update an existing client
    question: How do I edit an existing client's data?
  - id: GetClientById
    intent: Get a client by ID
    question: What are the details of one client?
  - id: CreateClientSecret
    intent: Add a secret to a client
    question: How do I store a new secret for a client?
  - id: GetClientSecrets
    intent: List a client's secrets
    question: What secrets are stored for a client?
  - id: DeleteClientSecret
    intent: Delete a secret from a client
    question: How do I remove a secret from a client?
  phrasing_ops: 10
  slug: fenergo-clients-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The Collateral API from Fenergo — 7 operation(s) for collateral.
  name: Fenergo Collateral API
  phrasing_intents:
  - id: postApiCollateral
    intent: Create a collateral record
    question: How do I add a new collateral record for a customer?
  - id: GetCollaterals
    intent: List collateral records (legacy)
    question: Is there an older endpoint that still returns all collateral records for a tenant?
  - id: deleteApiCollateralById
    intent: Delete a collateral record
    question: Can I delete a collateral record that is still a draft?
  - id: GetCollateralById
    intent: Get a collateral record
    question: How do I look up one collateral record by ID?
  - id: postApiCollateralJourneyByJourneyIdTaskByTaskIdEntityByEntityIdSnapshot
    intent: Save a collateral snapshot for a task
    question: How do I save the collateral lists for a task in a journey?
  - id: GetCollateralsList
    intent: Search collateral records by attributes
    question: How do I find collateral records that match certain attributes?
  - id: GetCollateralsSnapShot
    intent: Get a collateral snapshot for a task
    question: How do I retrieve the collateral snapshot saved for a task?
  - id: ValidateDealCollateralAllocation
    intent: Validate collateral allocations on a deal
    question: How do I check that collateral is properly allocated to a deal?
  phrasing_ops: 9
  slug: fenergo-collateral-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The CollateralDraft API from Fenergo — 7 operation(s) for collateraldraft.
  name: Fenergo Collateral Draft API
  phrasing_intents:
  - id: postApiCollateralByCollateralIdDraftJourneyByJourneyId
    intent: Start a collateral draft journey
    question: How do I kick off a new collateral draft for a collateral and journey?
  - id: putApiCollateralByCollateralIdDraftById
    intent: Update a collateral draft
    question: How do I edit the metadata on a collateral draft?
  - id: deleteApiCollateralByCollateralIdDraftById
    intent: Delete a collateral draft
    question: How do I delete a collateral draft I no longer need?
  - id: putApiCollateralByCollateralIdDraftByIdVerify
    intent: Verify a collateral draft
    question: How do I verify a collateral draft before approving it?
  - id: GetCollateralDraftById
    intent: Get a collateral draft by id
    question: How do I fetch one collateral draft by its id?
  - id: GetCollateralDraftByCollateralId
    intent: Get a collateral draft by id and collateral
    question: Can I fetch a collateral draft using both its id and the collateral it belongs to?
  - id: GetCollateralDraftByIds
    intent: Get several collateral drafts by id
    question: How do I fetch multiple collateral drafts at once by id?
  - id: GetCollateralDraftsByJourney
    intent: List collateral drafts by journey
    question: Which collateral drafts belong to a given journey?
  phrasing_ops: 8
  slug: fenergo-collateraldraft-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The ComplianceNarrative API from Fenergo — 2 operation(s) for compliancenarrative.
  name: Fenergo Compliance Narrative API
  phrasing_intents:
  - id: CreateComplianceNarrative
    intent: Create a compliance narrative
    question: How do I create a narrative to record a compliance review?
  - id: UpdateComplianceNarrative
    intent: Update a compliance narrative
    question: Can I edit an existing compliance narrative?
  - id: DeleteComplianceNarrative
    intent: Delete a compliance narrative
    question: How do I remove a compliance narrative?
  phrasing_ops: 3
  slug: fenergo-compliancenarrative-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The ComplianceNarratives API from Fenergo — 3 operation(s) for compliancenarratives.
  name: Fenergo Compliance Narratives API
  phrasing_intents:
  - id: SearchComplianceNarratives
    intent: Search compliance narratives
    question: Which narratives are flagged for compliance review?
  - id: GetComplianceNarrativeById
    intent: Get a compliance narrative
    question: What does a specific compliance narrative say?
  - id: GetPreSignComplianceUrlForFileIdentifiers
    intent: Get pre-signed URLs for compliance files
    question: How do I download the files referenced in a compliance narrative?
  phrasing_ops: 3
  slug: fenergo-compliancenarratives-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The ConfigEnvironment API from Fenergo — 2 operation(s) for configenvironment.
  name: Fenergo Config Environment API
  phrasing_intents:
  - id: CreateConfigurationEnvironment
    intent: Create a configuration environment
    question: How do I add a new configuration environment?
  - id: GetAllConfigurationEnvironments
    intent: List configuration environments
    question: Which configuration environments exist for my tenant?
  - id: UpdateConfigurationEnvironment
    intent: Update a configuration environment
    question: How do I change an existing configuration environment?
  - id: DeleteConfigurationEnvironment
    intent: Delete a configuration environment
    question: How do I remove a configuration environment?
  - id: GetConfigurationEnvironmentById
    intent: Get a configuration environment
    question: What are the details of one configuration environment?
  phrasing_ops: 5
  slug: fenergo-configenvironment-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The ConfigurableSections API from Fenergo — 3 operation(s) for configurablesections.
  name: Fenergo Configurable Sections API
  phrasing_intents:
  - id: SaveConfigurableSections
    intent: Save a configurable section
    question: How do I save a configurable section for my tenant?
  - id: DeleteConfigurableSections
    intent: Delete a configurable section
    question: How do I delete the configurable section for my tenant?
  - id: GetConfigurableSections
    intent: Get the configurable section schema
    question: What does my configurable section schema look like?
  phrasing_ops: 3
  slug: fenergo-configurablesections-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The Configuration API from Fenergo — 45 operation(s) for configuration.
  name: Fenergo Configuration API
  phrasing_intents:
  - id: CreateConfiguration
    intent: Create a data protection configuration
    question: How do I set up a new data protection configuration?
  - id: GetConfiguration
    intent: Get the tenant's configuration
    question: What configuration is currently saved for my tenant?
  - id: SaveConfiguration
    intent: Save the tenant's configuration
    question: How do I save a new configuration for my tenant?
  - id: UpdateConfiguration
    intent: Update a data protection configuration
    question: How do I change an existing data protection configuration?
  - id: UpdateConfigurationAutomaticReOnboarding
    intent: Update automatic re-onboarding settings
    question: How do I turn on automatic re-onboarding for a data protection config?
  - id: GetAutomaticReOnboardingStatus
    intent: Get automatic re-onboarding status
    question: Is automatic re-onboarding enabled for my tenant?
  - id: SaveProviderStatus
    intent: Save a Digital IDV provider's status
    question: How do I save the status of a Digital IDV provider?
  - id: SaveProviderConfiguration
    intent: Save a Digital IDV provider's configuration
    question: How do I save the configuration of a Digital IDV provider?
  phrasing_ops: 67
  slug: fenergo-configuration-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The ConfigurationVersion API from Fenergo — 21 operation(s) for configurationversion.
  name: Fenergo Configuration Version API
  phrasing_intents:
  - id: GetCurrentConfigurationVersion
    intent: Get a configuration version by ID
    question: How do I read the current version of a configuration by its ID?
  - id: DeleteConfigurationVersion
    intent: Delete a configuration version
    question: How do I delete a configuration version by ID?
  - id: GetConfigurationByVersionNumber
    intent: Get a specific version of a configuration
    question: How do I fetch an older version of a configuration by its version number?
  - id: GetConfigurationLightByVersionNumber
    intent: Get a lightweight version of a configuration
    question: Is there a lighter version of a configuration that omits some fields?
  - id: GetConfigurationSchema
    intent: Get the configuration schema
    question: What does the configuration schema look like for my tenant?
  - id: GetAllLatestConfigurationVersions
    intent: List all latest configuration versions
    question: How do I list every configuration's latest version?
  - id: GetAllCurrentConfigurationVersions
    intent: List all current configuration versions
    question: Which configurations are currently active across the tenant?
  - id: GetConfigurationVersions
    intent: List all versions of a configuration
    question: How do I see every version of one configuration?
  phrasing_ops: 33
  slug: fenergo-configurationversion-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The Conflicts API from Fenergo — 2 operation(s) for conflicts.
  name: Fenergo Conflicts API
  phrasing_intents:
  - id: CreateConflicts
    intent: Create a change management conflict
    question: How do I record a conflict detected during a change management workflow?
  - id: UpdateConflicts
    intent: Update an existing change management conflict
    question: Can I edit a conflict that was already recorded?
  phrasing_ops: 2
  slug: fenergo-conflicts-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The CovenantCondition API from Fenergo — 11 operation(s) for covenantcondition.
  name: Fenergo Covenant Condition API
  phrasing_intents:
  - id: CreateCovenantConditionSet
    intent: Create a covenant condition set
    question: How do I create a new set of covenant conditions for a customer?
  - id: CreateCovenantConditionVersion
    intent: Create a version of a covenant condition set
    question: How do I add a new version to an existing covenant condition set?
  - id: UpdateCovenantConditionVersion
    intent: Edit a draft covenant condition version
    question: Can I edit a covenant condition version that is still a draft?
  - id: UpdateCovenantConditionVersionStatus
    intent: Change a covenant condition version's status
    question: How do I move a draft condition version to a different status?
  - id: VerifyCovenantConditionsForJourney
    intent: Verify completed covenant conditions for a journey
    question: How do I verify the completed covenant conditions for a customer journey?
  - id: SnapshotCovenantConditionConfiguration
    intent: Take a policy snapshot of a condition set
    question: How do I take a policy snapshot of a covenant condition set?
  - id: GetCovenantConditionSetById
    intent: Get a covenant condition set with all versions
    question: What versions exist for a particular covenant condition set?
  - id: GetCovenantConditionDataByParentJourneyTaskId
    intent: Get condition details for a journey task
    question: What covenant conditions apply to a specific journey task?
  phrasing_ops: 11
  slug: fenergo-covenantcondition-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The CovenantConditionBatch API from Fenergo — 3 operation(s) for covenantconditionbatch.
  name: Fenergo Covenant Condition Batch API
  phrasing_intents:
  - id: UpdateBatch
    intent: Update a batch of covenant condition versions
    question: How do I edit several covenant condition versions at once?
  - id: CompleteBatch
    intent: Complete a batch of covenant condition versions
    question: How do I finalize a batch of covenant condition versions?
  - id: BatchSnapshot
    intent: Take a snapshot of a batch of covenant condition versions
    question: How do I take a snapshot of several covenant condition versions at once?
  phrasing_ops: 3
  slug: fenergo-covenantconditionbatch-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The CreditAssessment API from Fenergo — 13 operation(s) for creditassessment.
  name: Fenergo Credit Assessment API
  phrasing_intents:
  - id: CreateCreditAssessmentSet
    intent: Create a credit assessment journey
    question: How do I start a credit assessment journey for a customer?
  - id: DeleteCreditAssessmentSet
    intent: Delete a credit assessment journey
    question: How do I delete a credit assessment journey and all its assessments?
  - id: CreateCreditAssessment
    intent: Add an assessment to a credit assessment journey
    question: How do I add a new credit assessment to an existing journey?
  - id: CreateNewCreditAssessmentVersion
    intent: Start a new credit assessment version
    question: How do I create a new credit assessment version based on the latest completed one?
  - id: UpdateCreditAssessmentVersion
    intent: Edit a draft credit assessment version
    question: How do I edit a credit assessment version that is still in draft?
  - id: CompleteCreditAssessmentVersion
    intent: Complete a credit assessment version
    question: How do I mark a credit assessment version as complete?
  - id: CreateCreditAsssessmentSnapshot
    intent: Take a manual snapshot of a credit assessment version
    question: How do I take a manual snapshot of a credit assessment version?
  - id: GetCreditAssessmentSetById
    intent: Get a credit assessment journey
    question: How do I view a credit assessment journey and its latest assessments?
  phrasing_ops: 14
  slug: fenergo-creditassessment-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The CreditAssessmentProvider API from Fenergo — 14 operation(s) for creditassessmentprovider.
  name: Fenergo Credit Assessment Provider API
  phrasing_intents:
  - id: CreateCreditAssessmentProvider
    intent: Create an automated credit assessment provider
    question: How do I add a new automated credit assessment provider?
  - id: GetAllCreditAssessmentProviders
    intent: List automated credit assessment providers
    question: Which automated credit assessment providers are configured for my tenant?
  - id: UpdateCreditAssessmentProvider
    intent: Update an automated credit assessment provider
    question: How do I change the settings of an existing automated credit assessment provider?
  - id: DeleteCreditAssessmentProvider
    intent: Delete an automated credit assessment provider
    question: How do I remove an automated credit assessment provider?
  - id: GetCreditAssessmentProvidersById
    intent: Get an automated credit assessment provider
    question: What are the details of one automated credit assessment provider?
  - id: UpdateCreditAssessmentProviderEnabled
    intent: Enable or disable a credit assessment provider
    question: How do I turn an automated credit assessment provider on or off?
  - id: CreateProviderConfiguration
    intent: Save a new credit assessment provider configuration
    question: How do I save a new configuration for an automated credit assessment provider?
  - id: UpdateProviderConfiguration
    intent: Update a credit assessment provider's configuration
    question: How do I change the configuration of an existing credit assessment provider?
  phrasing_ops: 25
  slug: fenergo-creditassessmentprovider-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The CreditScreening API from Fenergo — 9 operation(s) for creditscreening.
  name: Fenergo Credit Screening API
  phrasing_intents:
  - id: CreditScreening
    intent: Start a credit screening enquiry
    question: How do I start a credit screening for a customer?
  - id: DeleteCreditScreening
    intent: Delete a credit screening enquiry
    question: Can I delete a credit screening enquiry?
  - id: GetCreditScreeningById
    intent: Get a credit screening enquiry
    question: What is the status of a credit screening enquiry?
  - id: GetCreditScreeningSnapshotById
    intent: Get a credit screening snapshot
    question: Can I get a snapshot of a screening enquiry?
  - id: GetCreditScreeningByEntityJoureyTaskId
    intent: Find a screening for an entity in a journey task
    question: Which credit screening is attached to an entity in a specific journey task?
  - id: GetCreditScreeningByJourneyId
    intent: List screenings for a journey
    question: What credit screenings are attached to a journey?
  - id: GetCreditScreeningByJoureyTaskId
    intent: List screenings for a journey task
    question: Which screenings are attached to a journey task?
  - id: GetInScopedCreditScreeningByJourneyTaskId
    intent: List screenings in scope for a task
    question: Which screenings are in scope for a journey task?
  phrasing_ops: 10
  slug: fenergo-creditscreening-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The CreditScreeningProvider API from Fenergo — 13 operation(s) for creditscreeningprovider.
  name: Fenergo Credit Screening Provider API
  phrasing_intents:
  - id: CreateCreditScreeningProvider
    intent: Create a credit screening provider
    question: How do I add a new credit screening provider?
  - id: GetAllCreditScreeningProviders
    intent: List credit screening providers
    question: Which credit screening providers are configured for my tenant?
  - id: UpdateCreditScreeningProvider
    intent: Update a credit screening provider
    question: Can I rename or change the details of an existing credit provider?
  - id: DeleteCreditScreeningProvider
    intent: Delete a credit screening provider and its configs
    question: Can I delete a credit screening provider along with its configuration?
  - id: GetCreditScreeningProvidersById
    intent: Get a credit screening provider
    question: What details are stored for one credit screening provider?
  - id: UpdateCreditScreeningProviderEnabled
    intent: Enable or disable a credit provider
    question: How do I turn a credit screening provider on or off?
  - id: CreateCreditScreeningProviderConfiguration
    intent: Create a credit provider configuration
    question: How do I save a new configuration for a credit screening provider?
  - id: UpdateCreditScreeningProviderConfiguration
    intent: Update a credit provider's configuration
    question: Can I change the configuration of an existing credit provider?
  phrasing_ops: 24
  slug: fenergo-creditscreeningprovider-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The CustomTable API from Fenergo — 13 operation(s) for customtable.
  name: Fenergo Custom Table API
  phrasing_intents:
  - id: CreateCustomTable
    intent: Create a custom table
    question: How do I create a custom table to store my own data?
  - id: GetAllCustomTables
    intent: List active custom tables
    question: Which custom tables have I created for reporting?
  - id: RenameCustomTable
    intent: Rename a custom table
    question: Can I rename a custom table I already created?
  - id: SetCustomTableType
    intent: Set a custom table's type
    question: Can I change whether a custom table is a list or a form?
  - id: UpdateCustomTableDescription
    intent: Update a custom table's description
    question: Can I add a description to a custom table?
  - id: EditCustomTableSchema
    intent: Replace a custom table's column schema
    question: How do I change the columns of a custom table?
  - id: DeleteCustomTable
    intent: Delete a custom table
    question: How do I delete a custom table I no longer need?
  - id: GetCustomTableById
    intent: Get a custom table
    question: What are the details of one custom table?
  phrasing_ops: 17
  slug: fenergo-customtable-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The Dashboard API from Fenergo — 4 operation(s) for dashboard.
  name: Fenergo Dashboard API
  phrasing_intents:
  - id: UpsertEntityTypeDashboardConfig
    intent: Save dashboard config grouped by entity type
    question: How do I save a dashboard config that groups fields by entity type?
  - id: GetDashboardConfigById
    intent: Get a legacy dashboard config by id
    question: Is the old single dashboard config endpoint still available?
  - id: GetEntityTypeDashboardConfigById
    intent: Get an entity-type dashboard config
    question: How do I read a dashboard config grouped by entity type?
  - id: GetDashboardConfigs
    intent: List dashboard configs
    question: Which dashboard configs exist for my tenant?
  phrasing_ops: 4
  slug: fenergo-dashboard-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The DashboardConfiguration API from Fenergo — 2 operation(s) for dashboardconfiguration.
  name: Fenergo Dashboard Configuration API
  phrasing_intents:
  - id: GetJourneyDashboardConfiguration
    intent: Get the journey dashboard configuration
    question: What does the journey dashboard look like for my tenant?
  - id: GetTaskDashboardConfiguration
    intent: Get the task dashboard configuration
    question: What does the task dashboard look like for my tenant?
  phrasing_ops: 2
  slug: fenergo-dashboardconfiguration-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The Dashboards API from Fenergo — 7 operation(s) for dashboards.
  name: Fenergo Dashboards API
  phrasing_intents:
  - id: GetJourneyDashboard
    intent: Get the journey dashboard for a tenant
    question: How do I pull the journey dashboard data for my tenant?
  - id: GetJourneyDataAggregation
    intent: Aggregate journey dashboard data
    question: How do I get grouped journey data for a pie chart?
  - id: GetTaskDashboard
    intent: Get the task dashboard for a tenant
    question: How do I load the task dashboard for my tenant?
  - id: GetTaskDataAggregation
    intent: Aggregate task dashboard data
    question: How do I get grouped task data for a chart?
  - id: GetTasksByJourneyId
    intent: List tasks in a journey
    question: What tasks are in a particular journey?
  - id: GetJourneyDashboardFilterOptions
    intent: Get filter options for the journey dashboard
    question: What values can I filter the journey dashboard by?
  - id: GetTaskDashboardFilterOptions
    intent: Get filter options for the task dashboard
    question: What values can I filter the task dashboard by?
  phrasing_ops: 7
  slug: fenergo-dashboards-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The Data API from Fenergo — 4 operation(s) for data.
  name: Fenergo Data API
  phrasing_intents:
  - id: UpdateOutreachData
    intent: Update outreach entity data (v1)
    question: How do I update the data on an outreach journey with the v1 API?
  - id: UpdateOutreachDataV2
    intent: Update outreach entity data (v2)
    question: How do I update an outreach journey's data with the v2 API?
  - id: UpdateOutreachDataV3
    intent: Update the data of an outreach entity
    question: How do I update the data of an outreach journey by its journey id?
  - id: GetDataByJourneyId
    intent: Get outreach entity data by journey id
    question: What data is stored on an outreach journey?
  phrasing_ops: 4
  slug: fenergo-data-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The Data & Docs Collection API from Fenergo — 13 operation(s) for data & docs collection.
  name: Fenergo Data & Docs Collection API
  phrasing_intents:
  - id: SaveDataDocsResult
    intent: Save a Data&Doc collection
    question: How do I save the results of a Data&Doc collection?
  - id: SaveDataDocsTaskStatusResult
    intent: Save a Data&Doc task state
    question: How do I record the state of a Data&Doc import task?
  - id: ProcessDataDocsSummarisation
    intent: Summarise Data&Doc documents for a task
    question: How do I summarise the Data&Doc documents for a task?
  - id: importDataDocs
    intent: Start importing Data&Doc documents
    question: How do I kick off an import of Data&Doc documents?
  - id: GetDataDocsByTaskId
    intent: Get aggregated company data for a task
    question: What aggregated company data was collected for a Data&Doc task?
  - id: GetDataDocsStatesByTaskId
    intent: Get Data&Doc task states
    question: What stages has a Data&Doc task gone through?
  - id: GetRelatedPartiesDetails
    intent: Get related parties for a task
    question: Which related parties were found for a Data&Doc task?
  - id: GetAggregatedEntityDocuments
    intent: Get documents for a task
    question: What documents were collected for a Data&Doc task?
  phrasing_ops: 13
  slug: fenergo-data-docs-collection-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The Data & Docs Documents API from Fenergo — 2 operation(s) for data & docs documents.
  name: Fenergo Data & Docs Documents API
  phrasing_intents:
  - id: SaveDataDocsDocument
    intent: Save Data&Doc document status
    question: How do I save the status of a Data&Doc document?
  - id: ImportDataDocsDocuments
    intent: Import Data&Doc documents
    question: How do I import documents from Data&Doc into Nebula?
  phrasing_ops: 2
  slug: fenergo-data-docs-documents-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The Data & Docs Entity Details API from Fenergo — 2 operation(s) for data & docs entity details.
  name: Fenergo Data & Docs Entity Details API
  phrasing_intents:
  - id: SaveDataDocsEntityDetails
    intent: Save Data&Doc entity details
    question: How do I save entity details from an external data provider?
  - id: ImportDocsDataEntityDetails
    intent: Import Data&Doc entity details
    question: How do I import entity details from an external data provider?
  phrasing_ops: 2
  slug: fenergo-data-docs-entity-details-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The Data & Docs Related Parties API from Fenergo — 1 operation(s) for data & docs related parties.
  name: Fenergo Data & Docs Related Parties API
  phrasing_intents:
  - id: SaveDataDocsRelatedParties
    intent: Save data and document related parties
    question: How do I save related parties for data and document imports?
  phrasing_ops: 1
  slug: fenergo-data-docs-related-parties-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The Data Export feature allows you to generate and download transaction reports for a specific date. Reports contain a list of all modification external IDs that were ingested on the requested date, e
  name: Fenergo Data Export API
  phrasing_intents:
  - id: request_report_api_v1_data_export_trigger_post
    intent: Request a transaction report for a date
    question: How do I get all modification external IDs ingested on a specific day?
  - id: get_report_status_endpoint_api_v1_data_export__job_id__get
    intent: Check a transaction report job
    question: Has my transaction report finished generating?
  phrasing_ops: 2
  slug: fenergo-data-export-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The DataDeletionProcess API from Fenergo — 7 operation(s) for datadeletionprocess.
  name: Fenergo Data Deletion Process API
  phrasing_intents:
  - id: CreateDataDeletionProcess
    intent: Start a data deletion process
    question: How do I kick off a data deletion process for an entity?
  - id: GetAllDataDeletionProcessesByEntityId
    intent: List data deletion processes for an entity
    question: Which data deletion processes exist for a given entity?
  - id: UpdateDataDeletionProcess
    intent: Update a data deletion process
    question: Can I edit an existing data deletion process?
  - id: DeleteDataDeletionProcess
    intent: Delete a data deletion process
    question: How do I delete a data deletion process?
  - id: PauseDataDeletionProcess
    intent: Pause a data deletion process
    question: Can I pause a data deletion process for an entity and jurisdiction?
  - id: UnpauseDataDeletionProcess
    intent: Resume a data deletion process
    question: How do I resume a paused data deletion process?
  - id: GetAllDataDeletionProcessesUpToDate
    intent: List deletion processes up to a trigger date
    question: Can I get data deletion processes that trigger up to a certain date?
  - id: GetAllDataDeletionProcesses
    intent: List all data deletion processes
    question: Which data deletion processes exist across the whole tenant?
  phrasing_ops: 10
  slug: fenergo-datadeletionprocess-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The DataGroup API from Fenergo — 23 operation(s) for datagroup.
  name: Fenergo Data Group API
  phrasing_intents:
  - id: CreateDataGroup
    intent: Create a data group with a draft version
    question: How do I start a new data group with a blank draft version?
  - id: GetAllDataGroups
    intent: List data groups via the obsolete endpoint
    question: Can I still list all data group versions with the old data-group endpoint?
  - id: CreateDataGroupVersion
    intent: Create a new version of an existing data group
    question: How do I add a new version to a data group that already exists?
  - id: DeleteDataGroup
    intent: Delete a data group and all its versions
    question: Can I delete a whole data group along with every version it has?
  - id: CreateDataGroupVersionDraft
    intent: Create a draft from an existing data group version
    question: How do I start a new draft version of a data group from an older version?
  - id: UpdateDataGroupVersion
    intent: Update a draft or rejected data group version
    question: Can I edit a data group version that has already been rejected?
  - id: DeleteDataGroupVersion
    intent: Delete one version of a data group
    question: How do I delete a single version of a data group?
  - id: CloneDataGroupVersion
    intent: Clone a data group version into a new data group
    question: How do I make a copy of a data group version as a brand-new data group?
  phrasing_ops: 27
  slug: fenergo-datagroup-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The DataInScope API from Fenergo — 1 operation(s) for datainscope.
  name: Fenergo Data In Scope API
  phrasing_intents:
  - id: GetProductsInScope
    intent: List products in scope for a review journey
    question: Which products are in scope for a review journey?
  phrasing_ops: 1
  slug: fenergo-datainscope-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The DataProtectionRegime API from Fenergo — 2 operation(s) for dataprotectionregime.
  name: Fenergo Data Protection Regime API
  phrasing_intents:
  - id: CreateDataProtectionRegime
    intent: Create a data protection regime
    question: How do I add a new data protection regime?
  - id: GetAllDataProtectionRegimes
    intent: List data protection regimes
    question: Which data protection regimes exist in my tenant?
  - id: UpdateDataProtectionRegime
    intent: Update a data protection regime
    question: Can I change an existing data protection regime?
  - id: DeleteDataProtectionRegime
    intent: Delete a data protection regime
    question: How do I delete a data protection regime?
  - id: GetDataProtectionRegime
    intent: Get a data protection regime
    question: How do I look up one data protection regime by id?
  phrasing_ops: 5
  slug: fenergo-dataprotectionregime-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The DataRetentionCheck API from Fenergo — 1 operation(s) for dataretentioncheck.
  name: Fenergo Data Retention Check API
  phrasing_intents:
  - id: TriggerDataRetentionCheck
    intent: Run a data retention check
    question: How do I manually trigger a data retention check for a tenant?
  phrasing_ops: 1
  slug: fenergo-dataretentioncheck-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The DealDocumentModel API from Fenergo — 12 operation(s) for dealdocumentmodel.
  name: Fenergo Deal Document Model API
  phrasing_intents:
  - id: GetAllDealDocumentsByDealId
    intent: List all documents for a deal
    question: What documents are attached to a deal?
  - id: GetPagedDocumentsByDealId
    intent: Paginate documents for a deal
    question: How do I page through a deal's documents?
  - id: GetPagedDocumentsLiteByDealId
    intent: Paginate light document models for a deal
    question: Is there a lighter document model to page through a deal's documents?
  - id: GetPagedDocumentsByDealIdAndStatus
    intent: Paginate documents for a deal by status
    question: Can I page through only documents on a deal with a given status?
  - id: GetPagedDocumentsByDealIdAndStatusLite
    intent: Paginate light document models for a deal by status
    question: Can I get slim document models for a deal filtered by status?
  - id: GetPagedDocumentsByDealIdExcludingStatus
    intent: Paginate documents for a deal excluding a status
    question: Can I page through a deal's documents but skip one status?
  - id: GetPagedDocumentsByDealIdExcludingStatusLite
    intent: List documents for a deal (light)
    question: Can I list only the documents on a deal page that are not in a given status?
  - id: GetAllModelsByDealIdAndJourneyId
    intent: List documents for a deal journey
    question: What documents are in a specific journey of a deal?
  phrasing_ops: 12
  slug: fenergo-dealdocumentmodel-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The DealDocumentRequirement API from Fenergo — 5 operation(s) for dealdocumentrequirement.
  name: Fenergo Deal Document Requirement API
  phrasing_intents:
  - id: GetAllDealRequirementModelsByJourneyId
    intent: List document requirements for a journey
    question: What documents are required for a deal journey?
  - id: GetDealDocumentRequirementModelByJourneyIdAndRequirementId
    intent: Get one document requirement on a journey
    question: How do I read a single document requirement on a journey?
  - id: GetDealDocumentRequirementModelByJourneyIdandDocumentDataKey
    intent: Get a document requirement by its data key
    question: Can I look up a document requirement by its data key?
  - id: GetAllRequirementModelsByDealIdAndJourneyId
    intent: List document requirement statuses for a deal and journey
    question: Which documents are still missing on a deal journey?
  - id: GetAllRequirementModelsByDealId
    intent: List document requirement statuses for a deal
    question: What documents are required across all journeys of a deal?
  phrasing_ops: 5
  slug: fenergo-dealdocumentrequirement-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The DealDraft API from Fenergo — 2 operation(s) for dealdraft.
  name: Fenergo Deal Draft API
  phrasing_intents:
  - id: GetDealDraftById
    intent: Get one deal draft
    question: Can I fetch a single deal draft by its ID?
  - id: GetDealDraftsByJourneyId
    intent: List deal drafts in a journey
    question: Which deal drafts belong to a journey?
  phrasing_ops: 2
  slug: fenergo-dealdraft-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The DealDrafts API from Fenergo — 3 operation(s) for dealdrafts.
  name: Fenergo Deal Drafts API
  phrasing_intents:
  - id: CreateDealDraft
    intent: Create a draft for a deal
    question: How do I save a draft of a deal before finalizing it?
  - id: UpdateDealDraft
    intent: Update an existing deal draft
    question: Can I edit a deal draft after creating it?
  - id: DeleteDealDraft
    intent: Delete a deal draft
    question: How do I delete a draft of a deal?
  - id: ValidateAndUpdateDealDraft
    intent: Validate and save a deal draft update
    question: Can I check a deal draft update for errors before saving it?
  phrasing_ops: 4
  slug: fenergo-dealdrafts-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The Deals API from Fenergo — 12 operation(s) for deals.
  name: Fenergo Deals API
  phrasing_intents:
  - id: GetDealProductAssociations
    intent: List product associations for a journey
    question: Which products are associated with a journey for an entity?
  - id: GetDealAssociationsByDealId
    intent: List associations for a deal
    question: What associations point to a particular deal?
  - id: CreateDeal
    intent: Create a deal
    question: How do I create a new deal?
  - id: GetAllDeals
    intent: List all deals for the tenant
    question: What deals exist across my whole tenant?
  - id: DeleteDeal
    intent: Delete a deal and its drafts
    question: How do I delete a deal and all of its drafts?
  - id: CreateUrlToUploadFile
    intent: Get a URL to upload a file to a deal
    question: How do I upload a file to a deal?
  - id: EnableEditing
    intent: Start editing a verified deal
    question: How do I start editing a verified deal?
  - id: GetDealById
    intent: Get a deal by ID
    question: What are the details of a single deal?
  phrasing_ops: 13
  slug: fenergo-deals-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The Debug API from Fenergo — 3 operation(s) for debug.
  name: Fenergo Debug API
  phrasing_intents:
  - id: TriggerScheduleCron
    intent: Manually trigger a cron scan locally
    question: Can a developer manually kick off the cron scan in local development?
  - id: GetLastDispatchArtifact
    intent: Get the last dispatch artifact for a schedule
    question: Where can I see the most recent dispatch artifact a schedule produced?
  - id: GetLastDispatchEmail
    intent: Get the last email payload a schedule dispatched
    question: What email payload did a schedule dispatch most recently?
  phrasing_ops: 3
  slug: fenergo-debug-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The DocGenComponent API from Fenergo — 12 operation(s) for docgencomponent.
  name: Fenergo Doc Gen Component API
  phrasing_intents:
  - id: CreateDocGenComponentLibrary
    intent: Create a document generation component library
    question: How do I create a new library of document generation components?
  - id: GetDocGenComponentLibrary
    intent: List document generation component libraries
    question: What document generation component libraries exist for my tenant?
  - id: DeleteDocGenComponentLibrary
    intent: Delete a document generation component library
    question: How do I delete a whole document generation component library and all its versions?
  - id: GetDocGenComponentLibraryById
    intent: Get a document generation component library
    question: How do I fetch one document generation component library by its set id?
  - id: CreateDocGenComponentVersion
    intent: Create a new version of a component library
    question: How do I create a new version of an existing document generation component library?
  - id: CreateDocGenComponentEmptyVersion
    intent: Create a blank version of a component library
    question: How do I create a new version of a document generation component library without copying any components?
  - id: UpdateDocGenComponentVersion
    intent: Update a component library version
    question: How do I edit the components in a document generation component library version?
  - id: DeleteDocGenComponentVersion
    intent: Delete a component library version
    question: How do I delete one version of a document generation component library?
  phrasing_ops: 18
  slug: fenergo-docgencomponent-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The DocSplit API from Fenergo — 2 operation(s) for docsplit.
  name: Fenergo Doc Split API
  phrasing_intents:
  - id: getApiDocsplitPreviewByDocumentId
    intent: Preview a document split
    question: Can I see how a document is split before saving it?
  - id: postApiDocsplitPreview
    intent: Complete and update a document split preview
    question: How do I finish a document split preview after editing it?
  phrasing_ops: 2
  slug: fenergo-docsplit-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The Document API from Fenergo — 7 operation(s) for document.
  name: Fenergo Document API
  phrasing_intents:
  - id: GetDocumentById
    intent: Get a document by ID
    question: How do I fetch a single document when I know its ID?
  - id: GetDocumentsByJourneyIdTaskId
    intent: List documents for a journey and task
    question: Which documents are attached to a specific journey and task?
  - id: postApiDocument
    intent: Create a legacy document retrieval request
    question: Is the old document retrieval endpoint still available?
  - id: postApiDocumentSaveDocumentsStatuses
    intent: Reject or reset document statuses
    question: How do I reject documents that failed external data checks?
  - id: getApiDocumentSignedurlByFileName
    intent: Get a signed URL to open a document
    question: How do I get a temporary link to open a document in the browser?
  - id: getApiV1DocumentByExtractionIdByDocumentIdDownload
    intent: Download a policy document
    question: How do I download a policy document that was uploaded?
  - id: postApiV1Document
    intent: Upload a policy document
    question: How do I upload a policy document to an extraction?
  phrasing_ops: 7
  slug: fenergo-document-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The DocumentRequirement API from Fenergo — 22 operation(s) for documentrequirement.
  name: Fenergo Document Requirement API
  phrasing_intents:
  - id: CreateDocumentRequirement
    intent: Create a document requirement (v1)
    question: How do I add a mandatory document requirement for a customer in v1?
  - id: UpdateDocumentRequirement
    intent: Update a document requirement (v1)
    question: Can I edit an existing document requirement through the v1 API?
  - id: UpdateDocumentRequirementProperties
    intent: Update a document requirement's custom properties
    question: Can I change only the custom properties of a document requirement?
  - id: putApiV2DocumentrequirementById
    intent: Update a document requirement (v2)
    question: Can I update a document requirement using the v2 API?
  - id: product/UpdateDocumentRequirement
    intent: Update a product document requirement
    question: Can I update a document requirement that belongs to a product?
  - id: deal/UpdateDocumentRequirement
    intent: Update a deal document requirement
    question: Can I update a document requirement that belongs to a deal?
  - id: postApiV2Documentrequirement
    intent: Create a document requirement (v2)
    question: How do I add a document requirement for a product or a deal in v2?
  - id: product/CreateDocumentRequirement
    intent: Create a product document requirement (v2)
    question: How do I attach a document requirement specifically to a product in v2?
  phrasing_ops: 23
  slug: fenergo-documentrequirement-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The DocumentRequirementMetadata API from Fenergo — 17 operation(s) for documentrequirementmetadata.
  name: Fenergo Document Requirement Metadata API
  phrasing_intents:
  - id: CreateDocumentRequirementMetadataSet
    intent: Create a document requirement metadata set
    question: How do I create a new document requirement metadata set?
  - id: GetDefaultDocumentRequirementMetadataSet
    intent: Get the tenant's default document requirement set
    question: What does the default document requirement metadata set look like for my tenant?
  - id: CreateDocumentRequirementMetadataSetVersionByVersionNumber
    intent: Clone an existing document requirement set version
    question: How do I create a new version of a document requirement set by cloning an existing one?
  - id: UpdateDocumentRequirementMetadataSetVersion
    intent: Update a draft or rejected document requirement set version
    question: Can I edit a document requirement set version that is still a draft?
  - id: DeleteDocumentRequirementMetadataSetVersion
    intent: Delete a document requirement set version
    question: Can I delete an old version of a document requirement set?
  - id: GetDocumentRequirementMetadataSetVersion
    intent: Get a version of a document requirement set
    question: How do I view a specific version of a document requirement set?
  - id: CreateDocumentRequirementMetadataSetVersion
    intent: Create a new version of a document requirement set
    question: How do I add a new version to an existing document requirement set?
  - id: DeleteDocumentRequirementMetadataSet
    intent: Delete a document requirement set and all its versions
    question: How do I delete a whole document requirement set with every version?
  phrasing_ops: 28
  slug: fenergo-documentrequirementmetadata-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The Domain API from Fenergo — 3 operation(s) for domain.
  name: Fenergo Domain API
  phrasing_intents:
  - id: putApiDomainsBrandEmailSettings
    intent: Update a brand's email sender settings
    question: How do I change the sender email address a branded portal uses?
  - id: getApiDomainsBrandEmailSettings
    intent: Get a brand's email sender settings
    question: Which email address and domain does a branded portal send from?
  - id: getApiDomainsByPortalTenantId
    intent: List a tenant's portal domains
    question: Which portal domains belong to a tenant?
  - id: getApiDomainsBrandConfig
    intent: Get a brand's configuration
    question: What branding configuration is set for a portal URL?
  phrasing_ops: 4
  slug: fenergo-domain-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The DynamicConfiguration API from Fenergo — 5 operation(s) for dynamicconfiguration.
  name: Fenergo Dynamic Configuration API
  phrasing_intents:
  - id: CreateDynamicConfiguration
    intent: Create a dynamic configuration
    question: How do I add a new dynamic configuration to a tenant?
  - id: GetDynamicConfigurationsPage
    intent: List dynamic configurations (v1)
    question: How do I list the dynamic configurations in my tenant?
  - id: CloneDynamicConfiguration
    intent: Clone a dynamic configuration
    question: How do I duplicate an existing dynamic configuration?
  - id: UpdateDynamicConfiguration
    intent: Update a dynamic configuration
    question: How do I change an existing dynamic configuration?
  - id: DeleteDynamicConfiguration
    intent: Delete a dynamic configuration
    question: How do I remove a dynamic configuration?
  - id: GetDynamicConfigurationById
    intent: Get a dynamic configuration (v1)
    question: How do I read one dynamic configuration by id?
  - id: getApiV2DynamicConfiguration
    intent: List dynamic configurations (v2)
    question: How do I list dynamic configurations using the v2 API?
  - id: getApiV2DynamicConfigurationById
    intent: Get a dynamic configuration setting
    question: How do I read a dynamic configuration value stored in v2?
  phrasing_ops: 8
  slug: fenergo-dynamicconfiguration-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The Email API from Fenergo — 2 operation(s) for email.
  name: Fenergo Email API
  phrasing_intents:
  - id: SendEmail
    intent: Send an email from the configured email domain
    question: How do I send an email through the configured outreach email domain?
  - id: GetEmailProvider
    intent: Get the tenant's email provider
    question: Which email provider is my tenant configured to use?
  phrasing_ops: 2
  slug: fenergo-email-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The EndpointConfiguration API from Fenergo — 3 operation(s) for endpointconfiguration.
  name: Fenergo Endpoint Configuration API
  phrasing_intents:
  - id: CreateConfiguration
    intent: Create an external authentication endpoint configuration
    question: How do I register a new external authentication endpoint configuration?
  - id: UpdateConfiguration
    intent: Update an external authentication endpoint configuration
    question: How do I change the endpoint configuration for an external authentication system?
  - id: DeleteConfiguration
    intent: Delete an external authentication endpoint configuration
    question: How do I remove an external authentication endpoint configuration?
  - id: GetConfigurationById
    intent: Get one external authentication endpoint configuration
    question: What endpoint configuration is set up for a given configuration ID?
  - id: GetAllConfigurationsByTenant
    intent: List all external authentication endpoint configurations
    question: Which external authentication endpoint configurations exist for my tenant?
  phrasing_ops: 5
  slug: fenergo-endpointconfiguration-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The Engine API from Fenergo — 18 operation(s) for engine.
  name: Fenergo Engine API
  phrasing_intents:
  - id: EvaluateJourneySchema
    intent: Find journey schemas that match a condition
    question: Which client onboarding journeys match a given condition?
  - id: EvaluateJourneySchemaV2
    intent: Evaluate a journey schema
    question: How do I evaluate a journey schema against a customer's data?
  - id: Evaluate
    intent: Evaluate policy requirements
    question: Which policy requirements match a set of conditions?
  - id: EvaluateRequirementSets
    intent: Evaluate requirement sets
    question: How do I find which policy requirement sets match a customer's data?
  - id: EvaluateDataGroupFields
    intent: Evaluate data group fields
    question: How do I test data group field conditions against customer data?
  - id: EvaluateV2
    intent: Evaluate policy requirements
    question: How do I find which policy requirements apply to a customer?
  - id: postApiV2EngineEvaluateRequirementSets
    intent: Evaluate requirement sets (v2)
    question: Is there a v2 API to evaluate requirement sets?
  - id: postApiV2EngineEvaluateDataGroupFields
    intent: Evaluate data group fields (v2)
    question: Can the v2 data group field evaluator accept an object?
  phrasing_ops: 18
  slug: fenergo-engine-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The Entity API from Fenergo — 56 operation(s) for entity.
  name: Fenergo Entity API
  phrasing_intents:
  - id: UpdateEntity
    intent: Update an entity's metadata
    question: How do I edit the metadata of an existing entity?
  - id: GetEntityById
    intent: Get an entity's association metadata
    question: How do I see the association metadata for an entity?
  - id: putApiV2EntityById
    intent: Update an entity (v2)
    question: How do I update an entity with the v2 endpoint?
  - id: getApiV2EntityById
    intent: Get an entity (v2)
    question: Can I fetch an entity using the v2 entity endpoint?
  - id: GetAuditEventSummariesByFieldName
    intent: Summarize audit events by field
    question: How do I see which fields of an entity changed, grouped by field?
  - id: GetAuditEventsForField
    intent: List audit events for one field
    question: How do I see the full audit trail for a single field of an entity?
  - id: RevealAuditEventsForField
    intent: Reveal sensitive field audit events
    question: How do I read the actual values of a sensitive field that was audited?
  - id: CreateEntity
    intent: Create an entity
    question: How do I create a new entity?
  phrasing_ops: 58
  slug: fenergo-entity-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The EntityAccessLogs API from Fenergo — 1 operation(s) for entityaccesslogs.
  name: Fenergo Entity Access Logs API
  phrasing_intents:
  - id: GetEntityQuerySideAuditEvents
    intent: List who accessed an entity
    question: Which users have accessed a particular company or customer entity?
  phrasing_ops: 1
  slug: fenergo-entityaccesslogs-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The EntityAccessLogs v3 API from Fenergo — 1 operation(s) for entityaccesslogs v3.
  name: Fenergo EntityAccessLogs v3 API
  phrasing_intents:
  - id: GetEntityQuerySideAuditEventsV3
    intent: List who accessed an entity
    question: Which users have accessed a particular entity record?
  phrasing_ops: 1
  slug: fenergo-entityaccesslogs-v3-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The EntityCheckConfiguration API from Fenergo — 8 operation(s) for entitycheckconfiguration.
  name: Fenergo Entity Check Configuration API
  phrasing_intents:
  - id: CreateEntityCheckConfiguration
    intent: Create an entity check configuration
    question: How do I create a new entity check configuration with a draft version?
  - id: GetAllEntityCheckConfigurations
    intent: List entity check configurations
    question: Which entity check configurations exist for my tenant?
  - id: CreateEntityCheckConfigurationVersion
    intent: Create a new version of an entity check configuration
    question: How do I add a new version to an existing entity check configuration?
  - id: DeleteEntityCheckConfiguration
    intent: Delete an entity check configuration and all its versions
    question: Can I delete an entire entity check configuration along with every version?
  - id: GetEntityCheckConfigurationById
    intent: Get the active entity check configuration
    question: What is the currently published entity check configuration for a given id?
  - id: CreateEntityCheckConfigurationVersionFromParentId
    intent: Create a version from a parent configuration's data
    question: Can I create a new entity check configuration version based on an existing parent configuration?
  - id: UpdateEntityCheckConfigurationVersion
    intent: Update an entity check configuration version
    question: Can I edit an entity check configuration version that has been rejected?
  - id: DeleteEntityCheckConfigurationVersion
    intent: Delete one version of an entity check configuration
    question: How do I remove a single version of an entity check configuration?
  phrasing_ops: 13
  slug: fenergo-entitycheckconfiguration-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The EntityCheckRequirements API from Fenergo — 1 operation(s) for entitycheckrequirements.
  name: Fenergo Entity Check Requirements API
  phrasing_intents:
  - id: GetEntityCheckRequirements
    intent: Get entity check requirements for a type
    question: What KYC and AML checks are required for a given entity type?
  phrasing_ops: 1
  slug: fenergo-entitycheckrequirements-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The EntityCheckVerification API from Fenergo — 1 operation(s) for entitycheckverification.
  name: Fenergo Entity Check Verification API
  phrasing_intents:
  - id: GetLatestEntityCheckVerification
    intent: Get the latest entity check verification
    question: What is the latest entity check verification for a given type?
  phrasing_ops: 1
  slug: fenergo-entitycheckverification-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The EntityDocument API from Fenergo — 2 operation(s) for entitydocument.
  name: Fenergo Entity Document API
  phrasing_intents:
  - id: GetEntityDocumentsV4
    intent: Get documents for an entity in a batch
    question: What documents have been uploaded for an entity in one screening batch?
  - id: GetEntityDocumentsAcrossBatchesV4
    intent: Get an entity's documents across batches
    question: Which documents have been uploaded for an entity across all screening batches?
  phrasing_ops: 2
  slug: fenergo-entitydocument-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The EntityDraft API from Fenergo — 39 operation(s) for entitydraft.
  name: Fenergo Entity Draft API
  phrasing_intents:
  - id: CreateEntityDraft
    intent: Create a draft for an entity
    question: How do I start a draft for an entity?
  - id: GetEntityDrafts
    intent: List drafts for an entity
    question: What drafts exist for an entity?
  - id: UpdateEntityDraftRecord
    intent: Update an entity draft (v1)
    question: How do I edit an existing entity draft?
  - id: GetEntityDraftById
    intent: Get one entity draft
    question: How do I fetch a single entity draft by id?
  - id: VerifyEntityDraft
    intent: Verify an entity draft
    question: How do I approve an entity draft?
  - id: RejectEntityDraft
    intent: Reject an entity draft
    question: How do I reject an entity draft?
  - id: UpdateEntityDraftRisk
    intent: Update an entity draft's risk
    question: How do I change the risk properties of an entity draft?
  - id: UpdateEntityDraftRole
    intent: Update an entity draft's role
    question: How do I change the role of an entity draft?
  phrasing_ops: 42
  slug: fenergo-entitydraft-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The EntityDraftsInScope API from Fenergo — 3 operation(s) for entitydraftsinscope.
  name: Fenergo Entity Drafts In Scope API
  phrasing_intents:
  - id: SearchEntityDrafts
    intent: Search entity drafts
    question: Which entity drafts match my search criteria?
  - id: postApiV2DraftsInScopeSearchentitydrafts
    intent: Search entity drafts (v2)
    question: Is there a v2 endpoint for searching entity drafts?
  - id: SearchEntityDraftsLight
    intent: Search entity drafts with light projection
    question: Can I get only entity and draft IDs back when searching drafts?
  phrasing_ops: 3
  slug: fenergo-entitydraftsinscope-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The EntityIndexConfiguration API from Fenergo — 2 operation(s) for entityindexconfiguration.
  name: Fenergo Entity Index Configuration API
  phrasing_intents:
  - id: GetIndexedEntityProperties
    intent: List indexed entity properties (v1)
    question: Which entity properties are indexed in the v1 entity index?
  - id: getApiV2EntityIndexConfiguration
    intent: List entity properties configured for search
    question: Which entity properties are indexed for search in my tenant?
  phrasing_ops: 2
  slug: fenergo-entityindexconfiguration-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The EntityInScopeForIdv API from Fenergo — 12 operation(s) for entityinscopeforidv.
  name: Fenergo Entity In Scope For Idv API
  phrasing_intents:
  - id: CreateEntityInScopeForIdv
    intent: Add an entity to IDV scope
    question: How do I include an entity in the IDV scope for a journey?
  - id: UpdateEntityInScopeForIdv
    intent: Update an entity in IDV scope
    question: Can I change an entity already in IDV scope?
  - id: DeleteEntityInScopeForIdv
    intent: Remove an entity from IDV scope
    question: How do I take an entity out of IDV scope?
  - id: EvaluateCreateIdvStatus
    intent: Evaluate and create an IDV model for an entity
    question: Can I evaluate an entity's data and documents against policy and create an IDV model?
  - id: EvaluateUpdateIdvStatus
    intent: Evaluate and update an IDV model for an entity
    question: Can I re-evaluate an entity's IDV model after changes?
  - id: IncludeEntityInScopeForIdv
    intent: Include an entity in IDV scope (v2)
    question: Is there a v2 endpoint for including an entity in IDV scope?
  - id: ExcludeEntityFromScopeForIdv
    intent: Exclude an entity from IDV scope (v2)
    question: Can I remove an entity from IDV scope using the v2 exclude call?
  - id: putApiV2EntityInScopeEvaluateUpdateIdvStatusById
    intent: Evaluate and update an IDV model (v2)
    question: Can I re-evaluate an entity's IDV model through the v2 path?
  phrasing_ops: 13
  slug: fenergo-entityinscopeforidv-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The EntityMetrics API from Fenergo — 2 operation(s) for entitymetrics.
  name: Fenergo Entity Metrics API
  phrasing_intents:
  - id: postApiEntitymetricsGetentitycountbydaterange
    intent: Count entities added in a date range
    question: How many entities were added to my Value Story in a given date range?
  - id: postApiEntitymetricsGetrelatedpartycountbydaterange
    intent: Count related parties added in a date range
    question: How many related parties were added in a date range?
  phrasing_ops: 2
  slug: fenergo-entitymetrics-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The EntityProfileConfiguration API from Fenergo — 5 operation(s) for entityprofileconfiguration.
  name: Fenergo Entity Profile Configuration API
  phrasing_intents:
  - id: postApiEntityProfileConfiguration
    intent: Create an entity profile configuration
    question: How do I set up the entity profile page for a new entity type?
  - id: putApiEntityProfileConfigurationById
    intent: Update an entity profile configuration
    question: Can I change the order of categories on an existing entity profile?
  - id: LogEntityProfileAccess
    intent: Log an action on an entity profile
    question: How do I record that a user viewed an entity profile?
  - id: GetConfigurations
    intent: List all entity profile configurations
    question: What entity profile configurations exist across my tenant?
  - id: GetConfiguration
    intent: Get one entity profile configuration
    question: How do I read the profile configuration for a single entity type?
  phrasing_ops: 5
  slug: fenergo-entityprofileconfiguration-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The EntityRule API from Fenergo — 7 operation(s) for entityrule.
  name: Fenergo Entity Rule API
  phrasing_intents:
  - id: CreateEntityRule
    intent: Create an entity rule
    question: How do I create a new entity rule with a draft version?
  - id: GetAllEntityRules
    intent: List entity rules
    question: Which entity rules are defined in my review journey?
  - id: CreateEntityRuleVersion
    intent: Create a new version of an entity rule
    question: How do I add a new version to an existing entity rule?
  - id: DeleteEntityRule
    intent: Delete an entity rule and all its versions
    question: How do I delete an entity rule and every version it has?
  - id: GetEntityRuleById
    intent: Get the active entity rule version
    question: What is the currently published version of an entity rule?
  - id: UpdateEntityRuleVersion
    intent: Update an existing entity rule version
    question: Can I edit an existing entity rule version?
  - id: DeleteEntityRuleVersion
    intent: Delete an entity rule version
    question: How do I delete one version of an entity rule?
  - id: GetEntityRuleVersionById
    intent: Get an entity rule by version
    question: Can I fetch a specific version of an entity rule?
  phrasing_ops: 12
  slug: fenergo-entityrule-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The ESignatureConfiguration API from Fenergo — 9 operation(s) for esignatureconfiguration.
  name: Fenergo E Signature Configuration API
  phrasing_intents:
  - id: SaveProviderStatus
    intent: Save an eSignature provider's status
    question: How do I turn an eSignature provider on or off?
  - id: SaveProviderConfiguration
    intent: Save an eSignature provider's configuration
    question: How do I configure an eSignature provider?
  - id: refreshLookups
    intent: Refresh the IDV provider list
    question: How do I refresh the list of identity verification providers?
  - id: putApiV2EsignatureconfigurationProviderByProviderIdStatus
    intent: Save an eSignature provider's status (v2)
    question: Can I set an eSignature provider's status using the v2 API?
  - id: putApiV2EsignatureconfigurationProviderByProviderIdConfiguration
    intent: Save an eSignature provider's configuration (v2)
    question: Can I save an eSignature provider's configuration through the v2 API?
  - id: putApiV2EsignatureconfigurationProviderByProviderIdRefreshLookups
    intent: Refresh the IDV provider list (v2)
    question: Can I refresh the identity verification provider list through the v2 API?
  - id: GetConfiguration
    intent: Get the eSignature configuration
    question: What eSignature configuration is set for my tenant?
  - id: GetProviderConfiguration
    intent: Get an eSignature provider's configuration
    question: What configuration does a specific eSignature provider have?
  phrasing_ops: 9
  slug: fenergo-esignatureconfiguration-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The ESignatureDocumentRequirement API from Fenergo — 15 operation(s) for esignaturedocumentrequirement.
  name: Fenergo E Signature Document Requirement API
  phrasing_intents:
  - id: CreateESignatureDocumentRequirement
    intent: Create an e-signature document requirement
    question: How do I add an e-signature requirement for a document in a journey?
  - id: UpdateESignatureDocumentRequirement
    intent: Update an e-signature document requirement
    question: How do I change an existing e-signature requirement on a journey?
  - id: postApiV2Esignaturedocumentrequirement
    intent: Create an external signature document requirement
    question: How do I require a digital signature for a document a customer must sign?
  - id: putApiV2EsignaturedocumentrequirementById
    intent: Update an external signature document requirement
    question: Can I change what signature a customer is asked to provide on a document?
  - id: GetAllESignatureRequirementModelsByJourneyId
    intent: List e-signature requirements for a journey
    question: Which e-signature requirements are set up for a journey?
  - id: GetESignatureDocumentRequirementModelById
    intent: Get an e-signature requirement by ID
    question: How do I fetch one e-signature requirement by its ID?
  - id: GetAllESignatureRequirementModelsByEntityIdAndJourneyId
    intent: List e-signature requirements for an entity and journey
    question: What e-signature requirements apply to an entity within a journey?
  - id: GetESignatureDocumentRequirementModelByJourneyIdAndDocumentDataKey
    intent: Find an e-signature requirement by data key
    question: How do I find a journey e-signature requirement by its data key?
  phrasing_ops: 16
  slug: fenergo-esignaturedocumentrequirement-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The ESignatureTypeConfiguration API from Fenergo — 4 operation(s) for esignaturetypeconfiguration.
  name: Fenergo E Signature Type Configuration API
  phrasing_intents:
  - id: SaveSignatureTypeConfiguration
    intent: Save an e-signature type configuration (v1)
    question: How do I save an e-signature type configuration using the v1 endpoint?
  - id: GetAllSignatureTypeConfigurations
    intent: List e-signature type configurations
    question: Which e-signature type configurations are available for my tenant?
  - id: putApiV2Esignaturetypeconfiguration
    intent: Save an e-signature type configuration (v2)
    question: Can I save an e-signature type configuration with the v2 API?
  - id: GetSignatureTypeConfiguration
    intent: Get one e-signature type configuration
    question: What are the settings of a specific e-signature type configuration?
  - id: CalculateEntitySignatureType
    intent: Determine an entity's e-signature type
    question: What e-signature type does a draft entity need?
  phrasing_ops: 5
  slug: fenergo-esignaturetypeconfiguration-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The EvaluateReviewDatesTaskState API from Fenergo — 2 operation(s) for evaluatereviewdatestaskstate.
  name: Fenergo Evaluate Review Dates Task State API
  phrasing_intents:
  - id: CreateTaskState
    intent: Create state for a review date evaluation task
    question: How do I start tracking review dates for a task?
  - id: UpdateTaskState
    intent: Update state of a review date evaluation task
    question: How do I update the state of a review date evaluation task?
  - id: GetTaskState
    intent: Get state of a review date evaluation task
    question: What state is a review date evaluation task in?
  phrasing_ops: 3
  slug: fenergo-evaluatereviewdatestaskstate-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The Event API from Fenergo — 1 operation(s) for event.
  name: Fenergo Event API
  phrasing_intents:
  - id: handle_transaction_event_event_transaction_v3_post
    intent: Record a transaction modification event
    question: How do I record a change to a payment transaction and run rules on it?
  phrasing_ops: 1
  slug: fenergo-event-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The Events API from Fenergo — 6 operation(s) for events.
  name: Fenergo Events API
  phrasing_intents:
  - id: GetEvent
    intent: Get an event with its entities
    question: What does an event ingress event contain, including the entities it relates to?
  - id: GetEventsByFilter
    intent: List events by date range (obsolete)
    question: Is the old events-by-filter endpoint still available?
  - id: GetEventsByFilterPaginated
    intent: List events between two dates
    question: Which endpoint do I use to list events that happened between two dates?
  - id: GetEventMessageUrl
    intent: Get an event's message file
    question: Where can I download the actual message behind an event?
  - id: SendEvent
    intent: Send an event to the event bridge
    question: How do I send an event so it triggers a business process journey?
  - id: GetEventTypes
    intent: List event types and subtypes
    question: What event types and subtypes does the event ingress accept?
  phrasing_ops: 6
  slug: fenergo-events-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The Execution API from Fenergo — 16 operation(s) for execution.
  name: Fenergo Execution API
  phrasing_intents:
  - id: GetExecution
    intent: Get one flow execution
    question: How do I look up a single flow execution by its ID?
  - id: StartExecution
    intent: Start a flow execution
    question: How do I kick off a flow execution for a given flow?
  - id: StartTestExecution
    intent: Start a test execution of a flow
    question: How do I run a test execution of a flow without affecting production?
  - id: DebugExecution
    intent: Test a flow execution in debug mode
    question: How can I run a flow in debug mode to check it before production?
  - id: DebugTransformerTask
    intent: Test a transformer task
    question: How do I test a custom transformer task with sample input?
  - id: CallbackExecution
    intent: Callback a flow execution
    question: How do I resume a flow execution from a callback?
  - id: RetryExecution
    intent: Retry a failed flow execution
    question: How do I retry a flow execution that failed?
  - id: CancelExecution
    intent: Cancel an in-progress or paused execution
    question: How do I cancel a flow execution that is still in progress?
  phrasing_ops: 16
  slug: fenergo-execution-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The ExportRequirementSetVersionById API from Fenergo — 1 operation(s) for exportrequirementsetversionbyid.
  name: Fenergo Export Requirement Set Version By ID API
  phrasing_intents:
  - id: ExportRequirementSetVersionById
    intent: Export a requirement set version as PDF
    question: How do I download a specific version of a policy requirement set as a PDF?
  phrasing_ops: 1
  slug: fenergo-exportrequirementsetversionbyid-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The ExternalAdapter API from Fenergo — 8 operation(s) for externaladapter.
  name: Fenergo External Adapter API
  phrasing_intents:
  - id: GetMultiFieldSuggestions
    intent: Get multi-field suggestions from an external provider
    question: How do I get suggestions from an external provider based on several field values?
  - id: GetMultiFieldSuggestionDetails
    intent: Get details for multi-field suggestions
    question: How do I get the full details behind a multi-field suggestion?
  - id: GetSuggestions
    intent: Get suggestions from an external provider
    question: How do I get suggestions from an external provider for a field value?
  - id: GetValidation
    intent: Validate a field value against an external provider
    question: How do I check whether a field value is valid against an external provider?
  - id: GetDataGroupValidation
    intent: Validate a group of fields against an external provider
    question: How do I validate a whole data group against an external provider?
  - id: GetCustomTask
    intent: Send a custom task for external validation
    question: How do I send a custom task to an external provider for validation?
  - id: GetCalculatedPropertyValue
    intent: Calculate a property value from borrower data
    question: How do I calculate a property value using borrower data?
  - id: GetExtendedSearchResults
    intent: Perform an extended search against an external provider
    question: How do I perform an extended search against an external provider?
  phrasing_ops: 8
  slug: fenergo-externaladapter-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The ExternalCalculations API from Fenergo — 1 operation(s) for externalcalculations.
  name: Fenergo External Calculations API
  phrasing_intents:
  - id: GetCalculatedPropertyValue
    intent: Calculate a property value
    question: How do I get the calculated value of a property?
  phrasing_ops: 1
  slug: fenergo-externalcalculations-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The Extraction API from Fenergo — 10 operation(s) for extraction.
  name: Fenergo Extraction API
  phrasing_intents:
  - id: postApiV1Extraction
    intent: Create a policy agent extraction
    question: How do I kick off a new policy agent extraction for a document?
  - id: getApiV1Extraction
    intent: List policy agent extractions
    question: Which policy agent extractions have been run for my tenant?
  - id: deleteApiV1ExtractionById
    intent: Delete a policy agent extraction
    question: How do I delete a policy agent extraction?
  - id: getApiV1ExtractionById
    intent: Get a policy agent extraction
    question: What are the details of one policy agent extraction?
  - id: getApiV1ExtractionHistory
    intent: List policy agent extraction history
    question: What policy agent extractions has my tenant run over time?
  - id: getApiV1ExtractionVersion
    intent: Get the policy agent extraction schema version
    question: Which version of the policy agent extraction record schema is current?
  - id: putApiV1ExtractionByIdStatus
    intent: Update a policy agent extraction's status
    question: How do I mark a policy agent extraction as complete or failed?
  - id: getApiExtractionEntitydataByEntityIdByJourneyInstanceIdByDocumentModelId
    intent: Get one entity's extraction for a document model
    question: What did the policy agent extract for one entity on a specific document model?
  phrasing_ops: 13
  slug: fenergo-extraction-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The Favourites API from Fenergo — 3 operation(s) for favourites.
  name: Fenergo Favourites API
  phrasing_intents:
  - id: AddFavourite
    intent: Add a query to my favourites
    question: How do I save a report query as a favourite?
  - id: RemoveFavourite
    intent: Remove a favourite query
    question: How do I unfavourite a saved query?
  - id: GetFavourites
    intent: List my favourite queries
    question: Which saved queries have I added to my favourites?
  - id: GetRecentFavouriteActivity
    intent: See recent activity on favourite queries
    question: What have I run recently on my favourite queries?
  phrasing_ops: 4
  slug: fenergo-favourites-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The Feedback API from Fenergo — 2 operation(s) for feedback.
  name: Fenergo Feedback API
  phrasing_intents:
  - id: PromoteFeedbackClusterToGoldenDataset
    intent: Promote a feedback cluster to the golden dataset
    question: How do I promote a feedback cluster to the golden dataset?
  - id: RecordFeedback
    intent: Record human thumbs-up or thumbs-down feedback
    question: How do I record a thumbs-up or thumbs-down on an agent's output?
  phrasing_ops: 2
  slug: fenergo-feedback-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The Fenergo.Nebula.Outreach.Command.Api API from Fenergo — 10 operation(s) for fenergo.nebula.outreach.command.api.
  name: Fenergo Fenergo.Nebula.Outreach.Command.Api API
  phrasing_intents:
  - id: postApiEmailDomain
    intent: Create an email domain
    question: How do I add a new email domain for verification?
  - id: putApiEmailDomainByIdVerify
    intent: Verify an email domain
    question: How do I verify an email domain I added?
  - id: putApiEmailDomainByIdEnable
    intent: Enable an email domain
    question: How do I turn on an email domain?
  - id: putApiEmailDomainByIdDisable
    intent: Disable an email domain
    question: How do I turn off an email domain?
  - id: deleteApiEmailDomainById
    intent: Delete an email domain
    question: How do I remove an email domain?
  - id: postApiEmailMessages
    intent: Send an email message
    question: How do I send an email message through the API?
  - id: postApiPortalAccess
    intent: Send a portal access link
    question: How do I send a portal access link to a user?
  - id: postApiOutreachDraft
    intent: Create an outreach draft
    question: How do I start a new outreach campaign draft?
  phrasing_ops: 11
  slug: fenergo-fenergo-nebula-outreach-command-api-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The Fenergo.Nebula.Outreach.Query.Api API from Fenergo — 8 operation(s) for fenergo.nebula.outreach.query.api.
  name: Fenergo Fenergo.Nebula.Outreach.Query.Api API
  phrasing_intents:
  - id: getApiEmailDomain
    intent: Get the tenant's email domain settings
    question: What email domain is configured for my tenant?
  - id: getApiEmailDomainById
    intent: Get an email domain by ID
    question: How do I look up one email domain by its ID?
  - id: getApiEmailDomainAll
    intent: List all email domains
    question: Which email domains are configured across the tenant?
  - id: getApiEmailTemplates
    intent: Get the tenant's email templates
    question: What email templates are available for my tenant?
  - id: getApiOutreachDraftDraftIdById
    intent: Get an outreach draft by its draft ID
    question: How do I retrieve an outreach draft using its draft ID?
  - id: getApiOutreachDraftDraftIdByIdReport
    intent: Get an outreach draft's report by draft ID
    question: Can I get a report for an outreach draft by its draft ID?
  - id: getApiOutreachDraftJourneyIdById
    intent: Get an outreach draft by journey ID
    question: Can I retrieve an outreach draft journey by its ID?
  - id: getApiOutreachDraftMainEntityIdById
    intent: Get an outreach draft by its main entity ID
    question: How do I find an outreach draft using its main entity ID?
  phrasing_ops: 8
  slug: fenergo-fenergo-nebula-outreach-query-api-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The Field API from Fenergo — 10 operation(s) for field.
  name: Fenergo Field API
  phrasing_intents:
  - id: CreatePolicyField
    intent: Add a field to a policy
    question: How do I add a new field to a policy?
  - id: UpdatePolicyField
    intent: Update an existing policy field
    question: How do I change an existing field on a policy?
  - id: DeletePolicyField
    intent: Delete a policy field
    question: How do I remove a field from a policy?
  - id: RevertPolicyField
    intent: Revert changes to a policy field
    question: How do I undo changes made to a policy field?
  - id: GetField
    intent: Get a policy field in the current version
    question: What is configured on a field in the current version of a policy?
  - id: GetHistoricField
    intent: Get a policy field from a past version
    question: What did a policy field look like in an earlier version?
  - id: ListFields
    intent: List fields in the current version of a policy
    question: Which fields are configured on the current version of a policy?
  - id: ListHistoricFields
    intent: List fields from a past policy version
    question: What fields existed in a previous version of a policy?
  phrasing_ops: 11
  slug: fenergo-field-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The FinancialAnalysis API from Fenergo — 19 operation(s) for financialanalysis.
  name: Fenergo Financial Analysis API
  phrasing_intents:
  - id: CreateFinancialAnalysisSet
    intent: Create a financial analysis set for an entity
    question: How do I start a financial analysis for a customer?
  - id: InitializeJointFinancialAnalysis
    intent: Start a joint financial analysis for two entities
    question: Can I run a financial analysis on two entities together?
  - id: CreateFinancialAnalysisVersion
    intent: Create a new version of a financial analysis set
    question: How do I create a new version of a financial analysis set?
  - id: UpdateFinancialAnalysisVersion
    intent: Update a draft financial analysis version
    question: Can I edit a financial analysis version that is still a draft?
  - id: UpdateScenarios
    intent: Update the scenario of a financial analysis version
    question: How do I change the scenario on a financial analysis version?
  - id: UpdateSummary
    intent: Update the summary of a financial analysis version
    question: How do I update the summary of a financial analysis version?
  - id: UpdateFinancialAnalysisStatus
    intent: Update a financial analysis set's status
    question: How do I reject a financial analysis set?
  - id: putApiFinancialanalysisBySetIdByIdStatus
    intent: Update a financial analysis version status (obsolete)
    question: Is there still an endpoint to update a financial analysis version status?
  phrasing_ops: 19
  slug: fenergo-financialanalysis-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The FlowTemplate API from Fenergo — 5 operation(s) for flowtemplate.
  name: Fenergo Flow Template API
  phrasing_intents:
  - id: GetAvailableTemplates
    intent: List active flow templates
    question: Which integration flow templates are available to me?
  - id: GetTemplateByKey
    intent: Get a flow template by key
    question: What does a specific flow template contain?
  - id: ImportFlowTemplate
    intent: Import a flow template as a draft
    question: How do I import a flow template into a new draft configuration?
  - id: UnlockManagedFlowForEdit
    intent: Unlock a managed flow for editing
    question: How do I unlock a managed flow so I can edit it?
  - id: UpdateManagedFlowToTemplateVersion
    intent: Update a managed flow to the latest template version
    question: How do I bring a managed flow up to date with its template?
  phrasing_ops: 5
  slug: fenergo-flowtemplate-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The GetFieldsGroupedLookupOptions API from Fenergo — 2 operation(s) for getfieldsgroupedlookupoptions.
  name: Fenergo Get Fields Grouped Lookup Options API
  phrasing_intents:
  - id: GetFieldsGroupedLookupOptions
    intent: Get grouped lookup options for requirement fields
    question: What lookup options are available for fields in a requirement set?
  - id: postApiProductRequirementSetFieldsGroupedLookupOptions
    intent: Look up grouped dropdown options for product fields
    question: Which dropdown choices does a product configuration field offer, organized into groups?
  phrasing_ops: 2
  slug: fenergo-getfieldsgroupedlookupoptions-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The GetMergedProductRequirementSetsDataFields API from Fenergo — 1 operation(s) for getmergedproductrequirementsetsdatafields.
  name: Fenergo Get Merged Product Requirement Sets Data Fields API
  phrasing_intents:
  - id: GetMergedProductRequirementSetsDataFields
    intent: Summarize data fields across jurisdictions
    question: How do I get the merged data field summary across all jurisdictions?
  phrasing_ops: 1
  slug: fenergo-getmergedproductrequirementsetsdatafields-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The GetMergedRequirementSetsDataFields API from Fenergo — 1 operation(s) for getmergedrequirementsetsdatafields.
  name: Fenergo Get Merged Requirement Sets Data Fields API
  phrasing_intents:
  - id: GetMergedRequirementSetsDataFields
    intent: Summarize data fields across jurisdictions
    question: How do I get the merged data field summary across all jurisdictions for a property name?
  phrasing_ops: 1
  slug: fenergo-getmergedrequirementsetsdatafields-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The GetRequirementsByVersionIdPaged API from Fenergo — 1 operation(s) for getrequirementsbyversionidpaged.
  name: Fenergo Get Requirements By Version ID Paged API
  phrasing_intents:
  - id: GetRequirementsByVersionIdPaged
    intent: List requirements for a requirement set version
    question: What requirements are in a requirement set version?
  phrasing_ops: 1
  slug: fenergo-getrequirementsbyversionidpaged-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The GetRequirementSetVersionLightById API from Fenergo — 1 operation(s) for getrequirementsetversionlightbyid.
  name: Fenergo Get Requirement Set Version Light By ID API
  phrasing_intents:
  - id: GetRequirementSetVersionLightById
    intent: Get a light requirement set version
    question: Can I fetch a requirement set's structure without its full requirements?
  phrasing_ops: 1
  slug: fenergo-getrequirementsetversionlightbyid-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The GetRequirenmentSetsByIdsLight API from Fenergo — 1 operation(s) for getrequirenmentsetsbyidslight.
  name: Fenergo Get Requirenment Sets By IDS Light API
  phrasing_intents:
  - id: GetRequirenmentSetsByIdsLight
    intent: Get light requirement sets for entity requirements
    question: How do I get a light version of requirement sets for an entity's requirements?
  phrasing_ops: 1
  slug: fenergo-getrequirenmentsetsbyidslight-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The Groups API from Fenergo — 3 operation(s) for groups.
  name: Fenergo Groups API
  phrasing_intents:
  - id: GetAllGroups
    intent: List SCIM identity groups
    question: Which SCIM groups exist in the identity system?
  - id: CreateGroup
    intent: Create a SCIM group
    question: How do I create a new SCIM group?
  - id: SearchGroups
    intent: Search SCIM groups with a POST body filter
    question: Can I search SCIM groups using a POST body filter?
  - id: GetGroupById
    intent: Get a SCIM group by ID
    question: How do I read one SCIM group by its ID?
  - id: DeleteGroup
    intent: Delete a SCIM group
    question: How do I delete a SCIM group?
  - id: UpdateGroup
    intent: Replace a SCIM group's details
    question: How do I replace all the details of a SCIM group?
  - id: PatchGroup
    intent: Patch some fields of a SCIM group
    question: Can I add or remove members of a SCIM group without replacing it?
  phrasing_ops: 7
  slug: fenergo-groups-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The IdvBusinessProcess API from Fenergo — 4 operation(s) for idvbusinessprocess.
  name: Fenergo Idv Business Process API
  phrasing_intents:
  - id: InitiateIdvRequirementsValidation
    intent: Start an IDV requirements validation
    question: How do I kick off an IDV requirements validation for a customer?
  - id: postApiV2IdvBusinessProcess
    intent: Start an IDV validation via v2
    question: Is there a v2 endpoint for starting an IDV validation?
  - id: GetIdvRequirementsValidationBusinessProcess
    intent: Get an IDV validation by id
    question: How do I check the status of an IDV validation I started?
  - id: getApiV2IdvBusinessProcessByBusinessProcessId
    intent: Get an IDV validation by id via v2
    question: Is there a v2 endpoint for fetching an IDV business process?
  phrasing_ops: 4
  slug: fenergo-idvbusinessprocess-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The IdvConfiguration API from Fenergo — 24 operation(s) for idvconfiguration.
  name: Fenergo Idv Configuration API
  phrasing_intents:
  - id: CreateIdvConfiguration
    intent: Create an IDV configuration with a draft
    question: How do I set up a new identity verification configuration with a first draft?
  - id: CreateDraftIdvConfiguration
    intent: Start a draft IDV configuration
    question: Can I create a draft IDV configuration before publishing it?
  - id: UpdateDraftIdvConfiguration
    intent: Update a draft IDV configuration
    question: How do I edit an IDV configuration draft?
  - id: DeleteDraftIdvConfiguration
    intent: Delete a draft IDV configuration
    question: How do I remove a draft IDV configuration?
  - id: PublishDraftIdvConfiguration
    intent: Publish an IDV configuration
    question: How do I publish an IDV configuration so it can be used?
  - id: ArchivePublishedIdvConfiguration
    intent: Archive a published IDV configuration
    question: How do I archive an IDV configuration I no longer use?
  - id: postApiV2IdvConfigurationCreateConfiguration
    intent: Create an IDV configuration with a draft (v2)
    question: Can I create an IDV configuration with a draft using the v2 API?
  - id: postApiV2IdvConfigurationCreateDraft
    intent: Start a draft IDV configuration (v2)
    question: How do I create a draft for an IDV configuration in v2?
  phrasing_ops: 24
  slug: fenergo-idvconfiguration-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The IdvRequirementStatus API from Fenergo — 12 operation(s) for idvrequirementstatus.
  name: Fenergo Idv Requirement Status API
  phrasing_intents:
  - id: CreateIdvRequirementStatusModel
    intent: Create an IDV requirement status model
    question: How do I create a new IDV requirement status model for a tenant?
  - id: CreateSingleIdvRequirementStatusModel
    intent: Create one IDV requirement status
    question: Can I create a single IDV requirement status and have its parent created if missing?
  - id: UpdateIdvRequirementStatusModel
    intent: Update an IDV requirement status model
    question: How do I update an existing IDV requirement status model?
  - id: GetIdvRequirementStatusModelById
    intent: Get an IDV requirement status model by ID
    question: How do I fetch an IDV requirement status model by its ID?
  - id: UpdateSingleIdvRequirementStatus
    intent: Update one IDV requirement status
    question: Can I update a single IDV requirement status without touching its parent?
  - id: MeasureCompleteness
    intent: Measure IDV requirement completeness
    question: How complete are the ownership and control IDV requirements for a tenant?
  - id: postApiV2IdvRequirementStatus
    intent: Create an IDV requirement status model (v2)
    question: How do I create an IDV requirement status model using the v2 API?
  - id: postApiV2IdvRequirementStatusCreateSingleStatus
    intent: Create one IDV requirement status (v2)
    question: Can I create a single IDV requirement status with the v2 API?
  phrasing_ops: 14
  slug: fenergo-idvrequirementstatus-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The Import API from Fenergo — 7 operation(s) for import.
  name: Fenergo Import API
  phrasing_intents:
  - id: CreateBundleImportSession
    intent: Start a bundle import session
    question: How do I kick off a bundle import for a tenant?
  - id: postApiImportSaveDeduplicationResults
    intent: Save deduplicated associated parties
    question: How do I save the deduplicated results of associated parties?
  - id: GetImportedDataById
    intent: Get imported company data by import request
    question: What company data was imported in a given import request?
  - id: GetImportedDataByJourneyIdAndExternalId
    intent: Get imported company data by journey and external ID
    question: How do I find imported company data using the journey ID and external system ID?
  - id: GetImportIdentifierOfLastSavedImportByJourneyId
    intent: Get the external ID of the last saved import
    question: What external ID came back from the most recent saved import in a journey?
  - id: CreateFinancialImport
    intent: Create a financial import for a provider
    question: How do I import financial data from an external provider?
  - id: GetFinanciaImportsByEntityAndJourneyId
    intent: List financial imports for an entity and journey
    question: Which financial imports are linked to an entity and journey?
  phrasing_ops: 7
  slug: fenergo-import-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The ImportHistory API from Fenergo — 1 operation(s) for importhistory.
  name: Fenergo Import History API
  phrasing_intents:
  - id: GetLatestImportedConfigsBySourceIds
    intent: Get the latest import history for source configs
    question: What was the most recent import status for several source tenant configurations?
  phrasing_ops: 1
  slug: fenergo-importhistory-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The ImportProvider API from Fenergo — 14 operation(s) for importprovider.
  name: Fenergo Import Provider API
  phrasing_intents:
  - id: UpdateImportProvider
    intent: Update an import provider's configuration
    question: How do I change the configuration of an existing import provider?
  - id: DeleteImportProvider
    intent: Delete an import provider
    question: How do I remove an import provider I no longer use?
  - id: GetImportProviderById
    intent: Get an import provider's configuration
    question: What configuration details are saved for an import provider?
  - id: CreateImportProvider
    intent: Create an import provider
    question: How do I set up a new import provider for data sources?
  - id: GetAllImportProviders
    intent: List all import providers
    question: Which import providers are configured for my tenant?
  - id: CreateDefaultImportProvider
    intent: Create a default provider for a system
    question: Can I create a default provider for a specific provider ID?
  - id: UpdateImportProviderEnabled
    intent: Enable or disable an import provider
    question: How do I turn an import provider on or off?
  - id: CreateImportMapping
    intent: Create an import mapping
    question: How do I define how data from a source maps to my fields?
  phrasing_ops: 19
  slug: fenergo-importprovider-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The ImportRecord API from Fenergo — 2 operation(s) for importrecord.
  name: Fenergo Import Record API
  phrasing_intents:
  - id: CreateImportRecord
    intent: Create an import history record
    question: How do I add a new import history record?
  - id: GetAllImportRecords
    intent: List import history records
    question: Which import history records have been processed for my tenant?
  - id: GetImportRecordById
    intent: Get an import history record
    question: What are the details of one import history record?
  phrasing_ops: 3
  slug: fenergo-importrecord-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The ImportSession API from Fenergo — 4 operation(s) for importsession.
  name: Fenergo Import Session API
  phrasing_intents:
  - id: CreateImportSession
    intent: Create an import session
    question: How do I start a new import session?
  - id: GetAllImportSessionSummaries
    intent: List import sessions
    question: Which import sessions have run in my tenant?
  - id: AddSessionLogs
    intent: Add logs to an import session
    question: How do I append new log lines to an import session?
  - id: GetLogs
    intent: Get an import session's logs
    question: What happened during a specific import session?
  - id: CloseImportPhase
    intent: Close the current import phase
    question: How do I close the current phase of an import session?
  - id: GetImportSession
    intent: Get an import session
    question: What are the details of one import session?
  phrasing_ops: 6
  slug: fenergo-importsession-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The Insights API from Fenergo — 2 operation(s) for insights.
  name: Fenergo Insights API
  phrasing_intents:
  - id: insights_download_api_post
    intent: Request an insights data export
    question: How do I export insights data for a date range?
  - id: insights_download_api_get
    intent: Check an insights export job
    question: Has my insights data export finished?
  phrasing_ops: 2
  slug: fenergo-insights-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The JourneyCompletedElapsedTimeDaily API from Fenergo — 2 operation(s) for journeycompletedelapsedtimedaily.
  name: Fenergo Journey Completed Elapsed Time Daily API
  phrasing_intents:
  - id: GetAllJourneyCompletedTimeDailyRecords
    intent: List journey completion times per day
    question: How long does it take customers to complete onboarding journeys each day?
  - id: GetJourneyCompletedDailyRecordsByDateRange
    intent: Get journey completion times for a date range
    question: What is the average journey completion time for a given date range?
  phrasing_ops: 2
  slug: fenergo-journeycompletedelapsedtimedaily-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The JourneyConfiguration API from Fenergo — 1 operation(s) for journeyconfiguration.
  name: Fenergo Journey Configuration API
  phrasing_intents:
  - id: putApiConfiguration
    intent: Update the journey configuration
    question: How do I change the journey configuration for my tenant?
  - id: getApiConfiguration
    intent: Get the journey configuration
    question: What journey configuration is currently set up for my tenant?
  phrasing_ops: 2
  slug: fenergo-journeyconfiguration-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The JourneyDashboard API from Fenergo — 7 operation(s) for journeydashboard.
  name: Fenergo Journey Dashboard API
  phrasing_intents:
  - id: GetTeamJourneyDashboard
    intent: List in-progress journeys for a team
    question: Which open journeys are assigned to my team?
  - id: GetTeamJourneyDashboardLite
    intent: List in-progress journeys for a team without tasks
    question: Can I get a team's open journeys without the tasks?
  - id: GetTeamJourneyDashboardPreview
    intent: Preview a team's journey dashboard without tasks
    question: Can I preview a team's journey dashboard without tasks?
  - id: GetTeamJourneys
    intent: List a team's journey IDs without tasks
    question: Can I get just the journey IDs for a team without tasks?
  - id: GetEntityJourneys
    intent: List all journeys for an entity
    question: What journeys has a specific entity gone through?
  - id: GetJourneyTasks
    intent: List tasks for a journey
    question: What tasks are left on a journey?
  - id: getJourneyMilestonesTasks
    intent: List journey milestones with tasks
    question: Which milestones and tasks does a journey have?
  phrasing_ops: 7
  slug: fenergo-journeydashboard-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The JourneyDashboardConfigurationVersion API from Fenergo — 11 operation(s) for journeydashboardconfigurationversion.
  name: Fenergo Journey Dashboard Configuration Version API
  phrasing_intents:
  - id: CreateJourneyDashboardConfigurationVersion
    intent: Create a journey dashboard configuration version
    question: How do I create a new journey dashboard configuration version?
  - id: GetJourneyConfigurationVersionsList
    intent: List journey dashboard configuration versions
    question: Which journey dashboard configuration versions exist for my tenant?
  - id: CreateJourneyDashboardConfigurationVersionDraft
    intent: Draft a journey config version from an existing one
    question: Can I draft a new journey dashboard config version based on an existing version?
  - id: UpdateJourneyDashboardConfigurationVersion
    intent: Update a journey dashboard config version
    question: How do I edit an existing journey dashboard configuration version?
  - id: DeleteJourneyDashboardConfigurationVersion
    intent: Delete a journey dashboard config version draft
    question: How do I delete a journey dashboard configuration version draft?
  - id: GetJourneyConfigurationVersionById
    intent: Get a journey dashboard config version
    question: What does a specific journey dashboard configuration version contain?
  - id: SubmitJourneyDashboardConfigurationVersion
    intent: Submit a journey config version for review
    question: How do I submit a journey dashboard configuration version so it can be reviewed?
  - id: AddJourneyDashboardConfigurationVersionView
    intent: Add a view to a journey config version
    question: How do I add a new view to a journey dashboard configuration version?
  phrasing_ops: 18
  slug: fenergo-journeydashboardconfigurationversion-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The JourneyInstance API from Fenergo — 25 operation(s) for journeyinstance.
  name: Fenergo Journey Instance API
  phrasing_intents:
  - id: CreateJourney
    intent: Create a journey instance
    question: How do I start a new journey instance for a customer?
  - id: AbortJourneyInstance
    intent: Cancel a journey instance
    question: How do I cancel a journey instance that is still in progress?
  - id: BatchAbortJourneyInstances
    intent: Cancel many journey instances at once
    question: Can I cancel all in-progress journey instances in one call?
  - id: CompleteTask
    intent: Complete a journey task
    question: How do I mark a task in a journey as complete?
  - id: SaveReviewOutcome
    intent: Save a review outcome on a journey task
    question: How do I record the outcome of a review on a journey task?
  - id: ReassignTask
    intent: Reassign a journey task to a team
    question: How do I hand a journey task over to a different team?
  - id: ReassignTaskBulk
    intent: Reassign many journey tasks at once
    question: Can I reassign a batch of journey tasks to new teams in one call?
  - id: ResetTask
    intent: Reset a journey task
    question: How do I reset a journey task so it starts over?
  phrasing_ops: 27
  slug: fenergo-journeyinstance-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The JourneyLaunchControls API from Fenergo — 3 operation(s) for journeylaunchcontrols.
  name: Fenergo Journey Launch Controls API
  phrasing_intents:
  - id: CreateJourneyLaunchControls
    intent: Create journey launch controls
    question: How do I define new journey launch controls?
  - id: UpdateJourneyLaunchControls
    intent: Update journey launch controls
    question: How do I change the journey launch controls definition?
  - id: GetJourneyLaunchControls
    intent: List journey launch controls
    question: What journey launch controls are defined for my tenant?
  - id: DeleteJourneyLaunchControls
    intent: Delete journey launch controls
    question: How do I remove an old journey launch controls definition?
  - id: GetJourneyLaunchControlsById
    intent: Get journey launch controls by id
    question: What does a specific journey launch controls definition contain?
  phrasing_ops: 5
  slug: fenergo-journeylaunchcontrols-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The JourneyReport API from Fenergo — 6 operation(s) for journeyreport.
  name: Fenergo Journey Report API
  phrasing_intents:
  - id: GetJourneyStartedReport
    intent: List journeys started in a date range
    question: Which journeys started within a given date range?
  - id: GetJourneyStartedFileReport
    intent: Get a file of journeys started
    question: Can I download a file of journeys that started?
  - id: GetJourneyCompletedReport
    intent: List journeys completed in a date range
    question: Which journeys were completed within a date range?
  - id: GetJourneyCompletedFileReport
    intent: Get a file of journeys completed
    question: Can I download a file of journeys that were completed?
  - id: GetJourneyUpdatedReport
    intent: List journeys updated in a date range
    question: Which journeys were updated within a date range?
  - id: GetJourneyUpdatedFileReport
    intent: Get a file of journeys updated
    question: Can I download a file of journeys that were updated?
  phrasing_ops: 6
  slug: fenergo-journeyreport-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The JourneySchedule API from Fenergo — 7 operation(s) for journeyschedule.
  name: Fenergo Journey Schedule API
  phrasing_intents:
  - id: CreateJourneySchedule
    intent: Create a journey schedule
    question: How do I create a new journey schedule with a draft version?
  - id: GetAllJourneySchedules
    intent: List journey schedules
    question: Which journey schedules are configured for my tenant?
  - id: CreateJourneyScheduleVersion
    intent: Create a new version of a journey schedule
    question: How do I add a new version to an existing journey schedule?
  - id: DeleteJourneySchedule
    intent: Delete a journey schedule and all its versions
    question: Can I delete a journey schedule along with every version it has?
  - id: GetJourneyScheduleById
    intent: Get a journey schedule's active version
    question: What is the currently active journey schedule for a given id?
  - id: UpdateJourneyScheduleVersion
    intent: Update a draft or rejected journey schedule version
    question: Can I edit a journey schedule version that is still a draft?
  - id: DeleteJourneyScheduleVersion
    intent: Delete a journey schedule version
    question: How do I delete one version of a journey schedule?
  - id: GetJourneyScheduleVersionById
    intent: Get a journey schedule version
    question: Can I fetch an older version of a journey schedule by version number?
  phrasing_ops: 12
  slug: fenergo-journeyschedule-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The JourneyScheduleDate API from Fenergo — 3 operation(s) for journeyscheduledate.
  name: Fenergo Journey Schedule Date API
  phrasing_intents:
  - id: CreateJourneyScheduleDate
    intent: Schedule a journey for a date
    question: How do I schedule a journey to launch on a specific date?
  - id: UpdateJourneyScheduleDate
    intent: Update a journey's scheduled date
    question: How do I reschedule a journey that's already scheduled?
  - id: DeleteJourneyScheduleDate
    intent: Delete a journey schedule date record
    question: How do I remove a journey schedule date?
  - id: GetJourneyScheduleDateById
    intent: Get a journey schedule date record
    question: What date is a particular journey scheduled for?
  - id: GetScheduleDatesByScheduleDate
    intent: Find journeys scheduled for a date
    question: Which journeys are scheduled to launch on a given date?
  phrasing_ops: 5
  slug: fenergo-journeyscheduledate-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The JourneySchema API from Fenergo — 10 operation(s) for journeyschema.
  name: Fenergo Journey Schema API
  phrasing_intents:
  - id: CreateJourneySchema
    intent: Create a journey schema
    question: How do I create a new journey schema with a draft version?
  - id: CreateJourneySchemaVersion
    intent: Create a new version of a journey schema
    question: How do I add a new version to an existing journey schema?
  - id: DeleteJourneySchema
    intent: Delete a journey schema and all its versions
    question: How do I delete a journey schema and every version it has?
  - id: GetJourneySchemaById
    intent: Get the active journey schema version
    question: What is the currently published version of a journey schema?
  - id: CreateJourneySchemaDraftFromVersionNumber
    intent: Create a draft from an existing journey schema version
    question: Can I start a new draft based on an existing journey schema version?
  - id: UpdateJourneySchemaVersion
    intent: Update a draft or rejected journey schema version
    question: Can I edit a journey schema version that is still a draft?
  - id: DeleteJourneySchemaVersion
    intent: Delete one journey schema version
    question: How do I delete a single version of a journey schema?
  - id: GetJourneySchemaVersionById
    intent: Get a journey schema version
    question: Can I fetch one version of a journey schema by its number?
  phrasing_ops: 14
  slug: fenergo-journeyschema-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The JourneySlaConfiguration API from Fenergo — 1 operation(s) for journeyslaconfiguration.
  name: Fenergo Journey Sla Configuration API
  phrasing_intents:
  - id: putApiSlaConfiguration
    intent: Update journey SLA configuration
    question: How do I change the SLA settings for my tenant's journeys?
  - id: getApiSlaConfiguration
    intent: Get the journey SLA configuration
    question: What SLA configuration is set for my tenant's journeys?
  phrasing_ops: 2
  slug: fenergo-journeyslaconfiguration-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The JourneyStats API from Fenergo — 1 operation(s) for journeystats.
  name: Fenergo Journey Stats API
  phrasing_intents:
  - id: GetJourneyStatsDashboard
    intent: Get journey completion stats
    question: How many journeys have been completed in my tenant?
  phrasing_ops: 1
  slug: fenergo-journeystats-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The JourneySummary API from Fenergo — 2 operation(s) for journeysummary.
  name: Fenergo Journey Summary API
  phrasing_intents:
  - id: postApiJourneysummary
    intent: Create journey summaries for journeys
    question: How do I generate journey summaries for specific journeys?
  - id: postApiJourneysummaryTriggerscheduledsummaries
    intent: Create journey summaries for scheduled journeys
    question: How do I generate journey summaries for journeys that are currently scheduled?
  phrasing_ops: 2
  slug: fenergo-journeysummary-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The Jurisdiction API from Fenergo — 8 operation(s) for jurisdiction.
  name: Fenergo Jurisdiction API
  phrasing_intents:
  - id: CreatePolicyJurisdiction
    intent: Add a jurisdiction to a policy
    question: How do I add a new jurisdiction to a policy?
  - id: UpdatePolicyJurisdiction
    intent: Update a policy jurisdiction
    question: How do I change an existing jurisdiction on a policy?
  - id: DeletePolicyJurisdiction
    intent: Delete a policy jurisdiction
    question: How do I remove a jurisdiction from a policy?
  - id: RevertPolicyJurisdiction
    intent: Revert changes to a policy jurisdiction
    question: How do I undo changes made to a jurisdiction on a policy?
  - id: ListJurisdictions
    intent: List a policy's current jurisdictions
    question: Which jurisdictions are currently on a policy?
  - id: ListHistoricJurisdictions
    intent: List a policy version's jurisdictions
    question: What jurisdictions did a policy have in a past version?
  - id: GetJurisdiction
    intent: Get a policy jurisdiction
    question: How do I read one jurisdiction on a policy?
  - id: GetHistoricJurisdiction
    intent: Get a jurisdiction from a policy version
    question: How do I read a jurisdiction as it was in a past policy version?
  phrasing_ops: 9
  slug: fenergo-jurisdiction-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The LegalHoldEntity API from Fenergo — 2 operation(s) for legalholdentity.
  name: Fenergo Legal Hold Entity API
  phrasing_intents:
  - id: CreateLegalHoldEntity
    intent: Create a legal hold entity
    question: How do I set up a new legal hold entity?
  - id: UpdateLegalHoldEntity
    intent: Update a legal hold entity
    question: How do I change the details of an existing legal hold entity?
  - id: DeleteLegalHoldEntity
    intent: Delete a legal hold entity
    question: How do I remove a legal hold entity?
  phrasing_ops: 3
  slug: fenergo-legalholdentity-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The Localisation API from Fenergo — 12 operation(s) for localisation.
  name: Fenergo Localisation API
  phrasing_intents:
  - id: CreateLocalisation
    intent: Create a new localisation
    question: How do I add a new language localisation file?
  - id: GetAllLocalisations
    intent: List all localisations for a tenant
    question: Which localisation files exist for my tenant?
  - id: UpdateLocalisation
    intent: Set a localisation as default
    question: How do I make a localisation the default one?
  - id: DeleteLocalisation
    intent: Delete a localisation and all its versions
    question: How do I remove a localisation and every version of it?
  - id: CreateLocalisationVersion
    intent: Create a new version of existing localisation
    question: How do I create a draft version of an existing localisation?
  - id: GetLocalisationById
    intent: Get the active version of a localisation
    question: What is the currently published version of a localisation?
  - id: UpdateLocalisationVersion
    intent: Edit a draft or rejected localisation version
    question: Can I change a localisation version that is still a draft?
  - id: DeleteLocalisationVersion
    intent: Delete one version of a localisation
    question: How do I remove a single version of a localisation?
  phrasing_ops: 18
  slug: fenergo-localisation-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The LocalisationContext API from Fenergo — 6 operation(s) for localisationcontext.
  name: Fenergo Localisation Context API
  phrasing_intents:
  - id: CreateLocalisationContext
    intent: Create a localisation context
    question: How do I add a new language context for fen-x pages?
  - id: UpdateLocalisationContextMetadata
    intent: Update a localisation context's metadata
    question: How do I change the metadata of an existing context?
  - id: DeleteLocalisationContext
    intent: Delete a localisation context
    question: How do I delete a context from a localisation version?
  - id: UpdateLocalisationContextFileLite
    intent: Upload a localisation context file
    question: How do I upload a JSON file to a context?
  - id: DeleteLocalisationContextFile
    intent: Delete a localisation context file
    question: How do I remove the file from a context?
  - id: ValidateContextAndRefreshCache
    intent: Validate and refresh a context's cache
    question: How do I validate a context file and refresh the cache?
  phrasing_ops: 6
  slug: fenergo-localisationcontext-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The Logs API from Fenergo — 9 operation(s) for logs.
  name: Fenergo Logs API
  phrasing_intents:
  - id: postApiLogsGetqueryids
    intent: Get a query ID for log entries
    question: How do I get a query ID for log entries matching a search?
  - id: ByCorrelationId
    intent: Get log entries by correlation ID
    question: How do I find the log entries for a specific correlation ID?
  - id: ByEntityId
    intent: Get log entries for an entity
    question: Where are the logs for a particular entity?
  - id: ByJourneyId
    intent: Get log entries for a journey
    question: How do I get the logs for one journey?
  - id: ByComponentTypeAndInstanceId
    intent: Get log entries for a component instance
    question: How do I get logs for a specific component instance?
  - id: GetLogsByQueryId
    intent: Get log entries by query ID
    question: How do I fetch the actual log entries once I have a query ID?
  - id: GetLoggingStatus
    intent: Check logging status for a tenant
    question: Is logging enabled for my tenant?
  - id: OptIn
    intent: Opt in to the logging centre
    question: How do I turn on the logging centre for my tenant?
  phrasing_ops: 9
  slug: fenergo-logs-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The Lookup API from Fenergo — 24 operation(s) for lookup.
  name: Fenergo Lookup API
  phrasing_intents:
  - id: GetLanguageCodes
    intent: List BCP-47 language codes
    question: What language codes does Fenergo support for multi-lingual content?
  - id: GetLanguageSelect
    intent: List language codes with descriptions
    question: Which language codes come with a description for the user interface?
  - id: CreateLookup
    intent: Create a lookup from values
    question: How do I create a new lookup using values as the source of truth?
  - id: GetAllLookups
    intent: List all reference data lookups
    question: What reference data lookups exist in my tenant?
  - id: CreateLookupItems
    intent: Create a lookup from items
    question: Can I create a lookup by importing a list of items?
  - id: UpdateLookup
    intent: Make a lookup a system lookup
    question: Can I mark an existing lookup as a system lookup?
  - id: DeleteLookup
    intent: Delete a lookup and all its versions
    question: Can I delete a lookup along with every version it has?
  - id: CreateLookupVersion
    intent: Create a new version of a lookup from values
    question: How do I add a new version to an existing lookup from values?
  phrasing_ops: 31
  slug: fenergo-lookup-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The LookupLink API from Fenergo — 11 operation(s) for lookuplink.
  name: Fenergo Lookup Link API
  phrasing_intents:
  - id: CreateLookupLink
    intent: Create a parent-child lookup relationship
    question: How do I link two lookups together as parent and child?
  - id: GetAllLinkLookups
    intent: List all linked lookup relationships
    question: Which parent-child lookup relationships exist in my tenant?
  - id: CreateLookupLinkVersion
    intent: Create a new version of a linked lookup
    question: How do I draft a new version of an existing lookup link?
  - id: DeleteLookupLink
    intent: Delete a linked lookup and all its versions
    question: How do I remove a lookup link and every version of it?
  - id: GetLinkLookupById
    intent: Get a linked lookup and its active version
    question: What is the current published version of a linked lookup?
  - id: UpdateLookupLinkVersion
    intent: Update a draft or rejected lookup link version
    question: How do I edit a lookup link version that is still a draft?
  - id: DeleteLookupLinkVersion
    intent: Delete one version of a linked lookup
    question: How do I remove a single version of a lookup link?
  - id: GetLinkLookupVersionById
    intent: Get a specific version of a linked lookup
    question: Can I fetch an older version of a linked lookup?
  phrasing_ops: 17
  slug: fenergo-lookuplink-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The ManualCreditScreening API from Fenergo — 15 operation(s) for manualcreditscreening.
  name: Fenergo Manual Credit Screening API
  phrasing_intents:
  - id: CreateManualCreditScreeningSet
    intent: Create a manual credit screening set
    question: How do I start a manual credit screening for an entity?
  - id: CreateManualCreditScreeningVersion
    intent: Create a new version of a manual screening set
    question: Can I add a new draft version to an existing manual credit screening set?
  - id: UpdateManualCreditScreeningVersion
    intent: Edit a draft manual screening version
    question: Can I edit a manual credit screening version that is still a draft?
  - id: GetManualCreditScreeningVersionBySetIdVersionNumber
    intent: Get a manual screening version by set and version number
    question: What does a specific manual credit screening version contain?
  - id: UpdateManualCreditVersionScreeningStatusToCompleted
    intent: Mark a manual screening version as completed
    question: How do I approve a manual credit screening version?
  - id: UpdateManualCreditVersionScreeningStatusToRejected
    intent: Mark a manual screening version as rejected
    question: How do I reject a manual credit screening version?
  - id: SnapshotManualCreditScreeningVersion
    intent: Take a snapshot of a manual screening set
    question: Can I take a snapshot of a manual credit screening set?
  - id: GetManualCreditScreeningBySetId
    intent: Get a manual screening set and all its versions
    question: What versions exist for a manual credit screening set?
  phrasing_ops: 16
  slug: fenergo-manualcreditscreening-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The ManualCreditScreeningBatch API from Fenergo — 3 operation(s) for manualcreditscreeningbatch.
  name: Fenergo Manual Credit Screening Batch API
  phrasing_intents:
  - id: UpdateBatch
    intent: Update a batch of manual credit screenings
    question: How do I edit a batch of manual credit screening versions?
  - id: CompleteBatch
    intent: Complete a batch of manual credit screenings
    question: How do I mark a manual credit screening batch as complete?
  - id: BatchSnapshot
    intent: Take a snapshot of a manual credit screening batch
    question: How do I take a snapshot of a manual credit screening batch?
  phrasing_ops: 3
  slug: fenergo-manualcreditscreeningbatch-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The Mapping API from Fenergo — 3 operation(s) for mapping.
  name: Fenergo Mapping API
  phrasing_intents:
  - id: PutMapping
    intent: Create or replace a provider mapping
    question: How do I map a provider adapter schema to FenX policy?
  - id: DeleteMapping
    intent: Delete a provider's mapping
    question: How do I remove a provider's mapping?
  - id: GetProviderMapping
    intent: Get a provider's mapping
    question: What mapping does a provider adapter have for my tenant?
  - id: PutOperationMapping
    intent: Create or replace an operation mapping
    question: How do I map an operation type for a provider?
  - id: GetMappingConfiguration
    intent: Get the mapping configuration
    question: What is the current mapping configuration?
  phrasing_ops: 5
  slug: fenergo-mapping-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The Match API from Fenergo — 8 operation(s) for match.
  name: Fenergo Match API
  phrasing_intents:
  - id: GetMatchesByEntityId
    intent: List matches for an entity (v1)
    question: Which matches were found for an entity in a batch?
  - id: GetMatchById
    intent: Get one match for an entity (v1)
    question: How do I see the details of a single match?
  - id: getApiV2BatchByBatchIdEntityByEntityIdMatch
    intent: List matches for an entity (v2)
    question: Which matches were found for an entity in a batch using v2?
  - id: getApiV2BatchByBatchIdEntityByEntityIdMatchByMatchId
    intent: Get one match for an entity (v2)
    question: How do I see the details of a single match using v2?
  - id: getApiV3BatchByBatchIdEntityByEntityIdMatch
    intent: List matches for an entity (v3)
    question: Which matches were found for an entity in a batch using v3?
  - id: getApiV3BatchByBatchIdEntityByEntityIdMatchByMatchId
    intent: Get one match for an entity (v3)
    question: How do I see the details of a single match using v3?
  - id: GetMatchesByEntityIdV4
    intent: List matches for an entity (v4)
    question: Which matches were found for an entity in a batch using v4?
  - id: GetMatchByIdV4
    intent: Get one match for an entity (v4)
    question: How do I see the details of a single match using v4?
  phrasing_ops: 8
  slug: fenergo-match-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The MatchAndMergeConfiguration API from Fenergo — 2 operation(s) for matchandmergeconfiguration.
  name: Fenergo Match And Merge Configuration API
  phrasing_intents:
  - id: SaveMatchAndMergeConfiguration
    intent: Save the Match and Merge field configuration
    question: How do I change which fields are used in Match and Merge?
  - id: GetMatchAndMergeConfiguration
    intent: Get the Match and Merge field configuration
    question: Which fields are set up for Match and Merge on a given entity type?
  - id: getApiV2MatchAndMergeConfigurationByEntityType
    intent: Get v2 match and merge fields for an entity type
    question: Which fields does the v2 query API use for matching and merging a given entity type?
  phrasing_ops: 3
  slug: fenergo-matchandmergeconfiguration-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The MatchDocument API from Fenergo — 2 operation(s) for matchdocument.
  name: Fenergo Match Document API
  phrasing_intents:
  - id: GetMatchDocumentsV4
    intent: Get documents for a match in a batch
    question: How do I get every document uploaded against one match in a screening batch?
  - id: GetMatchDocumentsAcrossBatchesV4
    intent: Get documents for a match across batches
    question: Can I pull all documents for a match across every batch, not just one?
  phrasing_ops: 2
  slug: fenergo-matchdocument-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The Metric API from Fenergo — 3 operation(s) for metric.
  name: Fenergo Metric API
  phrasing_intents:
  - id: GetTaskAutocompletionMetrics
    intent: Get task autocomplete metrics
    question: How many task suggestions have digital agents completed for my tenant?
  - id: GetAgentMetrics
    intent: Get agent metrics by type and measure
    question: What are the performance metrics for digital agents of a given type?
  - id: GetAgentValueSummary
    intent: Summarize per-agent action counts
    question: How many actions has each agent completed this month?
  phrasing_ops: 3
  slug: fenergo-metric-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The Migration API from Fenergo — 35 operation(s) for migration.
  name: Fenergo Migration API
  phrasing_intents:
  - id: CreateMigration
    intent: Create a data migration instance
    question: How do I start a new data migration?
  - id: StartMigration
    intent: Start a data migration
    question: How do I kick off a data migration once its files are added?
  - id: StartAssociationMigration
    intent: Start only an association migration
    question: Can I run just the association migration without the main data migration?
  - id: AddFileToDataMigration
    intent: Add a file as a data source to a migration
    question: How do I add a CSV file as a data source to a migration?
  - id: DeleteMigrationFile
    intent: Delete a file from a migration
    question: How do I remove a file from a migration that hasn't been processed yet?
  - id: GenerateMigrationRecordsFileSignedUrl
    intent: Get a signed URL for the migration records file
    question: How do I download the migration records CSV file?
  - id: CreateRecordReferenceIngestion
    intent: Create a record reference ingestion process
    question: How do I create an ingestion process for record references bypassing DataMigration restrictions?
  - id: CreateRecordReferenceIngestionExecution
    intent: Run a record reference ingestion immediately
    question: How do I start a record reference ingestion right away?
  phrasing_ops: 38
  slug: fenergo-migration-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The NamingConvention API from Fenergo — 8 operation(s) for namingconvention.
  name: Fenergo Naming Convention API
  phrasing_intents:
  - id: CreateGlobalNamingConventionSet
    intent: Create a global naming convention set
    question: How do I create a new naming convention set for my tenant?
  - id: GetGlobalNamingConventionSets
    intent: List global naming convention sets
    question: What naming convention sets exist for my tenant?
  - id: DeleteGlobalNamingConventionSet
    intent: Delete a global naming convention set
    question: How do I delete a global naming convention set and all its versions?
  - id: GetGlobalNamingConventionSetById
    intent: Get a global naming convention set
    question: What does a particular global naming convention set contain?
  - id: CreateNamingConventionVersion
    intent: Create a draft version of a naming convention set
    question: How do I add a new version to an existing naming convention set?
  - id: UpdateNamingConventionVersion
    intent: Update an existing naming convention version
    question: Can I edit a naming convention version that is still a draft?
  - id: DeleteNamingConventionVersion
    intent: Delete a naming convention version
    question: How do I delete one version of a naming convention set?
  - id: SubmitNamingConventionVersion
    intent: Submit a naming convention version for approval
    question: How do I send a naming convention version to approval?
  phrasing_ops: 11
  slug: fenergo-namingconvention-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The Narrative API from Fenergo — 1 operation(s) for narrative.
  name: Fenergo Narrative API
  phrasing_intents:
  - id: GetNarrativeAuditEventsV3
    intent: Get narrative audit events
    question: Which narrative events have happened in my tenant?
  phrasing_ops: 1
  slug: fenergo-narrative-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The OngoingMonitoring API from Fenergo — 2 operation(s) for ongoingmonitoring.
  name: Fenergo Ongoing Monitoring API
  phrasing_intents:
  - id: UnsubscribeFromOngoingMonitoring
    intent: Unsubscribe from ongoing monitoring
    question: How do I stop ongoing monitoring for an entity?
  - id: GetSubscriptionsByEntityId
    intent: List ongoing monitoring subscriptions for an entity
    question: Which ongoing monitoring subscriptions exist for an entity?
  phrasing_ops: 2
  slug: fenergo-ongoingmonitoring-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The OrphanEntity API from Fenergo — 7 operation(s) for orphanentity.
  name: Fenergo Orphan Entity API
  phrasing_intents:
  - id: CreateOrphanEntity
    intent: Create an orphan entity
    question: How do I initialize a new orphan entity for an entity?
  - id: DeleteOrphanEntity
    intent: Delete an orphan entity
    question: Can I delete an orphan entity I no longer need?
  - id: UpdateOrphanEntity
    intent: Update one orphan entity
    question: How do I edit a single orphan entity?
  - id: UpdateOrphanEntities
    intent: Update many orphan entities at once
    question: Can I bulk update several orphan entities in one request?
  - id: VerifyOrphanEntity
    intent: Verify one orphan entity
    question: How do I verify a single orphan entity?
  - id: VerifyAllOrphanEnties
    intent: Verify all orphan entities
    question: Can I trigger verification for every orphan entity at once?
  - id: GetAllOrphanEntities
    intent: List orphan entities
    question: Which entities are currently orphaned?
  - id: GetOrphanEntityById
    intent: Get an orphan entity
    question: How do I look up one orphan entity by id?
  phrasing_ops: 8
  slug: fenergo-orphanentity-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The OrphanEntityProcess API from Fenergo — 2 operation(s) for orphanentityprocess.
  name: Fenergo Orphan Entity Process API
  phrasing_intents:
  - id: TriggerOrphanEntityCheck
    intent: Run an orphan entity check
    question: How do I find entities that don't belong to any regime?
  - id: TriggerDeleteExpiredOrphanEntitites
    intent: Delete expired orphan entities
    question: How do I clean up orphan entities that have been expired for too long?
  phrasing_ops: 2
  slug: fenergo-orphanentityprocess-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The Outcome API from Fenergo — 3 operation(s) for outcome.
  name: Fenergo Outcome API
  phrasing_intents:
  - id: GetOutcomes
    intent: List outcomes for an agent execution
    question: How do I see the outcomes of a specific agent execution?
  - id: GetOutcomesByEntityIdJourneyId
    intent: List outcomes for an entity's journey
    question: What outcomes did an agent produce for a specific entity in a journey?
  - id: GetOutcomesByJourneyId
    intent: List outcomes for a journey
    question: How do I get all outcomes produced by an agent in one journey?
  phrasing_ops: 3
  slug: fenergo-outcome-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The Passwordless API from Fenergo — 3 operation(s) for passwordless.
  name: Fenergo Passwordless API
  phrasing_intents:
  - id: postApiPasswordlessInit
    intent: Start a magic link passwordless login
    question: How do I kick off a passwordless login with a magic link?
  - id: postApiPasswordlessMagiclink
    intent: Get a magic link for a user
    question: Where do I get the magic link a user needs to log in?
  - id: postApiPasswordlessEncryptedUrl
    intent: Get an encrypted passwordless URL
    question: Can I get a passwordless link that expires at a set time?
  phrasing_ops: 3
  slug: fenergo-passwordless-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The Peer Group API from Fenergo — 1 operation(s) for peer group.
  name: Fenergo Peer Group API
  phrasing_intents:
  - id: test_get_peer_group_api_v1_peer_group_get
    intent: Test the peer group API
    question: Can I test the peer group endpoint before using it?
  phrasing_ops: 1
  slug: fenergo-peer-group-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The PersistedStorage API from Fenergo — 3 operation(s) for persistedstorage.
  name: Fenergo Persisted Storage API
  phrasing_intents:
  - id: SearchRecords
    intent: Search persisted storage records
    question: How do I find documents stored in Integration Core persisted storage?
  - id: UploadDocument
    intent: Upload a document to persisted storage
    question: How do I store a file in Integration Core persisted storage?
  - id: GetSignedUrl
    intent: Get a download URL for a storage record
    question: How do I download a file from persisted storage?
  - id: DeleteRecord
    intent: Delete a persisted storage record
    question: How do I delete a stored file from Integration Core?
  phrasing_ops: 4
  slug: fenergo-persistedstorage-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The Policy API from Fenergo — 17 operation(s) for policy.
  name: Fenergo Policy API
  phrasing_intents:
  - id: CreatePolicy
    intent: Create a policy for an entity type
    question: How do I create a policy for a new entity type?
  - id: CreatePolicyDraft
    intent: Start a draft of an existing policy
    question: How do I start editing an existing policy without touching the published version?
  - id: CreatePolicyDraftFromVersion
    intent: Create a draft version of a policy
    question: How do I start a new draft of a policy from one of its older versions?
  - id: PublishPolicy
    intent: Publish a policy's draft version
    question: How do I make my policy draft the active version?
  - id: ArchivePolicy
    intent: Archive a policy version
    question: How do I archive an older version of a policy?
  - id: LockPolicyWorkspace
    intent: Lock a policy workspace
    question: How do I lock a policy workspace so no one else can edit it?
  - id: UnlockPolicyWorkspace
    intent: Unlock a policy workspace
    question: How do I unlock a policy workspace so others can edit it?
  - id: UpdatePolicyDetails
    intent: Update a policy's metadata
    question: How do I change the version notes or other metadata on a policy?
  phrasing_ops: 17
  slug: fenergo-policy-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The PolicyDiff API from Fenergo — 2 operation(s) for policydiff.
  name: Fenergo Policy Diff API
  phrasing_intents:
  - id: StartPolicyDiff
    intent: Start a diff between policy configurations
    question: How do I compare a new policy configuration against the current one?
  - id: GetPolicyDiffResult
    intent: Get a policy diff result
    question: Where do I get the diff artifact after a policy diff completes?
  phrasing_ops: 2
  slug: fenergo-policydiff-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The PolicyProvider API from Fenergo — 3 operation(s) for policyprovider.
  name: Fenergo Policy Provider API
  phrasing_intents:
  - id: CreatePolicyProvider
    intent: Create an external policy provider
    question: How do I add a new external API provider for policy checks?
  - id: GetAllPolicyProviders
    intent: List external policy providers
    question: Which external API providers are configured for my data groups?
  - id: UpdatePolicyProvider
    intent: Update an external policy provider
    question: How do I change the settings of an existing policy provider?
  - id: DeleteProvider
    intent: Delete an external policy provider
    question: How do I remove an external policy provider?
  - id: GetProviderById
    intent: Get an external policy provider
    question: What are the details of one external policy provider?
  - id: GetPolicyProvidersByDataGroupId
    intent: List policy providers for a data group
    question: Which policy providers are assigned to a data group?
  phrasing_ops: 6
  slug: fenergo-policyprovider-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The PortalRole API from Fenergo — 6 operation(s) for portalrole.
  name: Fenergo Portal Role API
  phrasing_intents:
  - id: UpdateRoleDetails
    intent: Update a portal user role configuration
    question: How do I change the editable configuration of a portal user role?
  - id: SetDefaultRole
    intent: Make a portal role the default
    question: How do I make a particular portal role the default one for new users?
  - id: CreateRole
    intent: Create a portal user role
    question: How do I create a new role for users in the portal?
  - id: DeletePortalRole
    intent: Delete a portal user role
    question: How do I delete a portal role I no longer use?
  - id: GetPortalRoleById
    intent: Get a portal role by id
    question: What are the details of one portal role?
  - id: GetPortalRoles
    intent: List portal roles
    question: Which roles are available in the portal?
  phrasing_ops: 6
  slug: fenergo-portalrole-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The PortalUsers API from Fenergo — 14 operation(s) for portalusers.
  name: Fenergo Portal Users API
  phrasing_intents:
  - id: AddUserEntityLinks
    intent: Link portal users to entities
    question: How do I give a portal user access to an entity?
  - id: UpdateUserStatus
    intent: Activate or deactivate a portal user
    question: How do I deactivate a portal user?
  - id: DeleteUserEntityLink
    intent: Remove a portal user's entity link
    question: How do I take a portal user off an entity?
  - id: CreateUser
    intent: Create a portal user
    question: How do I add a new portal user?
  - id: RemovePortalUser
    intent: Delete a portal user
    question: How do I delete a portal user?
  - id: UpdateUserDetails
    intent: Update a portal user's details
    question: How do I change a portal user's email or name?
  - id: CreateUserWithEntitiesLinks
    intent: Create a user and link it to entities
    question: How do I create a portal user and attach entities to it in one step?
  - id: GetPortalUsers
    intent: List portal users
    question: Which portal users exist in my tenant?
  phrasing_ops: 14
  slug: fenergo-portalusers-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The Process API from Fenergo — 12 operation(s) for process.
  name: Fenergo Process API
  phrasing_intents:
  - id: RequestSearch
    intent: Start an external data search on a context type
    question: How do I kick off a background search for a client's data across external providers?
  - id: RequestNewRequestSearch
    intent: Start a search on an existing new request
    question: Can I run a new external data search on a new request that already exists?
  - id: GetNewRequest
    intent: Get a new request's process data
    question: What process data is available for a new request?
  - id: RequestProcessSearch
    intent: Start an external data search on a process
    question: How do I start a background search for a process's external data?
  - id: RequestProcessGet
    intent: Start an external data get on a process
    question: How do I retrieve specific external data for a process?
  - id: RequestProcessUbo
    intent: Start an ultimate beneficial owner discovery on a process
    question: How do I discover the ultimate beneficial owners of a process?
  - id: RequestNewRequestGet
    intent: Start an external data get on a new request
    question: Can I retrieve external data for a new request?
  - id: RequestNewRequestImport
    intent: Import external data into a new request
    question: How do I import external data into a new request?
  phrasing_ops: 13
  slug: fenergo-process-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The Product API from Fenergo — 16 operation(s) for product.
  name: Fenergo Product API
  phrasing_intents:
  - id: CreateManagedProduct
    intent: Create a managed product
    question: How do I create a managed product for a new product type?
  - id: CreateProduct
    intent: Create a product
    question: How do I create a new product in Fenergo?
  - id: CloneProduct
    intent: Clone a product
    question: How do I duplicate an existing product?
  - id: DeleteProduct
    intent: Delete a product
    question: How do I delete a product that hasn't started onboarding?
  - id: VerifyProduct
    intent: Approve a product
    question: How do I approve a product so it can move forward?
  - id: GetProductById
    intent: Get a product
    question: How do I look up a product by its ID?
  - id: ReprojectReports
    intent: Re-sync a product to reporting
    question: How do I rebuild the reporting projection for a product?
  - id: CreateUrlToUploadFile
    intent: Get a file upload URL for a product
    question: How do I upload a file to a product?
  phrasing_ops: 18
  slug: fenergo-product-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The ProductAccessLayer API from Fenergo — 1 operation(s) for productaccesslayer.
  name: Fenergo Product Access Layer API
  phrasing_intents:
  - id: postApiProductAccessLayerEvaluate
    intent: Evaluate product access layers
    question: Which access layers would a product get if I saved it with these properties?
  phrasing_ops: 1
  slug: fenergo-productaccesslayer-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The ProductDocumentModel API from Fenergo — 12 operation(s) for productdocumentmodel.
  name: Fenergo Product Document Model API
  phrasing_intents:
  - id: GetAllProductDocumentsByProductId
    intent: List all documents for a product
    question: What documents are attached to a product?
  - id: GetPagedDocumentsByProductId
    intent: Paginate documents for a product
    question: How do I page through all documents on a product?
  - id: GetPagedDocumentsLiteByProductId
    intent: Paginate lightened documents for a product
    question: Is there a lighter document model for paginating a product's documents?
  - id: GetPagedDocumentsByProductIdAndStatus
    intent: Paginate documents for a product by status
    question: How do I page through only the documents on a product with a given status?
  - id: GetPagedDocumentsLiteByEntityIdAndStatusQuery
    intent: List lightened product documents by status
    question: Can I page through the lightened product documents for a client that are in a specific status?
  - id: GetPagedDocumentsByProductIdExcludingStatus
    intent: Paginate documents for a product, excluding a status
    question: How do I page through a product's documents but skip ones with a certain status?
  - id: GetPagedDocumentsByProductIdExcludingStatusLite
    intent: List lightened product documents excluding a status
    question: Can I get a product's lightened documents without including ones with a particular status?
  - id: GetAllModelsByProductIdAndJourneyId
    intent: List document models for a product and journey
    question: What document models exist for a product within a specific journey?
  phrasing_ops: 12
  slug: fenergo-productdocumentmodel-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The ProductDocumentRequirement API from Fenergo — 5 operation(s) for productdocumentrequirement.
  name: Fenergo Product Document Requirement API
  phrasing_intents:
  - id: GetAllProductRequirementModelsByJourneyId
    intent: List document requirements for a journey
    question: Which document requirements are set up for a customer journey?
  - id: GetProductDocumentRequirementModelById
    intent: Get one document requirement by ID
    question: How do I fetch a single document requirement by its ID?
  - id: GetProductDocumentRequirementModelByJourneyIdandDocumentDataKey
    intent: Get a document requirement by its data key
    question: Can I look up a document requirement by its data key from the policy?
  - id: GetAllRequirementModelsByProductIdAndJourneyId
    intent: List document requirement statuses for a product and journey
    question: What document requirement statuses exist for a product in a journey?
  - id: GetAllRequirementModelsByProductId
    intent: List document requirement statuses for a product
    question: Which document requirement statuses are set up for a product?
  phrasing_ops: 5
  slug: fenergo-productdocumentrequirement-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The ProductDraft API from Fenergo — 15 operation(s) for productdraft.
  name: Fenergo Product Draft API
  phrasing_intents:
  - id: CreateProductDraft
    intent: Create a product draft from a journey
    question: How do I start a new product draft from a journey?
  - id: UpdateProductDraft
    intent: Update a product draft
    question: How do I edit a product draft I'm working on?
  - id: DeleteProductDraft
    intent: Delete a product draft
    question: How do I delete a product draft I no longer need?
  - id: UpdateProductDraftWithoutValidation
    intent: Save a product draft without validation
    question: How do I auto-save a product draft without validation?
  - id: VerifyProductDraft
    intent: Verify a product draft
    question: How do I verify a product draft so it can be approved?
  - id: GetProductDraftById
    intent: Get a product draft by id
    question: How do I fetch one product draft by its id?
  - id: GetProductDraftByProductId
    intent: Get a product draft by id and product
    question: How do I get a product draft when I know both its id and the product it belongs to?
  - id: GetProductDraftByIds
    intent: Get several product drafts by id
    question: How do I fetch multiple product drafts at once by their ids?
  phrasing_ops: 16
  slug: fenergo-productdraft-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The ProductDraftConflictResolution API from Fenergo — 3 operation(s) for productdraftconflictresolution.
  name: Fenergo Product Draft Conflict Resolution API
  phrasing_intents:
  - id: ProductDraftConflicts
    intent: Check and resolve conflicts on a product draft
    question: How can I resolve conflicts between my product draft and the latest verified record?
  - id: ProductDraftsBulkConflicts
    intent: Resolve conflicts across several product drafts
    question: Can I resolve conflicts for many product drafts in one request?
  - id: CompleteInaccessibleProductDraftConflicts
    intent: Complete conflict resolution for inaccessible product drafts
    question: How do I finish conflict resolution for product drafts I can't access?
  phrasing_ops: 3
  slug: fenergo-productdraftconflictresolution-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The ProductRequirementSet API from Fenergo — 13 operation(s) for productrequirementset.
  name: Fenergo Product Requirement Set API
  phrasing_intents:
  - id: CreateProductRequirementSet
    intent: Create a product requirement set
    question: How do I create a new requirement set for a product?
  - id: GetAllProductRequirementSets
    intent: List product requirement sets
    question: What product requirement sets exist for a product?
  - id: CreateProductRequirementSetVersion
    intent: Create a new version of a product requirement set
    question: How do I create a new version of a product requirement set?
  - id: DeleteProductRequirementSet
    intent: Delete a requirement set and all its versions
    question: How do I delete a requirement set and every version of it?
  - id: GetProductRequirementSetById
    intent: Get the active requirement set version
    question: Which version of a requirement set is currently in effect?
  - id: CreateProductRequirementSetVersionFromSetId
    intent: Create a draft version from a requirement set version
    question: How do I create a new draft version based on an existing requirement set version?
  - id: UpdateProductRequirementSetVersion
    intent: Update a draft requirement set version
    question: Can I edit a requirement set version that is still a draft?
  - id: DeleteProductRequirementSetVersion
    intent: Delete a requirement set version
    question: How do I delete one version of a requirement set?
  phrasing_ops: 19
  slug: fenergo-productrequirementset-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The ProductRequirementsInScope API from Fenergo — 5 operation(s) for productrequirementsinscope.
  name: Fenergo Product Requirements In Scope API
  phrasing_intents:
  - id: EvaluateProductRequirementsInScope
    intent: Evaluate conditional product requirements in scope
    question: Which conditional product requirements apply to a customer under a given policy?
  - id: EvaluateAllProductRequirements
    intent: Evaluate all product requirements in scope
    question: What are every product requirement, conditional and unconditional, that applies to a customer?
  - id: SearchProductRequirements
    intent: Search product requirements in scope
    question: Which product requirements match a search filter?
  - id: GetProductRequirementsInScope
    intent: Get deduplicated product requirements in scope
    question: Which product requirements are in scope for a customer, deduplicated?
  - id: GetEvaluationDefinitions
    intent: Get requirement evaluation definitions
    question: What requirement sets and evaluation definitions are configured for a product?
  phrasing_ops: 5
  slug: fenergo-productrequirementsinscope-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The ProductRequirementTag API from Fenergo — 3 operation(s) for productrequirementtag.
  name: Fenergo Product Requirement Tag API
  phrasing_intents:
  - id: GetProductRequirementsByTags
    intent: Find product requirements tagged with a list
    question: Which product requirements carry any of a list of tags?
  - id: GetTagsByTenant
    intent: List all published requirement set tags
    question: What tags are published across all requirement sets for my tenant?
  - id: GetTagsByRequirementSetId
    intent: List tags on one requirement set
    question: Which tags are published on a specific requirement set?
  phrasing_ops: 3
  slug: fenergo-productrequirementtag-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The ProductRule API from Fenergo — 3 operation(s) for productrule.
  name: Fenergo Product Rule API
  phrasing_intents:
  - id: GetAllProductRules
    intent: List product rules
    question: Which product rules are available for review scheduling?
  - id: GetProductRuleById
    intent: Get the current version of a product rule
    question: What is the active, published product rule for a given id?
  - id: GetProductRuleVersionById
    intent: Get a specific version of a product rule
    question: Can I fetch an older version of a product rule by its version number?
  phrasing_ops: 3
  slug: fenergo-productrule-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The ProductRules API from Fenergo — 7 operation(s) for productrules.
  name: Fenergo Product Rules API
  phrasing_intents:
  - id: CreateProductRule
    intent: Create a product rule
    question: How do I create a new product rule with a first draft version?
  - id: CreateProductRuleVersion
    intent: Create a version of an existing product rule
    question: How do I add a new version to an existing product rule?
  - id: DeleteProductRule
    intent: Delete a product rule and all its versions
    question: How do I delete a product rule along with every version it has?
  - id: UpdateProductRuleVersion
    intent: Edit an existing product rule version
    question: How do I edit a draft or rejected version of a product rule?
  - id: DeleteProductRuleVersion
    intent: Delete one version of a product rule
    question: How do I delete a single version of a product rule?
  - id: CloneProductRuleVersion
    intent: Clone a product rule version
    question: How do I copy an existing product rule version into a new product rule?
  - id: SubmitProductRuleVersion
    intent: Submit a product rule version for approval
    question: How do I send a product rule version to review?
  - id: SignProductRuleVersion
    intent: Approve or reject a product rule version
    question: How do I approve or reject a product rule version?
  phrasing_ops: 9
  slug: fenergo-productrules-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The Profiles API from Fenergo — 2 operation(s) for profiles.
  name: Fenergo Profiles API
  phrasing_intents:
  - id: get_profile_by_id_api_api_v1_profiles__profile_id__get
    intent: Get a profile by ID
    question: How do I fetch one profile's full record by its ID?
  - id: get_profiles_list_api_api_v1_profiles_get
    intent: List a tenant's profiles
    question: Which profiles exist for my tenant?
  phrasing_ops: 2
  slug: fenergo-profiles-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The ProjectedMetrics API from Fenergo — 1 operation(s) for projectedmetrics.
  name: Fenergo Projected Metrics API
  phrasing_intents:
  - id: postApiProjectedmetricsGetjourneyestimatesbytype
    intent: Get projected journey completion estimates
    question: How many journeys of each type are projected to complete this quarter?
  phrasing_ops: 1
  slug: fenergo-projectedmetrics-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The Protected API from Fenergo — 3 operation(s) for protected.
  name: Fenergo Protected API
  phrasing_intents:
  - id: get_batch_upload_url_api_transactions_batch_get_upload_url_post
    intent: Generate an upload URL for a transaction batch
    question: How do I get a signed URL to upload a batch of transactions to S3?
  - id: get_batch_status_api_transactions_batch_get_batch_status__batch_id__get
    intent: Check a transaction batch's status
    question: Has my transaction batch finished processing?
  - id: get_batch_validation_results_api_transactions_batch_validation_result__batch_id__get
    intent: Get a transaction batch's validation results
    question: Which lines in my transaction batch failed validation?
  phrasing_ops: 3
  slug: fenergo-protected-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The Providers Configuration API from Fenergo — 10 operation(s) for providers configuration.
  name: Fenergo Providers Configuration API
  phrasing_intents:
  - id: SaveProviderStatusV2
    intent: Activate or deactivate an external data provider
    question: How do I turn an external data provider on or off?
  - id: SaveEntityTypeStatus
    intent: Enable or disable an entity type for a provider
    question: Can I switch off one entity type for an external data provider?
  - id: SaveProviderConfigurationV2
    intent: Save an external data provider's configuration
    question: How do I save the authentication and monitoring settings for an external data provider?
  - id: AddCustomProviderV2
    intent: Add a custom external data provider
    question: How do I add a custom external data provider with its own URL and credentials?
  - id: UpdateCustomProviderV2
    intent: Update a custom external data provider
    question: How do I change the URL or credentials of a custom external data provider?
  - id: DeleteCustomProviderV2
    intent: Delete a custom external data provider
    question: How do I remove a custom external data provider?
  - id: GetCustomProviderConfigurationV2
    intent: Get a custom external data provider's configuration
    question: What URL and credentials are saved for a custom external data provider?
  - id: CreateFlowProvider
    intent: Create a flow external data provider
    question: How do I create a flow external data provider?
  phrasing_ops: 14
  slug: fenergo-providers-configuration-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The PublicDashboards API from Fenergo — 1 operation(s) for publicdashboards.
  name: Fenergo Public Dashboards API
  phrasing_intents:
  - id: GetPublicDashboards
    intent: List public dashboards for the tenant
    question: Which public dashboards are available to my tenant?
  phrasing_ops: 1
  slug: fenergo-publicdashboards-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The Publish API from Fenergo — 1 operation(s) for publish.
  name: Fenergo Publish API
  phrasing_intents:
  - id: postApiPublish
    intent: Publish external data to a downstream system
    question: How do I push client data from an external provider into a downstream system?
  phrasing_ops: 1
  slug: fenergo-publish-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The QaFindings API from Fenergo — 1 operation(s) for qafindings.
  name: Fenergo Qa Findings API
  phrasing_intents:
  - id: patchApiQafindings
    intent: Update a QA finding's status
    question: How do I mark a QA finding as resolved?
  phrasing_ops: 1
  slug: fenergo-qafindings-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The Query API from Fenergo — 8 operation(s) for query.
  name: Fenergo Query API
  phrasing_intents:
  - id: CreateSqlQueryDefinition
    intent: Create a stored SQL query definition
    question: How do I save a new SQL query for reuse?
  - id: UpdateSqlQueryDefinition
    intent: Update a stored SQL query definition
    question: How do I change the SQL behind a stored query definition?
  - id: DeleteSqlQueryDefinition
    intent: Delete a stored SQL query definition
    question: How do I remove a saved SQL query definition?
  - id: CreateSqlQueryDefinitionV2
    intent: Create a stored SQL query definition (v2)
    question: How do I create a new query definition using the v2 API?
  - id: GetAllQueries
    intent: List stored report queries
    question: What saved report queries do we have?
  - id: UpdateSqlQueryDefinitionV2
    intent: Update a stored SQL query definition (v2)
    question: How do I edit a saved query definition with the v2 API?
  - id: DeleteSqlQueryDefinitionV2
    intent: Delete a stored SQL query definition (v2)
    question: How do I delete a saved query definition with the v2 API?
  - id: GetQueriesPage
    intent: List stored query definitions (v2)
    question: How do I page through my stored query definitions with the v2 API?
  phrasing_ops: 11
  slug: fenergo-query-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The Rag API from Fenergo — 2 operation(s) for rag.
  name: Fenergo Rag API
  phrasing_intents:
  - id: getApiRagByResourceId
    intent: Get a RAG resource
    question: How do I fetch one RAG resource by its ID?
  - id: putApiRagByResourceId
    intent: Update a RAG resource
    question: How do I edit an existing RAG resource?
  - id: deleteApiRagByResourceId
    intent: Delete a RAG resource
    question: How do I delete a RAG resource?
  - id: GetPageRagResources
    intent: List RAG resources
    question: Which RAG resources exist in my tenant?
  - id: postApiRag
    intent: Create a RAG resource
    question: How do I create a new RAG resource?
  phrasing_ops: 5
  slug: fenergo-rag-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The Receptor API from Fenergo — 4 operation(s) for receptor.
  name: Fenergo Receptor API
  phrasing_intents:
  - id: Callback
    intent: Handle an adapter response over the receptor callback
    question: How does an adapter send its screening result back to Fenergo?
  - id: postReceptorCallback
    intent: Handle an adapter response callback
    question: What does the adapter callback do with adapter responses?
  - id: GetPresignedUrl
    intent: Get a presigned URL for an S3 upload
    question: How do I upload a document to S3 through receptor?
  - id: ReceiveResults
    intent: Receive screening adapter results
    question: How do I send screening results from an adapter back to receptor?
  phrasing_ops: 4
  slug: fenergo-receptor-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The RelatedPartyAccessLayersInheritanceConfiguration API from Fenergo — 3 operation(s) for relatedpartyaccesslayersinheritanceconfiguration.
  name: Fenergo Related Party Access Layers Inheritance Configuration API
  phrasing_intents:
  - id: UpdateRelatedPartyAccessLayersInheritanceConfiguration
    intent: Update related party access inheritance
    question: How do I change which access layers inherit related party access?
  - id: GetRelatedPartyAccessLayersInheritanceConfiguration
    intent: Get related party inheritance options
    question: Which inheritance options exist for related party access layers?
  - id: getApiV2RelatedPartyAccessLayersInheritanceConfiguration
    intent: Get related party inheritance (v2)
    question: What inheritance options exist for related party access layers on the v2 API?
  phrasing_ops: 3
  slug: fenergo-relatedpartyaccesslayersinheritanceconfiguration-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The RelatedPartyRequirement API from Fenergo — 7 operation(s) for relatedpartyrequirement.
  name: Fenergo Related Party Requirement API
  phrasing_intents:
  - id: CreateRelatedPartyRequirement
    intent: Add a related party requirement to a policy
    question: How do I require a related party on a policy?
  - id: UpdateRelatedPartyRequirement
    intent: Update a related party requirement on a policy
    question: Can I change an existing related party requirement on a policy?
  - id: DeleteRelatedPartyRequirement
    intent: Remove a related party requirement from a policy
    question: How do I remove a related party requirement from a policy?
  - id: RevertRelatedPartyRequirement
    intent: Revert changes to a related party requirement
    question: How do I undo changes made to a related party requirement?
  - id: GetRelatedPartyRequirement
    intent: Get a related party requirement from a policy
    question: What does a related party requirement on a policy contain?
  - id: GetHistoricRelatedPartyRequirement
    intent: Get a related party requirement on a policy version
    question: How do I read the related party requirement on a policy at a past version?
  - id: ListRelatedPartyRequirements
    intent: List related party requirements on a policy
    question: Which related party requirements are on a policy?
  - id: ListHistoricRelatedPartyRequirements
    intent: List related party requirements on a policy version
    question: What are the related party requirements on a policy at a past version?
  phrasing_ops: 8
  slug: fenergo-relatedpartyrequirement-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The Report API from Fenergo — 20 operation(s) for report.
  name: Fenergo Report API
  phrasing_intents:
  - id: GetFinancialAnalysisReportBySetIdAndVersionId
    intent: Get a Financial Analysis report version
    question: How do I pull the Financial Analysis data for a specific version of a set?
  - id: CreateReport
    intent: Create a report (v1)
    question: How do I create a new report through the v1 report endpoint?
  - id: Preview
    intent: Preview a report (v1)
    question: Can I see the first few rows of a report before saving it, using the v1 preview?
  - id: CreateReportV2
    intent: Create a report (v2)
    question: How do I create a report with the v2 report endpoint?
  - id: CreateQueryStatement
    intent: Generate an AI-driven report query
    question: Can I ask the AI assistant to write a report query from plain text?
  - id: AgentConversationTurn
    intent: Start an AI agent conversation turn
    question: How do I trigger an AI agent conversation turn on a report?
  - id: CreateReportInsights
    intent: Run AI insights on a completed report
    question: How do I get AI insights on a report that has already finished?
  - id: SubmitReportInsightFeedback
    intent: Rate a generated report insight
    question: Can I give thumbs up or down on a report insight without changing the agent's history?
  phrasing_ops: 20
  slug: fenergo-report-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The ReportBranding API from Fenergo — 2 operation(s) for reportbranding.
  name: Fenergo Report Branding API
  phrasing_intents:
  - id: ConfigureReportBranding
    intent: Apply tenant-level report branding to reports
    question: How do I set the logo and colors on reports my tenant generates?
  - id: ResetReportBranding
    intent: Reset report branding to platform defaults
    question: How do I clear my tenant's report branding and go back to the platform defaults?
  - id: GetReportBranding
    intent: Get the tenant's report branding settings
    question: What logo and colors are currently configured for my tenant's reports?
  - id: UploadLogo
    intent: Upload a logo for report branding
    question: How do I upload a company logo to be used on reports?
  phrasing_ops: 4
  slug: fenergo-reportbranding-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The Requirements API from Fenergo — 11 operation(s) for requirements.
  name: Fenergo Requirements API
  phrasing_intents:
  - id: getApiV1ExtractionByExtractionIdDocumentByDocumentIdCompare
    intent: Compare extracted requirements with policy fields
    question: How do I compare the extracted requirements of a document against its policy fields?
  - id: postApiV1ExtractionByExtractionIdDocumentByDocumentIdCompareExport
    intent: Export a policy comparison to Excel
    question: Can I download the policy comparison as an Excel file?
  - id: postApiV1ExtractionByExtractionIdDocumentByDocumentIdRequirementsExport
    intent: Export extracted requirements to Excel
    question: How do I export the extracted requirements of a document to Excel?
  - id: getApiV1ExtractionByExtractionIdRequirements
    intent: List all extracted requirements
    question: What requirements were extracted from a policy document?
  - id: getApiV1ExtractionByExtractionIdDocumentByDocumentIdRequirements
    intent: Get extracted requirements for one document
    question: Which requirements were extracted for a single document?
  - id: getApiV1ExtractionByExtractionIdDocumentByDocumentIdPushPolicyDraftByBusinessProcessId
    intent: Check a push-to-workspace status
    question: Did my push of approved requirements to the policy workspace succeed?
  - id: getApiV1ExtractionByExtractionIdDocumentByDocumentIdRequirementsByComparisonIdHistory
    intent: Review a requirement row's audit trail
    question: What changes were made to a requirement row over time?
  - id: postApiV1ExtractionByExtractionIdDocumentByDocumentIdRequirementsByComparisonIdKeepFenergoValue
    intent: Keep the Fenergo value for a requirement
    question: How do I keep the Fenergo value for a requirement row and exclude it from future pushes?
  phrasing_ops: 11
  slug: fenergo-requirements-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The RequirementSet API from Fenergo — 33 operation(s) for requirementset.
  name: Fenergo Requirement Set API
  phrasing_intents:
  - id: CreateRequirementSet
    intent: Create a requirement set
    question: How do I create a new requirement set with its first draft version?
  - id: GetAllRequirementSets
    intent: List requirement sets
    question: Which requirement sets exist in my tenant?
  - id: CreateRequirementSetVersion
    intent: Create a version of a requirement set
    question: How do I add a new version to an existing requirement set?
  - id: DeleteRequirementSet
    intent: Delete a requirement set
    question: Can I delete a requirement set I no longer need?
  - id: GetRequirementSetById
    intent: Get a requirement set
    question: What is in a specific requirement set?
  - id: UpdateRequirementSetVersion
    intent: Update a requirement set version
    question: Can I edit a draft or rejected requirement set version?
  - id: DeleteRequirementSetVersion
    intent: Delete a requirement set version
    question: Can I remove an old version of a requirement set?
  - id: GetRequirementSetByIdVersionNumber
    intent: Get a requirement set version
    question: What does a specific version of a requirement set contain?
  phrasing_ops: 44
  slug: fenergo-requirementset-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The RequirementsInScope API from Fenergo — 7 operation(s) for requirementsinscope.
  name: Fenergo Requirements In Scope API
  phrasing_intents:
  - id: GetRequirementsInScope
    intent: List policy requirements in scope (v1)
    question: Which policy requirements are in scope for a given search in v1?
  - id: GetActiveSetVersionByJurisdiction
    intent: Get the active requirement set version for a jurisdiction
    question: Which version of the requirement set is active in a given jurisdiction?
  - id: GetRequirementsInScopeV2
    intent: List deduplicated requirements in scope (v2)
    question: Can the v2 requirements in scope be deduplicated?
  - id: SearchRequirements
    intent: Search requirements in scope (v2)
    question: How do I search requirements that are in scope using the v2 endpoint?
  - id: EvaluateRequirementsInScope
    intent: Evaluate requirements in scope (v2)
    question: Can the v2 requirements in scope be evaluated for an entity?
  - id: GetRequirementsInScopeV3
    intent: List deduplicated requirements in scope (v3)
    question: Which requirements are in scope according to the v3 endpoint?
  - id: postApiV3RequirementsInScopeSearch
    intent: Search requirements in scope (v3)
    question: How do I search requirements in scope with the v3 endpoint?
  phrasing_ops: 7
  slug: fenergo-requirementsinscope-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The Review API from Fenergo — 6 operation(s) for review.
  name: Fenergo Review API
  phrasing_intents:
  - id: CreateReview
    intent: Create a review
    question: How do I create a new review for an entity?
  - id: UpdateReview
    intent: Replace a review's data
    question: How do I overwrite all the fields of an existing review?
  - id: PatchReview
    intent: Change a review's launch date
    question: How do I reschedule a review's launch date?
  - id: DeleteReview
    intent: Delete a review
    question: How do I delete a review I no longer need?
  - id: TriggerReviewScheduler
    intent: Launch today's scheduled reviews
    question: How do I kick off the review journeys scheduled for today?
  - id: GetReviewById
    intent: Get a review
    question: What are the details of one review?
  - id: GetPendingReviewsForEntity
    intent: List pending reviews for an entity
    question: Which reviews are still pending for an entity?
  - id: GetReviewsByJourneyId
    intent: List reviews in a review journey
    question: What reviews belong to a particular review journey?
  phrasing_ops: 8
  slug: fenergo-review-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The ReviewAndApprovalConfiguration API from Fenergo — 8 operation(s) for reviewandapprovalconfiguration.
  name: Fenergo Review And Approval Configuration API
  phrasing_intents:
  - id: CreateConfiguration
    intent: Create a review and approval configuration
    question: How do I set up a new review and approval configuration for a profile?
  - id: DeleteConfiguration
    intent: Delete a review and approval configuration
    question: How do I remove a review and approval configuration?
  - id: UpdateConfiguration
    intent: Update an existing review and approval configuration
    question: How do I change the approval settings on a configuration I already have?
  - id: CreateDraftConfigurationVersion
    intent: Clone the published version of a configuration
    question: How do I start a draft of a configuration by cloning its published version?
  - id: PublishConfigurationVersion
    intent: Publish a draft review approval config version
    question: How do I publish the draft review approval configuration profile I just edited?
  - id: ArchiveConfigurationVersion
    intent: Archive an older published configuration version
    question: How do I archive an older published version of a configuration?
  - id: SubmitConfigurationVersion
    intent: Submit a configuration version for approval
    question: How do I send a configuration version to reviewers?
  - id: RejectConfigurationVersion
    intent: Reject a submitted configuration version
    question: How do I reject a configuration version that was submitted for approval?
  phrasing_ops: 9
  slug: fenergo-reviewandapprovalconfiguration-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The ReviewAndApprovalConfigurationQuery API from Fenergo — 5 operation(s) for reviewandapprovalconfigurationquery.
  name: Fenergo Review And Approval Configuration Query API
  phrasing_intents:
  - id: getApiReviewApprovalConfiguration
    intent: List review and approval configurations
    question: Which review and approval configurations exist for my tenant?
  - id: getApiReviewApprovalConfigurationByConfigurationId
    intent: Get a review and approval configuration
    question: What does one review approval configuration contain?
  - id: getApiReviewApprovalConfigurationByConfigurationIdVersions
    intent: List versions of a review approval configuration
    question: Which versions of an approval configuration have been saved?
  - id: getApiReviewApprovalConfigurationByConfigurationIdVersionsByVersionNumber
    intent: Get one version of a review approval configuration
    question: Can I read a specific older version of an approval configuration?
  - id: getApiReviewApprovalConfigurationByConfigurationIdDraft
    intent: Get the current draft of a review approval configuration
    question: Is there a draft version of an approval configuration I'm working on?
  phrasing_ops: 5
  slug: fenergo-reviewandapprovalconfigurationquery-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The ReviewAndApprovalTask API from Fenergo — 7 operation(s) for reviewandapprovaltask.
  name: Fenergo Review And Approval Task API
  phrasing_intents:
  - id: CreateComment
    intent: Comment on a review and approval task
    question: How do I add a comment to a review task in a journey?
  - id: DeleteComment
    intent: Delete a comment on a review task
    question: Can I remove a comment from a review and approval task?
  - id: UpdateComment
    intent: Edit a comment on a review task
    question: Can I change a comment left on a review and approval task?
  - id: ResolveComment
    intent: Mark a review task comment as resolved
    question: How do I mark a comment on a review task as resolved?
  - id: ResolveAllCommentsForItem
    intent: Resolve every comment on a review item
    question: Can I close all comments on one item in a review task at once?
  - id: CreateApproval
    intent: Approve a review and approval task
    question: How do I approve a review task in a journey?
  - id: getApiReviewApprovalTaskJourneyByJourneyIdTaskByTaskId
    intent: Get a review and approval task
    question: What are the details of a review and approval task?
  - id: getApiReviewApprovalTaskJourneyByJourneyIdTaskByTaskIdSnapshot
    intent: Get a review task snapshot
    question: Can I get a snapshot of a review task at a point in time?
  phrasing_ops: 8
  slug: fenergo-reviewandapprovaltask-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The ReviewConfig API from Fenergo — 1 operation(s) for reviewconfig.
  name: Fenergo Review Config API
  phrasing_intents:
  - id: UpdateDeferredDocRequirementsReviewConfig
    intent: Update the deferred document review config
    question: How do I change the deferred document requirements review config?
  - id: GetDeferredDocRequirementsReviewConfig
    intent: Get the deferred document review config
    question: What deferred document requirements review config is set up for my tenant?
  phrasing_ops: 2
  slug: fenergo-reviewconfig-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The ReviewManager API from Fenergo — 1 operation(s) for reviewmanager.
  name: Fenergo Review Manager API
  phrasing_intents:
  - id: GetReviewManagerConfigurationAuditEvents
    intent: Get audit events for review manager config
    question: What changes were made to the review manager configuration?
  phrasing_ops: 1
  slug: fenergo-reviewmanager-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The ReviewManagerConfiguration API from Fenergo — 7 operation(s) for reviewmanagerconfiguration.
  name: Fenergo Review Manager Configuration API
  phrasing_intents:
  - id: CreateReviewManagerConfiguration
    intent: Create a review manager configuration
    question: How do I create a new review manager configuration for a given type?
  - id: DuplicateReviewManagerConfiguration
    intent: Duplicate a review manager configuration
    question: Can I copy an existing review manager configuration as a new one?
  - id: UpdateReviewManagerConfiguration
    intent: Update a review manager configuration
    question: How do I change an existing review manager configuration?
  - id: DeleteReviewManagerConfiguration
    intent: Delete a review manager configuration
    question: How do I delete a review manager configuration?
  - id: PublishReviewManagerConfiguration
    intent: Publish a review manager configuration
    question: How do I publish a review manager configuration so it goes live?
  - id: GetReviewManagerConfigurationsList
    intent: List review manager configurations
    question: Which review manager configurations exist for my tenant?
  - id: GetReviewManagerConfigurationById
    intent: Get a review manager configuration
    question: What does a specific review manager configuration contain?
  - id: GetActiveReviewManagerConfiguration
    intent: Get the active review manager configuration
    question: Which review manager configuration is currently active?
  phrasing_ops: 8
  slug: fenergo-reviewmanagerconfiguration-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The RichTextEditor API from Fenergo — 1 operation(s) for richtexteditor.
  name: Fenergo Rich Text Editor API
  phrasing_intents:
  - id: CreateUrlToUploadFile
    intent: Get a URL to upload a file for a narrative
    question: How do I upload a file to an entity's narrative?
  phrasing_ops: 1
  slug: fenergo-richtexteditor-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The RiskCalculatorOptionModel API from Fenergo — 2 operation(s) for riskcalculatoroptionmodel.
  name: Fenergo Risk Calculator Option Model API
  phrasing_intents:
  - id: CreateRiskCalculatorOptions
    intent: Create a risk calculator option model
    question: How do I add a new risk calculator option model?
  - id: GetAllRiskCalculatorOptionModels
    intent: List risk calculator option models
    question: Which risk calculator option models are configured for my tenant?
  - id: UpdateRiskCalculatorOptions
    intent: Update a risk calculator option model
    question: Can I change the settings of an existing risk calculator option model?
  - id: DeleteRiskCalculatorOptions
    intent: Delete a risk calculator option model
    question: How do I remove a risk calculator option model?
  - id: GetRiskCalculatorOptionModelById
    intent: Get a risk calculator option model
    question: What does a particular risk calculator option model contain?
  phrasing_ops: 5
  slug: fenergo-riskcalculatoroptionmodel-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The RiskConfiguration API from Fenergo — 12 operation(s) for riskconfiguration.
  name: Fenergo Risk Configuration API
  phrasing_intents:
  - id: CreateRiskConfigurationModel
    intent: Create a risk configuration model
    question: How do I create a new risk configuration model?
  - id: GetAllRiskConfigurationModels
    intent: List risk configuration models
    question: Which risk configuration models exist for my tenant?
  - id: CreateRiskConfigurationModelVersion
    intent: Create a new version of a risk model
    question: How do I add a new version to an existing risk model?
  - id: UpdateRiskConfigurationModel
    intent: Update a draft or rejected risk model version
    question: Can I edit a risk model version that is still a draft?
  - id: DeleteRiskConfigurationModel
    intent: Delete a risk configuration model and all its versions
    question: Can I delete a risk model along with every version it has?
  - id: GetRiskConfigurationModelById
    intent: Get the active risk model version
    question: What is the current active version of a risk model?
  - id: CreateRiskConfigurationModelVersionDraft
    intent: Clone a risk model version into a new draft
    question: Can I clone an existing risk model version into a new draft?
  - id: CloneRiskConfigurationModelVersion
    intent: Clone a risk model version into a new model
    question: Can I copy a risk model version into a brand new risk model?
  phrasing_ops: 18
  slug: fenergo-riskconfiguration-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The RiskExport API from Fenergo — 1 operation(s) for riskexport.
  name: Fenergo Risk Export API
  phrasing_intents:
  - id: RiskConfigurationExport
    intent: Export risk configuration
    question: Can I export the risk configuration for a tenant?
  phrasing_ops: 1
  slug: fenergo-riskexport-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The RiskModel API from Fenergo — 7 operation(s) for riskmodel.
  name: Fenergo Risk Model API
  phrasing_intents:
  - id: CreateRiskModel
    intent: Create a new risk model
    question: How do I create a new risk model with a draft version?
  - id: GetAllRiskModels
    intent: List risk models in a tenant
    question: Which risk models exist for my tenant?
  - id: CreateRiskModelVersion
    intent: Create a new version of a risk model
    question: How do I add a new version to an existing risk model?
  - id: UpdateRiskModelVersion
    intent: Update an existing version of a risk model
    question: Can I edit a draft or rejected risk model version?
  - id: DeleteRiskModel
    intent: Delete a risk model and all its versions
    question: Can I delete a risk model along with every version it has?
  - id: GetRiskModelById
    intent: Get the active version of a risk model
    question: What is the current active version of a risk model?
  - id: CloneRiskModelVersion
    intent: Clone a risk model version into a new model
    question: Can I copy one version of a risk model into a brand-new model?
  - id: SignRiskModelVersion
    intent: Approve or reject a risk model version
    question: Can I approve a draft risk model version?
  phrasing_ops: 12
  slug: fenergo-riskmodel-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The Rules API from Fenergo — 5 operation(s) for rules.
  name: Fenergo Rules API
  phrasing_intents:
  - id: rules_execution_api_v1_rules_execution_get
    intent: Summarize rule executions
    question: How do I see the results of rules run on a past date?
  - id: trigger_rule_execution_api_rules_execute_post
    intent: Run rules for a date
    question: How do I kick off rule execution for a specific date?
  - id: get_rule_execution_status_api_rules_status_execution_id_get
    intent: Check a rule run's status
    question: Has my rule run finished, and what did each rule report?
  - id: rerun_rules_api_rules_rerun_post
    intent: Rerun rules for a past date
    question: How do I re-run rules for a date that already ran?
  - id: get_rule_schedule_api_rules_schedule_get
    intent: See the rule execution schedule
    question: Which rules are scheduled to run on a given day?
  phrasing_ops: 5
  slug: fenergo-rules-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The Schedule API from Fenergo — 2 operation(s) for schedule.
  name: Fenergo Schedule API
  phrasing_intents:
  - id: CreateSchedule
    intent: Create a report schedule
    question: How do I schedule a saved report to run automatically?
  - id: GetAllSchedules
    intent: List report schedules
    question: Which report schedules are configured for my tenant?
  - id: UpdateSchedule
    intent: Update a report schedule
    question: How do I change the settings of an existing report schedule?
  - id: DeleteSchedule
    intent: Delete a report schedule
    question: How do I stop a scheduled report permanently?
  - id: GetScheduleById
    intent: Get a report schedule
    question: What are the settings of one report schedule?
  phrasing_ops: 5
  slug: fenergo-schedule-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The Schema API from Fenergo — 4 operation(s) for schema.
  name: Fenergo Schema API
  phrasing_intents:
  - id: GetTables
    intent: List Glue tables for a tenant
    question: Which Glue tables exist in my Fenergo tenant?
  - id: GetTable
    intent: Get one Glue table
    question: How do I read the schema of a single Glue table?
  - id: getApiV2Schema
    intent: List Glue tables (v2)
    question: Is there a v2 endpoint that returns all Glue tables?
  - id: getApiV2SchemaByTableName
    intent: Get one Glue table (v2)
    question: Can I fetch a single table's schema through the v2 API?
  phrasing_ops: 4
  slug: fenergo-schema-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The Schemas API from Fenergo — 2 operation(s) for schemas.
  name: Fenergo Schemas API
  phrasing_intents:
  - id: GetAllSchemas
    intent: List all SCIM schemas
    question: Which SCIM schemas are available for provisioning users?
  - id: GetSchemaById
    intent: Get one SCIM schema
    question: How do I read a single SCIM schema by its ID?
  phrasing_ops: 2
  slug: fenergo-schemas-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The ScopedEntity API from Fenergo — 7 operation(s) for scopedentity.
  name: Fenergo Scoped Entity API
  phrasing_intents:
  - id: AddScopedEntities
    intent: Add new entities to a journey and process (v1)
    question: How do I add new entities to a journey and process in the v1 API?
  - id: UpdateScopedEntities
    intent: Update the entities in scope for screening (v1)
    question: How do I change which entities are in scope for screening in the v1 API?
  - id: postApiV2ScopedEntity
    intent: Add entities to a journey's screening scope (v2)
    question: How do I add entities to the screening scope of a journey process in Fenergo v2?
  - id: putApiV2ScopedEntity
    intent: Update the entities in scope for screening (v2)
    question: How do I update scoped entities for screening in the v2 API?
  - id: postApiV3ScopedEntity
    intent: Add entities to a journey's screening scope (v3)
    question: How do I add new entities to a screening journey's scope using v3?
  - id: putApiV3ScopedEntity
    intent: Update entities in a journey's screening scope (v3)
    question: How do I change which entities are in scope for screening in a journey?
  - id: GetScopedEntitiesByJourneyAndProcessId
    intent: List entities in scope for screening (v1)
    question: Which entities are in scope for screening in a journey and process on the v1 API?
  - id: getApiV2ScopedEntityJourneyByJourneyIdProcessByProcessId
    intent: List screening scope for a journey and process (v2)
    question: Which entities are in scope for screening in a journey process with v2?
  phrasing_ops: 10
  slug: fenergo-scopedentity-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The ScopingRuleSet API from Fenergo — 32 operation(s) for scopingruleset.
  name: Fenergo Scoping Rule Set API
  phrasing_intents:
  - id: CreateScopingRuleSet
    intent: Create an IDV scoping rule set (v1)
    question: How do I set up a brand-new IDV scoping rule set with the original v1 endpoint?
  - id: GetAllScopingRuleSetsLite
    intent: List scoping rule sets (v1)
    question: Which scoping rule sets are configured for digital IDV in the legacy v1 API?
  - id: CreateScopingRuleSetVersion
    intent: Create a version of a rule set (v1)
    question: How do I add a new version to an existing scoping rule set with the v1 API?
  - id: DeleteScopingRuleSet
    intent: Delete a scoping rule set and all its versions (v1)
    question: How do I delete a scoping rule set and every version of it with the v1 API?
  - id: GetCurrentScopingRuleSetVersionByRuleSetId
    intent: Get the current version of a rule set (v1)
    question: What is the active version of a scoping rule set in the v1 API?
  - id: UpdateScopingRuleSetVersion
    intent: Update a draft rule set version (v1)
    question: Can I edit a scoping rule set version that is still a draft with the v1 API?
  - id: DeleteScopingRuleSetVersion
    intent: Delete a rule set version (v1)
    question: How do I delete one version of a scoping rule set with the v1 API?
  - id: GetScopingRuleSetVersionByRuleSetIdAndVersionNumber
    intent: Get an IDV rule set version (v1)
    question: Can I look up one numbered revision of an IDV scoping rule set on the original v1 endpoint?
  phrasing_ops: 51
  slug: fenergo-scopingruleset-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The Scorecards API from Fenergo — 3 operation(s) for scorecards.
  name: Fenergo Scorecards API
  phrasing_intents:
  - id: StoreScorecard
    intent: Create or save a scorecard
    question: How do I save a new agent scorecard?
  - id: ListScorecards
    intent: List agent scorecards
    question: Which agent scorecards have been approved?
  - id: ApproveScorecard
    intent: Approve an existing scorecard
    question: How do I record an approver's sign-off on a scorecard?
  - id: DeleteScorecard
    intent: Delete a scorecard
    question: How do I delete a scorecard's artefact and DynamoDB record?
  - id: GetScorecard
    intent: Get one scorecard
    question: What does a specific agent scorecard contain?
  phrasing_ops: 5
  slug: fenergo-scorecards-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The ScreeningEntity API from Fenergo — 8 operation(s) for screeningentity.
  name: Fenergo Screening Entity API
  phrasing_intents:
  - id: GetEntity
    intent: Get a screening entity by ID (v1)
    question: How do I look up a screening entity by its ID in the v1 API?
  - id: GetEntitiesList
    intent: Retrieve screening entities by legal entity IDs (v1)
    question: How do I get screening entity records for a list of legal entity IDs using the v1 API?
  - id: getApiV2EntityByEntityId
    intent: Get a screening entity by ID (v2)
    question: How do I fetch a screening entity by ID with the v2 API?
  - id: postApiV2EntityGetentitieslist
    intent: Retrieve screening entities by legal entity IDs (v2)
    question: How do I retrieve screening entity records from a legal entity list using the v2 API?
  - id: getApiV3EntityByEntityId
    intent: Get one screening entity by ID (v3)
    question: How do I read a single screening entity by its Screening ID?
  - id: postApiV3EntityGetentitieslist
    intent: Retrieve screening entities by legal entity IDs (v3)
    question: How do I list screening entity records for a legal entity list with the v3 API?
  - id: getApiV4EntityByEntityId
    intent: Get one screening entity by ID (v4)
    question: How do I read a screening entity by its Screening ID using the v4 API?
  - id: postApiV4EntityGetentitieslist
    intent: List screening entities for legal entity IDs
    question: Which screening entities already exist for this batch of legal entities, using the latest version of the Screening API?
  phrasing_ops: 8
  slug: fenergo-screeningentity-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The Search API from Fenergo — 3 operation(s) for search.
  name: Fenergo Search API
  phrasing_intents:
  - id: postApiSearch
    intent: Start an obsolete search request
    question: Is the old /api/search endpoint still available for new searches?
  - id: GetSearchResultsById
    intent: Get results of a search request
    question: How do I fetch the screening results for a search request?
  - id: GetSearchResultsByJourneyId
    intent: Get results of a journey's search
    question: What screening results came back for a journey?
  phrasing_ops: 3
  slug: fenergo-search-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The SelfServiceClientManagement API from Fenergo — 2 operation(s) for selfserviceclientmanagement.
  name: Fenergo Self Service Client Management API
  phrasing_intents:
  - id: GetSelfServiceClientSecretManagementEventsV3
    intent: List self-service client secret management events
    question: Who changed self-service client secrets in my tenant?
  - id: GetSelfServiceClientManagementEventsV3
    intent: Query self-service client management audit events
    question: What self-service client management actions were recorded in the audit log?
  phrasing_ops: 2
  slug: fenergo-selfserviceclientmanagement-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The SelfServiceUserManagement API from Fenergo — 1 operation(s) for selfserviceusermanagement.
  name: Fenergo Self Service User Management API
  phrasing_intents:
  - id: GetSelfServiceUserManagementEventsV3
    intent: List self-service user management audit events
    question: Who changed self-service user settings in our tenant?
  phrasing_ops: 1
  slug: fenergo-selfserviceusermanagement-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The SensitiveDataAccessLog API from Fenergo — 3 operation(s) for sensitivedataaccesslog.
  name: Fenergo Sensitive Data Access Log API
  phrasing_intents:
  - id: GetPiiAccessLogBySearchTerm
    intent: List sensitive data access for an entity
    question: Who accessed sensitive data on a particular entity?
  - id: GetPiiAccessLogByUserId
    intent: List sensitive data access by user
    question: Which entities did a user access sensitive data on?
  - id: GetPiiAccessLogByresourceIds
    intent: List sensitive data access for several entities
    question: Can I get sensitive data access logs for a list of entities at once?
  phrasing_ops: 3
  slug: fenergo-sensitivedataaccesslog-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The SignificanceAgentConfig API from Fenergo — 1 operation(s) for significanceagentconfig.
  name: Fenergo Significance Agent Config API
  phrasing_intents:
  - id: GetSignificanceAgentConfigById
    intent: Check a significance agent config exists
    question: Does a significance agent configuration exist for a given agent type?
  phrasing_ops: 1
  slug: fenergo-significanceagentconfig-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The SignificanceResult API from Fenergo — 2 operation(s) for significanceresult.
  name: Fenergo Significance Result API
  phrasing_intents:
  - id: putApiV1SignificanceResultByJourneyIdByTaskId
    intent: Update a significance result
    question: How do I change the significance result of a task?
  - id: GetSignificanceResultByTaskId
    intent: Get significance results for a task
    question: What significance result did a risk task return in a journey?
  - id: putApiV1SignificanceResultOverrideByJourneyIdByTaskId
    intent: Override significance classifications
    question: How do I override the significance classification of a property?
  phrasing_ops: 3
  slug: fenergo-significanceresult-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The SignificanceRule API from Fenergo — 4 operation(s) for significancerule.
  name: Fenergo Significance Rule API
  phrasing_intents:
  - id: postApiV1SignificanceRule
    intent: Create a significance rule
    question: How do I add a new significance rule?
  - id: deleteApiV1SignificanceRule
    intent: Delete a significance rule by query id
    question: Can I delete a significance rule using its query id?
  - id: GetSignificanceRules
    intent: List significance rules
    question: Which significance rules are available for my tenant?
  - id: putApiV1SignificanceRuleById
    intent: Update a significance rule
    question: How do I change an existing significance rule?
  - id: deleteApiV1SignificanceRuleById
    intent: Delete a significance rule by route id
    question: Can I delete a significance rule using its route id?
  - id: GetSignificanceRuleById
    intent: Get a significance rule
    question: What does a particular significance rule contain?
  - id: postApiV1SignificanceRuleGetSignificanceRulesByListOfIds
    intent: Get significance rules by id list
    question: Can I fetch several significance rules at once by their ids?
  - id: SimulateSignificanceRuleEvaluation
    intent: Simulate a significance rule evaluation
    question: Can I test how a significance rule would evaluate a transaction?
  phrasing_ops: 8
  slug: fenergo-significancerule-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The State API from Fenergo — 6 operation(s) for state.
  name: Fenergo State API
  phrasing_intents:
  - id: get_profiles_api_state_profile_v3_get
    intent: Get the profile state
    question: What is the current state of the profile?
  - id: download_profile_calculation_logs_api_state_profile_v3_calculation_logs_get
    intent: Download profile calculation logs
    question: How do I download the calculation logs for a profile?
  - id: custom_profiles_api_state_profile_v3_custom_post
    intent: Set a custom profile value
    question: How do I store a custom value on a profile?
  - id: delete_custom_profiles_api_state_profile_v3_custom_delete
    intent: Delete a custom profile value
    question: How do I remove a custom value from a profile?
  - id: get_peergroup_entities_api_state_peer_group_v3__peergroup_id__entity_get
    intent: List entities in a peer group
    question: Which entities belong to a peer group?
  - id: change_peergroups_entities_api_state_peer_group_v3__peergroup_id__entity_post
    intent: Add and remove entities in a peer group
    question: How do I add and remove entities from a peer group?
  - id: list_peergroups_api_state_peer_group_v3_get
    intent: List peer groups
    question: Which peer groups exist?
  - id: create_peergroups_api_state_peer_group_v3_post
    intent: Create a peer group
    question: How do I create a new peer group?
  phrasing_ops: 9
  slug: fenergo-state-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The Tag API from Fenergo — 6 operation(s) for tag.
  name: Fenergo Tag API
  phrasing_intents:
  - id: GetRequirementsByTags
    intent: List requirements matching tags (v1)
    question: Which requirements match a given list of tags?
  - id: GetTagsByTenant
    intent: List published tags (v1)
    question: What tags are published for my tenant?
  - id: GetTagsByRequirementSetId
    intent: List tags in a requirement set (v1)
    question: Which tags are applied to a requirement set?
  - id: getApiV2TagRequirements
    intent: List requirements matching tags (v2)
    question: Using the v2 API, which requirements match a list of tags?
  - id: getApiV2Tag
    intent: List published tags for the tenant
    question: What tags has my organization published for policy configuration?
  - id: getApiV2TagRequirementSetBySetId
    intent: List tags in a requirement set
    question: Which tags are attached to a particular requirement set in Fenergo?
  phrasing_ops: 6
  slug: fenergo-tag-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The TaskDailyMetrics API from Fenergo — 1 operation(s) for taskdailymetrics.
  name: Fenergo Task Daily Metrics API
  phrasing_intents:
  - id: GetTaskDailyMetricsByDateRange
    intent: Get daily task metrics for a date range
    question: How many tasks were completed each day over a date range?
  phrasing_ops: 1
  slug: fenergo-taskdailymetrics-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The TaskDashboardConfigurationVersion API from Fenergo — 11 operation(s) for taskdashboardconfigurationversion.
  name: Fenergo Task Dashboard Configuration Version API
  phrasing_intents:
  - id: CreateTaskDashboardConfigurationVersion
    intent: Create a task dashboard configuration version
    question: How do I create a new task dashboard configuration version?
  - id: GetTaskConfigurationVersionsList
    intent: List task dashboard configuration versions
    question: Which versions of the task dashboard configuration exist for my tenant?
  - id: CreateTaskDashboardConfigurationVersionDraft
    intent: Create a draft from an existing task configuration version
    question: Can I start a draft of a task dashboard configuration based on an existing version?
  - id: UpdateTaskDashboardConfigurationVersion
    intent: Update a task dashboard configuration version
    question: How do I edit an existing task dashboard configuration version?
  - id: DeleteTaskDashboardConfigurationVersion
    intent: Delete a task dashboard configuration version
    question: Can I delete a task dashboard configuration version?
  - id: GetTaskConfigurationVersionById
    intent: Get a task dashboard configuration version
    question: What does a specific task dashboard configuration version contain?
  - id: SubmitTaskDashboardConfigurationVersion
    intent: Submit a task dashboard configuration version
    question: How do I submit a task dashboard configuration version for review?
  - id: AddTaskDashboardConfigurationVersionView
    intent: Add a view to a task configuration version
    question: How do I add a new view to a task dashboard configuration version?
  phrasing_ops: 18
  slug: fenergo-taskdashboardconfigurationversion-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The TaskQueueDashboard API from Fenergo — 2 operation(s) for taskqueuedashboard.
  name: Fenergo Task Queue Dashboard API
  phrasing_intents:
  - id: GetUserTasksDashboard
    intent: List a user's assigned tasks
    question: What tasks are assigned to a particular user?
  - id: GetFavouriteTasksDashboard
    intent: List a user's favourite tasks
    question: Which favourite tasks has a user saved?
  phrasing_ops: 2
  slug: fenergo-taskqueuedashboard-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The Tasks API from Fenergo — 2 operation(s) for tasks.
  name: Fenergo Tasks API
  phrasing_intents:
  - id: GetInternalApiEndpointsList
    intent: List internal API endpoints
    question: Which internal API endpoints are available for integration flows?
  - id: GetInternalApiEndpointConfiguration
    intent: Get an internal API endpoint's configuration
    question: What sample request does a specific internal API endpoint expect?
  phrasing_ops: 2
  slug: fenergo-tasks-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The Team API from Fenergo — 12 operation(s) for team.
  name: Fenergo Team API
  phrasing_intents:
  - id: CreateTeam
    intent: Create a team
    question: How do I create a new team?
  - id: GetAllTeams
    intent: List teams (v1)
    question: Which teams exist in my Fenergo tenant?
  - id: UpdateTeam
    intent: Update a team
    question: Can I rename an existing team?
  - id: DeleteTeam
    intent: Delete a team
    question: How do I delete a team?
  - id: GetTeam
    intent: Get a team (v1)
    question: How do I look up a team by id in the v1 API?
  - id: CloneTeam
    intent: Clone a team
    question: Can I copy an existing team?
  - id: AddUserToTeam
    intent: Add a user to a team
    question: How do I add a user to a team?
  - id: RemoveUserFromTeam
    intent: Remove a user from a team
    question: How do I take a user off a team?
  phrasing_ops: 16
  slug: fenergo-team-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The TeamTasks API from Fenergo — 1 operation(s) for teamtasks.
  name: Fenergo Team Tasks API
  phrasing_intents:
  - id: GetTeamTasksDashboard
    intent: Get the team tasks dashboard
    question: What tasks are assigned to my team right now?
  phrasing_ops: 1
  slug: fenergo-teamtasks-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The Template API from Fenergo — 21 operation(s) for template.
  name: Fenergo Template API
  phrasing_intents:
  - id: CreateCustomTemplateSet
    intent: Create a custom template set
    question: How do I create a new custom template set for my tenant?
  - id: GetCustomTemplateSets
    intent: List custom template sets for a tenant
    question: What custom document template sets exist for my client tenant?
  - id: DeleteCustomTemplateSet
    intent: Delete a custom template set and all its versions
    question: How do I delete a custom template set and every version it has?
  - id: GetCustomTemplateSetById
    intent: Get a custom template set
    question: What are the details of one custom template set?
  - id: CreateCustomTemplateVersion
    intent: Create a new version of a template set
    question: How do I add a new version to an existing custom template set?
  - id: CreateCustomTemplateEmptyVersion
    intent: Create a blank version of a template set
    question: Can I start a new template version without copying any existing components?
  - id: UpdateCustomTemplateVersion
    intent: Update a draft or rejected template version
    question: Can I edit a template version that is still a draft?
  - id: DeleteCustomTemplateVersion
    intent: Delete a template version
    question: How do I delete one version of a custom template set?
  phrasing_ops: 26
  slug: fenergo-template-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The TemporaryDocumentModel API from Fenergo — 2 operation(s) for temporarydocumentmodel.
  name: Fenergo Temporary Document Model API
  phrasing_intents:
  - id: CreateTemporaryDocumentMultipleRequirements
    intent: Create temporary documents with upload URLs
    question: How do I get a signed URL to upload a temporary document for a client?
  - id: postApiV2Temporarydocumentmanagement
    intent: Create temporary documents via v2
    question: Can I create temporary documents through the v2 endpoint?
  phrasing_ops: 2
  slug: fenergo-temporarydocumentmodel-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The ThresholdModel API from Fenergo — 7 operation(s) for thresholdmodel.
  name: Fenergo Threshold Model API
  phrasing_intents:
  - id: CreateThresholdModel
    intent: Create a threshold model
    question: How do I create a new threshold model with a draft version?
  - id: GetAllThresholdModels
    intent: List threshold models
    question: Which threshold models exist for my tenant?
  - id: CreateThresholdModelVersion
    intent: Create a new version of a threshold model
    question: How do I add a new version to an existing threshold model?
  - id: UpdateThresholdModelVersion
    intent: Update a draft or rejected threshold model version
    question: Can I edit a threshold model version that was already submitted?
  - id: DeleteThresholdModel
    intent: Delete a threshold model and all its versions
    question: Can I delete a threshold model along with every version it has?
  - id: GetThresholdModelById
    intent: Get the active version of a threshold model
    question: What is the currently published version of a threshold model?
  - id: CloneThresholdModelVersion
    intent: Clone a threshold version into a new model
    question: Can I copy an existing threshold model version into a brand-new model?
  - id: SignThresholdModelVersion
    intent: Approve or reject a threshold version
    question: How do I approve a draft threshold model version?
  phrasing_ops: 12
  slug: fenergo-thresholdmodel-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The TransactionAlertMetrics API from Fenergo — 1 operation(s) for transactionalertmetrics.
  name: Fenergo Transaction Alert Metrics API
  phrasing_intents:
  - id: postApiTransactionalertmetricsGettransactionalertcountsbydaterange
    intent: Get transaction alert counts by date range
    question: How many transaction alerts were raised in a date range?
  phrasing_ops: 1
  slug: fenergo-transactionalertmetrics-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The Transaction Observability endpoints monitor transactions ingested through the Transactions API. They allow you to monitor ingestion status, view daily success and failure metrics or investigate fa
  name: Fenergo Transactions API
  phrasing_intents:
  - id: transaction_ingestion_status_by_dates_api_v1_transactions_summary_get
    intent: Summarize transaction ingestion by date
    question: How many transaction requests were successful versus failed each day?
  - id: transaction_ingestion_status_by_modifications_api_v1_transactions_events_get
    intent: Get ingestion events for modifications
    question: What happened to the transactions I modified?
  - id: failed_modifications_per_date_api_v1_transactions_failed_modifications_get
    intent: List failed modifications for a date
    question: Which modifications failed on a given day?
  phrasing_ops: 3
  slug: fenergo-transactions-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The TransformerLibrary API from Fenergo — 3 operation(s) for transformerlibrary.
  name: Fenergo Transformer Library API
  phrasing_intents:
  - id: CreateTransformerLibraryDraft
    intent: Create a draft of a transformer library
    question: How do I start a new draft version of an existing transformer library?
  - id: GenerateTypesFromOpenApi
    intent: Generate TypeScript types from an OpenAPI spec
    question: Can I generate TypeScript type declarations from an OpenAPI specification?
  - id: FetchOpenApiSpec
    intent: Fetch an OpenAPI spec from a remote URL
    question: How do I pull an OpenAPI specification from a remote URL?
  phrasing_ops: 3
  slug: fenergo-transformerlibrary-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The UltimateBeneficialOwner API from Fenergo — 1 operation(s) for ultimatebeneficialowner.
  name: Fenergo Ultimate Beneficial Owner API
  phrasing_intents:
  - id: postApiUbo
    intent: Create a UBO discovery request (obsolete endpoint)
    question: Can I still use the older /api/ubo endpoint to discover ultimate beneficial owners?
  phrasing_ops: 1
  slug: fenergo-ultimatebeneficialowner-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The UnassignedTasks API from Fenergo — 3 operation(s) for unassignedtasks.
  name: Fenergo Unassigned Tasks API
  phrasing_intents:
  - id: GetUnassignedTasksDashboard
    intent: List unassigned tasks for a team
    question: Which unassigned tasks are waiting on a team?
  - id: GetUnassignedTasksDashboardPreview
    intent: Preview unassigned tasks for a team
    question: Can I preview unassigned tasks for a team before listing them?
  - id: GetUserUnassignedTasks
    intent: List my unassigned tasks
    question: What unassigned tasks are waiting on me?
  phrasing_ops: 3
  slug: fenergo-unassignedtasks-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The UnwrappingRequirementStatus API from Fenergo — 13 operation(s) for unwrappingrequirementstatus.
  name: Fenergo Unwrapping Requirement Status API
  phrasing_intents:
  - id: CreateUnwrappingRequirementStatusModel
    intent: Create an unwrapping requirement status (v1)
    question: How do I record the status of an ownership unwrapping requirement in the v1 API?
  - id: CreateSingleUnwrappingRequirementStatusModel
    intent: Create one unwrapping requirement status (v1)
    question: Can I create a single unwrapping requirement status that also creates its parent?
  - id: UpdateUnwrappingRequirementStatusModel
    intent: Update an unwrapping requirement status (v1)
    question: How do I update an existing unwrapping requirement status in the v1 API?
  - id: GetUnwrappingRequirementStatusModelById
    intent: Get an unwrapping requirement status by id (v1)
    question: How do I fetch one unwrapping requirement status by its id?
  - id: UpdateSingleUnwrappingRequirementStatusModel
    intent: Update one unwrapping requirement status
    question: How do I change a single unwrapping requirement's status?
  - id: MeasureCompleteness
    intent: Measure unwrapping requirement completeness (v1)
    question: How complete are the ownership and control unwrapping requirements?
  - id: InitiateMeasureCompleteness
    intent: Start an async unwrapping completeness check (v1)
    question: Can I kick off an asynchronous unwrapping requirement completeness calculation?
  - id: postApiV2UnwrappingRequirementStatus
    intent: Create an unwrapping requirement status (v2)
    question: How do I create an unwrapping requirement status with the v2 API?
  phrasing_ops: 14
  slug: fenergo-unwrappingrequirementstatus-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The User API from Fenergo — 10 operation(s) for user.
  name: Fenergo User API
  phrasing_intents:
  - id: GetAllUsers
    intent: List users (v1)
    question: How do I list all users in the v1 user API?
  - id: GetUserById
    intent: Get a user's profile (v1)
    question: How do I fetch one user's profile by id with the v1 API?
  - id: GetCurrentUserAuthorizationProfile
    intent: Get my authorization profile (v1)
    question: How do I see my own authorization profile with the v1 API?
  - id: GetUserAuthorizationProfileById
    intent: Get a user's authorization profile (v1)
    question: How do I get another user's authorization profile by id with the v1 API?
  - id: GetUserExtendedProfileById
    intent: Get an extended user profile (v1)
    question: How do I fetch a user's extended profile through the v1 endpoint?
  - id: getApiV2User
    intent: List users (v2)
    question: How do I list all users with the v2 user API?
  - id: getApiV2UserByIdProfile
    intent: Get a user's basic profile
    question: What does the v2 user profile include for a given user?
  - id: getApiV2UserAuthorizationProfile
    intent: Get the current user's authorization profile
    question: What teams and access layers is the signed-in user authorized for under the v2 profile endpoint?
  phrasing_ops: 10
  slug: fenergo-user-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The UserDashboards API from Fenergo — 5 operation(s) for userdashboards.
  name: Fenergo User Dashboards API
  phrasing_intents:
  - id: CreateUserDashboard
    intent: Create a personal dashboard
    question: How do I create my own personalised dashboard?
  - id: GetUserDashboards
    intent: List my saved dashboards
    question: Which dashboards have I saved?
  - id: UpdateUserDashboard
    intent: Update a personal dashboard
    question: Can I edit the dashboard I already saved?
  - id: DeleteUserDashboard
    intent: Delete a personal dashboard
    question: How do I delete a dashboard I saved?
  - id: ForkPublicDashboard
    intent: Copy a public dashboard
    question: Can I copy a public dashboard into my own?
  - id: ReorderUserDashboards
    intent: Reorder my personal dashboards
    question: Can I change the order of my saved dashboards?
  - id: RemovePersonaFromDashboard
    intent: Clear the persona on a dashboard
    question: Can I remove the persona association from a dashboard?
  phrasing_ops: 7
  slug: fenergo-userdashboards-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The UserJourneyDashboard API from Fenergo — 1 operation(s) for userjourneydashboard.
  name: Fenergo User Journey Dashboard API
  phrasing_intents:
  - id: GetUserJourneyDashboard
    intent: List tasks assigned to a user
    question: Which tasks are assigned to a particular user?
  phrasing_ops: 1
  slug: fenergo-userjourneydashboard-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The UserPreference API from Fenergo — 2 operation(s) for userpreference.
  name: Fenergo User Preference API
  phrasing_intents:
  - id: UpdateUserPreference
    intent: Set the user's language preference
    question: How do I change the language the logged-in user sees?
  - id: DeleteUserPreference
    intent: Reset the user's language preference
    question: How do I clear the language a user chose so they fall back to the tenant default?
  - id: GetUserPreference
    intent: Get the user's language preference
    question: What language has the current user selected?
  - id: UpdateUserPreferenceToSystemDefault
    intent: Set the user's language to the system default
    question: How do I make the user use the system language instead of their choice?
  phrasing_ops: 4
  slug: fenergo-userpreference-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The Users API from Fenergo — 7 operation(s) for users.
  name: Fenergo Users API
  phrasing_intents:
  - id: GetAllUsers
    intent: List users via SCIM /Users
    question: How do I list all users in my tenant with SCIM?
  - id: CreateUser
    intent: Create a user in the tenant
    question: How do I add a new user to my tenant?
  - id: SearchUsers
    intent: Search users with a POST search body
    question: Can I run a complex user search with a POST body instead of query parameters?
  - id: GetUserById
    intent: Get a user by SCIM ID
    question: How do I fetch one user's details by their SCIM ID?
  - id: DeleteUser
    intent: Delete a user by SCIM ID
    question: How do I delete a user by their SCIM ID?
  - id: UpdateUser
    intent: Replace a user's details
    question: How do I overwrite all of a user's details at once?
  - id: PatchUser
    intent: Patch a user's details
    question: How do I unlock a locked user with a PATCH request?
  - id: postApiUsers
    intent: Add a user to the tenant
    question: What happens if the person I'm onboarding already has an account in Fen-X Identity?
  phrasing_ops: 15
  slug: fenergo-users-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The ValidationRule API from Fenergo — 2 operation(s) for validationrule.
  name: Fenergo Validation Rule API
  phrasing_intents:
  - id: GetValidationRules
    intent: Get validation data by jurisdiction
    question: How do I get the validation requirements and data groups for a jurisdiction?
  - id: postApiV2ValidationRuleValidationRules
    intent: Get validation data by jurisdiction (v2)
    question: Can I fetch validation rules for jurisdictions through the v2 endpoint?
  phrasing_ops: 2
  slug: fenergo-validationrule-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The Verification API from Fenergo — 12 operation(s) for verification.
  name: Fenergo Verification API
  phrasing_intents:
  - id: InitiateVerification
    intent: Start a new identity verification
    question: How do I begin a new identity verification for a customer?
  - id: GetVerificationsByEntity
    intent: List verifications for an entity
    question: Which identity verifications exist for a customer or company?
  - id: DocumentIdvValidation
    intent: Record a document validation result
    question: How do I store the result of an identification document check?
  - id: FaceIdvSimilarity
    intent: Record face and document checks
    question: How do I store both a face similarity and document validation result?
  - id: UpdateIdentityVerificationResult
    intent: Update an existing identity verification result
    question: How do I change an identity verification result that already exists?
  - id: GetIdentityVerificationResult
    intent: Get an identity verification result
    question: What was the outcome of a completed identity verification journey?
  - id: postApiV2Verification
    intent: Start a verification via v2
    question: How do I start a verification with the v2 API?
  - id: getApiV2Verification
    intent: List verifications via v2
    question: Can I list verifications using the v2 API?
  phrasing_ops: 16
  slug: fenergo-verification-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The Webhooks API from Fenergo — 4 operation(s) for webhooks.
  name: Fenergo Webhooks API
  phrasing_intents:
  - id: ListWebhooks
    intent: List webhook configurations
    question: Which webhooks are configured for my tenant?
  - id: AddWebhook
    intent: Add a webhook
    question: How do I receive document creation events at my own URL?
  - id: DeleteWebhook
    intent: Delete a webhook
    question: How do I remove a webhook I no longer need?
  - id: UpdateWebhook
    intent: Update a webhook
    question: How do I change the URL a webhook posts to?
  - id: GetWebhook
    intent: Get a webhook configuration
    question: What URL and event types does a specific webhook use?
  - id: ListEventNotificationTypes
    intent: List available webhook event types
    question: Which event types can I subscribe a webhook to?
  - id: TestWebhook
    intent: Test a webhook's availability
    question: Is my webhook URL reachable before I start events?
  phrasing_ops: 7
  slug: fenergo-webhooks-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The Workspace API from Fenergo — 8 operation(s) for workspace.
  name: Fenergo Workspace API
  phrasing_intents:
  - id: CreateWorkspace
    intent: Create a workspace
    question: How do I create a new workspace for a policy?
  - id: UpdateWorkspace
    intent: Update a workspace
    question: Can I rename or change an existing workspace?
  - id: BulkDeleteWorkspaces
    intent: Soft delete workspaces in bulk
    question: Can I soft delete several workspaces at once?
  - id: UpdateCurrentUserWorkspace
    intent: Set the current workspace for the user
    question: How do I make a particular workspace my own?
  - id: ListAvailableWorkspaces
    intent: List workspaces available for a policy
    question: Which workspaces are available for a given policy?
  - id: ListWorkspaceChanges
    intent: List changes made in a workspace
    question: What changes have been made to a policy in a workspace?
  - id: ListActiveWorkspaces
    intent: List active workspaces
    question: Which workspaces exist in my tenant?
  - id: GetCurrentWorkspace
    intent: Get the user's current workspace
    question: Which workspace is my user set to?
  phrasing_ops: 8
  slug: fenergo-workspace-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The ESignature API from Fenergo — 4 operation(s) for esignature.
  name: Fenergo E Signature API
  phrasing_intents:
  - id: SendDocumentsForSignature
    intent: Send documents to an external eSignature provider
    question: How do I send documents out for electronic signature?
  - id: CancelESignature
    intent: Cancel an eSignature request
    question: Can I void an eSignature request and reset the status?
  - id: postApiV2Esignature
    intent: Send documents out for eSignature
    question: How do I send documents to an eSignature provider?
  - id: postApiV2EsignatureCancel
    intent: Cancel an eSignature request (v2)
    question: Can I cancel an eSignature request with the v2 endpoint?
  phrasing_ops: 4
  slug: fenergo-esignature-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The Bulk Actions API from Fenergo — 7 operation(s) for bulk actions.
  name: Fenergo Bulk Actions API
  phrasing_intents:
  - id: CreateBulkAction
    intent: Create a bulk action for tasks
    question: How do I create a bulk action that runs several tasks at once?
  - id: ExecuteBulkAction
    intent: Run a created bulk action
    question: How do I execute a bulk action I already created?
  - id: DismissBulkAction
    intent: Dismiss a bulk action
    question: How do I dismiss a bulk action I no longer need?
  - id: GetBulkAction
    intent: Get a bulk action
    question: What tasks and status does a bulk action contain?
  - id: GetBulkActionRequirements
    intent: Get what a bulk action needs before it runs
    question: What does a bulk action require before it can be executed?
  - id: GetActiveBulkAction
    intent: Check the active bulk action
    question: Is there an active bulk action request right now?
  - id: GetBulkActionResultsByActionId
    intent: Get the results of a bulk action
    question: Did my bulk action succeed for each task?
  phrasing_ops: 7
  slug: fenergo-bulk-actions-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The Bulk Load API from Fenergo — 12 operation(s) for bulk load.
  name: Fenergo Bulk Load API
  phrasing_intents:
  - id: CreateJob
    intent: Create a bulk load job
    question: How do I start a bulk load job for a data source?
  - id: GetAllJobs
    intent: List all bulk load jobs
    question: Which bulk load jobs have been run in my tenant?
  - id: CancelJob
    intent: Cancel a bulk load job
    question: How do I stop a bulk load job that is still running?
  - id: UpdateJob
    intent: Update a bulk load job
    question: Can I change the settings of a bulk load job after it is created?
  - id: GetJob
    intent: Get a bulk load job
    question: What is the status of a specific bulk load job?
  - id: SetJobUploadedBy
    intent: Set who uploaded a bulk load job
    question: How do I record who uploaded a bulk load job?
  - id: GenerateDataSourceUploadSignedUrl
    intent: Generate a signed URL to upload a data source
    question: How do I get a signed URL to upload a data source file?
  - id: GetDataSourceUploadSignedUrl
    intent: Get a signed URL to upload a data source (legacy)
    question: Is the old endpoint for getting a data source upload URL still available?
  phrasing_ops: 15
  slug: fenergo-bulk-load-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The Business Processes API from Fenergo — 1 operation(s) for business processes.
  name: Fenergo Business Processes API
  phrasing_intents:
  - id: ListBusinessProcessTypes
    intent: List business process types
    question: What business process types can I send events for?
  phrasing_ops: 1
  slug: fenergo-business-processes-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The Change Management API from Fenergo — 1 operation(s) for change management.
  name: Fenergo Change Management API
  phrasing_intents:
  - id: GetConflictsByTaskId
    intent: List conflicts on a change task
    question: What conflicts exist on a change management task?
  phrasing_ops: 1
  slug: fenergo-change-management-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The Data Deletion API from Fenergo — 3 operation(s) for data deletion.
  name: Fenergo Data Deletion API
  phrasing_intents:
  - id: DeleteEntityData
    intent: Delete data for an entity and jurisdiction
    question: How do I permanently delete data for a specific entity and jurisdiction?
  - id: MarkForDeletion
    intent: Mark an entity jurisdiction for deletion
    question: How do I mark an entity jurisdiction for deletion?
  - id: SetForDeletionProductDraft
    intent: Set a product draft for deletion
    question: How do I set a product draft for deletion?
  phrasing_ops: 3
  slug: fenergo-data-deletion-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The Data Source API from Fenergo — 1 operation(s) for data source.
  name: Fenergo Data Source API
  phrasing_intents:
  - id: GetDatasources
    intent: List document generation data sources
    question: Which data sources are configured for document generation in my tenant?
  phrasing_ops: 1
  slug: fenergo-data-source-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The Document Configuration API from Fenergo — 1 operation(s) for document configuration.
  name: Fenergo Document Configuration API
  phrasing_intents:
  - id: getApiConfiguration
    intent: Get the document configuration
    question: What document configuration is used for the UI?
  phrasing_ops: 1
  slug: fenergo-document-configuration-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The Document Model API from Fenergo — 58 operation(s) for document model.
  name: Fenergo Document Model API
  phrasing_intents:
  - id: UploadDocumentModel
    intent: Upload a document to a tenant
    question: How do I upload a file so it can be linked to a customer entity?
  - id: UpdateDocument
    intent: Update a document's metadata
    question: Can I change the metadata of a document that's already uploaded?
  - id: DeleteDocumentModel
    intent: Delete a document
    question: How do I delete a document record?
  - id: GetDocumentModelById
    intent: Get a document by id
    question: How do I fetch a document's metadata by its id?
  - id: UpdateRequirementIds
    intent: Link a document to new requirements
    question: Can I attach a document to different document requirements?
  - id: UpdateDocumentFile
    intent: Replace a document's file
    question: How do I upload a new version of a document's file?
  - id: UpdateDataKey
    intent: Update a document's requirement data key
    question: Can I change which requirement data key a document is linked to?
  - id: CreateDocumentModel
    intent: Create a document model and get an upload URL
    question: How do I create a document model and get a signed URL to upload the file?
  phrasing_ops: 63
  slug: fenergo-document-model-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The Email Template API from Fenergo — 2 operation(s) for email template.
  name: Fenergo Email Template API
  phrasing_intents:
  - id: AddEmailTemplate
    intent: Create an email template
    question: How do I add a new email template to my tenant?
  - id: GetEmailTemplates
    intent: List email templates
    question: Which email templates are available to my tenant?
  - id: UpdateEmailTemplate
    intent: Update an email template's content
    question: How do I change the subject and text of an existing email template?
  - id: GetEmailTemplateById
    intent: Get an email template
    question: How do I fetch one email template by its ID?
  phrasing_ops: 4
  slug: fenergo-email-template-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The Entity Report API from Fenergo — 4 operation(s) for entity report.
  name: Fenergo Entity Report API
  phrasing_intents:
  - id: GetEntityCreatedReport
    intent: List entities created in a date range
    question: Which entities were created within a date range?
  - id: GetEntityCreatedFileReport
    intent: Download a file of entities created in a date range
    question: Can I download a file of entities created in a date range?
  - id: GetEntityUpdatedReport
    intent: List entities updated in a date range
    question: Which entities were updated within a date range?
  - id: GetEntityUpdatedFileReport
    intent: Download a file of entities updated in a date range
    question: Can I download a file of entities updated in a date range?
  phrasing_ops: 4
  slug: fenergo-entity-report-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The Event Notifications API from Fenergo — 6 operation(s) for event notifications.
  name: Fenergo Event Notifications API
  phrasing_intents:
  - id: getV1ByFeedIdNext
    intent: Get the next batch of event notifications (v1)
    question: How do I fetch the next batch of event notifications from a feed using the v1 API?
  - id: postV1ByFeedIdByBatchIdComplete
    intent: Mark a v1 notification batch as complete
    question: How do I mark a v1 notification batch as completed?
  - id: DiscardAll
    intent: Discard all messages in a feed's queue
    question: How do I clear every pending notification from a feed's queue?
  - id: GetNext
    intent: Get the next batch of event notifications
    question: How do I fetch the next batch of event notifications for a feed?
  - id: ListEventNotificationTypes
    intent: List available event notification types
    question: What event notification types are available for my tenant?
  - id: postV2ByFeedIdByBatchIdComplete
    intent: Mark a v2 notification batch as complete
    question: How do I mark a v2 notification batch as completed?
  phrasing_ops: 6
  slug: fenergo-event-notifications-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The Event Types API from Fenergo — 2 operation(s) for event types.
  name: Fenergo Event Types API
  phrasing_intents:
  - id: ListEventTypes
    intent: List event types and subtypes
    question: Which event types and subtypes can my tenant send?
  - id: AddEventType
    intent: Add an event type and map its subtypes
    question: How do I add a new event type for my tenant?
  - id: UpdateEventType
    intent: Update an event type and its subtypes
    question: How do I change the subtypes an existing event type supports?
  - id: DeleteEventType
    intent: Delete an event type and its subtypes
    question: How do I remove an event type my tenant no longer sends?
  phrasing_ops: 4
  slug: fenergo-event-types-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The Global Settings API from Fenergo — 1 operation(s) for global settings.
  name: Fenergo Global Settings API
  phrasing_intents:
  - id: UpdateGlobalPortalTenantSettings
    intent: Update the portal tenant's global settings
    question: How do I change the global portal settings for my organization?
  - id: GetGlobalPortalTenantSettings
    intent: Get the portal tenant's global settings
    question: What are the global settings for my portal tenant?
  phrasing_ops: 2
  slug: fenergo-global-settings-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The Legal Hold API from Fenergo — 4 operation(s) for legal hold.
  name: Fenergo Legal Hold API
  phrasing_intents:
  - id: GetLegalHoldById
    intent: Get a legal hold on an entity
    question: Is there an active or expired legal hold on a specific entity?
  - id: GetLegalHoldStatusById
    intent: Check the status of a legal hold
    question: Is a particular legal hold still active or has it expired?
  - id: GetActiveLegalHolds
    intent: List a tenant's active legal holds
    question: Which entities are under legal hold right now?
  - id: GetExpiredLegalHolds
    intent: List a tenant's expired legal holds
    question: What legal holds have already expired?
  phrasing_ops: 4
  slug: fenergo-legal-hold-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The Ongoing Screening API from Fenergo — 3 operation(s) for ongoing screening.
  name: Fenergo Ongoing Screening API
  phrasing_intents:
  - id: CreateUnsubscribeBatch
    intent: Start an ongoing screening unsubscribe batch
    question: How do I stop ongoing screening for an entity in a journey?
  - id: UpdateUnsubscribeBatchEntities
    intent: Update an existing ongoing screening unsubscribe batch
    question: Can I add more entities to an existing unsubscribe batch?
  - id: GetUnsubscribeBatchByEntityIdAndJourneyId
    intent: Get an ongoing screening unsubscribe batch
    question: Is there an ongoing screening unsubscribe batch for this entity and journey?
  phrasing_ops: 3
  slug: fenergo-ongoing-screening-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The Query Definition API from Fenergo — 2 operation(s) for query definition.
  name: Fenergo Query Definition API
  phrasing_intents:
  - id: GetAllQueryDefinitions
    intent: List stored query definitions
    question: What query definitions have been saved for a tenant?
  - id: GetQueryDefinitionById
    intent: Get one stored query definition
    question: What does a specific saved query definition contain?
  phrasing_ops: 2
  slug: fenergo-query-definition-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The Reference Data API from Fenergo — 10 operation(s) for reference data.
  name: Fenergo Reference Data API
  phrasing_intents:
  - id: GetReferenceData
    intent: Get authorization reference data (v1)
    question: What authorization reference data does the v1 API return?
  - id: GetUsersNames
    intent: List user names (v1)
    question: Which users exist in the v1 reference data?
  - id: GetTeamsNames
    intent: List team names (v1)
    question: What teams are defined in the v1 reference data?
  - id: GetTeamWithUsersById
    intent: Get a team with its users (v1)
    question: Which users belong to a specific team in the v1 API?
  - id: GetAccessLayersLight
    intent: List access layers (v1)
    question: What access layers exist in the v1 reference data?
  - id: getApiV2ReferenceData
    intent: Get authorization reference data (v2)
    question: What authorization reference data does the v2 API return?
  - id: getApiV2ReferenceDataUsers
    intent: List user names (v2)
    question: Which users exist in the v2 reference data?
  - id: getApiV2ReferenceDataTeams
    intent: List team names (v2)
    question: What teams are defined in the v2 reference data?
  phrasing_ops: 10
  slug: fenergo-reference-data-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The Related Data API from Fenergo — 7 operation(s) for related data.
  name: Fenergo Related Data API
  phrasing_intents:
  - id: DeleteRelatedOutreachData
    intent: Delete related outreach data (v1)
    question: How do I remove an outreach related data record in the v1 API?
  - id: UpdateRelatedOutreachData
    intent: Update related outreach data (v1)
    question: How do I edit an existing outreach related data record in the v1 API?
  - id: CreateRelatedOutreachData
    intent: Create related outreach data (v1)
    question: How do I add related outreach data for a journey in the v1 API?
  - id: ClearOutreachRelatedData
    intent: Clear all related outreach data (v1)
    question: How do I permanently delete every outreach related data record for a journey in the v1 API?
  - id: UpdateRelatedOutreachDataV2
    intent: Update outreach related data on a journey (v2)
    question: Can I change an existing related data record on a journey using the v2 API?
  - id: deleteApiV2RelatedDataByIdJourneyByJourneyId
    intent: Delete related outreach data
    question: How do I remove related data from a journey?
  - id: postApiV2RelatedDataByJourneyId
    intent: Create related outreach data
    question: How do I add related outreach data to a journey?
  - id: deleteApiV2RelatedDataClearJourneyByJourneyId
    intent: Permanently delete all related outreach data
    question: How do I permanently wipe all related outreach data from a journey?
  phrasing_ops: 9
  slug: fenergo-related-data-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The Resource Types API from Fenergo — 2 operation(s) for resource types.
  name: Fenergo Resource Types API
  phrasing_intents:
  - id: GetAllResourceTypes
    intent: List SCIM resource types
    question: Which resource types does SCIM support for provisioning users and groups?
  - id: GetResourceTypeById
    intent: Get a SCIM resource type
    question: What attributes does a specific SCIM resource type define?
  phrasing_ops: 2
  slug: fenergo-resource-types-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The Risk Assessment API from Fenergo — 5 operation(s) for risk assessment.
  name: Fenergo Risk Assessment API
  phrasing_intents:
  - id: RiskAssessment
    intent: Calculate a risk assessment
    question: How do I calculate a risk score for a customer or transaction?
  - id: GetRiskAssessmentByTaskId
    intent: Get a risk assessment by task id
    question: How do I fetch a risk assessment that was generated by a task?
  - id: GetRiskAssessments
    intent: Get risk assessments for several tasks
    question: Can I fetch risk assessments for many tasks in one call?
  - id: GetRiskAssessmentsForRelatedParties
    intent: Get risk assessments for related parties
    question: How do I get risk scores for a customer's related parties?
  - id: GetRiskAssessmentDetailsForRelatedParty
    intent: Get one related party's risk assessment
    question: What is the risk score for one specific related party?
  phrasing_ops: 5
  slug: fenergo-risk-assessment-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The Service Provider Config API from Fenergo — 1 operation(s) for service provider config.
  name: Fenergo Service Provider Config API
  phrasing_intents:
  - id: GetServiceProviderConfig
    intent: Get the SCIM service provider config
    question: What SCIM configuration does my identity provider use?
  phrasing_ops: 1
  slug: fenergo-service-provider-config-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The Start Flow API from Fenergo — 1 operation(s) for start flow.
  name: Fenergo Start Flow API
  phrasing_intents:
  - id: StartIntegrationFlow
    intent: Start an integration flow
    question: How do I kick off an integration flow from an external system?
  phrasing_ops: 1
  slug: fenergo-start-flow-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The User Settings API from Fenergo — 6 operation(s) for user settings.
  name: Fenergo User Settings API
  phrasing_intents:
  - id: SaveUserViewSelection
    intent: Save which dashboard view a user sees
    question: How do I save the user's selected dashboard view?
  - id: SaveActiveFilterSet
    intent: Save the user's active filter set
    question: How do I save which filter set a user has selected?
  - id: CreateFilterSet
    intent: Save a new filter set for a user
    question: How do I save a new filter set for a user?
  - id: DeleteFilterSet
    intent: Delete a filter set
    question: How do I delete a saved filter set?
  - id: UpdateFilterSet
    intent: Update an existing filter set
    question: How do I change an existing filter set?
  - id: GetJourneyDashboardFilterSetsForUser
    intent: Get saved journey dashboard filter sets
    question: Which saved filters does the journey dashboard use for me?
  - id: GetTaskDashboardFilterSetsForUser
    intent: Get saved task dashboard filter sets
    question: What filters are saved on my task dashboard?
  phrasing_ops: 7
  slug: fenergo-user-settings-api
- baseURL: https://api.fenergox.com/advanceddashboardcommand
  baseurl_source: declared
  description: The User Tasks API from Fenergo — 2 operation(s) for user tasks.
  name: Fenergo User Tasks API
  phrasing_intents:
  - id: SetIsFavouriteFlag
    intent: Mark a user task as a favourite
    question: How do I star a user task so it shows up first?
  - id: BulkSetIsFavouriteFlag
    intent: Mark several user tasks as favourites
    question: Can I star many user tasks at once?
  phrasing_ops: 2
  slug: fenergo-user-tasks-api
artifact_total: 297
asyncapis:
- description: ''
  name: Fenergo Event Notifications Webhooks
  slug: fenergo-event-notifications-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/fenergo/finops/fenergo-finops.yml
  title: ''
  type: FinOps
  url: finops/fenergo-finops.yml
- group: other
  href: https://artifacts.apis.io/fenergo/capabilities/fenergo-capability-edges.yml
  title: Fenergo Business Capability Map
  type: CapabilityMap
  url: capabilities/fenergo-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.fenergo.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.fenergox.com/developer-hub/the-fenergo-saas-platform/introduction
- group: docs
  title: ''
  type: Documentation
  url: https://docs.fenergox.com/api-docs/fenergo-saas-api-specifications/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://docs.fenergox.com/developer-hub/api-overview/api-catalogue
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.fenergox.com/api-docs/getting-started-with-apis
- group: start
  title: ''
  type: Quickstart
  url: https://docs.fenergox.com/developer-hub/api-overview/api-quick-reference
- group: auth
  href: https://artifacts.apis.io/fenergo/authentication/fenergo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fenergo-authentication.yml
- group: auth
  href: https://artifacts.apis.io/fenergo/scopes/fenergo-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/fenergo-scopes.yml
- group: design
  href: https://artifacts.apis.io/fenergo/conventions/fenergo-conventions.yml
  title: ''
  type: Conventions
  url: conventions/fenergo-conventions.yml
- group: design
  href: https://artifacts.apis.io/fenergo/errors/fenergo-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fenergo-problem-types.yml
- group: design
  href: https://artifacts.apis.io/fenergo/lifecycle/fenergo-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/fenergo-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.fenergox.com/notice-of-change
- group: operate
  href: https://artifacts.apis.io/fenergo/changelog/fenergo-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/fenergo-changelog.yml
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://docs.fenergox.com/release-notes/api-changelog
- group: design
  href: https://artifacts.apis.io/fenergo/conformance/fenergo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fenergo-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.fenergo.com/trust-and-security
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.fenergo.com/
- group: auth
  href: https://artifacts.apis.io/fenergo/security/fenergo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fenergo-domain-security.yml
- group: design
  href: https://artifacts.apis.io/fenergo/data-model/fenergo-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fenergo-data-model.yml
- group: operate
  href: https://artifacts.apis.io/fenergo/rate-limits/fenergo-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/fenergo-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/fenergo/plans/fenergo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fenergo-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/fenergo/packages/fenergo-packages.yml
  title: ''
  type: Packages
  url: packages/fenergo-packages.yml
- group: agent
  href: https://artifacts.apis.io/fenergo/well-known/fenergo-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fenergo-well-known.yml
- group: agent
  href: https://artifacts.apis.io/fenergo/llms/fenergo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fenergo-llms.txt
- group: agent
  href: https://artifacts.apis.io/fenergo/mcp/fenergo-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/fenergo-mcp.yml
- group: agent
  href: https://artifacts.apis.io/fenergo/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/fenergo/asyncapi/fenergo-event-notifications-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/fenergo-event-notifications-webhooks.yml
- group: build
  title: ''
  type: Postman
  url: https://docs.fenergox.com/assets/files/getting-started-postman-collection-d4eadd0f784fea4a7ffc15b8cf5f3ba2.json
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Fenergo
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/fenergo
- group: company
  title: ''
  type: Blog
  url: https://resources.fenergo.com/
- group: company
  title: ''
  type: Blog
  url: https://docs.fenergox.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.fenergo.com/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.fenergo.com/privacy-policy
- group: build
  title: ''
  type: Integrations
  url: https://www.fenergo.com/integrations
- group: auth
  href: https://artifacts.apis.io/fenergo/security/fenergo-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/fenergo-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/fenergo/security/fenergo-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/fenergo-trust-center.yml
- group: other
  href: https://artifacts.apis.io/fenergo/overlays/fenergo-advanceddashboardquery-v1-0-0-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/fenergo-advanceddashboardquery-v1-0-0-overlay.yaml
- group: other
  href: https://artifacts.apis.io/fenergo/overlays/fenergo-associationquery-v1-0-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/fenergo-associationquery-v1-0-overlay.yaml
- group: other
  href: https://artifacts.apis.io/fenergo/overlays/fenergo-creditscreeningquery-v1-0-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/fenergo-creditscreeningquery-v1-0-overlay.yaml
- group: other
  href: https://artifacts.apis.io/fenergo/overlays/fenergo-dataprotectioncommand-v1-0-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/fenergo-dataprotectioncommand-v1-0-overlay.yaml
- group: other
  href: https://artifacts.apis.io/fenergo/overlays/fenergo-digitalidvcommand-v1-0-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/fenergo-digitalidvcommand-v1-0-overlay.yaml
- group: other
  href: https://artifacts.apis.io/fenergo/overlays/fenergo-digitalidvcommand-v2-0-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/fenergo-digitalidvcommand-v2-0-overlay.yaml
- group: other
  href: https://artifacts.apis.io/fenergo/overlays/fenergo-docgencommand-v1-0-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/fenergo-docgencommand-v1-0-overlay.yaml
- group: other
  href: https://artifacts.apis.io/fenergo/overlays/fenergo-documentmanagementcommand-v1-0-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/fenergo-documentmanagementcommand-v1-0-overlay.yaml
- group: other
  href: https://artifacts.apis.io/fenergo/overlays/fenergo-documentmanagementcommand-v2-0-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/fenergo-documentmanagementcommand-v2-0-overlay.yaml
- group: other
  href: https://artifacts.apis.io/fenergo/overlays/fenergo-documentmanagementquery-v1-0-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/fenergo-documentmanagementquery-v1-0-overlay.yaml
- group: other
  href: https://artifacts.apis.io/fenergo/overlays/fenergo-entitydataquery-v2-0-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/fenergo-entitydataquery-v2-0-overlay.yaml
- group: other
  href: https://artifacts.apis.io/fenergo/overlays/fenergo-externaldatacommand-v1-0-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/fenergo-externaldatacommand-v1-0-overlay.yaml
- group: other
  href: https://artifacts.apis.io/fenergo/overlays/fenergo-financialanalysiscommand-v1-0-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/fenergo-financialanalysiscommand-v1-0-overlay.yaml
- group: other
  href: https://artifacts.apis.io/fenergo/overlays/fenergo-financialanalysisquery-v1-0-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/fenergo-financialanalysisquery-v1-0-overlay.yaml
- group: other
  href: https://artifacts.apis.io/fenergo/overlays/fenergo-integrationcore-v1-0-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/fenergo-integrationcore-v1-0-overlay.yaml
- group: other
  href: https://artifacts.apis.io/fenergo/overlays/fenergo-journeycommand-v1-0-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/fenergo-journeycommand-v1-0-overlay.yaml
- group: other
  href: https://artifacts.apis.io/fenergo/overlays/fenergo-policycommand-v1-0-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/fenergo-policycommand-v1-0-overlay.yaml
- group: other
  href: https://artifacts.apis.io/fenergo/overlays/fenergo-policycommand-v2-0-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/fenergo-policycommand-v2-0-overlay.yaml
- group: other
  href: https://artifacts.apis.io/fenergo/overlays/fenergo-policyquery-v4-0-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/fenergo-policyquery-v4-0-overlay.yaml
- group: other
  href: https://artifacts.apis.io/fenergo/overlays/fenergo-reportscommand-v2-0-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/fenergo-reportscommand-v2-0-overlay.yaml
- group: other
  href: https://artifacts.apis.io/fenergo/overlays/fenergo-reviewcommand-v1-0-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/fenergo-reviewcommand-v1-0-overlay.yaml
- group: other
  href: https://artifacts.apis.io/fenergo/overlays/fenergo-riskcommand-v1-0-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/fenergo-riskcommand-v1-0-overlay.yaml
- group: other
  href: https://artifacts.apis.io/fenergo/overlays/fenergo-screeningcommand-v2-0-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/fenergo-screeningcommand-v2-0-overlay.yaml
- group: other
  href: https://artifacts.apis.io/fenergo/overlays/fenergo-screeningcommand-v3-0-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/fenergo-screeningcommand-v3-0-overlay.yaml
- group: other
  href: https://artifacts.apis.io/fenergo/overlays/fenergo-screeningquery-v4-0-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/fenergo-screeningquery-v4-0-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/fenergo/skills/fenergo-authenticate-and-read-entity.md
  title: ''
  type: AgentSkill
  url: skills/fenergo-authenticate-and-read-entity.md
- group: agent
  href: https://artifacts.apis.io/fenergo/skills/fenergo-create-entity-draft-and-verify.md
  title: ''
  type: AgentSkill
  url: skills/fenergo-create-entity-draft-and-verify.md
- group: agent
  href: https://artifacts.apis.io/fenergo/skills/fenergo-scim-user-provisioning.md
  title: ''
  type: AgentSkill
  url: skills/fenergo-scim-user-provisioning.md
- group: agent
  href: https://artifacts.apis.io/fenergo/skills/fenergo-screening-batch.md
  title: ''
  type: AgentSkill
  url: skills/fenergo-screening-batch.md
- group: agent
  href: https://artifacts.apis.io/fenergo/skills/fenergo-webhooks-and-events.md
  title: ''
  type: AgentSkill
  url: skills/fenergo-webhooks-and-events.md
- group: docs
  title: ''
  type: GraphQL
  url: https://docs.fenergox.com/developer-hub/data-extraction/supergraph-query-overview
- group: docs
  title: ''
  type: Documentation
  url: https://docs.fenergox.com/developer-hub/event-notifications/event-registry
- group: operate
  href: https://artifacts.apis.io/fenergo/deprecation/fenergo-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/fenergo-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/fenergo/privacy/fenergo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/fenergo-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/fenergo/compliance/fenergo-compliance.yml
  title: ''
  type: Attestations
  url: compliance/fenergo-compliance.yml
created: '2025-05-02'
description: Fenergo is an Irish-headquartered financial-services SaaS vendor whose Fen-X platform delivers Client Lifecycle Management (CLM), Know Your Customer (KYC), AML screening, client onboarding, transaction monitoring and regulatory compliance to banks, asset managers and financial institutions. The platform is API-first and built on CQRS with event sourcing, so nearly every domain ships a separate Command (write) and Query (read) REST API. Fenergo publishes 145 OpenAPI 3.0/3.1 contracts covering Entity Data, Journey, Policy, Risk, Screening, Associations, Documents, Document Generation, Product, Deals, Collateral, Financial Analysis, Credit Screening, Data Migration, ETL, Bulk Load, Audit, Authorization, Identity, SCIM 2.0, Data Protection, Event Ingress, Event Notifications, Webhooks, Portal, Reporting, Dashboards, Digital IDV, Digital Agents and Transaction Monitoring. Authentication is OAuth 2.0 / OpenID Connect client-credentials against a Duende Identity Server, with mTLS available
  and 105 published granular fenx.* scopes.
finops:
- has_sources: true
  method: derived
  name: Fenergo Finops
  primary_unit: ''
  service_category: ''
  slug: fenergo-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/fenergo.png
layout: provider
mcp_servers:
- description: MCP server requiring OAuth; 10 tools listed. A candidate, not confirmed as published by the provider.
  name: Fenergo MCP Server
  slug: fenergo-mcp-yml
modified: '2026-09-09'
name: Fenergo
nav: Providers
network: true
overview: 'Fenergo publishes 145 API contracts, indexed on the [APIs.io](https://apis.io/) network as 281 APIs, including Acceptable Document API, Access Layer API, Adapter Mock API, and 278 more. Tagged areas include Compliance, Financial Services, KYC, AML, and Onboarding.


  The Fenergo catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Fenergo''s developer surface includes documentation, API reference, getting-started guide, quickstart, authentication, changelog, release notes, and 67 more developer resources.'
plans:
- name: Fenergo Plans Pricing
  plan_count: 0
  slug: fenergo-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 25
  name: Fenergo Rate Limits
  slug: fenergo-rate-limits
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Fenergo API Rules
  rule_count: 63
  severity_counts:
    error: 30
    hint: 0
    info: 4
    warn: 29
  slug: fenergo-rules
scopes:
- name: Fenergo Scopes
  scope_count: 105
  slug: fenergo-scopes
  summary_line: 105 scopes · clientCredentials/authorizationCode/external-token-exchange
score:
  band: strong
  composite: 64.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.9
      facet: regulatory
      mean: 15.1
      score: 41.1
      weight: 0.15
    - against: peer mean
      contribution: 5.4
      facet: upsert
      mean: 7.06
      score: 61.1
      weight: 0.1
    base: 55.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.66
  coverage:
    artifact_dirs: 36
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 31.8
    contract_quality: 61.5
    developer_ergonomics: 62.2
    discoverability: 78.6
    operational_transparency: 76.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - ireland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 64.7
  provenance:
    conformance: first-party
    contracts:
      callable: 4.7
      derived: 0
      marker_coverage: 0.0
      total: 281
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
    score: 41.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 61.1
screenshot: https://apis.io/screenshots/fenergo/fenergo-2026-06-20T181135.png
security:
- kind: authentication
  name: Fenergo Authentication
  slug: fenergo-authentication
  summary_line: oauth2/openIdConnect/apiKey/http/mutualTLS · 3 schemes
- kind: domain-security
  name: Fenergo Domain Security
  slug: fenergo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Fenergo Vulnerability Disclosure
  slug: fenergo-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: Fenergo Trust Center
  slug: fenergo-trust-center
  summary_line: ISO/IEC 27001:2022, SOC 2 Type II (SSAE 18)
skill_count: 5
skills:
- name: Authenticate and read a Fenergo legal entity
  slug: fenergo-authenticate-and-read-entity
  url: https://artifacts.apis.io/fenergo/skills/fenergo-authenticate-and-read-entity.md
- name: Create, update and verify a Fenergo entity draft
  slug: fenergo-create-entity-draft-and-verify
  url: https://artifacts.apis.io/fenergo/skills/fenergo-create-entity-draft-and-verify.md
- name: Provision Fen-X users with SCIM 2.0
  slug: fenergo-scim-user-provisioning
  url: https://artifacts.apis.io/fenergo/skills/fenergo-scim-user-provisioning.md
- name: Run and resolve a Fenergo AML screening batch
  slug: fenergo-screening-batch
  url: https://artifacts.apis.io/fenergo/skills/fenergo-screening-batch.md
- name: Subscribe to Fenergo events by webhook or polling
  slug: fenergo-webhooks-and-events
  url: https://artifacts.apis.io/fenergo/skills/fenergo-webhooks-and-events.md
slug: fenergo
tags:
- Compliance
- Financial Services
- KYC
- AML
- Onboarding
- Client Lifecycle Management
- Transaction Monitoring
- Screening
- Risk Management
- RegTech
- Software-as-a-Service
- Identity
website: https://www.fenergo.com/
---
