---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - security
  - '{''url'': ''https://www.conductorone.com/'', ''status'': 301, ''note'': ''declared website redirects to https://www.c1.ai/ — a different registrable domain (conductorone.com -> c1.ai), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 137
  human_in_the_loop: 6
  name: ConductorOne Agentic Access
  operation_count: 243
  slug: conductorone-agentic-access
  summary_line: 243 operations · 137 acting · 6 human-in-the-loop
api_count: 1
apis:
- baseURL: https://example.conductor.one
  baseurl_source: declared
  description: The Access Conflict API from ConductorOne — 2 operation(s) for access conflict.
  name: ConductorOne Access Conflict API
  phrasing_intents:
  - id: c1.api.accessconflict.v1.AccessConflictService.CreateMonitor
    intent: Create an access conflict monitor
    question: How do I set up a monitor that watches for access conflicts?
  - id: c1.api.accessconflict.v1.AccessConflictService.DeleteMonitor
    intent: Delete an access conflict monitor
    question: How do I stop watching for access conflicts by removing a monitor?
  - id: c1.api.accessconflict.v1.AccessConflictService.GetMonitor
    intent: Get an access conflict monitor
    question: What notification settings does a conflict monitor have?
  - id: c1.api.accessconflict.v1.AccessConflictService.UpdateMonitor
    intent: Update an access conflict monitor
    question: How do I rename an existing conflict monitor?
  phrasing_ops: 4
  slug: conductorone-access-conflict-api
- baseURL: https://example.conductor.one
  baseurl_source: declared
  description: The App API from ConductorOne — 3 operation(s) for app.
  name: ConductorOne App API
  phrasing_intents:
  - id: c1.api.app.v1.Apps.List
    intent: List manual apps
    question: Which manual apps exist in my ConductorOne tenant?
  - id: c1.api.app.v1.Apps.Create
    intent: Create a manual app
    question: How do I add a new manual app without a connector?
  - id: c1.api.app.v1.Apps.Delete
    intent: Delete a manual app
    question: How do I remove a manual app?
  - id: c1.api.app.v1.Apps.Get
    intent: Get a manual app
    question: What are the details of one manual app?
  - id: c1.api.app.v1.Apps.Update
    intent: Update a manual app
    question: How do I change an existing manual app?
  - id: c1.api.app.v1.AppSearch.Search
    intent: Search manual apps
    question: Which manual apps match a display name?
  phrasing_ops: 6
  slug: conductorone-app-api
- baseURL: https://example.conductor.one
  baseurl_source: declared
  description: The App Entitlement API from ConductorOne — 11 operation(s) for app entitlement.
  name: ConductorOne App Entitlement API
  phrasing_intents:
  - id: c1.api.app.v1.AppEntitlements.List
    intent: List entitlements for an app
    question: Which entitlements are granted to users in a particular app?
  - id: c1.api.app.v1.AppEntitlements.Create
    intent: Create an app entitlement
    question: How do I create a new entitlement in an app?
  - id: c1.api.app.v1.AppEntitlements.AddManuallyManagedMembers
    intent: Add users to a manually managed entitlement
    question: How do I add users to an entitlement that is managed manually?
  - id: c1.api.app.v1.AppEntitlementSearchService.SearchAppEntitlementsWithExpired
    intent: List expiring grants for an entitlement
    question: Which users have expired grants on a given entitlement?
  - id: c1.api.app.v1.AppEntitlements.RemoveEntitlementMembership
    intent: Revoke a user from an entitlement
    question: How do I revoke a user's access to an entitlement?
  - id: c1.api.app.v1.AppEntitlements.ListUsers
    intent: List users of an entitlement
    question: Who holds a given entitlement in an app?
  - id: c1.api.app.v1.AppEntitlements.Delete
    intent: Delete an app entitlement
    question: How do I delete an entitlement from an app?
  - id: c1.api.app.v1.AppEntitlements.Get
    intent: Get an app entitlement
    question: What are the details of one entitlement in an app?
  phrasing_ops: 14
  slug: conductorone-app-entitlement-api
- baseURL: https://example.conductor.one
  baseurl_source: declared
  description: The App Entitlement Automation API from ConductorOne — 3 operation(s) for app entitlement automation.
  name: ConductorOne App Entitlement Automation API
  phrasing_intents:
  - id: c1.api.app.v1.AppEntitlements.DeleteAutomation
    intent: Delete an app entitlement automation
    question: Can I remove the automation from an app entitlement?
  - id: c1.api.app.v1.AppEntitlements.GetAutomation
    intent: Get an app entitlement automation
    question: What conditions does an app entitlement automation check?
  - id: c1.api.app.v1.AppEntitlements.CreateAutomation
    intent: Create an app entitlement automation
    question: How do I add an automation to an app entitlement?
  - id: c1.api.app.v1.AppEntitlements.UpdateAutomation
    intent: Update an app entitlement automation
    question: Can I change the conditions of an existing entitlement automation?
  phrasing_ops: 4
  slug: conductorone-app-entitlement-automation-api
- baseURL: https://example.conductor.one
  baseurl_source: declared
  description: The App Entitlement Automation Exclusion API from ConductorOne — 1 operation(s) for app entitlement automation exclusion.
  name: ConductorOne App Entitlement Automation Exclusion API
  phrasing_intents:
  - id: c1.api.app.v1.AppEntitlements.RemoveAutomationExclusion
    intent: Remove users from an entitlement's automation exclusion
    question: How do I re-enable automation for users on an entitlement?
  - id: c1.api.app.v1.AppEntitlements.ListAutomationExclusions
    intent: List automation exclusions on an entitlement
    question: Which users are excluded from automation on an app entitlement?
  - id: c1.api.app.v1.AppEntitlements.AddAutomationExclusion
    intent: Exclude users from automation on an entitlement
    question: How do I stop automation from acting on certain users of an entitlement?
  phrasing_ops: 3
  slug: conductorone-app-entitlement-automation-exclusion-api
- baseURL: https://example.conductor.one
  baseurl_source: declared
  description: The App Entitlement Monitor Binding API from ConductorOne — 2 operation(s) for app entitlement monitor binding.
  name: ConductorOne App Entitlement Monitor Binding API
  phrasing_intents:
  - id: c1.api.accessconflict.v1.AppEntitlementMonitorBindingService.DeleteAppEntitlementMonitorBinding
    intent: Unbind an app entitlement from a monitor
    question: How do I stop an app entitlement from being monitored?
  - id: c1.api.accessconflict.v1.AppEntitlementMonitorBindingService.CreateAppEntitlementMonitorBinding
    intent: Bind an app entitlement to a monitor
    question: How do I attach an app entitlement to an access conflict monitor?
  - id: c1.api.accessconflict.v1.AppEntitlementMonitorBindingService.GetAppEntitlementMonitorBinding
    intent: Get an app entitlement monitor binding
    question: Which monitor is an app entitlement bound to?
  phrasing_ops: 3
  slug: conductorone-app-entitlement-monitor-binding-api
