---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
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
    openapi_examples: verified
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 187
  human_in_the_loop: 1
  name: ConfigHub Agentic Access
  operation_count: 310
  slug: confighub-agentic-access
  summary_line: 310 operations · 187 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://hub.confighub.com/api
  baseurl_source: declared
  description: The Attest API from ConfigHub — 1 operation(s) for attest.
  name: ConfigHub Attest API
  phrasing_intents:
  - id: Attest
    intent: Record an attestation across spaces
    question: How do I record an attestation for a unit revision in a space?
  phrasing_ops: 1
  slug: confighub-attest-api
- baseURL: https://hub.confighub.com/api
  baseurl_source: declared
  description: The Attestation API from ConfigHub — 3 operation(s) for attestation.
  name: ConfigHub Attestation API
  phrasing_intents:
  - id: ListAllAttestations
    intent: List attestation records across the organization
    question: Which attestation records exist across all spaces in my organization?
  - id: ListExtendedAttestations
    intent: List attestation records in a space
    question: What attestation records cover my units in a specific space?
  - id: CreateAttestation
    intent: Record an attestation for a unit revision
    question: How do I attest that a unit revision meets a claim?
  - id: GetExtendedAttestation
    intent: Get an attestation record
    question: What does a specific attestation record cover?
  phrasing_ops: 4
  slug: confighub-attestation-api
- baseURL: https://hub.confighub.com/api
  baseurl_source: declared
  description: The Attribute API from ConfigHub — 5 operation(s) for attribute.
  name: ConfigHub Attribute API
  phrasing_intents:
  - id: BulkDeleteAttributes
    intent: Delete attributes in bulk
    question: How do I delete several attributes at once?
  - id: ListAllAttributes
    intent: List attributes across all spaces
    question: Which attributes exist across my whole organization?
  - id: BulkPatchAttributes
    intent: Patch many attributes at once
    question: How can I change the data type of several attributes in one request?
  - id: BulkCreateAttributes
    intent: Clone attributes into spaces
    question: How do I copy attributes from one space into several other spaces?
  - id: BulkMoveAttributes
    intent: Move attributes to another space
    question: How do I move several attributes into a different space?
  - id: ListAttributes
    intent: List attributes in a space
    question: What attributes are defined in one space?
  - id: CreateAttribute
    intent: Create an attribute in a space
    question: How do I add a new attribute to a space?
  - id: DeleteAttribute
    intent: Delete an attribute
    question: How do I delete an attribute from a space?
  phrasing_ops: 13
  slug: confighub-attribute-api
- baseURL: https://hub.confighub.com/api
  baseurl_source: declared
  description: The BridgeWorker API from ConfigHub — 5 operation(s) for bridgeworker.
  name: ConfigHub Bridge Worker API
  phrasing_intents:
  - id: BulkDeleteBridgeWorkers
    intent: Delete several bridge workers at once
    question: How do I delete multiple bridge workers in one request?
  - id: ListAllBridgeWorkers
    intent: List bridge workers across the organization
    question: Which bridge workers exist across all spaces in my organization?
  - id: BulkPatchBridgeWorkers
    intent: Patch several bridge workers at once
    question: How do I rename or relabel many bridge workers in one request?
  - id: UserCreateActionResult
    intent: Record a bridge worker's action result
    question: How does a bridge worker report the outcome of an action it executed?
  - id: ListBridgeWorkers
    intent: List bridge workers in a space
    question: Which bridge workers are registered in a particular space?
  - id: CreateBridgeWorker
    intent: Create a bridge worker in a space
    question: How do I register a new bridge worker in a space?
  - id: DeleteBridgeWorker
    intent: Delete a bridge worker
    question: How do I delete one bridge worker from a space?
  - id: GetBridgeWorker
    intent: Get a bridge worker in a space
    question: What details are stored for one bridge worker?
  phrasing_ops: 11
  slug: confighub-bridgeworker-api
- baseURL: https://hub.confighub.com/api
  baseurl_source: declared
  description: The BridgeWorkerStatus API from ConfigHub — 2 operation(s) for bridgeworkerstatus.
  name: ConfigHub Bridge Worker Status API
  phrasing_intents:
  - id: ListBridgeWorkerStatuses
    intent: List a bridge worker's status history
    question: What status entries has a bridge worker recorded over time?
  - id: GetBridgeWorkerStatus
    intent: Get one bridge worker status entry
    question: How do I read a single status entry of a bridge worker?
  phrasing_ops: 2
  slug: confighub-bridgeworkerstatus-api
- baseURL: https://hub.confighub.com/api
  baseurl_source: declared
  description: The BrowserSession API from ConfigHub — 1 operation(s) for browsersession.
  name: ConfigHub Browser Session API
  phrasing_intents:
  - id: CreateBrowserSession
    intent: Create a browser login link
    question: How do I sign a user into the browser app without an identity provider?
  phrasing_ops: 1
  slug: confighub-browsersession-api
- baseURL: https://hub.confighub.com/api
  baseurl_source: declared
  description: The ChangeOrder API from ConfigHub — 5 operation(s) for changeorder.
  name: ConfigHub Change Order API
  phrasing_intents:
  - id: BulkDeleteChangeOrders
    intent: Delete multiple change orders
    question: How do I delete a batch of change orders at once?
  - id: ListAllChangeOrders
    intent: List change orders across all spaces
    question: Which change orders exist across my whole organization?
  - id: BulkPatchChangeOrders
    intent: Patch multiple change orders
    question: How do I change labels on many change orders in one request?
  - id: BulkCreateChangeOrders
    intent: Clone multiple change orders
    question: How do I clone a batch of change orders into new spaces?
  - id: BulkRefreshChangeOrderStages
    intent: Refresh the stage of many change orders
    question: How do I recalculate the stage of several change orders at once?
  - id: ListChangeOrders
    intent: List change orders in a space
    question: What change orders are in a particular space?
  - id: CreateChangeOrder
    intent: Create a change order in a space
    question: How do I create a change order that promotes a release into a space?
  - id: DeleteChangeOrder
    intent: Delete a change order
    question: How do I delete a change order from a space?
  phrasing_ops: 12
  slug: confighub-changeorder-api
