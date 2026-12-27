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
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: verified
    mcp_tool_quality: full
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 52.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 99
  human_in_the_loop: 0
  name: Google Cloud Platform Agentic Access
  operation_count: 196
  slug: google-cloud-platform-agentic-access
  summary_line: 196 operations · 99 acting
api_count: 31
apis:
- description: Unified AI platform for building, deploying, and scaling ML models.
  name: Vertex AI API
  slug: vertex-ai-api
- baseURL: https://cloudasset.googleapis.com
  baseurl_source: declared
  description: The Assets API from Google Cloud Platform — 1 operation(s) for assets.
  name: Google Cloud Platform Assets API
  phrasing_intents:
  - id: cloudasset.assets.list
    intent: List assets in a project
    question: How do I list the assets in my Google Cloud project?
  phrasing_ops: 1
  slug: google-cloud-platform-assets-api
- baseURL: https://billingbudgets.googleapis.com
  baseurl_source: declared
  description: The BillingAccounts API from Google Cloud Platform — 10 operation(s) for billingaccounts.
  name: Google Cloud Platform Billing Accounts API
  phrasing_intents:
  - id: billingbudgets.billingAccounts.budgets.create
    intent: Create a budget on a billing account
    question: How do I set a monthly spend budget for a billing account?
  - id: billingbudgets.billingAccounts.budgets.list
    intent: List budgets on a billing account
    question: Which budgets have I set up on a billing account?
  - id: billingbudgets.billingAccounts.budgets.delete
    intent: Delete a budget on a billing account
    question: How do I remove a budget from a billing account?
  - id: billingbudgets.billingAccounts.budgets.patch
    intent: Update a budget on a billing account
    question: Can I change the spend threshold on an existing billing account budget?
  - id: billingbudgets.billingAccounts.budgets.get
    intent: Get a budget on a billing account
    question: What amount and thresholds does a specific billing account budget have?
  - id: cloudbilling.billingAccounts.setIamPolicy
    intent: Set the IAM policy on a billing account
    question: How do I grant a user access to a billing account?
  - id: cloudbilling.billingAccounts.list
    intent: List billing accounts I can view
    question: Which billing accounts does my current user have permission to view?
  - id: cloudbilling.billingAccounts.create
    intent: Create a subaccount under a billing account
    question: How do I create a new subaccount under an existing billing account?
  phrasing_ops: 16
  slug: google-cloud-platform-billingaccounts-api
- baseURL: https://cloudbilling.googleapis.com
  baseurl_source: declared
  description: The Card API from Google Cloud Platform — 1 operation(s) for card.
  name: Google Cloud Platform Card API
  phrasing_intents:
  - id: cloudbilling.getCard
    intent: Get the agent's card
    question: What card does the agent have set up?
  phrasing_ops: 1
  slug: google-cloud-platform-card-api
- baseURL: https://cloudasset.googleapis.com
  baseurl_source: declared
  description: The Cloud Asset API V1 API API from Google Cloud Platform — 11 operation(s) for cloud asset api v1 api.
  name: Google Cloud Platform Cloud Asset API V1 API
  phrasing_intents:
  - id: cloudasset.analyzeIamPolicy
    intent: Analyze who has access to a resource
    question: Which users have access to a particular resource?
  - id: cloudasset.analyzeOrgPolicies
    intent: Analyze org policies for a constraint
    question: Which organization policies apply to a given constraint?
  - id: cloudasset.exportAssets
    intent: Export assets to Cloud Storage or BigQuery
    question: Can I export my cloud assets to a Cloud Storage bucket or BigQuery table?
  - id: cloudasset.searchAllIamPolicies
    intent: Search IAM policies across a scope
    question: Which IAM policies grant a given role to anyone in my project?
  - id: cloudasset.analyzeOrgPolicyGovernedContainers
    intent: Find containers governed by a policy constraint
    question: Which folders and projects are governed by an organization policy constraint?
  - id: cloudasset.analyzeMove
    intent: Preview moving a resource to a new parent
    question: What would happen if I moved a project to a different folder?
  - id: cloudasset.searchAllResources
    intent: Search all cloud resources
    question: What compute and storage resources exist in my project?
  - id: cloudasset.analyzeIamPolicyLongrunning
    intent: Analyze IAM access and write results to storage
    question: Can I run a large IAM access analysis and write the results to Cloud Storage or BigQuery?
  phrasing_ops: 11
  slug: google-cloud-platform-cloud-asset-api-v1-api-api
- baseURL: https://cloudasset.googleapis.com
  baseurl_source: declared
  description: The EffectiveIamPolicies API from Google Cloud Platform — 1 operation(s) for effectiveiampolicies.
  name: Google Cloud Platform Effective Iam Policies API
  phrasing_intents:
  - id: cloudasset.effectiveIamPolicies.batchGet
    intent: Get effective IAM policies for several resources
    question: What policy applies to a group of resources when I list them together?
  phrasing_ops: 1
  slug: google-cloud-platform-effectiveiampolicies-api
- baseURL: https://cloudresourcemanager.googleapis.com
  baseurl_source: declared
  description: The EffectiveTags API from Google Cloud Platform — 1 operation(s) for effectivetags.
  name: Google Cloud Platform Effective Tags API
  phrasing_intents:
  - id: cloudresourcemanager.effectiveTags.list
    intent: List effective tags on a resource
    question: What effective tags are applied to a folder or project?
  phrasing_ops: 1
  slug: google-cloud-platform-effectivetags-api
- baseURL: https://cloudasset.googleapis.com
  baseurl_source: declared
  description: The Feeds API from Google Cloud Platform — 2 operation(s) for feeds.
  name: Google Cloud Platform Feeds API
  phrasing_intents:
  - id: cloudasset.feeds.create
    intent: Create an asset feed
    question: How do I start exporting asset updates to a destination?
  - id: cloudasset.feeds.list
    intent: List asset feeds
    question: Which asset feeds are listening to updates in my project?
  - id: cloudasset.feeds.delete
    intent: Delete an asset feed
    question: How do I stop exporting asset updates by deleting a feed?
  - id: cloudasset.feeds.get
    intent: Get an asset feed
    question: What filter and destination does a specific asset feed have?
  - id: cloudasset.feeds.patch
    intent: Update an asset feed
    question: How do I change the filter on an existing asset feed?
  phrasing_ops: 5
  slug: google-cloud-platform-feeds-api
- baseURL: https://cloudresourcemanager.googleapis.com
  baseurl_source: declared
  description: The Folders API from Google Cloud Platform — 22 operation(s) for folders.
  name: Google Cloud Platform Folders API
  phrasing_intents:
  - id: cloudresourcemanager.folders.getIamPolicy
    intent: Get a folder's IAM policy
    question: What access control policy is set on a folder?
  - id: cloudresourcemanager.folders.create
    intent: Create a folder
    question: How do I create a new folder under a parent?
  - id: cloudresourcemanager.folders.list
    intent: List folders under a parent
    question: Which folders sit under a given parent folder?
  - id: cloudresourcemanager.folders.delete
    intent: Delete a folder
    question: How do I delete a folder?
  - id: cloudresourcemanager.folders.patch
    intent: Rename a folder
    question: Can I change a folder's display name?
  - id: cloudresourcemanager.folders.get
    intent: Get a folder
    question: What are the details of a specific folder?
  - id: cloudresourcemanager.folders.move
    intent: Move a folder under a new parent
    question: How do I move a folder to a different parent?
  - id: cloudresourcemanager.folders.updateBoundaryConfig
    intent: Update a folder's boundary configuration
    question: How do I change the tag key on a folder's BoundaryConfig?
  phrasing_ops: 39
  slug: google-cloud-platform-folders-api
- baseURL: https://cloudresourcemanager.googleapis.com
  baseurl_source: declared
  description: The Liens API from Google Cloud Platform — 2 operation(s) for liens.
  name: Google Cloud Platform Liens API
  phrasing_intents:
  - id: cloudresourcemanager.liens.delete
    intent: Remove a lien from a resource
    question: How do I remove a lien that's blocking a resource?
  - id: cloudresourcemanager.liens.get
    intent: Get a lien on a resource
    question: How do I look up one lien on a project or folder?
  - id: cloudresourcemanager.liens.list
    intent: List liens on a resource
    question: Which liens are applied to a project or folder?
  - id: cloudresourcemanager.liens.create
    intent: Apply a lien to a resource
    question: How do I block certain actions on a project with a lien?
  phrasing_ops: 4
  slug: google-cloud-platform-liens-api
- baseURL: https://cloudresourcemanager.googleapis.com
  baseurl_source: declared
  description: The Locations API from Google Cloud Platform — 2 operation(s) for locations.
  name: Google Cloud Platform Locations API
  phrasing_intents:
  - id: cloudresourcemanager.locations.tagBindingCollections.get
    intent: Get a resource's direct tag bindings
    question: Which tag keys and values are directly attached to a GCP resource?
  - id: cloudresourcemanager.locations.tagBindingCollections.patch
    intent: Update a resource's direct tag bindings
    question: How do I change the tag keys directly bound to a resource?
  - id: cloudresourcemanager.locations.effectiveTagBindingCollections.get
    intent: Get a resource's effective tag bindings
    question: What tag bindings apply to a resource when inherited ones are included?
  phrasing_ops: 3
  slug: google-cloud-platform-locations-api
