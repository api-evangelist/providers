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
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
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
    openapi_examples: partial
    operation_distinctiveness: false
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.9
  scored_at: '2026-12-26'
api_count: 5
apis:
- baseURL: https://sandkiste.ehrbase.org/ehrbase
  baseurl_source: declared
  conformant_ops: 1
  description: The ADL 1.4 TEMPLATE API from vitagroup — 3 operation(s) for adl 1.4 template.
  name: vitagroup ADL 1.4 TEMPLATE API
  phrasing_intents:
  - id: getTemplatesClassic
    intent: List ADL 1.4 templates
    question: Which ADL 1.4 templates are available in my openEHR repository?
  - id: createTemplateClassic
    intent: Upload an ADL 1.4 template
    question: How do I upload a new ADL 1.4 archetype template?
  - id: getTemplateClassic
    intent: Get an ADL 1.4 template
    question: What ADL 1.4 text does a specific template ID contain?
  - id: getTemplateExample
    intent: Get a composition example for a template
    question: Can I get a sample composition that fits a given ADL 1.4 template?
  phrasing_ops: 4
  slug: vitagroup-adl-1-4-template-api
- baseURL: https://sandkiste.ehrbase.org/ehrbase
  baseurl_source: declared
  description: The ADL 2 TEMPLATE API from vitagroup — 2 operation(s) for adl 2 template.
  name: vitagroup ADL 2 TEMPLATE API
  phrasing_intents:
  - id: getTemplatesNew
    intent: List ADL2 templates
    question: Which ADL2 templates are available in my openEHR repository?
  - id: createTemplateNew
    intent: Upload an ADL2 template
    question: How do I upload a new ADL2 template to the repository?
  - id: getTemplateNew
    intent: Get an ADL2 template
    question: How do I fetch one ADL2 template by its ID and version pattern?
  phrasing_ops: 3
  slug: vitagroup-adl-2-template-api
- baseURL: https://sandkiste.ehrbase.org/ehrbase
  baseurl_source: declared
  description: The Admin - Composition API from vitagroup — 1 operation(s) for admin - composition.
  name: vitagroup Admin - Composition API
  phrasing_intents:
  - id: deleteComposition_1
    intent: Delete a composition from an EHR
    question: How do I remove a composition from an EHR?
  phrasing_ops: 1
  slug: vitagroup-admin-composition-api
- baseURL: https://sandkiste.ehrbase.org/ehrbase
  baseurl_source: declared
  description: The Admin - Contribution API from vitagroup — 1 operation(s) for admin - contribution.
  name: vitagroup Admin - Contribution API
  phrasing_intents:
  - id: updateContribution
    intent: Update an EHR contribution
    question: How do I edit a contribution in an EHR?
  - id: deleteContribution
    intent: Delete an EHR contribution
    question: Can I delete a contribution from an EHR?
  phrasing_ops: 2
  slug: vitagroup-admin-contribution-api
- baseURL: https://sandkiste.ehrbase.org/ehrbase
  baseurl_source: declared
  description: The Admin - Directory API from vitagroup — 1 operation(s) for admin - directory.
  name: vitagroup Admin - Directory API
  phrasing_intents:
  - id: deleteDirectory_1
    intent: Delete a directory from an EHR
    question: How do I remove a directory from an EHR?
  phrasing_ops: 1
  slug: vitagroup-admin-directory-api
- baseURL: https://sandkiste.ehrbase.org/ehrbase
  baseurl_source: declared
  description: The Admin - EHR API from vitagroup — 1 operation(s) for admin - ehr.
  name: vitagroup Admin - EHR API
  phrasing_intents:
  - id: updateEhr
    intent: Update an EHR
    question: How do I update an existing EHR record?
  - id: deleteEhr
    intent: Delete an EHR
    question: How do I delete an EHR?
  phrasing_ops: 2
  slug: vitagroup-admin-ehr-api