- baseURL: https://example.conductor.one
  baseurl_source: declared
  description: The App Entitlement Owner API from ConductorOne — 3 operation(s) for app entitlement owner.
  name: ConductorOne App Entitlement Owner API
  phrasing_intents:
  - id: c1.api.app.v1.AppEntitlementOwners.ListOwnerIDs
    intent: List owner IDs of an app entitlement
    question: Which user IDs hold a given app entitlement?
  - id: c1.api.app.v1.AppEntitlementOwners.Delete
    intent: Remove all owners from an app entitlement
    question: How do I remove every owner from an app entitlement?
  - id: c1.api.app.v1.AppEntitlementOwners.List
    intent: List owners of an app entitlement
    question: Who are the current owners of an app entitlement?
  - id: c1.api.app.v1.AppEntitlementOwners.Add
    intent: Add an owner to an app entitlement
    question: How do I add one user as an owner of an app entitlement?
  - id: c1.api.app.v1.AppEntitlementOwners.Set
    intent: Replace the owners of an app entitlement
    question: How do I replace the owners of an app entitlement with a new list?
  - id: c1.api.app.v1.AppEntitlementOwners.Remove
    intent: Remove one owner from an app entitlement
    question: How do I take a specific user off an app entitlement?
  phrasing_ops: 6
  slug: conductorone-app-entitlement-owner-api
- baseURL: https://example.conductor.one
  baseurl_source: declared
  description: The App Entitlement Proxy Binding API from ConductorOne — 1 operation(s) for app entitlement proxy binding.
  name: ConductorOne App Entitlement Proxy Binding API
  phrasing_intents:
  - id: c1.api.app.v1.AppEntitlementsProxy.Delete
    intent: Delete an app entitlement binding
    question: Can I remove a proxy binding between two app entitlements?
  - id: c1.api.app.v1.AppEntitlementsProxy.Get
    intent: Get an app entitlement binding
    question: Is there a proxy binding between two app entitlements?
  - id: c1.api.app.v1.AppEntitlementsProxy.Create
    intent: Create an app entitlement binding
    question: How do I proxy one app's entitlement to another app?
  phrasing_ops: 3
  slug: conductorone-app-entitlement-proxy-binding-api
- baseURL: https://example.conductor.one
  baseurl_source: declared
  description: The App Entitlement User Binding API from ConductorOne — 3 operation(s) for app entitlement user binding.
  name: ConductorOne App Entitlement User Binding API
  phrasing_intents:
  - id: c1.api.app.v1.AppEntitlementUserBindingService.RemoveGrantDuration
    intent: Remove a user's entitlement grant duration
    question: How do I remove the grant duration from a user's entitlement binding?
  - id: c1.api.app.v1.AppEntitlementUserBindingService.UpdateGrantDuration
    intent: Extend or shorten a user's entitlement grant
    question: Can I extend a user's access to an app entitlement?
  - id: c1.api.app.v1.AppEntitlementUserBindingService.ListAppUsersForIdentityWithGrant
    intent: List app users for an identity with entitlement grants
    question: Which app users does an identity have grants to an entitlement?
  phrasing_ops: 3
  slug: conductorone-app-entitlement-user-binding-api
- baseURL: https://example.conductor.one
  baseurl_source: declared
  description: The App Entitlement User Binding Feed API from ConductorOne — 1 operation(s) for app entitlement user binding feed.
  name: ConductorOne App Entitlement User Binding Feed API
  phrasing_intents:
  - id: c1.api.app.v1.AppEntitlementUserBindingService.SearchGrantFeed
    intent: List app entitlement grants
    question: Which users have been granted access to an app entitlement?
  phrasing_ops: 1
  slug: conductorone-app-entitlement-user-binding-feed-api
- baseURL: https://example.conductor.one
  baseurl_source: declared
  description: The App Entitlement User Binding History API from ConductorOne — 1 operation(s) for app entitlement user binding history.
  name: ConductorOne App Entitlement User Binding History API
  phrasing_intents:
  - id: c1.api.app.v1.AppEntitlementUserBindingService.SearchPastGrants
    intent: Search past entitlement grants
    question: Who was granted an app entitlement in the past?
  phrasing_ops: 1
  slug: conductorone-app-entitlement-user-binding-history-api
- baseURL: https://example.conductor.one
  baseurl_source: declared
  description: The App Owner API from ConductorOne — 3 operation(s) for app owner.
  name: ConductorOne App Owner API
  phrasing_intents:
  - id: c1.api.app.v1.AppOwners.ListOwnerIDs
    intent: List owner IDs for an app
    question: Which user IDs are owners of an app?
  - id: c1.api.app.v1.AppOwners.Delete
    intent: Remove owners from an app
    question: Can I remove specific users as owners of an app?
  - id: c1.api.app.v1.AppOwners.List
    intent: List owners of an app
    question: Who are the current owners of an app?
  - id: c1.api.app.v1.AppOwners.Set
    intent: Set the owners of an app
    question: How do I replace the owners of an app with a specific list?
  - id: c1.api.app.v1.AppOwners.Remove
    intent: Remove an owner from an app
    question: How do I take away someone's ownership of an app?
  - id: c1.api.app.v1.AppOwners.Add
    intent: Add an owner to an app
    question: How do I add a single user as an owner of an app?
  phrasing_ops: 6
  slug: conductorone-app-owner-api
- baseURL: https://example.conductor.one
  baseurl_source: declared
  description: The App Reports API from ConductorOne — 1 operation(s) for app reports.
  name: ConductorOne App Reports API
  phrasing_intents:
  - id: c1.api.app.v1.AppReportService.List
    intent: List an app's reports
    question: What reports exist for an app?
  - id: c1.api.app.v1.AppReportActionService.GenerateReport
    intent: Generate a report for an app
    question: How do I generate a report for an app?
  phrasing_ops: 2
  slug: conductorone-app-reports-api
- baseURL: https://example.conductor.one
  baseurl_source: declared
  description: The App Resource API from ConductorOne — 4 operation(s) for app resource.
  name: ConductorOne App Resource API
  phrasing_intents:
  - id: c1.api.app.v1.AppResourceService.List
    intent: List manually managed resources in an app
    question: Which manually managed resources exist in an app for a given resource type?
  - id: c1.api.app.v1.AppResourceService.CreateManuallyManagedAppResource
    intent: Create a manually managed resource
    question: How do I add a resource to an app that I manage myself instead of syncing it?
  - id: c1.api.app.v1.AppResourceService.DeleteManuallyManagedAppResource
    intent: Delete a manually managed resource
    question: How do I remove a manually managed resource from an app?
  - id: c1.api.app.v1.AppResourceService.Get
    intent: Get a manually managed resource
    question: What are the details of one manually managed resource?
  - id: c1.api.app.v1.AppResourceService.Update
    intent: Update a manually managed resource
    question: How do I change the details of a manually managed resource?
  - id: c1.api.app.v1.AppResourceSearch.SearchAppResourceTypes
    intent: Search app resource types
    question: Which resource types exist for a given app in ConductorOne?
  - id: c1.api.app.v1.AppResourceSearch.SearchAppResources
    intent: Search app resources
    question: Which resources exist in an app?
  phrasing_ops: 7
  slug: conductorone-app-resource-api