- baseURL: https://cloudbilling.googleapis.com
  baseurl_source: declared
  description: The Message API from Google Cloud Platform — 2 operation(s) for message.
  name: Google Cloud Platform Message API
  phrasing_intents:
  - id: cloudbilling.message.send
    intent: Send a blocking message to the agent
    question: How do I send a message to the Cloud Billing agent and wait for the task to finish?
  - id: cloudbilling.message.stream
    intent: Stream task updates for a message
    question: How do I stream task updates until a sent message's task is interrupted or terminal?
  phrasing_ops: 2
  slug: google-cloud-platform-message-api
- baseURL: https://cloudasset.googleapis.com
  baseurl_source: declared
  description: The Operations API from Google Cloud Platform — 2 operation(s) for operations.
  name: Google Cloud Platform Operations API
  phrasing_intents:
  - id: cloudasset.operations.get
    intent: Check a long-running Cloud Asset operation
    question: Has my long-running asset inventory operation finished?
  - id: cloudresourcemanager.operations.get
    intent: Check a Cloud Resource Manager long-running operation
    question: Has my Cloud Resource Manager operation finished?
  phrasing_ops: 2
  slug: google-cloud-platform-operations-api
- baseURL: https://cloudbilling.googleapis.com
  baseurl_source: declared
  description: The Organizations API from Google Cloud Platform — 22 operation(s) for organizations.
  name: Google Cloud Platform Organizations API
  phrasing_intents:
  - id: cloudbilling.organizations.billingAccounts.list
    intent: List billing accounts for an organization
    question: Which billing accounts can I view under an organization?
  - id: cloudbilling.organizations.billingAccounts.create
    intent: Create a billing subaccount
    question: How do I create a subaccount under an organization?
  - id: cloudbilling.organizations.billingAccounts.move
    intent: Move a billing account to another organization
    question: Can I move a billing account to a different parent organization?
  - id: cloudresourcemanager.organizations.updateBoundaryConfig
    intent: Update an organization's boundary config
    question: Can I change the tag key on an organization's boundary config?
  - id: cloudresourcemanager.organizations.getBoundaryConfig
    intent: Get an organization's boundary config
    question: What tag key is set on an organization's boundary config?
  - id: cloudresourcemanager.organizations.testIamPermissions
    intent: Check IAM permissions on an organization
    question: What permissions does my account have on an organization?
  - id: cloudresourcemanager.organizations.getIamPolicy
    intent: Get an organization's IAM policy
    question: What access control policy is set on an organization?
  - id: cloudresourcemanager.organizations.get
    intent: Get an organization
    question: What are the details of a Cloud organization?
  phrasing_ops: 39
  slug: google-cloud-platform-organizations-api
- baseURL: https://cloudbilling.googleapis.com
  baseurl_source: declared
  description: The Projects API from Google Cloud Platform — 19 operation(s) for projects.
  name: Google Cloud Platform Projects API
  phrasing_intents:
  - id: cloudbilling.projects.updateBillingInfo
    intent: Set or change a project's billing account
    question: How do I associate a project with a billing account?
  - id: cloudbilling.projects.getBillingInfo
    intent: Get a project's billing info
    question: Which billing account is a project currently billed to?
  - id: cloudresourcemanager.projects.setIamPolicy
    intent: Replace a project's IAM policy
    question: How do I replace the IAM policy on a project?
  - id: cloudresourcemanager.projects.getIamPolicy
    intent: Get a project's IAM policy
    question: What IAM roles are set on a project?
  - id: cloudresourcemanager.projects.get
    intent: Get a project's details
    question: What are the details of a specific project?
  - id: cloudresourcemanager.projects.delete
    intent: Delete a project
    question: How do I delete a project?
  - id: cloudresourcemanager.projects.patch
    intent: Update a project's display name and labels
    question: How do I rename a project or change its labels?
  - id: cloudresourcemanager.projects.search
    intent: Search projects by query
    question: How do I find projects that match a query?
  phrasing_ops: 32
  slug: google-cloud-platform-projects-api
- baseURL: https://cloudbilling.googleapis.com
  baseurl_source: declared
  description: The Services API from Google Cloud Platform — 2 operation(s) for services.
  name: Google Cloud Platform Services API
  phrasing_intents:
  - id: cloudbilling.services.list
    intent: List public cloud services
    question: Which Google Cloud services are available to bill?
  - id: cloudbilling.services.skus.list
    intent: List SKUs for a cloud service
    question: What pricing SKUs are available for a given cloud service?
  phrasing_ops: 2
  slug: google-cloud-platform-services-api
- baseURL: https://cloudresourcemanager.googleapis.com
  baseurl_source: declared
  description: The TagBindings API from Google Cloud Platform — 2 operation(s) for tagbindings.
  name: Google Cloud Platform Tag Bindings API
  phrasing_intents:
  - id: cloudresourcemanager.tagBindings.create
    intent: Bind a tag value to a resource
    question: How do I tag a project with a tag value?
  - id: cloudresourcemanager.tagBindings.list
    intent: List tag bindings on a resource
    question: Which tags are bound to a particular project or folder?
  - id: cloudresourcemanager.tagBindings.delete
    intent: Untag a resource
    question: How do I remove a tag from a project?
  phrasing_ops: 3
  slug: google-cloud-platform-tagbindings-api
- baseURL: https://cloudresourcemanager.googleapis.com
  baseurl_source: declared
  description: The TagKeys API from Google Cloud Platform — 6 operation(s) for tagkeys.
  name: Google Cloud Platform Tag Keys API
  phrasing_intents:
  - id: cloudresourcemanager.tagKeys.delete
    intent: Delete a TagKey
    question: How do I delete a TagKey?
  - id: cloudresourcemanager.tagKeys.patch
    intent: Update a TagKey
    question: How do I change the description or allowed values regex of a TagKey?
  - id: cloudresourcemanager.tagKeys.get
    intent: Get a TagKey
    question: How do I read a TagKey by its resource ID?
  - id: cloudresourcemanager.tagKeys.setIamPolicy
    intent: Set the IAM policy on a TagKey
    question: How do I replace the access policy on a TagKey?
  - id: cloudresourcemanager.tagKeys.list
    intent: List TagKeys under a parent
    question: Which TagKeys exist under an organization or project?
  - id: cloudresourcemanager.tagKeys.create
    intent: Create a TagKey
    question: How do I create a TagKey for tagging resources?
  - id: cloudresourcemanager.tagKeys.getIamPolicy
    intent: Get the IAM policy on a TagKey
    question: What access policy is set on a TagKey?
  - id: cloudresourcemanager.tagKeys.getNamespaced
    intent: Get a TagKey by its namespaced name
    question: How do I fetch a TagKey using its namespaced name?
  phrasing_ops: 9
  slug: google-cloud-platform-tagkeys-api
- baseURL: https://cloudbilling.googleapis.com
  baseurl_source: declared
  description: The Tasks API from Google Cloud Platform — 5 operation(s) for tasks.
  name: Google Cloud Platform Tasks API
  phrasing_intents:
  - id: cloudbilling.tasks.get
    intent: Get a task's current state
    question: What is the current state of a task I'm tracking?
  - id: cloudbilling.tasks.subscribe
    intent: Stream updates for a task
    question: How do I stream task updates as they happen?
  - id: cloudbilling.tasks.cancel
    intent: Cancel a task
    question: Can I cancel a task that is still in progress?
  - id: cloudbilling.tasks.pushNotificationConfigs.delete
    intent: Delete a task's push notification config
    question: How do I remove a push notification config from a task?
  - id: cloudbilling.tasks.pushNotificationConfigs.get
    intent: Get a task's push notification config
    question: How do I read the push notification config set on a task?
  - id: cloudbilling.tasks.pushNotificationConfigs.list
    intent: List push notification configs for a task
    question: Which push notification configs are set on a task?
  - id: cloudbilling.tasks.pushNotificationConfigs.create
    intent: Set a push notification config on a task
    question: How do I get push notifications sent to a URL when a task changes?
  phrasing_ops: 7
  slug: google-cloud-platform-tasks-api
- baseURL: https://cloudresourcemanager.googleapis.com
  baseurl_source: declared
  description: The V3:fetchResourceSemantics API from Google Cloud Platform — 1 operation(s) for v3:fetchresourcesemantics.
  name: Google Cloud Platform V3:fetch Resource Semantics API
  phrasing_intents:
  - id: cloudresourcemanager.fetchResourceSemantics
    intent: Get semantics for a resource
    question: What semantics are attached to a given GCP resource?
  phrasing_ops: 1
  slug: google-cloud-platform-v3-fetchresourcesemantics-api