- baseURL: https://sandkiste.ehrbase.org/ehrbase
  baseurl_source: declared
  description: The Admin - EHR-Merge API from vitagroup — 4 operation(s) for admin - ehr-merge.
  name: vitagroup Admin - EHR-Merge API
  phrasing_intents:
  - id: mergeEhrs
    intent: Merge a source EHR into a target EHR
    question: How do I merge two electronic health records into one?
  - id: getMergeTarget
    intent: Find the EHR a merged EHR was merged into
    question: Which EHR was a given EHR merged into?
  - id: getMergeStatusList
    intent: Check merge status of source and target EHRs
    question: Has a particular EHR been merged yet?
  - id: getMergeDetails
    intent: Get the details of a merge operation
    question: What happened during a specific EHR merge?
  phrasing_ops: 4
  slug: vitagroup-admin-ehr-merge-api
- baseURL: https://sandkiste.ehrbase.org/ehrbase
  baseurl_source: declared
  conformant_ops: 1
  description: The Admin - Heartbeat API from vitagroup — 1 operation(s) for admin - heartbeat.
  name: vitagroup Admin - Heartbeat API
  phrasing_intents:
  - id: getStatus
    intent: Get the admin status
    question: Is the admin service up and responding?
  phrasing_ops: 1
  slug: vitagroup-admin-heartbeat-api
- baseURL: https://sandkiste.ehrbase.org/ehrbase
  baseurl_source: declared
  description: The Admin - Stored-Query API from vitagroup — 1 operation(s) for admin - stored-query.
  name: vitagroup Admin - Stored-Query API
  phrasing_intents:
  - id: deleteStoredQuery
    intent: Delete a stored query
    question: How do I remove a stored query from the admin system?
  phrasing_ops: 1
  slug: vitagroup-admin-stored-query-api
- baseURL: https://sandkiste.ehrbase.org/ehrbase
  baseurl_source: declared
  description: The Admin - Template API from vitagroup — 2 operation(s) for admin - template.
  name: vitagroup Admin - Template API
  phrasing_intents:
  - id: updateTemplate
    intent: Update a template
    question: How do I change the content of an existing template?
  - id: deleteTemplate
    intent: Delete a template
    question: How do I delete a single template?
  - id: deleteAllTemplates
    intent: Delete all templates
    question: Can I delete every template at once?
  phrasing_ops: 3
  slug: vitagroup-admin-template-api
- baseURL: https://sandkiste.ehrbase.org/ehrbase
  baseurl_source: declared
  description: The Compensation API from vitagroup — 1 operation(s) for compensation.
  name: vitagroup Compensation API
  phrasing_intents:
  - id: rollback
    intent: Roll back a contribution
    question: How do I undo a contribution made to an EHR?
  phrasing_ops: 1
  slug: vitagroup-compensation-api
- baseURL: https://sandkiste.ehrbase.org/ehrbase
  baseurl_source: declared
  description: The COMPOSITION API from vitagroup — 5 operation(s) for composition.
  name: vitagroup COMPOSITION API
  phrasing_intents:
  - id: getComposition
    intent: Get an EHR composition at a point in time
    question: How do I read an EHR composition as it existed at a specific moment?
  - id: updateComposition
    intent: Update an EHR composition
    question: How do I edit an existing EHR composition?
  - id: getComposition_1
    intent: Get a composition (legacy ECIS)
    question: Can I still fetch a composition by UID with the older ECIS endpoint?
  - id: update
    intent: Update a composition (legacy ECIS)
    question: Can I still update a composition through the older ECIS endpoint?
  - id: delete
    intent: Delete a composition (legacy ECIS)
    question: Can I still delete a composition by UID with the older ECIS endpoint?
  - id: createComposition
    intent: Create an EHR composition
    question: How do I add a new composition to an EHR?
  - id: createComposition_1
    intent: Create a composition (legacy ECIS)
    question: Can I still create a composition through the older ECIS endpoint?
  - id: deleteComposition
    intent: Delete an EHR composition
    question: How do I delete an old version of an EHR composition?
  phrasing_ops: 8
  slug: vitagroup-composition-api