- baseURL: https://example.conductor.one
  baseurl_source: declared
  description: The App Resource Owner API from ConductorOne — 2 operation(s) for app resource owner.
  name: ConductorOne App Resource Owner API
  phrasing_intents:
  - id: c1.api.app.v1.AppResourceOwners.Delete
    intent: Remove owners from an app resource
    question: How do I remove owners from an app resource?
  - id: c1.api.app.v1.AppResourceOwners.ListOwnerIDs
    intent: List owner IDs of an app resource
    question: Which owner IDs are attached to a given app resource?
  - id: c1.api.app.v1.AppResourceOwners.Remove
    intent: Remove a user as an owner of a resource
    question: How do I revoke a user's ownership of a resource in my app?
  - id: c1.api.app.v1.AppResourceOwners.List
    intent: List owners of an app resource
    question: Who are the owners of a given app resource?
  - id: c1.api.app.v1.AppResourceOwners.Add
    intent: Add an owner to an app resource
    question: How do I add a single user as an owner of an app resource?
  - id: c1.api.app.v1.AppResourceOwners.Set
    intent: Replace the owners of an app resource
    question: How do I set the owners of an app resource to a specific list?
  phrasing_ops: 6
  slug: conductorone-app-resource-owner-api
- baseURL: https://example.conductor.one
  baseurl_source: declared
  description: The App Resource Type API from ConductorOne — 2 operation(s) for app resource type.
  name: ConductorOne App Resource Type API
  phrasing_intents:
  - id: c1.api.app.v1.AppResourceTypeService.List
    intent: List an app's resource types
    question: What resource types are defined for my app?
  - id: c1.api.app.v1.AppResourceTypeService.CreateManuallyManagedResourceType
    intent: Create a manually managed resource type
    question: How do I add a custom resource type like Group or Role to an app?
  - id: c1.api.app.v1.AppResourceTypeService.DeleteManuallyManagedResourceType
    intent: Delete a manually managed resource type
    question: How do I remove a resource type I no longer use?
  - id: c1.api.app.v1.AppResourceTypeService.Get
    intent: Get an app resource type
    question: What are the details of one resource type in my app?
  - id: c1.api.app.v1.AppResourceTypeService.UpdateManuallyManagedResourceType
    intent: Update a manually managed resource type
    question: How do I rename an existing manually managed resource type?
  phrasing_ops: 5
  slug: conductorone-app-resource-type-api
- baseURL: https://example.conductor.one
  baseurl_source: declared
  description: The App Usage Controls API from ConductorOne — 1 operation(s) for app usage controls.
  name: ConductorOne App Usage Controls API
  phrasing_intents:
  - id: c1.api.app.v1.AppUsageControlsService.Get
    intent: Get an app's usage controls
    question: What usage controls are configured for my app?
  - id: c1.api.app.v1.AppUsageControlsService.Update
    intent: Update an app's usage controls
    question: How do I change the usage controls on an app?
  phrasing_ops: 2
  slug: conductorone-app-usage-controls-api
- baseURL: https://example.conductor.one
  baseurl_source: declared
  description: The AppAccessRequestDefaults API from ConductorOne — 2 operation(s) for appaccessrequestdefaults.
  name: ConductorOne AppAccessRequestDefaults API
  phrasing_intents:
  - id: c1.api.app.v1.AppAccessRequestsDefaultsService.GetAppAccessRequestsDefaults
    intent: Get an app's access request defaults
    question: What default access request settings are configured for an app?
  - id: c1.api.app.v1.AppAccessRequestsDefaultsService.CreateAppAccessRequestsDefaults
    intent: Set an app's access request defaults
    question: How do I set default access request settings for an app?
  - id: c1.api.app.v1.AppAccessRequestsDefaultsService.CancelAppAccessRequestsDefaults
    intent: Cancel an app's access request defaults
    question: How do I cancel the default access request settings on an app?
  phrasing_ops: 3
  slug: conductorone-appaccessrequestdefaults-api
- baseURL: https://example.conductor.one
  baseurl_source: declared
  description: The Attribute API from ConductorOne — 6 operation(s) for attribute.
  name: ConductorOne Attribute API
  phrasing_intents:
  - id: c1.api.attribute.v1.Attributes.DeleteAttributeValue
    intent: Delete an attribute value
    question: How do I remove an attribute value I no longer need?
  - id: c1.api.attribute.v1.Attributes.CreateAttributeValue
    intent: Create an attribute value
    question: How do I add a new value to an attribute type?
  - id: c1.api.attribute.v1.Attributes.GetAttributeValue
    intent: Get an attribute value
    question: What value is stored on a particular attribute value?
  - id: c1.api.attribute.v1.Attributes.ListAttributeTypes
    intent: List attribute types
    question: What attribute types are available in ConductorOne?
  - id: c1.api.attribute.v1.Attributes.ListAttributeValues
    intent: List values of one attribute type
    question: What values exist for a given attribute type?
  - id: c1.api.attribute.v1.AttributeSearch.SearchAttributeValues
    intent: Search attribute values
    question: How do I find an attribute value by its value?
  phrasing_ops: 6
  slug: conductorone-attribute-api
- baseURL: https://example.conductor.one
  baseurl_source: declared
  description: The Auth API from ConductorOne — 1 operation(s) for auth.
  name: ConductorOne Auth API
  phrasing_intents:
  - id: c1.api.auth.v1.Auth.Introspect
    intent: Check my current roles and permissions
    question: Which roles and permissions does the current user have?
  phrasing_ops: 1
  slug: conductorone-auth-api
- baseURL: https://example.conductor.one
  baseurl_source: declared
  description: The Automations API from ConductorOne — 9 operation(s) for automations.
  name: ConductorOne Automations API
  phrasing_intents:
  - id: c1.api.automations.v1.AutomationExecutionService.ListAutomationExecutions
    intent: List automation executions
    question: Which automations have run recently?
  - id: c1.api.automations.v1.AutomationExecutionService.GetAutomationExecution
    intent: Get an automation execution
    question: What happened in one specific automation run?
  - id: c1.api.automations.v1.AutomationExecutionActionsService.TerminateAutomation
    intent: Terminate an automation execution
    question: Can I stop a workflow that is still running?
  - id: c1.api.automations.v1.AutomationExecutionSearchService.SearchAutomationExecutions
    intent: Search automation executions
    question: Which workflows failed in a given time window?
  - id: c1.api.automations.v1.AutomationSearchService.SearchAutomationTemplateVersions
    intent: Search automation template versions
    question: What versions of a workflow template exist?
  - id: c1.api.automations.v1.AutomationService.ListAutomations
    intent: List automations
    question: Which workflows are defined in my account?
  - id: c1.api.automations.v1.AutomationService.CreateAutomation
    intent: Create an automation
    question: How do I create a new workflow?
  - id: c1.api.automations.v1.AutomationService.DeleteAutomation
    intent: Delete an automation
    question: How do I delete a workflow?
  phrasing_ops: 12
  slug: conductorone-automations-api
- baseURL: https://example.conductor.one
  baseurl_source: declared
  description: The AWS External ID Settings API from ConductorOne — 1 operation(s) for aws external id settings.
  name: ConductorOne AWS External ID Settings API
  phrasing_intents:
  - id: c1.api.settings.v1.AWSExternalIDSettings.Get
    intent: Get the AWS external ID setting
    question: What AWS external ID setting is configured for my account?
  phrasing_ops: 1
  slug: conductorone-aws-external-id-settings-api