- baseURL: https://cloudasset.googleapis.com
  baseurl_source: declared
  description: The Saved Queries API from Google Cloud Platform — 2 operation(s) for saved queries.
  name: Google Cloud Platform Saved Queries API
  phrasing_intents:
  - id: cloudasset.savedQueries.get
    intent: Get a saved asset query
    question: What content does a saved asset query hold?
  - id: cloudasset.savedQueries.delete
    intent: Delete a saved asset query
    question: Can I delete a saved asset query I no longer use?
  - id: cloudasset.savedQueries.patch
    intent: Update a saved asset query
    question: Can I change the description of a saved asset query?
  - id: cloudasset.savedQueries.list
    intent: List saved asset queries
    question: Which saved asset queries exist in my project?
  - id: cloudasset.savedQueries.create
    intent: Create a saved asset query
    question: How do I save a frequently run asset query?
  phrasing_ops: 5
  slug: google-cloud-platform-saved-queries-api
- baseURL: https://cloudresourcemanager.googleapis.com
  baseurl_source: declared
  description: The Tag Values API from Google Cloud Platform — 8 operation(s) for tag values.
  name: Google Cloud Platform Tag Values API
  phrasing_intents:
  - id: cloudresourcemanager.tagValues.getNamespaced
    intent: Look up a tag value by its namespaced name
    question: How do I resolve a tag value's namespaced name to its resource?
  - id: cloudresourcemanager.tagValues.delete
    intent: Delete a tag value
    question: How do I delete a tag value?
  - id: cloudresourcemanager.tagValues.get
    intent: Get a tag value by ID
    question: What are the details of one tag value?
  - id: cloudresourcemanager.tagValues.patch
    intent: Update a tag value
    question: How do I change the description of a tag value?
  - id: cloudresourcemanager.tagValues.list
    intent: List tag values under a tag key
    question: Which tag values exist under a given tag key?
  - id: cloudresourcemanager.tagValues.create
    intent: Create a tag value under a tag key
    question: How do I create a new tag value for a tag key?
  - id: cloudresourcemanager.tagValues.testIamPermissions
    intent: Check IAM permissions on a tag value
    question: What permissions does my account have on a tag value?
  - id: cloudresourcemanager.tagValues.getIamPolicy
    intent: Get the IAM policy on a tag value
    question: What access control policy is applied to a tag value?
  phrasing_ops: 12
  slug: google-cloud-platform-tag-values-api
arazzos:
- description: Search for a folder, fetch its record, then list the projects directly under it.
  name: Google Cloud Platform Audit Folder and Projects
  slug: google-cloud-platform-audit-folder-and-projects-workflow
- description: Look up a tag value for a key, create a tag binding to a resource, poll, then list bindings.
  name: Google Cloud Platform Bind Tag to Project
  slug: google-cloud-platform-bind-tag-to-project-workflow
- description: Read the IAM policy of a source project and apply its bindings to a target project.
  name: Google Cloud Platform Copy Project IAM Policy
  slug: google-cloud-platform-copy-project-iam-policy-workflow
- description: Create a folder, poll the long-running operation until done, then read back the folder.
  name: Google Cloud Platform Create Folder and Poll Operation
  slug: google-cloud-platform-create-folder-and-poll-workflow
- description: Create a project, poll the long-running operation until done, then read back the project.
  name: Google Cloud Platform Create Project and Poll Operation
  slug: google-cloud-platform-create-project-and-poll-workflow
- description: Create a tag key, poll the operation, then create a tag value under it and poll again.
  name: Google Cloud Platform Create Tag Key and Value
  slug: google-cloud-platform-create-tag-key-and-value-workflow
- description: Mark a folder for deletion, wait for it, then undelete it within the grace period.
  name: Google Cloud Platform Delete and Restore Folder
  slug: google-cloud-platform-delete-and-restore-folder-workflow
- description: Mark a project for deletion, confirm DELETE_REQUESTED, then undelete it back to active.
  name: Google Cloud Platform Delete and Restore Project
  slug: google-cloud-platform-delete-and-restore-project-workflow
- description: Confirm a folder has no child projects, then delete it and poll the operation.
  name: Google Cloud Platform Delete Empty Folder
  slug: google-cloud-platform-delete-empty-folder-workflow
- description: Search for an organization, fetch its record, then read its IAM policy.
  name: Google Cloud Platform Inspect Organization Access
  slug: google-cloud-platform-inspect-organization-access-workflow
- description: List an organization's tag keys, then list the tag values under the first key.
  name: Google Cloud Platform Inventory Organization Tags
  slug: google-cloud-platform-inventory-organization-tags-workflow
- description: Read a project, patch its labels, poll the operation, then confirm the new labels.
  name: Google Cloud Platform Label Project and Poll Operation
  slug: google-cloud-platform-label-project-and-poll-workflow
- description: Read a folder, move it under a new parent, poll the operation, then confirm the new parent.
  name: Google Cloud Platform Move Folder and Poll Operation
  slug: google-cloud-platform-move-folder-and-poll-workflow
- description: Create a folder, wait for it, then create a project under that folder and wait for it.
  name: Google Cloud Platform Provision Folder with Project
  slug: google-cloud-platform-provision-folder-with-project-workflow
- description: Read a folder, patch its display name, poll the operation, then confirm the new name.
  name: Google Cloud Platform Rename Folder and Poll Operation
  slug: google-cloud-platform-rename-folder-and-poll-workflow
- description: Read a project, patch its display name, poll the operation, then confirm the new name.
  name: Google Cloud Platform Rename Project and Poll Operation
  slug: google-cloud-platform-rename-project-and-poll-workflow
- description: Read a project IAM policy, then overwrite it with a single owner binding using the etag.
  name: Google Cloud Platform Reset Project IAM Policy
  slug: google-cloud-platform-reset-project-iam-policy-workflow
- description: Fetch a project, read its IAM policy, then list the tag bindings applied to it.
  name: Google Cloud Platform Review Project Governance
  slug: google-cloud-platform-review-project-governance-workflow
- description: Search for a project, fetch its full record, then read its IAM policy.
  name: Google Cloud Platform Search and Inspect Project
  slug: google-cloud-platform-search-and-inspect-project-workflow
- description: Read an organization IAM policy, add a member binding, and write it back with the etag.
  name: Google Cloud Platform Update Organization IAM Policy
  slug: google-cloud-platform-update-organization-iam-policy-workflow
- description: Read a project IAM policy, add a member binding, and write the policy back with the etag.
  name: Google Cloud Platform Update Project IAM Policy
  slug: google-cloud-platform-update-project-iam-policy-workflow
- description: Find an organization, list its folders, then list the projects directly under it.
  name: Google Cloud Platform Walk Resource Hierarchy
  slug: google-cloud-platform-walk-resource-hierarchy-workflow
artifact_total: 277
collections:
- collection_type: postman
  name: Google Cloud Platform Google Cloud Resource Manager API
  slug: postman-cloud-resource-manager
- collection_type: open
  name: Google Cloud Platform Google Cloud Resource Manager API
  slug: open-cloud-resource-manager
- collection_type: open
  name: Google Cloud Platform Google Cloud Resource Manager Folders API
  slug: open-google-cloud-platform-folders-api
- collection_type: open
  name: Google Cloud Platform Google Cloud Resource Manager Folders Operations API
  slug: open-google-cloud-platform-operations-api
- collection_type: open
  name: Google Cloud Platform Google Cloud Resource Manager Folders Organizations API
  slug: open-google-cloud-platform-organizations-api
- collection_type: open
  name: Google Cloud Platform Google Cloud Resource Manager Folders Projects API
  slug: open-google-cloud-platform-projects-api
- collection_type: open
  name: Google Cloud Platform Google Cloud Resource Manager Folders TagBindings API
  slug: open-google-cloud-platform-tagbindings-api
- collection_type: open
  name: Google Cloud Platform Google Cloud Resource Manager Folders TagKeys API
  slug: open-google-cloud-platform-tagkeys-api
- collection_type: open
  name: Google Cloud Platform Google Cloud Resource Manager Folders TagValues API
  slug: open-google-cloud-platform-tagvalues-api
common:
- group: agent
  href: https://artifacts.apis.io/google-cloud-platform/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-platform/rules/google-cloud-platform-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/google-cloud-platform-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-platform/rules/google-cloud-platform-rules.yml
  title: ''
  type: Spectral
  url: rules/google-cloud-platform-rules.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-platform/rules/google-cloud-platform-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/google-cloud-platform-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-platform/json-ld/cloud-resource-manager-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cloud-resource-manager-context.jsonld
- group: design
  href: https://artifacts.apis.io/google-cloud-platform/vocabulary/google-cloud-platform-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/google-cloud-platform-vocabulary.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://cloud.google.com/terms/