- baseURL: https://hub.confighub.com/api
  baseurl_source: declared
  description: The ChangeSet API from ConfigHub — 4 operation(s) for changeset.
  name: ConfigHub Change Set API
  phrasing_intents:
  - id: BulkDeleteChangeSets
    intent: Delete several change sets at once
    question: How do I remove a batch of change sets in one request?
  - id: ListAllChangeSets
    intent: List change sets across all spaces
    question: Which change sets exist across every space in my organization?
  - id: BulkPatchChangeSets
    intent: Patch several change sets at once
    question: Can I update labels on many change sets in one call?
  - id: BulkCreateChangeSets
    intent: Clone several change sets at once
    question: How do I copy a batch of change sets into a new space?
  - id: BulkMoveChangeSets
    intent: Move several change sets to another space
    question: How do I move a batch of change sets to a different space?
  - id: ListChangeSets
    intent: List change sets in a space
    question: What change sets exist in one space?
  - id: CreateChangeSet
    intent: Create a change set in a space
    question: How do I open a new change set in a space?
  - id: DeleteChangeSet
    intent: Delete a change set
    question: How do I delete a single change set?
  phrasing_ops: 11
  slug: confighub-changeset-api
- baseURL: https://hub.confighub.com/api
  baseurl_source: declared
  description: The ChangeWorkflow API from ConfigHub — 5 operation(s) for changeworkflow.
  name: ConfigHub Change Workflow API
  phrasing_intents:
  - id: BulkDeleteChangeWorkflows
    intent: Delete several change workflows
    question: How do I delete a batch of change workflows?
  - id: ListAllChangeWorkflows
    intent: List change workflows across all spaces
    question: Which change workflows exist across my whole organization?
  - id: BulkPatchChangeWorkflows
    intent: Patch several change workflows
    question: How do I update many change workflows in one request?
  - id: BulkCreateChangeWorkflows
    intent: Clone or bulk create change workflows
    question: How do I clone several change workflows at once?
  - id: BulkMoveChangeWorkflows
    intent: Move change workflows to another space
    question: How do I move several change workflows into a different space?
  - id: ListChangeWorkflows
    intent: List change workflows in a space
    question: What change workflows exist in one space?
  - id: CreateChangeWorkflow
    intent: Create a change workflow in a space
    question: How do I create a change workflow in a space?
  - id: DeleteChangeWorkflow
    intent: Delete a change workflow
    question: How do I delete a change workflow?
  phrasing_ops: 13
  slug: confighub-changeworkflow-api
- baseURL: https://hub.confighub.com/api
  baseurl_source: declared
  description: The Channel API from ConfigHub — 7 operation(s) for channel.
  name: ConfigHub Channel API
  phrasing_intents:
  - id: BulkDeleteChannels
    intent: Delete several channels at once
    question: Can I delete a batch of channels that match a filter?
  - id: ListAllChannels
    intent: List channels across all spaces
    question: Which channels exist across every space in my organization?
  - id: BulkPatchChannels
    intent: Patch several channels at once
    question: How do I update labels on many channels in one request?
  - id: BulkCreateChannels
    intent: Clone or bulk create channels
    question: How do I clone several channels into a new space at once?
  - id: BulkMoveChannels
    intent: Move channels to another space
    question: How do I move several channels to a different space?
  - id: ListChannels
    intent: List channels in a space
    question: What channels live in a particular space?
  - id: CreateChannel
    intent: Create a channel in a space
    question: How do I create a new channel in a space?
  - id: DeleteChannel
    intent: Delete a channel
    question: How do I delete a single channel?
  phrasing_ops: 16
  slug: confighub-channel-api
- baseURL: https://hub.confighub.com/api
  baseurl_source: declared
  description: The CommandRun API from ConfigHub — 5 operation(s) for commandrun.
  name: ConfigHub Command Run API
  phrasing_intents:
  - id: ListAllCommandRuns
    intent: List command runs across the organization
    question: Which command runs have been run across my whole organization?
  - id: ReportCommandRunResult
    intent: Report a command run's result
    question: How does a channel report that a command run failed?
  - id: ListCommandRuns
    intent: List command runs in a space
    question: What command runs have been run in one space?
  - id: CreateCommandRun
    intent: Run a command on a channel
    question: How do I run a command on a channel in a space?
  - id: GetCommandRun
    intent: Get a command run
    question: What is the status of a command run I started?
  - id: CancelCommandRun
    intent: Cancel a pending command run
    question: How do I cancel a command run that hasn't been delivered yet?
  phrasing_ops: 6
  slug: confighub-commandrun-api
- baseURL: https://hub.confighub.com/api
  baseurl_source: declared
  description: The Component API from ConfigHub — 4 operation(s) for component.
  name: ConfigHub Component API
  phrasing_intents:
  - id: BulkDeleteComponents
    intent: Delete many components at once
    question: How do I delete a batch of components that match a filter?
  - id: BulkPatchComponents
    intent: Patch many components at once
    question: Can I change the display name of several components in one request?
  - id: ListComponents
    intent: List components
    question: What components exist in my organization?
  - id: CreateComponent
    intent: Create a component
    question: How do I create a new component with a backing unit?
  - id: DeleteComponent
    intent: Delete a component
    question: How do I delete a single component?
  - id: GetComponent
    intent: Get a component
    question: What are the details of one component?
  - id: PatchComponent
    intent: Patch a component's fields
    question: Can I rename a component without resending all its fields?
  - id: UpdateComponent
    intent: Replace a component's details
    question: How do I fully replace a component's display name and labels?
  phrasing_ops: 10
  slug: confighub-component-api