- baseURL: https://example.conductor.one
  baseurl_source: declared
  description: The Compliance Framework API from ConductorOne — 2 operation(s) for compliance framework.
  name: ConductorOne Compliance Framework API
  phrasing_intents:
  - id: c1.api.attribute.v1.Attributes.ListComplianceFrameworks
    intent: List compliance frameworks
    question: Which compliance frameworks are available for my organization?
  - id: c1.api.attribute.v1.Attributes.CreateComplianceFrameworkAttributeValue
    intent: Add a value to a compliance framework
    question: How do I record a compliance framework value for a user or group?
  - id: c1.api.attribute.v1.Attributes.DeleteComplianceFrameworkAttributeValue
    intent: Delete a compliance framework value
    question: How do I remove a compliance framework attribute value?
  - id: c1.api.attribute.v1.Attributes.GetComplianceFrameworkAttributeValue
    intent: Get a compliance framework value
    question: What value is set on a compliance framework attribute?
  phrasing_ops: 4
  slug: conductorone-compliance-framework-api
- baseURL: https://example.conductor.one
  baseurl_source: declared
  description: The Connector API from ConductorOne — 11 operation(s) for connector.
  name: ConductorOne Connector API
  phrasing_intents:
  - id: c1.api.app.v1.ConnectorService.List
    intent: List an app's connectors
    question: Which connectors are configured for my app?
  - id: c1.api.app.v1.ConnectorService.CreateDelegated
    intent: Create a connector pending config
    question: How do I create a connector that still needs its configuration?
  - id: c1.api.app.v1.ConnectorService.ConfirmSyncValid
    intent: Confirm a sync lifecycle is valid
    question: How do I confirm a sync lifecycle is valid?
  - id: c1.api.app.v1.ConnectorService.GetCredentials
    intent: Get a connector's credentials
    question: How do I retrieve the credentials stored for a connector?
  - id: c1.api.app.v1.ConnectorService.RevokeCredential
    intent: Revoke a connector's credentials
    question: How do I revoke a connector's stored credentials?
  - id: c1.api.app.v1.ConnectorService.ForceSync
    intent: Force a connector to sync now
    question: How do I kick off a connector sync immediately?
  - id: c1.api.app.v1.ConnectorService.PauseSync
    intent: Pause a connector's sync
    question: How do I pause a connector's ongoing sync?
  - id: c1.api.app.v1.ConnectorService.ResumeSync
    intent: Resume a paused connector sync
    question: How do I restart a connector's sync after pausing it?
  phrasing_ops: 15
  slug: conductorone-connector-api
- baseURL: https://example.conductor.one
  baseurl_source: declared
  description: The Connector Catalog API from ConductorOne — 1 operation(s) for connector catalog.
  name: ConductorOne Connector Catalog API
  phrasing_intents:
  - id: c1.api.integration.connector.v1.ConnectorCatalogService.ConfigurationSchema
    intent: Get a connector's configuration schema
    question: What fields does a connector's configuration schema expect?
  phrasing_ops: 1
  slug: conductorone-connector-catalog-api
- baseURL: https://example.conductor.one
  baseurl_source: declared
  description: The Directory API from ConductorOne — 2 operation(s) for directory.
  name: ConductorOne Directory API
  phrasing_intents:
  - id: c1.api.directory.v1.DirectoryService.List
    intent: List directories
    question: Which directories are configured in ConductorOne?
  - id: c1.api.directory.v1.DirectoryService.Create
    intent: Create a directory
    question: How do I create a directory for an app?
  - id: c1.api.directory.v1.DirectoryService.Delete
    intent: Delete a directory
    question: How do I delete a directory?
  - id: c1.api.directory.v1.DirectoryService.Get
    intent: Get a directory
    question: What filter does a given directory use?
  - id: c1.api.directory.v1.DirectoryService.Update
    intent: Update a directory
    question: Can I change the filter on an existing directory?
  phrasing_ops: 5
  slug: conductorone-directory-api
- baseURL: https://example.conductor.one
  baseurl_source: declared
  description: The Function API from ConductorOne — 5 operation(s) for function.
  name: ConductorOne Function API
  phrasing_intents:
  - id: c1.api.functions.v1.FunctionsService.ListFunctions
    intent: List code functions
    question: Which code functions are available in my ConductorOne instance?
  - id: c1.api.functions.v1.FunctionsService.CreateFunction
    intent: Create a code function
    question: How do I add a new code function to ConductorOne?
  - id: c1.api.functions.v1.FunctionsService.Invoke
    intent: Invoke a code function
    question: How do I run a function's code?
  - id: c1.api.functions.v1.FunctionsService.DeleteFunction
    intent: Delete a code function
    question: How do I remove a function?
  - id: c1.api.functions.v1.FunctionsService.GetFunction
    intent: Get a code function
    question: What type and content does a function have?
  - id: c1.api.functions.v1.FunctionsService.UpdateFunction
    intent: Update a function's metadata
    question: How do I rename a function or change its description?
  - id: c1.api.functions.v1.FunctionsSearch.Search
    intent: Search functions
    question: Which functions match a query?
  phrasing_ops: 7
  slug: conductorone-function-api
- baseURL: https://example.conductor.one
  baseurl_source: declared
  description: The Function Commit API from ConductorOne — 2 operation(s) for function commit.
  name: ConductorOne Function Commit API
  phrasing_intents:
  - id: c1.api.functions.v1.FunctionsService.ListCommits
    intent: List a function's commit history
    question: What commits have been made to my function over time?
  - id: c1.api.functions.v1.FunctionsService.Commit
    intent: Save a new version of a function
    question: How do I save a new version of my function code?
  - id: c1.api.functions.v1.FunctionsService.GetCommit
    intent: Get a function version's code
    question: What code was in a specific version of my function?
  phrasing_ops: 3
  slug: conductorone-function-commit-api
- baseURL: https://example.conductor.one
  baseurl_source: declared
  description: The Function Tag API from ConductorOne — 1 operation(s) for function tag.
  name: ConductorOne Function Tag API
  phrasing_intents:
  - id: c1.api.functions.v1.FunctionsService.ListTags
    intent: List a function's tags
    question: Which tags are attached to a function?
  - id: c1.api.functions.v1.FunctionsService.CreateTag
    intent: Tag a function's commit
    question: How do I create a named reference to a specific commit of a function?
  phrasing_ops: 2
  slug: conductorone-function-tag-api
- baseURL: https://example.conductor.one
  baseurl_source: declared
  description: The Org Domain API from ConductorOne — 1 operation(s) for org domain.
  name: ConductorOne Org Domain API
  phrasing_intents:
  - id: c1.api.settings.v1.OrgDomainService.List
    intent: List allowed email domains
    question: Which email domains are allowed for my organization?
  - id: c1.api.settings.v1.OrgDomainService.Update
    intent: Update allowed email domains
    question: How do I change which email domains are allowed?
  phrasing_ops: 2
  slug: conductorone-org-domain-api