- group: other
  href: https://artifacts.apis.io/google-cloud-platform/grpc/google-cloud-platform-tag_values.proto
  title: ''
  type: Protobuf
  url: grpc/google-cloud-platform-tag_values.proto
- group: other
  href: https://artifacts.apis.io/google-cloud-platform/grpc/google-cloud-platform-tag_keys.proto
  title: ''
  type: Protobuf
  url: grpc/google-cloud-platform-tag_keys.proto
- group: other
  href: https://artifacts.apis.io/google-cloud-platform/grpc/google-cloud-platform-tag_bindings.proto
  title: ''
  type: Protobuf
  url: grpc/google-cloud-platform-tag_bindings.proto
- group: other
  href: https://artifacts.apis.io/google-cloud-platform/grpc/google-cloud-platform-projects.proto
  title: ''
  type: Protobuf
  url: grpc/google-cloud-platform-projects.proto
- group: other
  href: https://artifacts.apis.io/google-cloud-platform/grpc/google-cloud-platform-organizations.proto
  title: ''
  type: Protobuf
  url: grpc/google-cloud-platform-organizations.proto
- group: other
  href: https://artifacts.apis.io/google-cloud-platform/grpc/google-cloud-platform-folders.proto
  title: ''
  type: Protobuf
  url: grpc/google-cloud-platform-folders.proto
- group: other
  href: https://artifacts.apis.io/google-cloud-platform/hosts/google-cloud-platform-hosts.yml
  title: ''
  type: Hosts
  url: hosts/google-cloud-platform-hosts.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-platform/integrations/google-cloud-platform-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/google-cloud-platform-integration-edges.yml
- group: docs
  title: ''
  type: APIReference
  url: https://cloud.google.com/cpp/docs/reference/gkehub/2.19.0
- group: other
  href: https://artifacts.apis.io/google-cloud-platform/capabilities/google-cloud-platform-capability-edges.yml
  title: Google Cloud Platform Business Capability Map
  type: CapabilityMap
  url: capabilities/google-cloud-platform-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/google-cloud-platform/plans/google-cloud-platform-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/google-cloud-platform-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/google-cloud-platform/rate-limits/google-cloud-platform-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/google-cloud-platform-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/google-cloud-platform/finops/google-cloud-platform-finops.yml
  title: ''
  type: FinOps
  url: finops/google-cloud-platform-finops.yml
- group: commercial
  title: ''
  type: Pricing Calculator
  url: https://cloud.google.com/products/calculator
- group: agent
  title: ''
  type: MCPServer
  url: https://docs.cloud.google.com/mcp/overview
- group: company
  title: ''
  type: BlogRSS
  url: https://cloudblog.withgoogle.com/rss/
- group: company
  title: ''
  type: BlogRSS
  url: https://cloudblog.withgoogle.com/products/ai-machine-learning/rss/
- group: company
  title: ''
  type: Website
  url: https://cloud.google.com/
- group: agent
  href: https://artifacts.apis.io/google-cloud-platform/agentic-access/google-cloud-platform-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/google-cloud-platform-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-platform/security/google-cloud-platform-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/google-cloud-platform-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-platform/security/google-cloud-platform-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/google-cloud-platform-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-platform/authentication/google-cloud-platform-authentication.yml
  title: ''
  type: Authentication
  url: authentication/google-cloud-platform-authentication.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-platform/scopes/google-cloud-platform-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/google-cloud-platform-scopes.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-platform/security/google-cloud-platform-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/google-cloud-platform-trust-center.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-platform/packages/google-cloud-platform-packages.yml
  title: ''
  type: Packages
  url: packages/google-cloud-platform-packages.yml
- group: agent
  href: https://artifacts.apis.io/google-cloud-platform/well-known/google-cloud-platform-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/google-cloud-platform-well-known.yml
- group: auth
  href: https://artifacts.apis.io/google-cloud-platform/well-known/google-cloud-platform-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/google-cloud-platform-security.txt
- group: agent
  href: https://artifacts.apis.io/google-cloud-platform/mcp/google-cloud-platform-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/google-cloud-platform-mcp.yml
- group: agent
  href: https://artifacts.apis.io/google-cloud-platform/llms/google-cloud-platform-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/google-cloud-platform-llms.txt
- group: other
  href: https://artifacts.apis.io/google-cloud-platform/overlays/google-cloud-platform-cloud-resource-manager-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/google-cloud-platform-cloud-resource-manager-overlay.yaml
- group: other
  href: https://artifacts.apis.io/google-cloud-platform/grpc/google-cloud-platform-grpc.yml
  title: ''
  type: Protobuf
  url: grpc/google-cloud-platform-grpc.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-platform/conformance/google-cloud-platform-conformance.yml
  title: ''
  type: Conformance
  url: conformance/google-cloud-platform-conformance.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-platform/errors/google-cloud-platform-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/google-cloud-platform-problem-types.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-platform/lifecycle/google-cloud-platform-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/google-cloud-platform-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-platform/conventions/google-cloud-platform-conventions.yml
  title: ''
  type: Conventions
  url: conventions/google-cloud-platform-conventions.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-platform/data-model/google-cloud-platform-data-model.yml
  title: ''
  type: DataModel
  url: data-model/google-cloud-platform-data-model.yml
- group: operate
  href: https://artifacts.apis.io/google-cloud-platform/changelog/google-cloud-platform-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/google-cloud-platform-changelog.yml
- group: build
  href: https://artifacts.apis.io/google-cloud-platform/cli/google-cloud-platform-cli.yml
  title: ''
  type: CLI
  url: cli/google-cloud-platform-cli.yml
- group: start
  href: https://artifacts.apis.io/google-cloud-platform/sandbox/google-cloud-platform-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/google-cloud-platform-sandbox.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/google-cloud-platform/overview
- group: design
  href: https://artifacts.apis.io/google-cloud-platform/arazzo/google-cloud-platform-audit-folder-and-projects-workflow.yml
  title: Google Cloud Platform Audit Folder and Projects
  type: Arazzo
  url: arazzo/google-cloud-platform-audit-folder-and-projects-workflow.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-platform/arazzo/google-cloud-platform-bind-tag-to-project-workflow.yml
  title: Google Cloud Platform Bind Tag to Project
  type: Arazzo
  url: arazzo/google-cloud-platform-bind-tag-to-project-workflow.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-platform/arazzo/google-cloud-platform-copy-project-iam-policy-workflow.yml
  title: Google Cloud Platform Copy Project IAM Policy
  type: Arazzo
  url: arazzo/google-cloud-platform-copy-project-iam-policy-workflow.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-platform/arazzo/google-cloud-platform-create-folder-and-poll-workflow.yml
  title: Google Cloud Platform Create Folder and Poll Operation
  type: Arazzo
  url: arazzo/google-cloud-platform-create-folder-and-poll-workflow.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-platform/arazzo/google-cloud-platform-create-project-and-poll-workflow.yml
  title: Google Cloud Platform Create Project and Poll Operation
  type: Arazzo
  url: arazzo/google-cloud-platform-create-project-and-poll-workflow.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-platform/arazzo/google-cloud-platform-create-tag-key-and-value-workflow.yml
  title: Google Cloud Platform Create Tag Key and Value
  type: Arazzo
  url: arazzo/google-cloud-platform-create-tag-key-and-value-workflow.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-platform/arazzo/google-cloud-platform-delete-and-restore-folder-workflow.yml
  title: Google Cloud Platform Delete and Restore Folder
  type: Arazzo
  url: arazzo/google-cloud-platform-delete-and-restore-folder-workflow.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-platform/arazzo/google-cloud-platform-delete-and-restore-project-workflow.yml
  title: Google Cloud Platform Delete and Restore Project
  type: Arazzo
  url: arazzo/google-cloud-platform-delete-and-restore-project-workflow.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-platform/arazzo/google-cloud-platform-delete-empty-folder-workflow.yml
  title: Google Cloud Platform Delete Empty Folder
  type: Arazzo
  url: arazzo/google-cloud-platform-delete-empty-folder-workflow.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-platform/arazzo/google-cloud-platform-inspect-organization-access-workflow.yml
  title: Google Cloud Platform Inspect Organization Access
  type: Arazzo
  url: arazzo/google-cloud-platform-inspect-organization-access-workflow.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-platform/arazzo/google-cloud-platform-inventory-organization-tags-workflow.yml
  title: Google Cloud Platform Inventory Organization Tags
  type: Arazzo
  url: arazzo/google-cloud-platform-inventory-organization-tags-workflow.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-platform/arazzo/google-cloud-platform-label-project-and-poll-workflow.yml
  title: Google Cloud Platform Label Project and Poll Operation
  type: Arazzo
  url: arazzo/google-cloud-platform-label-project-and-poll-workflow.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-platform/arazzo/google-cloud-platform-move-folder-and-poll-workflow.yml
  title: Google Cloud Platform Move Folder and Poll Operation
  type: Arazzo
  url: arazzo/google-cloud-platform-move-folder-and-poll-workflow.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-platform/arazzo/google-cloud-platform-provision-folder-with-project-workflow.yml
  title: Google Cloud Platform Provision Folder with Project
  type: Arazzo
  url: arazzo/google-cloud-platform-provision-folder-with-project-workflow.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-platform/arazzo/google-cloud-platform-rename-folder-and-poll-workflow.yml
  title: Google Cloud Platform Rename Folder and Poll Operation
  type: Arazzo
  url: arazzo/google-cloud-platform-rename-folder-and-poll-workflow.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-platform/arazzo/google-cloud-platform-rename-project-and-poll-workflow.yml
  title: Google Cloud Platform Rename Project and Poll Operation
  type: Arazzo
  url: arazzo/google-cloud-platform-rename-project-and-poll-workflow.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-platform/arazzo/google-cloud-platform-reset-project-iam-policy-workflow.yml
  title: Google Cloud Platform Reset Project IAM Policy
  type: Arazzo
  url: arazzo/google-cloud-platform-reset-project-iam-policy-workflow.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-platform/arazzo/google-cloud-platform-review-project-governance-workflow.yml
  title: Google Cloud Platform Review Project Governance
  type: Arazzo
  url: arazzo/google-cloud-platform-review-project-governance-workflow.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-platform/arazzo/google-cloud-platform-search-and-inspect-project-workflow.yml
  title: Google Cloud Platform Search and Inspect Project
  type: Arazzo
  url: arazzo/google-cloud-platform-search-and-inspect-project-workflow.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-platform/arazzo/google-cloud-platform-update-organization-iam-policy-workflow.yml
  title: Google Cloud Platform Update Organization IAM Policy
  type: Arazzo
  url: arazzo/google-cloud-platform-update-organization-iam-policy-workflow.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-platform/arazzo/google-cloud-platform-update-project-iam-policy-workflow.yml
  title: Google Cloud Platform Update Project IAM Policy
  type: Arazzo
  url: arazzo/google-cloud-platform-update-project-iam-policy-workflow.yml