- baseURL: https://hub.confighub.com/api
  baseurl_source: declared
  description: The DeclaredCommand API from ConfigHub — 2 operation(s) for declaredcommand.
  name: ConfigHub Declared Command API
  phrasing_intents:
  - id: ListAllCommands
    intent: List all declared commands in the organization
    question: Which commands are declared across my whole organization?
  - id: ListCommands
    intent: List commands runnable in a space
    question: Which commands can channels in a space actually run?
  phrasing_ops: 2
  slug: confighub-declaredcommand-api
- baseURL: https://hub.confighub.com/api
  baseurl_source: declared
  description: The Demote API from ConfigHub — 1 operation(s) for demote.
  name: ConfigHub Demote API
  phrasing_intents:
  - id: Demote
    intent: Undo an aborted change order
    question: How do I roll back a change order that was aborted in a space?
  phrasing_ops: 1
  slug: confighub-demote-api
- baseURL: https://hub.confighub.com/api
  baseurl_source: declared
  description: The Filter API from ConfigHub — 5 operation(s) for filter.
  name: ConfigHub Filter API
  phrasing_intents:
  - id: BulkDeleteFilters
    intent: Delete filters in bulk
    question: How do I delete a batch of filters at once?
  - id: ListAllFilters
    intent: List filters across the organization
    question: Which filters exist across all spaces in my organization?
  - id: BulkPatchFilters
    intent: Patch many filters at once
    question: Can I patch several filters in one request?
  - id: BulkCreateFilters
    intent: Clone filters into other spaces
    question: How do I copy a set of filters into a different space?
  - id: BulkMoveFilters
    intent: Move filters to another space
    question: How do I move several filters into a different space?
  - id: ListFilters
    intent: List filters in a space
    question: What filters are defined in a particular space?
  - id: CreateFilter
    intent: Create a filter in a space
    question: How do I create a filter that finds units matching a condition?
  - id: DeleteFilter
    intent: Delete a filter
    question: How do I remove a filter I no longer need?
  phrasing_ops: 13
  slug: confighub-filter-api
- baseURL: https://hub.confighub.com/api
  baseurl_source: declared
  description: The Function API from ConfigHub — 4 operation(s) for function.
  name: ConfigHub Function API
  phrasing_intents:
  - id: ListOrgFunctions
    intent: List Functions across the organization
    question: Which Functions are available across my whole organization?
  - id: InvokeFunctionsOnOrg
    intent: Invoke Functions across the organization
    question: How do I run Functions against every Unit in my organization at once?
  - id: ListFunctions
    intent: List Functions in a space
    question: What Functions are defined in a particular space?
  - id: InvokeFunctions
    intent: Invoke Functions in a space
    question: How do I run Functions against a single Unit in a space?
  phrasing_ops: 4
  slug: confighub-function-api
- baseURL: https://hub.confighub.com/api
  baseurl_source: declared
  description: The Group API from ConfigHub — 3 operation(s) for group.
  name: ConfigHub Group API
  phrasing_intents:
  - id: ListGroups
    intent: List groups
    question: Which groups exist in my organization?
  - id: GetGroup
    intent: Get a group
    question: What are the details of one group?
  - id: RemoveGroupBotUser
    intent: Remove a bot user from a group
    question: How do I remove a bot user from a group?
  - id: AddGroupBotUser
    intent: Add a bot user to a group
    question: How do I add a bot user to a group?
  phrasing_ops: 4
  slug: confighub-group-api
- baseURL: https://hub.confighub.com/api
  baseurl_source: declared
  description: The Invocation API from ConfigHub — 5 operation(s) for invocation.
  name: ConfigHub Invocation API
  phrasing_intents:
  - id: BulkDeleteInvocations
    intent: Delete multiple invocations
    question: Can I delete several invocations at once?
  - id: ListAllInvocations
    intent: List invocations across the organization
    question: Which invocations exist across all spaces in my organization?
  - id: BulkPatchInvocations
    intent: Batch update many invocation records
    question: How do I update several function invocations at once?
  - id: BulkCreateInvocations
    intent: Clone multiple invocations into spaces
    question: How do I clone several invocations into a destination space?
  - id: BulkMoveInvocations
    intent: Move invocations to another space
    question: Can I move several invocations to a different space?
  - id: ListInvocations
    intent: List invocations in a space
    question: What invocations exist in one of my spaces?
  - id: CreateInvocation
    intent: Create an invocation in a space
    question: How do I create a new invocation in a space?
  - id: DeleteInvocation
    intent: Delete an invocation
    question: Can I delete a single invocation?
  phrasing_ops: 13
  slug: confighub-invocation-api
- baseURL: https://hub.confighub.com/api
  baseurl_source: declared
  description: The Link API from ConfigHub — 4 operation(s) for link.
  name: ConfigHub Link API
  phrasing_intents:
  - id: BulkDeleteLinks
    intent: Delete many links at once
    question: How do I delete a large batch of links selected by a filter?
  - id: SearchListLinks
    intent: Search links across all spaces
    question: How do I find links across every space in my organization?
  - id: BulkPatchLinks
    intent: Patch many entity links at once
    question: How do I change DisplayName or FromUnit on a batch of entity links?
  - id: BulkCreateLinks
    intent: Copy or retarget many links at once
    question: How do I copy a batch of links into a different space?
  - id: ListLinks
    intent: List links in a space
    question: What links exist in one space?
  - id: CreateLink
    intent: Create a link between units
    question: How do I link a consumer unit to a producer unit?
  - id: DeleteLink
    intent: Delete a unit link
    question: How do I remove a link between two units?
  - id: GetLink
    intent: Get one link
    question: What are the details of a single link?
  phrasing_ops: 12
  slug: confighub-link-api