- baseURL: https://sandkiste.ehrbase.org/ehrbase
  baseurl_source: declared
  description: The COMPOSITION ITEM_TAG API from vitagroup — 1 operation(s) for composition item_tag.
  name: vitagroup COMPOSITION ITEM_TAG API
  phrasing_intents:
  - id: getCompositionItemTags
    intent: List tags on a composition item
    question: What tags are attached to an item in a composition?
  - id: upsertCompositionItemTags
    intent: Create or update tags on a composition item
    question: How do I tag an item in a composition?
  - id: deleteCompositionItemTags
    intent: Delete tags on a composition item
    question: How do I remove tags from a composition item?
  phrasing_ops: 3
  slug: vitagroup-composition-item-tag-api
- baseURL: https://sandkiste.ehrbase.org/ehrbase
  baseurl_source: declared
  description: The CONTRIBUTION API from vitagroup — 2 operation(s) for contribution.
  name: vitagroup CONTRIBUTION API
  phrasing_intents:
  - id: createContribution
    intent: Create a contribution for an EHR
    question: How do I add a new contribution to an electronic health record?
  - id: getContribution
    intent: Get a contribution by ID
    question: How do I fetch one contribution from an EHR by its UID?
  phrasing_ops: 2
  slug: vitagroup-contribution-api
- baseURL: https://sandkiste.ehrbase.org/ehrbase
  baseurl_source: declared
  description: The DIRECTORY API from vitagroup — 2 operation(s) for directory.
  name: vitagroup DIRECTORY API
  phrasing_intents:
  - id: getFolderInDirectoryVersionAtTime
    intent: Get a folder in the EHR directory at a time
    question: How do I read the folder structure of an EHR at a specific point in time?
  - id: updateDirectory
    intent: Update the EHR directory
    question: How do I change the folder structure of an EHR?
  - id: createDirectory
    intent: Create the EHR directory
    question: How do I set up the initial folder structure for an EHR?
  - id: deleteDirectory
    intent: Delete the EHR directory
    question: How do I remove the folder structure from an EHR?
  - id: getFolderInDirectory
    intent: Get a folder in the EHR directory
    question: How do I read a folder inside an EHR directory by its version UID?
  phrasing_ops: 5
  slug: vitagroup-directory-api
- baseURL: https://sandkiste.ehrbase.org/ehrbase
  baseurl_source: declared
  description: The EHR API from vitagroup — 2 operation(s) for ehr.
  name: vitagroup EHR API
  phrasing_intents:
  - id: getEhrById
    intent: Get an EHR record
    question: How do I fetch a patient's EHR record by its ID?
  - id: createEhrWithId
    intent: Create an EHR with a chosen ID
    question: Can I create an EHR and choose its own EHR ID?
  - id: getEhrBySubject
    intent: Find an EHR by patient subject ID
    question: Which EHR belongs to a patient when I know their subject ID and namespace?
  - id: createEhr
    intent: Create a new EHR
    question: How do I create a new EHR for a patient?
  phrasing_ops: 4
  slug: vitagroup-ehr-api
- baseURL: https://sandkiste.ehrbase.org/ehrbase
  baseurl_source: declared
  description: The EHR_STATUS API from vitagroup — 2 operation(s) for ehr_status.
  name: vitagroup EHR STATUS API
  phrasing_intents:
  - id: getEhrStatusVersionByTime
    intent: Get an EHR_STATUS version at a time
    question: What was the EHR_STATUS of an EHR at a past moment?
  - id: updateEhrStatus
    intent: Update an EHR_STATUS
    question: How do I update the EHR_STATUS of an EHR?
  - id: getEhrStatusByVersionId
    intent: Get an EHR_STATUS version
    question: Can I fetch a specific EHR_STATUS version by its uid?
  phrasing_ops: 3
  slug: vitagroup-ehr-status-api