- baseURL: https://example.conductor.one
  baseurl_source: declared
  description: The Personal Client API from ConductorOne — 3 operation(s) for personal client.
  name: ConductorOne Personal Client API
  phrasing_intents:
  - id: c1.api.iam.v1.PersonalClientService.List
    intent: List my personal client credentials
    question: Which personal client credentials have I created?
  - id: c1.api.iam.v1.PersonalClientService.Create
    intent: Create a personal client credential
    question: How do I create a personal client credential for my own use?
  - id: c1.api.iam.v1.PersonalClientService.Delete
    intent: Delete a personal client credential
    question: How do I delete a personal client credential I no longer use?
  - id: c1.api.iam.v1.PersonalClientService.Get
    intent: Get a personal client credential
    question: What roles and expiry does a specific personal client have?
  - id: c1.api.iam.v1.PersonalClientService.Update
    intent: Update a personal client credential
    question: Can I rotate the credentials of a personal client I already made?
  - id: c1.api.iam.v1.PersonalClientSearchService.Search
    intent: Search personal client credentials across users
    question: Can I search personal client credentials across all users?
  phrasing_ops: 6
  slug: conductorone-personal-client-api
- baseURL: https://example.conductor.one
  baseurl_source: declared
  description: The Policy API from ConductorOne — 5 operation(s) for policy.
  name: ConductorOne Policy API
  phrasing_intents:
  - id: c1.api.policy.v1.Policies.List
    intent: List policies
    question: Which policies are configured in ConductorOne?
  - id: c1.api.policy.v1.Policies.Create
    intent: Create a policy
    question: How do I create a new policy with a display name?
  - id: c1.api.policy.v1.Policies.Delete
    intent: Delete a policy
    question: How do I delete a policy?
  - id: c1.api.policy.v1.Policies.Get
    intent: Get a policy
    question: What are the rules of a specific policy?
  - id: c1.api.policy.v1.Policies.Update
    intent: Update a policy
    question: How do I change the rules of an existing policy?
  - id: c1.api.policy.v1.AccountProvisionPolicyTest.Test
    intent: Test an account provision policy
    question: Can I test an account provision policy with a CEL expression?
  - id: c1.api.policy.v1.PolicyValidate.ValidateCEL
    intent: Validate a CEL expression against policies
    question: How do I check a CEL expression against my policies?
  - id: c1.api.policy.v1.PolicySearch.Search
    intent: Search policies
    question: Which policies match a display name?
  phrasing_ops: 8
  slug: conductorone-policy-api
- baseURL: https://example.conductor.one
  baseurl_source: declared
  description: The Request Catalog API from ConductorOne — 13 operation(s) for request catalog.
  name: ConductorOne Request Catalog API
  phrasing_intents:
  - id: c1.api.requestcatalog.v1.RequestCatalogManagementService.List
    intent: List request catalogs
    question: What request catalogs exist in my tenant?
  - id: c1.api.requestcatalog.v1.RequestCatalogManagementService.Create
    intent: Create a request catalog
    question: How do I create a catalog where users can request entitlements?
  - id: c1.api.requestcatalog.v1.RequestCatalogManagementService.ListAllEntitlementIdsPerApp
    intent: List all entitlement IDs in a catalog
    question: Which entitlement IDs are in a request catalog?
  - id: c1.api.requestcatalog.v1.RequestCatalogManagementService.ListEntitlementsPerCatalog
    intent: List requestable entitlements in a catalog
    question: What entitlements can users request from a catalog?
  - id: c1.api.requestcatalog.v1.RequestCatalogManagementService.UpdateAppEntitlements
    intent: Update a catalog's app entitlements
    question: How do I change which app entitlements a catalog offers?
  - id: c1.api.requestcatalog.v1.RequestCatalogManagementService.RemoveAppEntitlements
    intent: Remove app entitlements from a catalog
    question: How do I take app entitlements out of a request catalog?
  - id: c1.api.requestcatalog.v1.RequestCatalogManagementService.AddAppEntitlements
    intent: Add app entitlements to a catalog
    question: How do I add new app entitlements to a request catalog?
  - id: c1.api.requestcatalog.v1.RequestCatalogManagementService.RemoveAccessEntitlements
    intent: Remove visibility bindings from a catalog
    question: How do I stop certain users from seeing a catalog?
  phrasing_ops: 20
  slug: conductorone-request-catalog-api
- baseURL: https://example.conductor.one
  baseurl_source: declared
  description: The Request Schema API from ConductorOne — 2 operation(s) for request schema.
  name: ConductorOne Request Schema API
  phrasing_intents:
  - id: c1.api.request_schema.v1.RequestSchemaService.Create
    intent: Create a request schema
    question: How do I define the fields a request must have before it can be submitted?
  - id: c1.api.request_schema.v1.RequestSchemaService.Delete
    intent: Delete a request schema
    question: How do I delete a request schema I no longer use?
  - id: c1.api.request_schema.v1.RequestSchemaService.Get
    intent: Get a request schema
    question: What fields does a particular request schema define?
  - id: c1.api.request_schema.v1.RequestSchemaService.Update
    intent: Update a request schema
    question: How do I change the fields of an existing request schema?
  phrasing_ops: 4
  slug: conductorone-request-schema-api
- baseURL: https://example.conductor.one
  baseurl_source: declared
  description: The Request Schema Entitlement Binding API from ConductorOne — 1 operation(s) for request schema entitlement binding.
  name: ConductorOne Request Schema Entitlement Binding API
  phrasing_intents:
  - id: c1.api.request_schema.v1.RequestSchemaService.RemoveEntitlementBinding
    intent: Unbind a request schema from an entitlement
    question: How do I stop requiring a request for an entitlement?
  - id: c1.api.request_schema.v1.RequestSchemaService.CreateEntitlementBinding
    intent: Bind a request schema to an entitlement
    question: How do I require a request for a particular entitlement?
  - id: c1.api.request_schema.v1.RequestSchemaService.FindBindingForAppEntitlement
    intent: Find the request schema binding for an entitlement
    question: Which request schema is bound to a given app entitlement?
  phrasing_ops: 3
  slug: conductorone-request-schema-entitlement-binding-api
- baseURL: https://example.conductor.one
  baseurl_source: declared
  description: The Risk Level API from ConductorOne — 2 operation(s) for risk level.
  name: ConductorOne Risk Level API
  phrasing_intents:
  - id: c1.api.attribute.v1.Attributes.ListRiskLevels
    intent: List risk levels
    question: What risk levels are defined for my attributes?
  - id: c1.api.attribute.v1.Attributes.CreateRiskLevelAttributeValue
    intent: Create a risk level attribute value
    question: How do I add a new risk level value?
  - id: c1.api.attribute.v1.Attributes.DeleteRiskLevelAttributeValue
    intent: Delete a risk level attribute value
    question: How do I remove a risk level attribute value?
  - id: c1.api.attribute.v1.Attributes.GetRiskLevelAttributeValue
    intent: Get a risk level attribute value
    question: What value does a given risk level attribute hold?
  phrasing_ops: 4
  slug: conductorone-risk-level-api
- baseURL: https://example.conductor.one
  baseurl_source: declared
  description: The Role API from ConductorOne — 2 operation(s) for role.
  name: ConductorOne Role API
  phrasing_intents:
  - id: c1.api.iam.v1.Roles.List
    intent: List IAM roles
    question: Which IAM roles exist in my ConductorOne tenant?
  - id: c1.api.iam.v1.Roles.Get
    intent: Get an IAM role
    question: What permissions does a specific role grant?
  - id: c1.api.iam.v1.Roles.Update
    intent: Update an IAM role
    question: How do I change the permissions of an existing role?
  phrasing_ops: 3
  slug: conductorone-role-api