- baseURL: https://hub.confighub.com/api
  baseurl_source: declared
  conformant_ops: 1
  description: The Meta API from ConfigHub — 1 operation(s) for meta.
  name: ConfigHub Meta API
  phrasing_intents:
  - id: apiInfo
    intent: Get information about the API server
    question: What version and build is this API server on?
  phrasing_ops: 1
  slug: confighub-meta-api
- baseURL: https://hub.confighub.com/api
  baseurl_source: declared
  description: The Mutation API from ConfigHub — 2 operation(s) for mutation.
  name: ConfigHub Mutation API
  phrasing_intents:
  - id: ListExtendedMutations
    intent: List a unit's configuration mutations
    question: What configuration changes have been made to my unit?
  - id: GetExtendedMutation
    intent: Get one unit mutation
    question: What exactly changed in a specific unit mutation?
  phrasing_ops: 2
  slug: confighub-mutation-api
- baseURL: https://hub.confighub.com/api
  baseurl_source: declared
  description: The OAuthClient API from ConfigHub — 2 operation(s) for oauthclient.
  name: ConfigHub O Auth Client API
  phrasing_intents:
  - id: ListOAuthClients
    intent: List OAuth clients
    question: Which OAuth clients has my organization registered?
  - id: CreateOAuthClient
    intent: Register an OAuth client
    question: How do I register a new OAuth client for my app?
  - id: DeleteOAuthClient
    intent: Delete an OAuth client
    question: How do I remove an OAuth client from my organization?
  - id: GetOAuthClient
    intent: Get an OAuth client
    question: What redirect URIs are registered for an OAuth client?
  phrasing_ops: 4
  slug: confighub-oauthclient-api
- baseURL: https://hub.confighub.com/api
  baseurl_source: declared
  description: The Organization API from ConfigHub — 2 operation(s) for organization.
  name: ConfigHub Organization API
  phrasing_intents:
  - id: ListOrganizations
    intent: List organizations
    question: Which organizations exist in my ConfigHub account?
  - id: GetOrganization
    intent: Get an organization
    question: What are the details of one organization?
  - id: PatchOrganization
    intent: Partially update an organization
    question: Can I change just an organization's display name without resending everything?
  - id: UpdateOrganization
    intent: Replace an organization's details
    question: How do I change an organization's display name or email domain?
  phrasing_ops: 4
  slug: confighub-organization-api
- baseURL: https://hub.confighub.com/api
  baseurl_source: declared
  description: The OrganizationMember API from ConfigHub — 2 operation(s) for organizationmember.
  name: ConfigHub Organization Member API
  phrasing_intents:
  - id: ListOrganizationMembers
    intent: List members of an organization
    question: Who are the members of my organization?
  - id: CreateOrganizationMember
    intent: Add a member to an organization
    question: How do I add a user as an organization member?
  - id: DeleteOrganizationMember
    intent: Remove an organization member
    question: How do I remove someone from my organization?
  - id: GetOrganizationMember
    intent: Get an organization member
    question: What are the details of one organization member?
  phrasing_ops: 4
  slug: confighub-organizationmember-api
- baseURL: https://hub.confighub.com/api
  baseurl_source: declared
  description: The Promote API from ConfigHub — 1 operation(s) for promote.
  name: ConfigHub Promote API
  phrasing_intents:
  - id: Promote
    intent: Promote changes into a downstream variant
    question: How do I promote changes from an upstream Space into a downstream variant?
  phrasing_ops: 1
  slug: confighub-promote-api
- baseURL: https://hub.confighub.com/api
  baseurl_source: declared
  description: The QueuedOperation API from ConfigHub — 3 operation(s) for queuedoperation.
  name: ConfigHub Queued Operation API
  phrasing_intents:
  - id: ListQueuedOperations
    intent: List queued operations for a bridge worker
    question: What operations are queued on a particular bridge worker?
  - id: GetQueuedOperation
    intent: Get one queued operation
    question: How do I look up a single queued operation?
  - id: ListAllUnitActions
    intent: List one queued action per unit
    question: Which unit actions are queued across my units?
  phrasing_ops: 3
  slug: confighub-queuedoperation-api
- baseURL: https://hub.confighub.com/api
  baseurl_source: declared
  description: The Release API from ConfigHub — 5 operation(s) for release.
  name: ConfigHub Release API
  phrasing_intents:
  - id: ListAllReleases
    intent: List releases across the organization
    question: Which release is published in each space of my organization?
  - id: ListExtendedReleases
    intent: List releases in one space
    question: What releases exist in a single space?
  - id: PublishRelease
    intent: Publish a release to a target
    question: How do I publish the current revisions of a space as a release?
  - id: DeleteRelease
    intent: Delete a release and its bundle
    question: How do I delete a release and its stored bundle?
  - id: GetExtendedRelease
    intent: Get one release in a space
    question: How do I look up a single release in a space?
  - id: PatchRelease
    intent: Patch a release's labels, annotations and delete gates
    question: Can I remove a label from a release with a JSON merge patch?
  - id: UpdateRelease
    intent: Update a release's labels and annotations
    question: Can I change the labels or annotations on a release?
  - id: DownloadReleaseData
    intent: Download a release's bundle
    question: How do I download the gzip tarball a release published?
  phrasing_ops: 9
  slug: confighub-release-api