- baseURL: https://sandkiste.ehrbase.org/ehrbase
  baseurl_source: declared
  description: The EHR_STATUS ITEM_TAGS API from vitagroup — 1 operation(s) for ehr_status item_tags.
  name: vitagroup EHR_STATUS ITEM_TAGS API
  phrasing_intents:
  - id: getEhrStatusItemTags
    intent: List item tags on an EHR status version
    question: What tags are attached to an EHR status version?
  - id: upsertEhrStatusItemTags
    intent: Create or update item tags on an EHR status version
    question: How do I tag an EHR status version with new item tags?
  - id: deleteEhrStatusItemTags
    intent: Delete item tags on an EHR status version
    question: How do I remove item tags from an EHR status version?
  phrasing_ops: 3
  slug: vitagroup-ehr-status-item-tags-api
- baseURL: https://sandkiste.ehrbase.org/ehrbase
  baseurl_source: declared
  description: The Event Trigger API from vitagroup — 3 operation(s) for event trigger.
  name: vitagroup Event Trigger API
  phrasing_intents:
  - id: getAll
    intent: List event triggers
    question: Which event triggers are defined in EHRbase?
  - id: store
    intent: Create an event trigger
    question: How do I define a new event trigger for a workflow?
  - id: activate
    intent: Activate an event trigger
    question: How do I activate an event trigger by its UUID?
  - id: getBy
    intent: Get an event trigger
    question: What is the definition of a given event trigger?
  - id: deleteBy
    intent: Delete an event trigger
    question: How do I delete an event trigger by its UUID?
  phrasing_ops: 5
  slug: vitagroup-event-trigger-api
- baseURL: https://sandkiste.ehrbase.org/ehrbase
  baseurl_source: declared
  description: The Multi tenant API from vitagroup — 2 operation(s) for multi tenant.
  name: vitagroup Multi tenant API
  phrasing_intents:
  - id: getTenants
    intent: List multi-tenant plugin tenants
    question: Which tenants exist in the multi-tenant plugin?
  - id: storeTenant
    intent: Create a multi-tenant plugin tenant
    question: How do I add a new tenant to the multi-tenant plugin?
  - id: deleteTenant
    intent: Delete a multi-tenant plugin tenant
    question: How do I remove a tenant from the multi-tenant plugin?
  phrasing_ops: 3
  slug: vitagroup-multi-tenant-api
- baseURL: https://sandkiste.ehrbase.org/ehrbase
  baseurl_source: declared
  description: The QUERY API from vitagroup — 3 operation(s) for query.
  name: vitagroup QUERY API
  phrasing_intents:
  - id: executeStoredQuery
    intent: Run a stored query by name and version
    question: How do I run a stored query when I know both its name and version?
  - id: executeStoredQuery_1
    intent: Run a stored query by name and version with a body
    question: Can I pass a JSON body when running a stored query by qualified name and version?
  - id: executeStoredQuery_2
    intent: Run a stored query by name only
    question: How do I run a stored query when I only have its name and not a version?
  - id: executeStoredQuery_3
    intent: Run a stored EHR query
    question: How do I run a saved AQL query by its qualified name?
  - id: executeAdHocQuery
    intent: Run an ad-hoc AQL query
    question: How do I run an AQL query that isn't stored in the repository?
  - id: executeAdHocQuery_1
    intent: Run an ad-hoc AQL query
    question: How do I run a one-time AQL query without saving it?
  phrasing_ops: 6
  slug: vitagroup-query-api
- baseURL: https://sandkiste.ehrbase.org/ehrbase
  baseurl_source: declared
  conformant_ops: 1
  description: Heartbeat, Version info, Status
  name: vitagroup Status API
  phrasing_intents:
  - id: getEhrbaseStatus
    intent: Get the status of the running EHRbase server
    question: Is my EHRbase server up and responding?
  phrasing_ops: 1
  slug: vitagroup-status-api