- group: design
  href: https://artifacts.apis.io/google-cloud-platform/arazzo/google-cloud-platform-walk-resource-hierarchy-workflow.yml
  title: Google Cloud Platform Walk Resource Hierarchy
  type: Arazzo
  url: arazzo/google-cloud-platform-walk-resource-hierarchy-workflow.yml
- group: start
  title: ''
  type: Portal
  url: https://cloud.google.com/
- group: docs
  title: ''
  type: Documentation
  url: https://cloud.google.com/docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://cloud.google.com/developers
- group: start
  title: ''
  type: GettingStarted
  url: https://cloud.google.com/docs/get-started
- group: auth
  title: ''
  type: Authentication
  url: https://cloud.google.com/docs/authentication
- group: start
  title: ''
  type: Console
  url: https://console.cloud.google.com/apis
- group: start
  title: ''
  type: Signup
  url: https://cloud.google.com/free
- group: start
  title: ''
  type: Login
  url: https://console.cloud.google.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cloud.google.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cloud.google.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cloud.google.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://cloud.google.com/support
- group: company
  title: ''
  type: Blog
  url: https://cloud.google.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/GoogleCloudPlatform
- group: commercial
  title: ''
  type: Pricing
  url: https://cloud.google.com/pricing
- group: build
  title: ''
  type: SDKs
  url: https://cloud.google.com/sdk
- group: auth
  title: ''
  type: Security
  url: https://cloud.google.com/security
- group: auth
  title: ''
  type: Compliance
  url: https://cloud.google.com/compliance
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://cloud.google.com/release-notes
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/googlecloudplatform
- group: operate
  title: ''
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/google-cloud-platform
- group: other
  title: ''
  type: X
  url: https://twitter.com/googlecloud
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/showcase/google-cloud/
- group: design
  href: https://artifacts.apis.io/google-cloud-platform/rules/google-cloud-platform-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/google-cloud-platform-spectral-rules.yml
- group: build
  title: ''
  type: Integrations
  url: https://cloud.google.com/marketplace
- group: commercial
  href: https://artifacts.apis.io/google-cloud-platform/terms/google-cloud-platform-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/google-cloud-platform-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-platform/privacy/google-cloud-platform-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/google-cloud-platform-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/google-cloud-platform/deprecation/google-cloud-platform-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/google-cloud-platform-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-platform/compliance/google-cloud-platform-compliance.yml
  title: ''
  type: Attestations
  url: compliance/google-cloud-platform-compliance.yml
- group: other
  href: https://artifacts.apis.io/google-cloud-platform/eligibility/google-cloud-platform-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/google-cloud-platform-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/google-cloud-platform/ai-preferences/google-cloud-platform-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/google-cloud-platform-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/google-cloud-platform/data-license/google-cloud-platform-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/google-cloud-platform-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/googlecloudplatform/knowledge-compiler
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/googlecloudplatform/bigquery-data-analytics-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/googlecloudplatform/alloydb-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/googlecloudplatform/conversational-insights-devkit
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/googlecloudplatform/alloydb-omni-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/googlecloudplatform/generative-ai
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/googlecloudplatform/data-agent-kit-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/googlecloudplatform/race-condition
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/googlecloudplatform/sre-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/googlecloudplatform/BigQuery-Agent-Analytics-SDK
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/googlecloudplatform/cortex-framework
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/googlecloudplatform/agent-substrate-workshop
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/googlecloudplatform/apf
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/googlecloudplatform/google-secops-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/googlecloudplatform/BigQuery-Agent-Analytics-Plugins
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/googlecloudplatform/genmedia-creative-studio
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/googlecloudplatform/vertex-ai-samples
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/googlecloudplatform/cluster-toolkit
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/googlecloudplatform/genai-factory
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/googlecloudplatform/cxas-scrapi
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/googlecloudplatform/evalbench
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/googlecloudplatform/gemini-cloud-assist-mcp
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/googlecloudplatform/db-context-enrichment
created: '2024-01-15'
description: Google Cloud Platform enables developers to build, test, and deploy applications on Google's highly-scalable and reliable infrastructure.
examples:
- key_count: 2
  name: Cloud Resource Manager Binding Example
  slug: cloud-resource-manager-binding-example
- key_count: 4
  name: Cloud Resource Manager Expr Example
  slug: cloud-resource-manager-expr-example
- key_count: 8
  name: Cloud Resource Manager Folder Example
  slug: cloud-resource-manager-folder-example
- key_count: 1
  name: Cloud Resource Manager Get Iam Policy Request Example
  slug: cloud-resource-manager-get-iam-policy-request-example
- key_count: 2
  name: Cloud Resource Manager List Folders Response Example
  slug: cloud-resource-manager-list-folders-response-example
- key_count: 2
  name: Cloud Resource Manager List Projects Response Example
  slug: cloud-resource-manager-list-projects-response-example
- key_count: 2
  name: Cloud Resource Manager List Tag Bindings Response Example
  slug: cloud-resource-manager-list-tag-bindings-response-example
- key_count: 2
  name: Cloud Resource Manager List Tag Keys Response Example
  slug: cloud-resource-manager-list-tag-keys-response-example
- key_count: 2
  name: Cloud Resource Manager List Tag Values Response Example
  slug: cloud-resource-manager-list-tag-values-response-example
- key_count: 1
  name: Cloud Resource Manager Move Folder Request Example
  slug: cloud-resource-manager-move-folder-request-example
- key_count: 4
  name: Cloud Resource Manager Operation Example
  slug: cloud-resource-manager-operation-example
- key_count: 8
  name: Cloud Resource Manager Organization Example
  slug: cloud-resource-manager-organization-example
- key_count: 3
  name: Cloud Resource Manager Policy Example
  slug: cloud-resource-manager-policy-example
- key_count: 10
  name: Cloud Resource Manager Project Example
  slug: cloud-resource-manager-project-example
- key_count: 2
  name: Cloud Resource Manager Search Folders Response Example
  slug: cloud-resource-manager-search-folders-response-example
- key_count: 2
  name: Cloud Resource Manager Search Organizations Response Example
  slug: cloud-resource-manager-search-organizations-response-example
- key_count: 2
  name: Cloud Resource Manager Search Projects Response Example
  slug: cloud-resource-manager-search-projects-response-example
- key_count: 1
  name: Cloud Resource Manager Set Iam Policy Request Example
  slug: cloud-resource-manager-set-iam-policy-request-example
- key_count: 3
  name: Cloud Resource Manager Status Example
  slug: cloud-resource-manager-status-example
- key_count: 4
  name: Cloud Resource Manager Tag Binding Example
  slug: cloud-resource-manager-tag-binding-example
- key_count: 8
  name: Cloud Resource Manager Tag Key Example
  slug: cloud-resource-manager-tag-key-example
- key_count: 8
  name: Cloud Resource Manager Tag Value Example
  slug: cloud-resource-manager-tag-value-example
- key_count: 0
  name: Cloud Resource Manager Undelete Folder Request Example
  slug: cloud-resource-manager-undelete-folder-request-example