- baseURL: https://example.conductor.one
  baseurl_source: declared
  description: The Session Settings API from ConductorOne — 2 operation(s) for session settings.
  name: ConductorOne Session Settings API
  phrasing_intents:
  - id: c1.api.settings.v1.SessionSettingsService.Get
    intent: Get the current session settings
    question: What session settings are currently configured?
  - id: c1.api.settings.v1.SessionSettingsService.Update
    intent: Update the session settings
    question: How do I change the session settings?
  - id: c1.api.settings.v1.SessionSettingsService.TestSourceIP
    intent: Test whether an IP would be allowed
    question: Would a given source IP be allowed by the session settings?
  phrasing_ops: 3
  slug: conductorone-session-settings-api
- baseURL: https://example.conductor.one
  baseurl_source: declared
  description: The Step Up Authentication Providers API from ConductorOne — 5 operation(s) for step up authentication providers.
  name: ConductorOne Step Up Authentication Providers API
  phrasing_intents:
  - id: c1.api.stepup.v1.StepUpProviderService.Search
    intent: Search step-up authentication providers
    question: Which step-up providers are configured for conditional access?
  - id: c1.api.stepup.v1.StepUpProviderService.List
    intent: List step-up authentication providers
    question: What step-up providers are configured?
  - id: c1.api.stepup.v1.StepUpProviderService.Create
    intent: Create a step-up authentication provider
    question: How do I add a step-up provider for conditional access?
  - id: c1.api.stepup.v1.StepUpProviderService.Delete
    intent: Delete a step-up authentication provider
    question: How do I remove a step-up provider?
  - id: c1.api.stepup.v1.StepUpProviderService.Get
    intent: Get a step-up authentication provider
    question: How do I view one step-up provider's settings?
  - id: c1.api.stepup.v1.StepUpProviderService.Update
    intent: Update a step-up authentication provider
    question: Can I change the issuer URL of an existing step-up provider?
  - id: c1.api.stepup.v1.StepUpProviderService.UpdateSecret
    intent: Rotate a step-up provider's client secret
    question: How do I rotate the client secret of a step-up provider?
  - id: c1.api.stepup.v1.StepUpProviderService.Test
    intent: Test a step-up authentication provider
    question: How do I verify a step-up provider works?
  phrasing_ops: 8
  slug: conductorone-step-up-authentication-providers-api
- baseURL: https://example.conductor.one
  baseurl_source: declared
  description: The Step Up Authentication Transactions API from ConductorOne — 2 operation(s) for step up authentication transactions.
  name: ConductorOne Step Up Authentication Transactions API
  phrasing_intents:
  - id: c1.api.stepup.v1.StepUpTransactionService.Search
    intent: Search step-up authentication transactions
    question: Which step-up transactions were issued to a particular user?
  - id: c1.api.stepup.v1.StepUpTransactionService.Get
    intent: Get a step-up transaction
    question: How do I look up one step-up authentication transaction by ID?
  phrasing_ops: 2
  slug: conductorone-step-up-authentication-transactions-api
- baseURL: https://example.conductor.one
  baseurl_source: declared
  description: The System Log API from ConductorOne — 1 operation(s) for system log.
  name: ConductorOne System Log API
  phrasing_intents:
  - id: c1.api.systemlog.v1.SystemLogService.ListEvents
    intent: List system log events
    question: How do I pull ConductorOne system log events for sync?
  phrasing_ops: 1
  slug: conductorone-system-log-api
- baseURL: https://example.conductor.one
  baseurl_source: declared
  description: The System Log Exporter API from ConductorOne — 4 operation(s) for system log exporter.
  name: ConductorOne System Log Exporter API
  phrasing_intents:
  - id: c1.api.systemlog.v1.ExportsSearchService.Search
    intent: Search system log exports
    question: Can I search system log exports by display name or reference?
  - id: c1.api.systemlog.v1.ExportService.List
    intent: List system log exports
    question: Which system log exports are configured?
  - id: c1.api.systemlog.v1.ExportService.Create
    intent: Create a system log export
    question: How do I export system logs to a destination?
  - id: c1.api.systemlog.v1.ExportService.Delete
    intent: Delete a system log export
    question: How do I stop a system log export?
  - id: c1.api.systemlog.v1.ExportService.Get
    intent: Get a system log export
    question: What destination does a specific log export use?
  - id: c1.api.systemlog.v1.ExportService.Update
    intent: Update a system log export
    question: Can I change the destination of an existing log export?
  - id: c1.api.systemlog.v1.ExportService.ListEvents
    intent: List events for a log export
    question: What events have happened on a system log export?
  phrasing_ops: 7
  slug: conductorone-system-log-exporter-api
- baseURL: https://example.conductor.one
  baseurl_source: declared
  description: The Task API from ConductorOne — 19 operation(s) for task.
  name: ConductorOne Task API
  phrasing_intents:
  - id: c1.api.task.v1.TaskSearchService.Search
    intent: Search access review tasks
    question: Which access review tasks are assigned to a given user?
  - id: c1.api.task.v1.TaskAudit.List
    intent: List task audit events
    question: Where can I see the audit trail of a task?
  - id: c1.api.task.v1.TaskService.CreateGrantTask
    intent: Request a grant of app access
    question: How do I request a user be granted access to an app?
  - id: c1.api.task.v1.TaskService.CreateOffboardingTask
    intent: Create an offboarding task
    question: How do I offboard a user from all their apps?
  - id: c1.api.task.v1.TaskService.CreateRevokeTask
    intent: Revoke app access
    question: How do I revoke a user's access to an app?
  - id: c1.api.task.v1.TaskService.Get
    intent: Get an access review task
    question: What is the state of a specific access review task?
  - id: c1.api.task.v1.TaskActionsService.Approve
    intent: Approve a policy step on a task
    question: How do I approve a pending policy step on a task?
  - id: c1.api.task.v1.TaskActionsService.ApproveWithStepUp
    intent: Approve a task with step-up authentication
    question: How do I approve a task that needs step-up authentication?
  phrasing_ops: 19
  slug: conductorone-task-api
- baseURL: https://example.conductor.one
  baseurl_source: declared
  description: The User API from ConductorOne — 5 operation(s) for user.
  name: ConductorOne User API
  phrasing_intents:
  - id: c1.api.user.v1.UserSearch.Search
    intent: Search users
    question: How do I find users in a particular department?
  - id: c1.api.user.v1.UserService.List
    intent: List users
    question: What users exist in my account?
  - id: c1.api.user.v1.UserService.Get
    intent: Get a user
    question: How do I look up one user by ID?
  - id: c1.api.user.v1.UserService.GetUserProfileTypes
    intent: List a user's profile types
    question: What profile types are defined for a user?
  - id: c1.api.user.v1.UserService.SetExpiringUserDelegationBindingByAdmin
    intent: Delegate a user's access for a time
    question: How do I let an admin temporarily take over a user's account?
  phrasing_ops: 5
  slug: conductorone-user-api