- baseURL: https://hub.confighub.com/api
  baseurl_source: declared
  description: The Resource API from ConfigHub — 3 operation(s) for resource.
  name: ConfigHub Resource API
  phrasing_intents:
  - id: ListAllResources
    intent: List resources across all spaces
    question: Which resources exist across every space in my organization?
  - id: ListExtendedResources
    intent: List resources in a unit
    question: How do I list the resources of one unit in a space?
  - id: GetExtendedResource
    intent: Get a resource in a unit
    question: How do I read one resource's configuration in a unit?
  phrasing_ops: 3
  slug: confighub-resource-api
- baseURL: https://hub.confighub.com/api
  baseurl_source: declared
  description: The ReviewComment API from ConfigHub — 3 operation(s) for reviewcomment.
  name: ConfigHub Review Comment API
  phrasing_intents:
  - id: BulkDeleteReviewComments
    intent: Delete many review comments at once
    question: Can I delete several review comments in one request?
  - id: ListAllReviewComments
    intent: List review comments across the organization
    question: Can I list review comments across every space in my organization?
  - id: BulkPatchReviewComments
    intent: Edit many review comments at once
    question: Can I edit the text of several review comments in one request?
  - id: ListReviewComments
    intent: List review comments on a unit
    question: What review comments have been left on a unit?
  - id: CreateReviewComment
    intent: Leave a review comment on a unit
    question: How do I leave a comment on a unit during a review?
  - id: DeleteReviewComment
    intent: Delete a review comment
    question: How do I delete a review comment?
  - id: GetReviewComment
    intent: Get one review comment
    question: What does a specific review comment say?
  - id: PatchReviewComment
    intent: Edit a review comment's text
    question: Can I change just the text of a review comment?
  phrasing_ops: 9
  slug: confighub-reviewcomment-api
- baseURL: https://hub.confighub.com/api
  baseurl_source: declared
  description: The Revision API from ConfigHub — 7 operation(s) for revision.
  name: ConfigHub Revision API
  phrasing_intents:
  - id: ListAllRevisions
    intent: List revisions across the organization
    question: Which revisions exist across all my spaces?
  - id: SearchRevisionData
    intent: Get the config data of many revisions
    question: Can I get the data stored in many revisions across my organization?
  - id: SearchRevisionMutationSources
    intent: Get where each revision's value came from
    question: Which rule or mutation set each value in many revisions?
  - id: ListExtendedRevisions
    intent: List revisions for a unit
    question: What revisions exist for a unit in one space?
  - id: GetExtendedRevision
    intent: Get one revision for a unit
    question: What does a specific revision of a unit contain?
  - id: DownloadRevisionData
    intent: Download a revision's config data
    question: How do I download the config data of a revision?
  - id: GetRevisionMutationSources
    intent: See what set each value in a revision
    question: Which mutations set each value in a unit revision?
  phrasing_ops: 7
  slug: confighub-revision-api
- baseURL: https://hub.confighub.com/api
  baseurl_source: declared
  description: The Space API from ConfigHub — 4 operation(s) for space.
  name: ConfigHub Space API
  phrasing_intents:
  - id: BulkDeleteSpaces
    intent: Delete several spaces at once
    question: How do I bulk delete spaces that match a filter?
  - id: BulkPatchSpaces
    intent: Patch many spaces matching a filter
    question: How do I rename several spaces that hold a given component at once?
  - id: BulkCreateSpaces
    intent: Clone several spaces at once
    question: How do I clone a batch of spaces matching a filter?
  - id: ListSpaces
    intent: List spaces
    question: Which spaces exist in my organization?
  - id: CreateSpace
    intent: Create a space
    question: How do I create a new space with a slug and a release target?
  - id: DeleteSpace
    intent: Delete a space
    question: How do I delete a single space?
  - id: GetSpace
    intent: Get a space
    question: What are the details of one space?
  - id: PatchSpace
    intent: Patch a space's fields
    question: How do I rename a space without replacing it?
  phrasing_ops: 11
  slug: confighub-space-api
- baseURL: https://hub.confighub.com/api
  baseurl_source: declared
  description: The Tag API from ConfigHub — 4 operation(s) for tag.
  name: ConfigHub Tag API
  phrasing_intents:
  - id: ListTags
    intent: List tags in a space
    question: How do I list all tags in one space?
  - id: CreateTag
    intent: Create a tag in a space
    question: How do I create a new tag in a space?
  - id: DeleteTag
    intent: Delete a tag in a space
    question: How do I delete one tag from a space?
  - id: GetTag
    intent: Get a tag in a space
    question: How do I look up one tag by its ID?
  - id: PatchTag
    intent: Patch a tag in a space
    question: How do I rename a tag without replacing it?
  - id: UpdateTag
    intent: Replace a tag in a space
    question: How do I overwrite a tag's display name and labels?
  - id: BulkDeleteTags
    intent: Delete many tags
    question: How do I delete a batch of tags at once?
  - id: ListAllTags
    intent: List tags across all spaces
    question: How do I list every tag in my organization?
  phrasing_ops: 11
  slug: confighub-tag-api