- key_count: 0
  name: Cloud Resource Manager Undelete Project Request Example
  slug: cloud-resource-manager-undelete-project-request-example
- key_count: 6
  name: Google Cloud Platform Cloudresourcemanagerfolderscreate Example
  slug: google-cloud-platform-cloudresourcemanagerfolderscreate-example
- key_count: 6
  name: Google Cloud Platform Cloudresourcemanagerfoldersdelete Example
  slug: google-cloud-platform-cloudresourcemanagerfoldersdelete-example
- key_count: 6
  name: Google Cloud Platform Cloudresourcemanagerfoldersget Example
  slug: google-cloud-platform-cloudresourcemanagerfoldersget-example
- key_count: 6
  name: Google Cloud Platform Cloudresourcemanagerfolderslist Example
  slug: google-cloud-platform-cloudresourcemanagerfolderslist-example
- key_count: 6
  name: Google Cloud Platform Cloudresourcemanagerfoldersmove Example
  slug: google-cloud-platform-cloudresourcemanagerfoldersmove-example
- key_count: 6
  name: Google Cloud Platform Cloudresourcemanagerfolderspatch Example
  slug: google-cloud-platform-cloudresourcemanagerfolderspatch-example
- key_count: 6
  name: Google Cloud Platform Cloudresourcemanagerfolderssearch Example
  slug: google-cloud-platform-cloudresourcemanagerfolderssearch-example
- key_count: 6
  name: Google Cloud Platform Cloudresourcemanagerfoldersundelete Example
  slug: google-cloud-platform-cloudresourcemanagerfoldersundelete-example
- key_count: 6
  name: Google Cloud Platform Cloudresourcemanageroperationsget Example
  slug: google-cloud-platform-cloudresourcemanageroperationsget-example
- key_count: 6
  name: Google Cloud Platform Cloudresourcemanagerorganizationsget Example
  slug: google-cloud-platform-cloudresourcemanagerorganizationsget-example
- key_count: 6
  name: Google Cloud Platform Cloudresourcemanagerorganizationsgetiampolicy Example
  slug: google-cloud-platform-cloudresourcemanagerorganizationsgetiampolicy-example
- key_count: 6
  name: Google Cloud Platform Cloudresourcemanagerorganizationssearch Example
  slug: google-cloud-platform-cloudresourcemanagerorganizationssearch-example
- key_count: 6
  name: Google Cloud Platform Cloudresourcemanagerorganizationssetiampolicy Example
  slug: google-cloud-platform-cloudresourcemanagerorganizationssetiampolicy-example
- key_count: 6
  name: Google Cloud Platform Cloudresourcemanagerprojectscreate Example
  slug: google-cloud-platform-cloudresourcemanagerprojectscreate-example
- key_count: 6
  name: Google Cloud Platform Cloudresourcemanagerprojectsdelete Example
  slug: google-cloud-platform-cloudresourcemanagerprojectsdelete-example
- key_count: 6
  name: Google Cloud Platform Cloudresourcemanagerprojectsget Example
  slug: google-cloud-platform-cloudresourcemanagerprojectsget-example
- key_count: 6
  name: Google Cloud Platform Cloudresourcemanagerprojectsgetiampolicy Example
  slug: google-cloud-platform-cloudresourcemanagerprojectsgetiampolicy-example
- key_count: 6
  name: Google Cloud Platform Cloudresourcemanagerprojectslist Example
  slug: google-cloud-platform-cloudresourcemanagerprojectslist-example
- key_count: 6
  name: Google Cloud Platform Cloudresourcemanagerprojectspatch Example
  slug: google-cloud-platform-cloudresourcemanagerprojectspatch-example
- key_count: 6
  name: Google Cloud Platform Cloudresourcemanagerprojectssearch Example
  slug: google-cloud-platform-cloudresourcemanagerprojectssearch-example
- key_count: 6
  name: Google Cloud Platform Cloudresourcemanagerprojectssetiampolicy Example
  slug: google-cloud-platform-cloudresourcemanagerprojectssetiampolicy-example
- key_count: 6
  name: Google Cloud Platform Cloudresourcemanagerprojectsundelete Example
  slug: google-cloud-platform-cloudresourcemanagerprojectsundelete-example
- key_count: 6
  name: Google Cloud Platform Cloudresourcemanagertagbindingscreate Example
  slug: google-cloud-platform-cloudresourcemanagertagbindingscreate-example
- key_count: 6
  name: Google Cloud Platform Cloudresourcemanagertagbindingslist Example
  slug: google-cloud-platform-cloudresourcemanagertagbindingslist-example
- key_count: 6
  name: Google Cloud Platform Cloudresourcemanagertagkeyscreate Example
  slug: google-cloud-platform-cloudresourcemanagertagkeyscreate-example
- key_count: 6
  name: Google Cloud Platform Cloudresourcemanagertagkeyslist Example
  slug: google-cloud-platform-cloudresourcemanagertagkeyslist-example
- key_count: 6
  name: Google Cloud Platform Cloudresourcemanagertagvaluescreate Example
  slug: google-cloud-platform-cloudresourcemanagertagvaluescreate-example
- key_count: 6
  name: Google Cloud Platform Cloudresourcemanagertagvalueslist Example
  slug: google-cloud-platform-cloudresourcemanagertagvalueslist-example
features:
- description: Run workloads on virtual machines, containers, and serverless platforms with automatic scaling.
  name: Compute Services
- description: Store data in object storage, relational databases, NoSQL databases, and in-memory stores.
  name: Storage and Databases
- description: Build and deploy ML models with Vertex AI, Vision, Natural Language, Speech, and Translation APIs.
  name: AI and Machine Learning
- description: Process and analyze data at scale with BigQuery, Dataflow, Dataproc, and Pub/Sub.
  name: Data Analytics
- description: Connect resources with DNS, load balancing, VPN, and CDN services.
  name: Networking
- description: Protect resources with IAM, KMS, Secret Manager, and data loss prevention services.
  name: Security and Identity
- description: Build, deploy, and manage applications with Cloud Build, Artifact Registry, and Cloud Deploy.
  name: DevOps and CI/CD
- description: Run code without managing infrastructure using Cloud Functions, Cloud Run, and App Engine.
  name: Serverless Computing
- description: Organize resources with projects, folders, organizations, and tags in a hierarchical structure.
  name: Resource Management
- description: Monitor, log, and trace applications with Cloud Monitoring, Logging, and Trace services.
  name: Observability
finops:
- has_sources: true
  method: derived
  name: Google Cloud Platform Finops
  primary_unit: ''
  service_category: ''
  slug: google-cloud-platform-finops
  template: true
image: https://cloud.google.com/_static/cloud/images/social-icon-google-cloud-1200-630.png
integrations:
- description: Provision and manage GCP infrastructure as code using the Google Cloud Terraform provider.
  name: Terraform
- description: Deploy containerized applications to Google Kubernetes Engine with native Kubernetes integration.
  name: Kubernetes
- description: Integrate with GitHub for source code management, CI/CD triggers, and code deployment.
  name: GitHub
- description: Monitor GCP resources and applications with Datadog's native integration.
  name: Datadog
- description: Receive GCP alerts and notifications directly in Slack channels.
  name: Slack
json_schemas:
- name: Binding
  property_count: 2
  slug: cloud-resource-manager-binding
- name: Expr
  property_count: 4
  slug: cloud-resource-manager-expr
- name: Folder
  property_count: 8
  slug: cloud-resource-manager-folder
- name: GetIamPolicyRequest
  property_count: 1
  slug: cloud-resource-manager-get-iam-policy-request
- name: ListFoldersResponse
  property_count: 2
  slug: cloud-resource-manager-list-folders-response
- name: ListProjectsResponse
  property_count: 2
  slug: cloud-resource-manager-list-projects-response
- name: ListTagBindingsResponse
  property_count: 2
  slug: cloud-resource-manager-list-tag-bindings-response
- name: ListTagKeysResponse
  property_count: 2
  slug: cloud-resource-manager-list-tag-keys-response
- name: ListTagValuesResponse
  property_count: 2
  slug: cloud-resource-manager-list-tag-values-response
- name: MoveFolderRequest
  property_count: 1
  slug: cloud-resource-manager-move-folder-request
- name: Operation
  property_count: 4
  slug: cloud-resource-manager-operation
- name: Organization
  property_count: 8
  slug: cloud-resource-manager-organization
- name: Policy
  property_count: 3
  slug: cloud-resource-manager-policy
- name: Project
  property_count: 10
  slug: cloud-resource-manager-project
- name: SearchFoldersResponse
  property_count: 2
  slug: cloud-resource-manager-search-folders-response
- name: SearchOrganizationsResponse
  property_count: 2
  slug: cloud-resource-manager-search-organizations-response
- name: SearchProjectsResponse
  property_count: 2
  slug: cloud-resource-manager-search-projects-response