- baseURL: https://example.conductor.one
  baseurl_source: declared
  description: The Webhook API from ConductorOne — 4 operation(s) for webhook.
  name: ConductorOne Webhook API
  phrasing_intents:
  - id: c1.api.webhooks.v1.WebhooksSearch.Search
    intent: Search webhooks
    question: Which webhooks are configured in ConductorOne?
  - id: c1.api.webhooks.v1.WebhooksService.List
    intent: List webhooks
    question: What webhooks are configured?
  - id: c1.api.webhooks.v1.WebhooksService.Create
    intent: Create a webhook
    question: How do I add a webhook that receives events?
  - id: c1.api.webhooks.v1.WebhooksService.Delete
    intent: Delete a webhook
    question: How do I remove a webhook?
  - id: c1.api.webhooks.v1.WebhooksService.Get
    intent: Get a webhook
    question: What URL and settings does a specific webhook have?
  - id: c1.api.webhooks.v1.WebhooksService.Update
    intent: Update a webhook
    question: How do I change the URL of an existing webhook?
  - id: c1.api.webhooks.v1.WebhooksService.Test
    intent: Send a test event to a webhook
    question: Can I send a test event to a webhook to check it works?
  phrasing_ops: 7
  slug: conductorone-webhook-api
- baseURL: https://example.conductor.one
  baseurl_source: declared
  description: The App Users API from ConductorOne — 5 operation(s) for app users.
  name: ConductorOne App Users API
  phrasing_intents:
  - id: c1.api.app.v1.AppUserService.List
    intent: List app users in an app
    question: Which app users have been provisioned into my SaaS app?
  - id: c1.api.app.v1.AppUserService.ListAppUserCredentials
    intent: List credentials for an app user
    question: What credentials are stored for a particular app user?
  - id: c1.api.app.v1.AppUserService.ListAppUsersForUser
    intent: List app users a person has access to
    question: Which app users does a given person have access to?
  - id: c1.api.app.v1.AppUserService.Update
    intent: Update an app user
    question: Can I change the type of an existing app user?
  - id: c1.api.app.v1.AppUserService.Search
    intent: Search app users
    question: Can I find app users whose status is disabled?
  phrasing_ops: 5
  slug: conductorone-app-users-api
artifact_total: 105
asyncapis:
- description: ''
  name: Conductorone Webhooks
  slug: conductorone-webhooks
collections:
- collection_type: open
  name: ConductorOne Access Conflict API
  slug: open-conductorone-access-conflict-api
- collection_type: open
  name: ConductorOne Access Conflict App API
  slug: open-conductorone-app-api
- collection_type: open
  name: ConductorOne Access Conflict App Entitlement API
  slug: open-conductorone-app-entitlement-api
- collection_type: open
  name: ConductorOne Access Conflict App Entitlement Automation API
  slug: open-conductorone-app-entitlement-automation-api
- collection_type: open
  name: ConductorOne Access Conflict App Entitlement Automation Exclusion API
  slug: open-conductorone-app-entitlement-automation-exclusion-api
- collection_type: open
  name: ConductorOne Access Conflict App Entitlement Monitor Binding API
  slug: open-conductorone-app-entitlement-monitor-binding-api
- collection_type: open
  name: ConductorOne Access Conflict App Entitlement Owner API
  slug: open-conductorone-app-entitlement-owner-api
- collection_type: open
  name: ConductorOne Access Conflict App Entitlement Proxy Binding API
  slug: open-conductorone-app-entitlement-proxy-binding-api
- collection_type: open
  name: ConductorOne Access Conflict App Entitlement User Binding API
  slug: open-conductorone-app-entitlement-user-binding-api
- collection_type: open
  name: ConductorOne Access Conflict App Entitlement User Binding Feed API
  slug: open-conductorone-app-entitlement-user-binding-feed-api
- collection_type: open
  name: ConductorOne Access Conflict App Entitlement User Binding History API
  slug: open-conductorone-app-entitlement-user-binding-history-api
- collection_type: open
  name: ConductorOne Access Conflict App Owner API
  slug: open-conductorone-app-owner-api
- collection_type: open
  name: ConductorOne Access Conflict App Reports API
  slug: open-conductorone-app-reports-api
- collection_type: open
  name: ConductorOne Access Conflict App Resource API
  slug: open-conductorone-app-resource-api
- collection_type: open
  name: ConductorOne Access Conflict App Resource Owner API
  slug: open-conductorone-app-resource-owner-api
- collection_type: open
  name: ConductorOne Access Conflict App Resource Type API
  slug: open-conductorone-app-resource-type-api
- collection_type: open
  name: ConductorOne Access Conflict App Usage Controls API
  slug: open-conductorone-app-usage-controls-api
- collection_type: open
  name: ConductorOne Access Conflict AppAccessRequestDefaults API
  slug: open-conductorone-appaccessrequestdefaults-api
- collection_type: open
  name: ConductorOne Access Conflict AppUsers API
  slug: open-conductorone-appusers-api
- collection_type: open
  name: ConductorOne Access Conflict Attribute API
  slug: open-conductorone-attribute-api
- collection_type: open
  name: ConductorOne Access Conflict Auth API
  slug: open-conductorone-auth-api
- collection_type: open
  name: ConductorOne Access Conflict Automations API
  slug: open-conductorone-automations-api
- collection_type: open
  name: ConductorOne Access Conflict AWS External ID Settings API
  slug: open-conductorone-aws-external-id-settings-api
- collection_type: open
  name: ConductorOne Access Conflict Compliance Framework API
  slug: open-conductorone-compliance-framework-api
- collection_type: open
  name: ConductorOne Access Conflict Connector API
  slug: open-conductorone-connector-api
- collection_type: open
  name: ConductorOne Access Conflict Connector Catalog API
  slug: open-conductorone-connector-catalog-api
- collection_type: open
  name: ConductorOne Access Conflict Directory API
  slug: open-conductorone-directory-api
- collection_type: open
  name: ConductorOne Access Conflict Function API
  slug: open-conductorone-function-api
- collection_type: open
  name: ConductorOne Access Conflict Function Commit API
  slug: open-conductorone-function-commit-api
- collection_type: open
  name: ConductorOne Access Conflict Function Tag API
  slug: open-conductorone-function-tag-api
- collection_type: open
  name: ConductorOne Access Conflict Org Domain API
  slug: open-conductorone-org-domain-api
- collection_type: open
  name: ConductorOne Access Conflict Personal Client API
  slug: open-conductorone-personal-client-api
- collection_type: open
  name: ConductorOne Access Conflict Policy API
  slug: open-conductorone-policy-api
- collection_type: open
  name: ConductorOne Access Conflict Request Catalog API
  slug: open-conductorone-request-catalog-api
- collection_type: open
  name: ConductorOne Access Conflict Request Schema API
  slug: open-conductorone-request-schema-api
- collection_type: open
  name: ConductorOne Access Conflict Request Schema Entitlement Binding API
  slug: open-conductorone-request-schema-entitlement-binding-api
- collection_type: open
  name: ConductorOne Access Conflict Risk Level API
  slug: open-conductorone-risk-level-api
- collection_type: open
  name: ConductorOne Access Conflict Role API
  slug: open-conductorone-role-api
- collection_type: open
  name: ConductorOne Access Conflict Session Settings API
  slug: open-conductorone-session-settings-api
- collection_type: open
  name: ConductorOne Access Conflict Step Up Authentication Providers API
  slug: open-conductorone-step-up-authentication-providers-api
- collection_type: open
  name: ConductorOne Access Conflict Step Up Authentication Transactions API
  slug: open-conductorone-step-up-authentication-transactions-api
- collection_type: open
  name: ConductorOne Access Conflict System Log API
  slug: open-conductorone-system-log-api