- baseURL: https://sandkiste.ehrbase.org/ehrbase
  baseurl_source: declared
  conformant_ops: 1
  description: The STORED_QUERY API from vitagroup — 3 operation(s) for stored_query.
  name: vitagroup STORED QUERY API
  phrasing_intents:
  - id: getStoredQueryVersion
    intent: Get a stored query and its metadata
    question: What metadata is stored with a particular version of a query?
  - id: putStoredQuery
    intent: Store a stored query
    question: How do I store a new version of a query in the repository?
  - id: getStoredQueryList
    intent: List versions of a stored query
    question: Which versions of a stored query are available?
  - id: putStoredQuery_1
    intent: Store a query at the latest version
    question: How do I store a query without specifying a version number?
  - id: getStoredQueryList_1
    intent: List all stored queries
    question: What stored queries are available in the repository?
  phrasing_ops: 5
  slug: vitagroup-stored-query-api
- baseURL: https://sandkiste.ehrbase.org/ehrbase
  baseurl_source: declared
  conformant_ops: 1
  description: The TEMPLATE API from vitagroup — 3 operation(s) for template.
  name: vitagroup TEMPLATE API
  phrasing_intents:
  - id: getWebTemplate
    intent: Get a web template (deprecated)
    question: Can I still fetch a web template by its ID with the old endpoint?
  - id: getTemplate
    intent: Get a template example (deprecated)
    question: Can I still get an example for a template with the old ECIS endpoint?
  - id: getTemplateExample_1
    intent: Get an example archetype instance from a template
    question: How do I get an archetype instance example for a template?
  phrasing_ops: 3
  slug: vitagroup-template-api
- baseURL: https://sandkiste.ehrbase.org/ehrbase
  baseurl_source: declared
  description: The VERSIONED_COMPOSITION API from vitagroup — 4 operation(s) for versioned_composition.
  name: vitagroup VERSIONED COMPOSITION API
  phrasing_intents:
  - id: retrieveVersionedCompositionByVersionedObjectUid
    intent: Get a versioned composition
    question: How do I fetch a versioned composition by its UID?
  - id: retrieveVersionOfCompositionByTime
    intent: Get a composition version at a point in time
    question: How do I see what a composition looked like at a specific time?
  - id: retrieveVersionOfCompositionByVersionUid
    intent: Get a composition version by its version ID
    question: How do I fetch one specific version of a composition?
  - id: retrieveVersionedCompositionRevisionHistoryByEhr
    intent: Get a composition's revision history
    question: How do I see the revision history of a composition?
  phrasing_ops: 4
  slug: vitagroup-versioned-composition-api
- baseURL: https://sandkiste.ehrbase.org/ehrbase
  baseurl_source: declared
  description: The VERSIONED_EHR_STATUS API from vitagroup — 4 operation(s) for versioned_ehr_status.
  name: vitagroup VERSIONED EHR STATUS API
  phrasing_intents:
  - id: retrieveVersionedEhrStatusByEhr
    intent: Get the current versioned EHR status
    question: What is the current versioned EHR status for an EHR?
  - id: retrieveVersionOfEhrStatusByTime
    intent: Get a versioned EHR status as of a time
    question: Can I get the versioned EHR status as it was at a past moment?
  - id: retrieveVersionOfEhrStatusByVersionUid
    intent: Get a versioned EHR status by version id
    question: Can I fetch a specific version of the versioned EHR status by its version id?
  - id: retrieveVersionedEhrStatusRevisionHistoryByEhr
    intent: List the revision history of versioned EHR status
    question: Which versions of the versioned EHR status have been recorded?
  phrasing_ops: 4
  slug: vitagroup-versioned-ehr-status-api
artifact_total: 37
asyncapis:
- description: ''
  name: Vitagroup Event Trigger Webhooks
  slug: vitagroup-event-trigger-webhooks
common:
- group: other
  href: https://artifacts.apis.io/vitagroup/capabilities/vitagroup-capability-edges.yml
  title: vitagroup Business Capability Map
  type: CapabilityMap
  url: capabilities/vitagroup-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/vitagroup/overlays/vitagroup-hip-ehrbase-admin-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/vitagroup-hip-ehrbase-admin-overlay.yaml