- baseURL: https://hub.confighub.com/api
  baseurl_source: declared
  description: The Target API from ConfigHub — 5 operation(s) for target.
  name: ConfigHub Target API
  phrasing_intents:
  - id: ListTargets
    intent: List targets in a space
    question: Which targets exist in a given space?
  - id: CreateTarget
    intent: Create a target in a space
    question: How do I add a new target to a space?
  - id: DeleteTarget
    intent: Delete a target
    question: How do I remove a single target?
  - id: GetTarget
    intent: Get a target in a space
    question: What facts and labels does a target hold?
  - id: PatchTarget
    intent: Patch a target's facts or labels
    question: Can I add a label to a target without replacing its facts?
  - id: UpdateTarget
    intent: Replace a target's facts and labels
    question: How do I overwrite all facts on a target?
  - id: GetTargetDocument
    intent: Get a target's backing unit document
    question: What backing unit document does a target hold?
  - id: UpdateTargetDocument
    intent: Save edits to a target's backing unit document
    question: How do I apply an edit to a target's backing unit document?
  phrasing_ops: 13
  slug: confighub-target-api
- baseURL: https://hub.confighub.com/api
  baseurl_source: declared
  description: The Trigger API from ConfigHub — 5 operation(s) for trigger.
  name: ConfigHub Trigger API
  phrasing_intents:
  - id: ListTriggers
    intent: List triggers in a space
    question: Which validation triggers are set up in my ConfigHub space?
  - id: CreateTrigger
    intent: Create a trigger
    question: How do I create a trigger that runs on every mutation?
  - id: DeleteTrigger
    intent: Delete a trigger
    question: How do I remove a trigger?
  - id: GetTrigger
    intent: Get a trigger
    question: What event and function does a specific trigger run?
  - id: PatchTrigger
    intent: Patch a trigger's fields
    question: Can I change just the description of a trigger?
  - id: UpdateTrigger
    intent: Update a trigger
    question: How do I change the function a trigger runs?
  - id: GetTriggerDocument
    intent: Get a trigger's backing unit document
    question: What does a trigger's backing unit document look like?
  - id: UpdateTriggerDocument
    intent: Apply an edited trigger document
    question: How do I save changes made to a trigger's backing unit document?
  phrasing_ops: 13
  slug: confighub-trigger-api
- baseURL: https://hub.confighub.com/api
  baseurl_source: declared
  description: The Unit API from ConfigHub — 16 operation(s) for unit.
  name: ConfigHub Unit API
  phrasing_intents:
  - id: DiffConfigurations
    intent: Compare two configurations for changes
    question: How do I see what changed between two versions of a configuration?
  - id: ListUnits
    intent: List configuration units in a space
    question: Which configuration units exist in my space?
  - id: CreateUnit
    intent: Create a configuration unit
    question: How do I create a new configuration unit in a space?
  - id: DeleteUnit
    intent: Delete a configuration unit
    question: How do I delete a configuration unit?
  - id: GetUnit
    intent: Get a configuration unit
    question: What configuration data is stored in a unit?
  - id: PatchUnit
    intent: Update a unit's configuration
    question: How do I change the configuration of a unit in a space?
  - id: UpdateUnit
    intent: Update a configuration unit
    question: How do I change the configuration data in a unit?
  - id: ResolveUnitConflicts
    intent: Apply or dismiss a unit's merge conflicts
    question: How do I resolve merge conflicts on a unit?
  phrasing_ops: 24
  slug: confighub-unit-api
- baseURL: https://hub.confighub.com/api
  baseurl_source: declared
  description: The UnitAction API from ConfigHub — 2 operation(s) for unitaction.
  name: ConfigHub Unit Action API
  phrasing_intents:
  - id: ListUnitActions
    intent: List a unit's queued actions
    question: What actions are queued for a unit?
  - id: GetUnitAction
    intent: Get a queued action on a unit
    question: How do I look up one queued action on a unit?
  phrasing_ops: 2
  slug: confighub-unitaction-api
- baseURL: https://hub.confighub.com/api
  baseurl_source: declared
  description: The UnitEvent API from ConfigHub — 3 operation(s) for unitevent.
  name: ConfigHub Unit Event API
  phrasing_intents:
  - id: ListUnitEvents
    intent: List unit events for a unit
    question: What happened on a specific unit in my space?
  - id: GetUnitEvent
    intent: Get one unit event
    question: How do I read a single unit event?
  - id: ListAllUnitEvents
    intent: List unit events across all units
    question: What is the most recent event on each unit in my organization?
  phrasing_ops: 3
  slug: confighub-unitevent-api
- baseURL: https://hub.confighub.com/api
  baseurl_source: declared
  description: The Upload API from ConfigHub — 1 operation(s) for upload.
  name: ConfigHub Upload API
  phrasing_intents:
  - id: Upload
    intent: Upload a bundle of rendered configuration
    question: How do I push rendered configuration files into a space?
  phrasing_ops: 1
  slug: confighub-upload-api
- baseURL: https://hub.confighub.com/api
  baseurl_source: declared
  description: The User API from ConfigHub — 4 operation(s) for user.
  name: ConfigHub User API
  phrasing_intents:
  - id: ListUsers
    intent: List users
    question: Which users exist in my organization?
  - id: GetUser
    intent: Get a user
    question: What are the details of a specific user?
  - id: ListUserKeys
    intent: List a user's public keys
    question: What public keys are registered for a user?
  - id: CreateUserKey
    intent: Register a public key for a user
    question: How does a worker authenticate without a secret?
  - id: DeleteUserKey
    intent: Remove a user's public key
    question: What do I do after a private key is compromised?
  phrasing_ops: 5
  slug: confighub-user-api