- name: SetIamPolicyRequest
  property_count: 1
  slug: cloud-resource-manager-set-iam-policy-request
- name: Status
  property_count: 3
  slug: cloud-resource-manager-status
- name: TagBinding
  property_count: 4
  slug: cloud-resource-manager-tag-binding
- name: TagKey
  property_count: 8
  slug: cloud-resource-manager-tag-key
- name: TagValue
  property_count: 8
  slug: cloud-resource-manager-tag-value
- name: UndeleteFolderRequest
  property_count: 0
  slug: cloud-resource-manager-undelete-folder-request
- name: UndeleteProjectRequest
  property_count: 0
  slug: cloud-resource-manager-undelete-project-request
- name: Google Cloud Platform Project Schema
  property_count: 9
  slug: gcp-project
- name: AgentCard
  property_count: 18
  slug: google-cloud-platform-agent-card
- name: AnalyzeIamPolicyLongrunningRequest
  property_count: 3
  slug: google-cloud-platform-analyze-iam-policy-longrunning-request
- name: AnalyzeIamPolicyResponse
  property_count: 3
  slug: google-cloud-platform-analyze-iam-policy-response
- name: BatchGetEffectiveIamPoliciesResponse
  property_count: 1
  slug: google-cloud-platform-batch-get-effective-iam-policies-response
- name: BillingAccount
  property_count: 6
  slug: google-cloud-platform-billing-account
- name: Binding
  property_count: 3
  slug: google-cloud-platform-binding
- name: BoundaryConfig
  property_count: 4
  slug: google-cloud-platform-boundary-config
- name: Boundary
  property_count: 8
  slug: google-cloud-platform-boundary
- name: CancelTaskRequest
  property_count: 1
  slug: google-cloud-platform-cancel-task-request
- name: CapabilityConfig
  property_count: 9
  slug: google-cloud-platform-capability-config
- name: CreateFeedRequest
  property_count: 2
  slug: google-cloud-platform-create-feed-request
- name: EffectiveTagBindingCollection
  property_count: 3
  slug: google-cloud-platform-effective-tag-binding-collection
- name: Empty
  property_count: 0
  slug: google-cloud-platform-empty
- name: ExportAssetsRequest
  property_count: 5
  slug: google-cloud-platform-export-assets-request
- name: Expr
  property_count: 4
  slug: google-cloud-platform-expr
- name: Feed
  property_count: 7
  slug: google-cloud-platform-feed
- name: FetchResourceSemanticsResponse
  property_count: 2
  slug: google-cloud-platform-fetch-resource-semantics-response
- name: Folder
  property_count: 8
  slug: google-cloud-platform-folder
- name: GetIamPolicyRequest
  property_count: 1
  slug: google-cloud-platform-getiampolicyrequest
- name: GoogleCloudBillingBudgetsV1Budget
  property_count: 9
  slug: google-cloud-platform-google-cloud-billing-budgets-v1-budget
- name: GoogleCloudBillingBudgetsV1ListBudgetsResponse
  property_count: 2
  slug: google-cloud-platform-google-cloud-billing-budgets-v1-list-budgets-response
- name: GoogleCloudEssentialcontactsV1ComputeContactsResponse
  property_count: 2
  slug: google-cloud-platform-google-cloud-essentialcontacts-v1-compute-contacts-response
- name: GoogleCloudEssentialcontactsV1Contact
  property_count: 6
  slug: google-cloud-platform-google-cloud-essentialcontacts-v1-contact
- name: GoogleCloudEssentialcontactsV1ListContactsResponse
  property_count: 2
  slug: google-cloud-platform-google-cloud-essentialcontacts-v1-list-contacts-response
- name: GoogleCloudEssentialcontactsV1SendTestMessageRequest
  property_count: 2
  slug: google-cloud-platform-google-cloud-essentialcontacts-v1-send-test-message-request
- name: GoogleCloudOrgpolicyV2CustomConstraint
  property_count: 8
  slug: google-cloud-platform-google-cloud-orgpolicy-v2-custom-constraint
- name: GoogleCloudOrgpolicyV2ListConstraintsResponse
  property_count: 2
  slug: google-cloud-platform-google-cloud-orgpolicy-v2-list-constraints-response
- name: GoogleCloudOrgpolicyV2ListCustomConstraintsResponse
  property_count: 2
  slug: google-cloud-platform-google-cloud-orgpolicy-v2-list-custom-constraints-response
- name: GoogleCloudOrgpolicyV2ListPoliciesResponse
  property_count: 2
  slug: google-cloud-platform-google-cloud-orgpolicy-v2-list-policies-response
- name: GoogleCloudOrgpolicyV2Policy
  property_count: 5
  slug: google-cloud-platform-google-cloud-orgpolicy-v2-policy
- name: GoogleProtobufEmpty
  property_count: 0
  slug: google-cloud-platform-google-protobuf-empty
- name: Lien
  property_count: 6
  slug: google-cloud-platform-lien
- name: ListAssetsResponse
  property_count: 3
  slug: google-cloud-platform-list-assets-response
- name: ListBillingAccountsResponse
  property_count: 2
  slug: google-cloud-platform-list-billing-accounts-response
- name: ListCapabilityConfigsResponse
  property_count: 2
  slug: google-cloud-platform-list-capability-configs-response
- name: ListEffectiveTagsResponse
  property_count: 2
  slug: google-cloud-platform-list-effective-tags-response
- name: ListFeedsResponse
  property_count: 1
  slug: google-cloud-platform-list-feeds-response
- name: ListLiensResponse
  property_count: 2
  slug: google-cloud-platform-list-liens-response
- name: ListProjectBillingInfoResponse
  property_count: 2
  slug: google-cloud-platform-list-project-billing-info-response
- name: ListProjectsResponse
  property_count: 2
  slug: google-cloud-platform-list-projects-response
- name: ListSavedQueriesResponse
  property_count: 2
  slug: google-cloud-platform-list-saved-queries-response
- name: ListServicesResponse
  property_count: 2
  slug: google-cloud-platform-list-services-response
- name: ListSkusResponse
  property_count: 2
  slug: google-cloud-platform-list-skus-response
- name: ListTagBindingsResponse
  property_count: 2
  slug: google-cloud-platform-list-tag-bindings-response
- name: ListTagHoldsResponse
  property_count: 2
  slug: google-cloud-platform-list-tag-holds-response
- name: ListTagKeysResponse
  property_count: 2
  slug: google-cloud-platform-list-tag-keys-response
- name: ListTaskPushNotificationConfigResponse
  property_count: 2
  slug: google-cloud-platform-list-task-push-notification-config-response
- name: ListFoldersResponse
  property_count: 2
  slug: google-cloud-platform-listfoldersresponse
- name: ListProjectsResponse
  property_count: 2
  slug: google-cloud-platform-listprojectsresponse
- name: ListTagBindingsResponse
  property_count: 2
  slug: google-cloud-platform-listtagbindingsresponse
- name: ListTagKeysResponse
  property_count: 2
  slug: google-cloud-platform-listtagkeysresponse
- name: ListTagValuesResponse
  property_count: 2
  slug: google-cloud-platform-listtagvaluesresponse
- name: MoveFolderRequest
  property_count: 1
  slug: google-cloud-platform-movefolderrequest
- name: Operation
  property_count: 5
  slug: google-cloud-platform-operation
- name: Organization
  property_count: 8
  slug: google-cloud-platform-organization
- name: Policy
  property_count: 3
  slug: google-cloud-platform-policy
- name: ProjectBillingInfo
  property_count: 4
  slug: google-cloud-platform-project-billing-info
- name: Project
  property_count: 10
  slug: google-cloud-platform-project
- name: QueryAssetsRequest
  property_count: 8
  slug: google-cloud-platform-query-assets-request
- name: QueryAssetsResponse
  property_count: 5
  slug: google-cloud-platform-query-assets-response
- name: SavedQuery
  property_count: 8
  slug: google-cloud-platform-saved-query
- name: SearchFoldersResponse
  property_count: 2
  slug: google-cloud-platform-searchfoldersresponse
- name: SearchOrganizationsResponse
  property_count: 2
  slug: google-cloud-platform-searchorganizationsresponse
- name: SearchProjectsResponse
  property_count: 2
  slug: google-cloud-platform-searchprojectsresponse
- name: SendMessageRequest
  property_count: 4
  slug: google-cloud-platform-send-message-request
- name: SendMessageResponse
  property_count: 2
  slug: google-cloud-platform-send-message-response
- name: SetIamPolicyRequest
  property_count: 2
  slug: google-cloud-platform-set-iam-policy-request
- name: SetIamPolicyRequest
  property_count: 2
  slug: google-cloud-platform-setiampolicyrequest
- name: Status
  property_count: 3
  slug: google-cloud-platform-status
- name: StreamResponse
  property_count: 4
  slug: google-cloud-platform-stream-response
- name: TagBindingCollection
  property_count: 4
  slug: google-cloud-platform-tag-binding-collection