- group: other
  href: https://artifacts.apis.io/vitagroup/overlays/vitagroup-hip-ehrbase-item-tags-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/vitagroup-hip-ehrbase-item-tags-overlay.yaml
- group: other
  href: https://artifacts.apis.io/vitagroup/overlays/vitagroup-hip-ehrbase-enterprise-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/vitagroup-hip-ehrbase-enterprise-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.vitagroup.ag/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.ehrbase.org/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.ehrbase.org/docs/EHRbase/openEHR-Introduction/Introduction
- group: docs
  title: ''
  type: APIReference
  url: https://docs.ehrbase.org/api/hip-ehrbase/openehr
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.ehrbase.org/docs/EHRbase/Installation
- group: start
  title: ''
  type: Sandbox
  url: https://sandkiste.ehrbase.org/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/vitagroupag
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/ehrbase/ehrbase
- group: operate
  title: ''
  type: Support
  url: https://hip.vitagroup.ag/en/contact/
- group: company
  title: ''
  type: Blog
  url: https://hip.vitagroup.ag/en/tech-blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://hip.vitagroup.ag/en/feed/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.vitagroup.ag/en/privacy/
- group: other
  title: ''
  type: Imprint
  url: https://www.vitagroup.ag/en/imprint/
- group: start
  title: ''
  type: SignUp
  url: https://hip.vitagroup.ag/en/contact/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/vitagroup-ag/
- group: build
  href: https://artifacts.apis.io/vitagroup/packages/vitagroup-packages.yml
  title: ''
  type: Packages
  url: packages/vitagroup-packages.yml
- group: build
  href: https://artifacts.apis.io/vitagroup/packages/vitagroup-packages.yml
  title: ''
  type: SDKs
  url: packages/vitagroup-packages.yml
- group: auth
  href: https://artifacts.apis.io/vitagroup/authentication/vitagroup-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vitagroup-authentication.yml
- group: auth
  href: https://artifacts.apis.io/vitagroup/scopes/vitagroup-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/vitagroup-scopes.yml
- group: design
  href: https://artifacts.apis.io/vitagroup/conventions/vitagroup-conventions.yml
  title: ''
  type: Conventions
  url: conventions/vitagroup-conventions.yml
- group: design
  href: https://artifacts.apis.io/vitagroup/errors/vitagroup-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/vitagroup-problem-types.yml
- group: design
  href: https://artifacts.apis.io/vitagroup/lifecycle/vitagroup-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/vitagroup-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/vitagroup/lifecycle/vitagroup-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/vitagroup-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/vitagroup/changelog/vitagroup-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/vitagroup-changelog.yml
- group: design
  href: https://artifacts.apis.io/vitagroup/conformance/vitagroup-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vitagroup-conformance.yml
- group: design
  href: https://artifacts.apis.io/vitagroup/data-model/vitagroup-data-model.yml
  title: ''
  type: DataModel
  url: data-model/vitagroup-data-model.yml
- group: design
  href: https://artifacts.apis.io/vitagroup/asyncapi/vitagroup-event-trigger-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/vitagroup-event-trigger-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/vitagroup/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/vitagroup/llms/vitagroup-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vitagroup-llms.txt
- group: agent
  href: https://artifacts.apis.io/vitagroup/mcp/vitagroup-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/vitagroup-mcp.yml
- group: commercial
  href: https://artifacts.apis.io/vitagroup/plans/vitagroup-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vitagroup-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/vitagroup/rate-limits/vitagroup-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/vitagroup-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/vitagroup/security/vitagroup-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vitagroup-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/vitagroup/security/vitagroup-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/vitagroup-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/vitagroup/security/vitagroup-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/vitagroup-vulnerability-disclosure.yml