- baseURL: https://hub.confighub.com/api
  baseurl_source: declared
  description: The View API from ConfigHub — 5 operation(s) for view.
  name: ConfigHub View API
  phrasing_intents:
  - id: ListViews
    intent: List views in a space
    question: Which views exist in a given space?
  - id: CreateView
    intent: Create a view in a space
    question: How do I create a new view of units in a space?
  - id: DeleteView
    intent: Delete a view
    question: How do I delete a view from a space?
  - id: GetView
    intent: Get a view in a space
    question: What columns and filter does a specific view use?
  - id: PatchView
    intent: Patch a view's columns or filter
    question: Can I change just the columns of a view without touching its filter?
  - id: UpdateView
    intent: Replace a view's columns and filter
    question: How do I change the columns shown in an existing view?
  - id: GetViewDocument
    intent: Get a view's backing unit document
    question: What does the backing unit document of a view contain?
  - id: UpdateViewDocument
    intent: Apply edits to a view's backing unit document
    question: How do I save changes made to a view's backing unit document?
  phrasing_ops: 13
  slug: confighub-view-api
- baseURL: https://hub.confighub.com/api
  baseurl_source: declared
  description: The Service Account API from ConfigHub — 8 operation(s) for service account.
  name: ConfigHub Service Account API
  phrasing_intents:
  - id: BulkDeleteServiceAccounts
    intent: Delete many service accounts at once
    question: How do I delete several service accounts in one request?
  - id: BulkPatchServiceAccounts
    intent: Patch many service accounts at once
    question: Can I change labels or permissions on many service accounts in one call?
  - id: ListServiceAccounts
    intent: List service accounts
    question: Which service accounts exist in my organization?
  - id: CreateServiceAccount
    intent: Create a service account
    question: How do I create a service account for an application?
  - id: DeleteServiceAccount
    intent: Delete a service account
    question: How do I delete a service account I no longer use?
  - id: GetServiceAccount
    intent: Get a service account
    question: What permissions and labels does a service account have?
  - id: PatchServiceAccount
    intent: Patch a service account
    question: Can I change just the display name of a service account?
  - id: UpdateServiceAccount
    intent: Replace a service account
    question: How do I fully replace a service account's permissions?
  phrasing_ops: 17
  slug: confighub-service-account-api
- baseURL: https://hub.confighub.com/api
  baseurl_source: declared
  description: The User Info API from ConfigHub — 1 operation(s) for user info.
  name: ConfigHub User Info API
  phrasing_intents:
  - id: GetMe
    intent: Get my own user information
    question: How do I see the user profile for the account I'm signed in with?
  phrasing_ops: 1
  slug: confighub-user-info-api
artifact_total: 94
common:
- group: other
  href: https://artifacts.apis.io/confighub/capabilities/confighub-capability-edges.yml
  title: ConfigHub Business Capability Map
  type: CapabilityMap
  url: capabilities/confighub-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/confighub/agentic-access/confighub-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/confighub-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/confighub/rules/confighub-rules.yml
  title: ''
  type: Spectral
  url: rules/confighub-rules.yml
- group: design
  href: https://artifacts.apis.io/confighub/json-ld/confighub-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/confighub-context.jsonld
- group: design
  href: https://artifacts.apis.io/confighub/vocabulary/confighub-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/confighub-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/confighub/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/confighub/data-model/confighub-data-model.yml
  title: ''
  type: DataModel
  url: data-model/confighub-data-model.yml
- group: build
  href: https://artifacts.apis.io/confighub/cli/confighub-cli.yml
  title: ''
  type: CLI
  url: cli/confighub-cli.yml
- group: auth
  href: https://artifacts.apis.io/confighub/authentication/confighub-authentication.yml
  title: ''
  type: Authentication
  url: authentication/confighub-authentication.yml
- group: design
  href: https://artifacts.apis.io/confighub/errors/confighub-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/confighub-problem-types.yml
- group: design
  href: https://artifacts.apis.io/confighub/conformance/confighub-conformance.yml
  title: ''
  type: Conformance
  url: conformance/confighub-conformance.yml
- group: other
  href: https://artifacts.apis.io/confighub/overlays/confighub-openapi-json-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/confighub-openapi-json-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/confighub/llms/confighub-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/confighub-llms.txt
- group: other
  href: https://artifacts.apis.io/confighub/hosts/confighub-hosts.yml
  title: ''
  type: Hosts
  url: hosts/confighub-hosts.yml
- group: build
  href: https://artifacts.apis.io/confighub/packages/confighub-packages.yml
  title: ''
  type: SDKs
  url: packages/confighub-packages.yml
- group: build
  href: https://artifacts.apis.io/confighub/packages/confighub-packages.yml
  title: ''
  type: Packages
  url: packages/confighub-packages.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.confighub.com/guide/releases/
- group: auth
  href: https://artifacts.apis.io/confighub/security/confighub-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/confighub-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.confighub.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.confighub.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.confighub.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.confighub.com/developer/api-reference/tag/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.confighub.com/get-started/setup/
- group: operate
  title: ''
  type: Support
  url: https://confighub.com/contact
- group: company
  title: ''
  type: Blog
  url: https://confighub.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/confighub
- group: commercial
  title: ''
  type: Pricing
  url: https://confighub.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://confighub.com/sign-up
- group: commercial
  title: ''
  type: TermsOfService
  url: https://confighub.com/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://confighub.com/privacy
- group: operate
  title: ''
  type: Roadmap
  url: https://confighub.com/roadmap
- group: commercial
  href: https://artifacts.apis.io/confighub/terms/confighub-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/confighub-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/confighub/privacy/confighub-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/confighub-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/confighub/eligibility/confighub-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/confighub-eligibility.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/confighub/confighub-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/confighub/cub-scout
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/confighub/helm-expt
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/confighub/cub-manage
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/confighub/pilot
created: '2026-10-29'
description: ConfigHub provides a configuration-as-data platform that centralizes, validates, and manages infrastructure configuration across environments. It enables teams to treat configuration like code, offering versioned, searchable, and policy‑enforced config stores that integrate with GitOps workflows, Kubernetes, and CI/CD pipelines. The service includes tools for promoting changes, auditing, and tracing configuration lineage, helping organizations reduce drift and improve operational reliability.
image: https://confighub.com/promotion-flow.png
json_schemas:
- name: ApiInfo
  property_count: 13
  slug: confighub-api-info