- collection_type: open
  name: ConductorOne Access Conflict System Log Exporter API
  slug: open-conductorone-system-log-exporter-api
- collection_type: open
  name: ConductorOne Access Conflict Task API
  slug: open-conductorone-task-api
- collection_type: open
  name: ConductorOne Access Conflict User API
  slug: open-conductorone-user-api
- collection_type: open
  name: ConductorOne Access Conflict Webhook API
  slug: open-conductorone-webhook-api
common:
- group: commercial
  href: https://artifacts.apis.io/conductorone/plans/conductorone-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/conductorone-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/conductorone/capabilities/conductorone-capability-edges.yml
  title: ConductorOne Business Capability Map
  type: CapabilityMap
  url: capabilities/conductorone-capability-edges.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.c1.ai/
- group: auth
  href: https://artifacts.apis.io/conductorone/security/conductorone-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/conductorone-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/conductorone/security/conductorone-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/conductorone-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/conductorone/agentic-access/conductorone-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/conductorone-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/conductorone/scopes/conductorone-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/conductorone-scopes.yml
- group: auth
  href: https://artifacts.apis.io/conductorone/authentication/conductorone-authentication.yml
  title: ''
  type: Authentication
  url: authentication/conductorone-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.conductorone.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.c1.ai/docs/developer/intro
- group: docs
  title: ''
  type: Documentation
  url: https://www.c1.ai/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://www.c1.ai/docs/conductorone-api/api
- group: start
  title: ''
  type: GettingStarted
  url: https://www.c1.ai/docs/conductorone-api/authenticate
- group: company
  title: ''
  type: Blog
  url: https://www.c1.ai/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/conductorone
- group: commercial
  title: ''
  type: Pricing
  url: https://www.c1.ai/pricing
- group: start
  title: ''
  type: Login
  url: https://app.conductor.one/login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.c1.ai/privacy-policy
- group: build
  title: ''
  type: Postman
  url: https://github.com/conductorone/conductorone-sdk-postman
- group: build
  href: https://artifacts.apis.io/conductorone/packages/conductorone-packages.yml
  title: ''
  type: Packages
  url: packages/conductorone-packages.yml
- group: build
  href: https://artifacts.apis.io/conductorone/packages/conductorone-packages.yml
  title: ''
  type: SDKs
  url: packages/conductorone-packages.yml
- group: build
  href: https://artifacts.apis.io/conductorone/cli/conductorone-cli.yml
  title: ''
  type: CLI
  url: cli/conductorone-cli.yml
- group: agent
  href: https://artifacts.apis.io/conductorone/mcp/conductorone-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/conductorone-mcp.yml
- group: agent
  href: https://artifacts.apis.io/conductorone/llms/conductorone-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/conductorone-llms.txt
- group: other
  href: https://artifacts.apis.io/conductorone/overlays/conductorone-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/conductorone-openapi-overlay.yaml
- group: design
  href: https://artifacts.apis.io/conductorone/conventions/conductorone-conventions.yml
  title: ''
  type: Conventions
  url: conventions/conductorone-conventions.yml
- group: design
  href: https://artifacts.apis.io/conductorone/errors/conductorone-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/conductorone-error-codes.yml
- group: design
  href: https://artifacts.apis.io/conductorone/data-model/conductorone-data-model.yml
  title: ''
  type: DataModel
  url: data-model/conductorone-data-model.yml
- group: design
  href: https://artifacts.apis.io/conductorone/lifecycle/conductorone-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/conductorone-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.c1.ai/
- group: design
  href: https://artifacts.apis.io/conductorone/conformance/conductorone-conformance.yml
  title: ''
  type: Conformance
  url: conformance/conductorone-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.c1.ai/
- group: design
  href: https://artifacts.apis.io/conductorone/asyncapi/conductorone-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/conductorone-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/conductorone/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.c1.ai/docs/product/release-notes
- group: auth
  title: ''
  type: Security
  url: https://www.c1.ai/security
- group: other
  href: https://artifacts.apis.io/conductorone/privacy/conductorone-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/conductorone-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/conductorone/compliance/conductorone-compliance.yml
  title: ''
  type: Attestations
  url: compliance/conductorone-compliance.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/conductorone/agent-tui
created: '2026-07-17'
description: ConductorOne (now branded C1) is an identity security and access governance platform that automates access reviews, just-in-time access requests, provisioning, role mining, and least-privilege enforcement across 400+ connected apps and cloud infrastructure, plus governance of AI/MCP access. Its HTTP API lets teams manage apps, entitlements, users, access reviews, automations, connectors, policies, and audit data, and integrate identity security directly into internal tools and developer workflows. The API is documented with a full OpenAPI 3.1 spec and backed by Go and TypeScript SDKs, a Terraform provider, a Postman collection, and the c1i/cone command-line tools.
finops:
- has_sources: true
  method: derived
  name: ConductorOne Finops
  primary_unit: ''
  service_category: ''
  slug: conductorone-finops
  template: true
image: https://www.c1.ai/favicon.ico
layout: provider
modified: '2026-07-18'
name: ConductorOne
nav: Providers
network: true
overview: 'ConductorOne publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 46 APIs, including Access Conflict API, App API, App Entitlement API, and 43 more. Tagged areas include Company, Cloud Saas, Identity Security, Access Governance, and Identity and Access Management.


  The ConductorOne catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  ConductorOne''s developer surface includes authentication, documentation, API reference, getting-started guide, engineering blog, pricing, CLI, and 32 more developer resources.'
plans:
- name: ConductorOne Plans Pricing
  plan_count: 2
  slug: conductorone-plans-pricing
random_paper: 19
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: ConductorOne API Rules
  rule_count: 56
  severity_counts:
    error: 50
    hint: 0
    info: 2
    warn: 4
  slug: conductorone-rules
scopes:
- name: ConductorOne Scopes
  scope_count: 0
  slug: conductorone-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: strong
  composite: 59.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.38
      facet: regulatory
      mean: 15.1
      score: 37.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.53
  coverage:
    artifact_dirs: 38
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 65.5
    developer_ergonomics: 73.8
    discoverability: 73.2
    operational_transparency: 42.9
  previous_composite: 59.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 46
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 37.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/conductorone/conductorone-2026-07-25T210248.png
security:
- kind: authentication
  name: ConductorOne Authentication
  slug: conductorone-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: ConductorOne Domain Security
  slug: conductorone-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: ConductorOne Vulnerability Disclosure
  slug: conductorone-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: ConductorOne Trust Center
  slug: conductorone-trust-center
  summary_line: SOC 2
skill_count: 3
skills:
- name: Grant and revoke access with ConductorOne
  slug: conductorone-grant-access
  url: https://artifacts.apis.io/conductorone/skills/conductorone-grant-access.md
- name: Register and test a ConductorOne outbound webhook
  slug: conductorone-register-webhook
  url: https://artifacts.apis.io/conductorone/skills/conductorone-register-webhook.md
- name: Configure a self-service access request catalog
  slug: conductorone-self-service-request
  url: https://artifacts.apis.io/conductorone/skills/conductorone-self-service-request.md
slug: conductorone
tags:
- Company
- Cloud Saas
- Identity Security
- Access Governance
- Identity and Access Management
- Access Reviews
- Provisioning
- Least Privilege
- MCP Governance
- Security
website: https://www.conductorone.com/
---