- group: other
  href: https://artifacts.apis.io/vitagroup/overlays/vitagroup-hip-ehrbase-openehr-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/vitagroup-hip-ehrbase-openehr-overlay.yaml
- group: other
  href: https://artifacts.apis.io/vitagroup/privacy/vitagroup-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/vitagroup-privacy-policy.yml
created: '2026-09-02'
description: vitagroup AG is a German health-technology company (Mannheim, HRB 727147) that builds the Health Intelligence Platform (HIP) — an open, vendor-neutral clinical data platform for hospitals, health regions and research institutions. HIP is built on the openEHR standard and its Clinical Data Repository is HIP EHRbase, the commercially supported distribution of EHRbase, the leading open-source openEHR server. vitagroup operates the EHRbase project (ehrbase.org names vitagroup AG as the responsible entity), publishes the openEHR REST, Admin, Item Tag and HIP Enterprise OpenAPI definitions at docs.ehrbase.org, and runs a public unauthenticated sandbox instance at sandkiste.ehrbase.org. FHIR and HL7v2 interoperability is provided through the CDR Bridge / FHIR Bridge and the openFHIR and FHIRconnect projects.
finops:
- has_sources: true
  method: derived
  name: vitagroup Finops
  primary_unit: ''
  service_category: ''
  slug: vitagroup-finops
  template: true
image: https://www.vitagroup.ag/wp-content/uploads/2023/09/vitagroup_Vorschau_berry_4zu3-1024x819.png
layout: provider
modified: '2026-09-02'
name: vitagroup
nav: Providers
network: true
overview: 'vitagroup publishes 5 API contracts, indexed on the [APIs.io](https://apis.io/) network as 26 APIs, including ADL 1.4 TEMPLATE API, ADL 2 TEMPLATE API, Admin - Composition API, and 23 more. Tagged areas include Company, Healthcare, Health IT, Electronic Health Records, and openEHR.


  The vitagroup catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  vitagroup''s developer surface includes documentation, API reference, getting-started guide, sandbox, support, engineering blog, signup flow, and 34 more developer resources.'
plans:
- name: vitagroup Plans Pricing
  plan_count: 0
  slug: vitagroup-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 0
  name: vitagroup Rate Limits
  slug: vitagroup-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: vitagroup API Rules
  rule_count: 55
  severity_counts:
    error: 39
    hint: 0
    info: 7
    warn: 9
  slug: vitagroup-rules
score:
  band: developing
  composite: 52.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.24
      facet: regulatory
      mean: 12.1
      score: 40.4
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 46.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.14
  coverage:
    artifact_dirs: 34
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 18.2
    contract_quality: 52.7
    developer_ergonomics: 64.5
    discoverability: 78.6
    operational_transparency: 42.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 52.1
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 26
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 40.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/vitagroup/vitagroup-2026-10-11T133052.png
security:
- kind: authentication
  name: vitagroup Authentication
  slug: vitagroup-authentication
  summary_line: none/http/oauth2 · 0 schemes
- kind: domain-security
  name: vitagroup Domain Security
  slug: vitagroup-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: vitagroup Vulnerability Disclosure
  slug: vitagroup-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 3
skills:
- name: create-ehr-and-commit-composition
  slug: vitagroup-create-ehr-and-commit-composition
  url: https://artifacts.apis.io/vitagroup/skills/vitagroup-create-ehr-and-commit-composition.md
- name: query-clinical-data-with-aql
  slug: vitagroup-query-clinical-data-with-aql
  url: https://artifacts.apis.io/vitagroup/skills/vitagroup-query-clinical-data-with-aql.md
- name: update-and-reverse-safely
  slug: vitagroup-update-and-reverse-safely
  url: https://artifacts.apis.io/vitagroup/skills/vitagroup-update-and-reverse-safely.md
slug: vitagroup
tags:
- Company
- Healthcare
- Health IT
- Electronic Health Records
- openEHR
- FHIR
- Clinical Data Repository
- Interoperability
- Germany
- Open Source
website: https://www.vitagroup.ag/
---