- name: AttestRequest
  property_count: 15
  slug: confighub-attest-request
- name: AttestResult
  property_count: 1
  slug: confighub-attest-result
- name: BridgeWorkerStatus
  property_count: 8
  slug: confighub-bridge-worker-status
- name: BrowserSessionResponse
  property_count: 3
  slug: confighub-browser-session-response
- name: ChangeOrder
  property_count: 47
  slug: confighub-change-order
- name: ComponentCreateOrUpdateResponse
  property_count: 2
  slug: confighub-component-create-or-update-response
- name: Component
  property_count: 17
  slug: confighub-component
- name: CreateUserKeyRequest
  property_count: 2
  slug: confighub-create-user-key-request
- name: CreateUserTokenRequest
  property_count: 2
  slug: confighub-create-user-token-request
- name: DeclaredCommand
  property_count: 6
  slug: confighub-declared-command
- name: DeleteResponse
  property_count: 2
  slug: confighub-delete-response
- name: DemoteRequest
  property_count: 7
  slug: confighub-demote-request
- name: DemoteResult
  property_count: 4
  slug: confighub-demote-result
- name: EntityDocumentEdit
  property_count: 3
  slug: confighub-entity-document-edit
- name: EntityDocument
  property_count: 2
  slug: confighub-entity-document
- name: ExtendedComponent
  property_count: 4
  slug: confighub-extended-component
- name: ExtendedGroup
  property_count: 3
  slug: confighub-extended-group
- name: ExtendedOrganizationMember
  property_count: 3
  slug: confighub-extended-organization-member
- name: ExtendedOrganization
  property_count: 3
  slug: confighub-extended-organization
- name: ExtendedServiceAccount
  property_count: 4
  slug: confighub-extended-service-account
- name: ExtendedUser
  property_count: 3
  slug: confighub-extended-user
- name: FunctionInvocationsRequest
  property_count: 15
  slug: confighub-function-invocations-request
- name: FunctionInvocationsResponse
  property_count: 17
  slug: confighub-function-invocations-response
- name: FunctionSignature
  property_count: 16
  slug: confighub-function-signature
- name: Link
  property_count: 41
  slug: confighub-link
- name: OAuthClient
  property_count: 5
  slug: confighub-oauth-client
- name: OrganizationMember
  property_count: 8
  slug: confighub-organization-member
- name: Organization
  property_count: 14
  slug: confighub-organization
- name: PromoteRequest
  property_count: 17
  slug: confighub-promote-request
- name: PromoteResult
  property_count: 8
  slug: confighub-promote-result
- name: QueuedOperation
  property_count: 21
  slug: confighub-queued-operation
- name: ServiceAccount
  property_count: 15
  slug: confighub-service-account
- name: Space
  property_count: 26
  slug: confighub-space
- name: Target
  property_count: 22
  slug: confighub-target
- name: Trigger
  property_count: 37
  slug: confighub-trigger
- name: UnitAction
  property_count: 21
  slug: confighub-unit-action
- name: UnitEvent
  property_count: 21
  slug: confighub-unit-event
- name: Unit
  property_count: 46
  slug: confighub-unit
- name: UploadRequest
  property_count: 14
  slug: confighub-upload-request
- name: UploadResult
  property_count: 4
  slug: confighub-upload-result
- name: UserKey
  property_count: 14
  slug: confighub-user-key
- name: User
  property_count: 12
  slug: confighub-user
- name: UserToken
  property_count: 15
  slug: confighub-user-token
jsonld:
- class_count: 120
  name: Confighub Context
  property_count: 355
  slug: confighub-context
layout: provider
modified: '2026-10-29'
name: ConfigHub
nav: Providers
network: true
overview: 'ConfigHub publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 42 APIs, including Attest API, Attestation API, Attribute API, and 39 more. Tagged areas include Company, Configuration, DevOps, Kubernetes, and GitOps.


  The ConfigHub catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ConfigHub''s developer surface includes CLI, authentication, changelog, documentation, API reference, getting-started guide, support, and 32 more developer resources.'
plans:
- name: ConfigHub Plans Pricing
  plan_count: 0
  slug: confighub-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 0
  name: ConfigHub Rate Limits
  slug: confighub-rate-limits
rules:
- authorship: generated
  effective_rule_count: 57
  extends:
  - spectral:oas
  name: ConfigHub API Rules
  rule_count: 16
  severity_counts:
    error: 10
    hint: 0
    info: 1
    warn: 5
  slug: confighub-rules
score:
  band: developing
  composite: 45.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.74
      facet: regulatory
      mean: 15.1
      score: 10.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.81
  coverage:
    artifact_dirs: 40
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 22.0
    contract_quality: 73.7
    developer_ergonomics: 71.4
    discoverability: 73.2
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 45.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 42
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/confighub/confighub-2026-11-03T125052.png
security:
- kind: authentication
  name: ConfigHub Authentication
  slug: confighub-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: ConfigHub Domain Security
  slug: confighub-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: bulk-delete-components
  slug: confighub-bulk-delete-components
  url: https://artifacts.apis.io/confighub/skills/confighub-bulk-delete-components.md
slug: confighub
tags:
- Company
- Configuration
- DevOps
- Kubernetes
- GitOps
- Platform
website: https://www.confighub.com/
---