- name: TagBinding
  property_count: 4
  slug: google-cloud-platform-tag-binding
- name: TagHold
  property_count: 5
  slug: google-cloud-platform-tag-hold
- name: TagKey
  property_count: 11
  slug: google-cloud-platform-tag-key
- name: TagValue
  property_count: 8
  slug: google-cloud-platform-tag-value
- name: TagBinding
  property_count: 4
  slug: google-cloud-platform-tagbinding
- name: TagKey
  property_count: 8
  slug: google-cloud-platform-tagkey
- name: TagValue
  property_count: 8
  slug: google-cloud-platform-tagvalue
- name: TaskPushNotificationConfig
  property_count: 2
  slug: google-cloud-platform-task-push-notification-config
- name: Task
  property_count: 6
  slug: google-cloud-platform-task
- name: TestIamPermissionsRequest
  property_count: 1
  slug: google-cloud-platform-test-iam-permissions-request
- name: UndeleteFolderRequest
  property_count: 0
  slug: google-cloud-platform-undeletefolderrequest
- name: UndeleteProjectRequest
  property_count: 0
  slug: google-cloud-platform-undeleteprojectrequest
- name: UpdateFeedRequest
  property_count: 2
  slug: google-cloud-platform-update-feed-request
json_structures:
- name: Cloud Resource Manager Binding Structure
  property_count: 2
  slug: cloud-resource-manager-binding-structure
- name: Cloud Resource Manager Expr Structure
  property_count: 4
  slug: cloud-resource-manager-expr-structure
- name: Cloud Resource Manager Folder Structure
  property_count: 8
  slug: cloud-resource-manager-folder-structure
- name: Cloud Resource Manager Get Iam Policy Request Structure
  property_count: 1
  slug: cloud-resource-manager-get-iam-policy-request-structure
- name: Cloud Resource Manager List Folders Response Structure
  property_count: 2
  slug: cloud-resource-manager-list-folders-response-structure
- name: Cloud Resource Manager List Projects Response Structure
  property_count: 2
  slug: cloud-resource-manager-list-projects-response-structure
- name: Cloud Resource Manager List Tag Bindings Response Structure
  property_count: 2
  slug: cloud-resource-manager-list-tag-bindings-response-structure
- name: Cloud Resource Manager List Tag Keys Response Structure
  property_count: 2
  slug: cloud-resource-manager-list-tag-keys-response-structure
- name: Cloud Resource Manager List Tag Values Response Structure
  property_count: 2
  slug: cloud-resource-manager-list-tag-values-response-structure
- name: Cloud Resource Manager Move Folder Request Structure
  property_count: 1
  slug: cloud-resource-manager-move-folder-request-structure
- name: Cloud Resource Manager Operation Structure
  property_count: 4
  slug: cloud-resource-manager-operation-structure
- name: Cloud Resource Manager Organization Structure
  property_count: 8
  slug: cloud-resource-manager-organization-structure
- name: Cloud Resource Manager Policy Structure
  property_count: 3
  slug: cloud-resource-manager-policy-structure
- name: Cloud Resource Manager Project Structure
  property_count: 10
  slug: cloud-resource-manager-project-structure
- name: Cloud Resource Manager Search Folders Response Structure
  property_count: 2
  slug: cloud-resource-manager-search-folders-response-structure
- name: Cloud Resource Manager Search Organizations Response Structure
  property_count: 2
  slug: cloud-resource-manager-search-organizations-response-structure
- name: Cloud Resource Manager Search Projects Response Structure
  property_count: 2
  slug: cloud-resource-manager-search-projects-response-structure
- name: Cloud Resource Manager Set Iam Policy Request Structure
  property_count: 1
  slug: cloud-resource-manager-set-iam-policy-request-structure
- name: Cloud Resource Manager Status Structure
  property_count: 3
  slug: cloud-resource-manager-status-structure
- name: Cloud Resource Manager Tag Binding Structure
  property_count: 4
  slug: cloud-resource-manager-tag-binding-structure
- name: Cloud Resource Manager Tag Key Structure
  property_count: 8
  slug: cloud-resource-manager-tag-key-structure
- name: Cloud Resource Manager Tag Value Structure
  property_count: 8
  slug: cloud-resource-manager-tag-value-structure
- name: Cloud Resource Manager Undelete Folder Request Structure
  property_count: 0
  slug: cloud-resource-manager-undelete-folder-request-structure
- name: Cloud Resource Manager Undelete Project Request Structure
  property_count: 0
  slug: cloud-resource-manager-undelete-project-request-structure
- name: Google Cloud Platform Structure
  property_count: 0
  slug: google-cloud-platform-structure
jsonld:
- class_count: 0
  name: Cloud Resource Manager Context
  property_count: 0
  slug: cloud-resource-manager-context
- class_count: 0
  name: Google Cloud Platform Context
  property_count: 22
  slug: google-cloud-platform-context
layout: provider
mcp_servers:
- description: ''
  name: Google Cloud Platform MCP Server
  slug: overview
modified: '2026-06-20'
name: Google Cloud Platform
nav: Providers
network: true
overview: 'Google Cloud Platform publishes 31 API contracts, indexed on the [APIs.io](https://apis.io/) network as 22 APIs, including Assets API, Billing Accounts API, Card API, and 19 more. Tagged areas include API Management, Cloud Computing, Infrastructure, Platform-as-a-Service, and A2A.


  The Google Cloud Platform catalog on APIs.io includes 2 JSON-LD contexts and 3 Spectral governance rulesets.


  Google Cloud Platform''s developer surface includes API reference, authentication, changelog, CLI, sandbox, developer portal, documentation, and 117 more developer resources.'
plans:
- name: Google Cloud Platform Plans Pricing
  plan_count: 0
  slug: google-cloud-platform-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 7
  name: Google Cloud Platform Rate Limits
  slug: google-cloud-platform-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Google Cloud Platform — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: google-cloud-platform-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Google Cloud Platform API Rules
  rule_count: 66
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 9
  slug: google-cloud-platform-rules
- authorship: generated
  effective_rule_count: 57
  extends:
  - spectral:oas
  name: Google Cloud Platform API Rules
  rule_count: 16
  severity_counts:
    error: 8
    hint: 0
    info: 1
    warn: 7
  slug: google-cloud-platform-spectral-rules
scopes:
- name: Google Cloud Platform Scopes
  scope_count: 2
  slug: google-cloud-platform-scopes
  summary_line: 2 scopes · authorizationCode
score:
  band: exemplar
  composite: 69.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.62
      facet: regulatory
      mean: 15.1
      score: 45.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 65.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 69.04
  coverage:
    artifact_dirs: 55
    catalog_earned: 55.0
    catalog_earned_first_party: 0.0
    catalog_gap: 60.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 31.8
    contract_quality: 73.7
    developer_ergonomics: 84.3
    discoverability: 65.0
    operational_transparency: 61.9
  previous_composite: 69.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 21
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 45.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/google-cloud-platform/google-cloud-platform-2026-06-20T182128.png
security:
- kind: authentication
  name: Google Cloud Platform Authentication
  slug: google-cloud-platform-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Google Cloud Platform Domain Security
  slug: google-cloud-platform-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Google Cloud Platform Vulnerability Disclosure
  slug: google-cloud-platform-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Google Cloud Platform Trust Center
  slug: google-cloud-platform-trust-center
  summary_line: SOC 1, SOC 2, SOC 3, ISO/IEC 27001, ISO/IEC 27017, ISO/IEC 27018, ISO/IEC 27701, PCI DSS, HIPAA, FedRAMP High, CSA STAR, GDPR, FIPS 140-2
skill_count: 3
skills:
- name: asset-inventory
  slug: google-cloud-platform-asset-inventory
  url: https://artifacts.apis.io/google-cloud-platform/skills/google-cloud-platform-asset-inventory.md
- name: essential-contacts
  slug: google-cloud-platform-essential-contacts
  url: https://artifacts.apis.io/google-cloud-platform/skills/google-cloud-platform-essential-contacts.md
- name: provision-project
  slug: google-cloud-platform-provision-project
  url: https://artifacts.apis.io/google-cloud-platform/skills/google-cloud-platform-provision-project.md
slug: google-cloud-platform
tags:
- API Management
- Cloud Computing
- Infrastructure
- Platform-as-a-Service
- A2A
use_cases:
- description: Migrate and modernize legacy applications to cloud-native architectures using containers and serverless.
  name: Application Modernization
- description: Build data lakes and run analytics pipelines with BigQuery, Dataflow, and Cloud Storage.
  name: Data Lake and Analytics
- description: Build intelligent applications with Vertex AI, Dialogflow, and pre-trained ML APIs.
  name: AI Application Development
- description: Manage workloads across multiple cloud providers with Anthos and GKE Enterprise.
  name: Multi-Cloud Management
- description: Deploy and manage IoT devices and edge computing workloads at scale.
  name: IoT and Edge Computing
website: https://cloud.google.com/
---
