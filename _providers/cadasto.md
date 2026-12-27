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
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: true
    oss_license_coverage: full
    pagination_ratio: false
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
  score: 36.3
  scored_at: '2026-12-26'
api_count: 8
apis:
- description: 'Cadasto''s live, hosted, anonymous Model Context Protocol server for openEHR modelling work: 12 tools (CKM archetype and template search/get, openEHR terminology resolution, BMM type specification sear'
  name: openEHR Assistant MCP Server
  slug: openehr-assistant-mcp-server
- baseURL: https://{mycompany}.api.prod.cadasto.io/openehr/v1
  baseurl_source: declared
  description: Management of [AOM and ADL 1.4](https://specifications.openehr.org/releases/AM/latest) Operational Templates (OPTs). These templates can be created using [modelling tools](https://www.openehr.org/down
  name: Cadasto ADL1.4 API
  phrasing_intents:
  - id: definition_template_adl1.4_upload
    intent: Upload an ADL 1.4 operational template
    question: How do I upload a new ADL 1.4 operational template?
  - id: definition_template_adl1.4_list
    intent: List ADL 1.4 operational templates
    question: Which ADL 1.4 operational templates are available on the system?
  - id: definition_template_adl1.4_get
    intent: Get an ADL 1.4 operational template
    question: Can I retrieve an ADL 1.4 operational template as XML or as a web template?
  - id: definition_template_adl1.4_example_get
    intent: Generate an example composition from a template
    question: How do I generate a sample composition from an ADL 1.4 operational template?
  phrasing_ops: 4
  slug: cadasto-adl1-4-api
- baseURL: https://{mycompany}.api.prod.cadasto.io/openehr/v1
  baseurl_source: declared
  description: Management of [AOM2](https://specifications.openehr.org/releases/AM/latest/AOM2.html#_templates) templates. See also [ADL2 Template specifications](https://specifications.openehr.org/releases/AM/lates
  name: Cadasto ADL2 API
  phrasing_intents:
  - id: definition_template_adl2_upload
    intent: Upload an ADL2 template
    question: How do I upload a new ADL2 template?
  - id: definition_template_adl2_list
    intent: List ADL2 templates
    question: Which ADL2 templates are available for defining AOM2 data?
  - id: definition_template_adl2_get
    intent: Get an ADL2 template
    question: What does a specific ADL2 template contain?
  - id: definition_template_adl2_version_get
    intent: Get an ADL2 template at a version
    question: Can I read an older version of an ADL2 template?
  phrasing_ops: 4
  slug: cadasto-adl2-api
- baseURL: https://{mycompany}.api.prod.cadasto.io/openehr/v1
  baseurl_source: declared
  description: Admin-only actions, such as permanently deleting (destroy) episodes.
  name: Cadasto Admin API
  phrasing_intents:
  - id: putExtraV1AdminEhrByEhrUidEpisodeByUidDestroy
    intent: Permanently delete an episode (admin)
    question: How do I permanently delete an episode as an admin?
  phrasing_ops: 1
  slug: cadasto-admin-api
- baseURL: https://{mycompany}.api.prod.cadasto.io/openehr/v1
  baseurl_source: declared
  description: Management of the [AGENT](https://specifications.openehr.org/releases/RM/latest/demographic.html#_agent_class) class.
  name: Cadasto AGENT API
  phrasing_intents:
  - id: agent_create
    intent: Create a demographic agent
    question: How do I register a new agent with demographic details?
  - id: agent_get
    intent: Get a demographic agent
    question: How do I look up an agent by its versioned object ID?
  - id: agent_update
    intent: Update a demographic agent
    question: How do I change an agent's details or roles?
  - id: agent_delete
    intent: Delete a demographic agent
    question: How do I delete an agent?
  phrasing_ops: 4
  slug: cadasto-agent-api
- baseURL: https://{mycompany}.api.prod.cadasto.io/openehr/v1
  baseurl_source: declared
  description: Management of [COMPOSITION](https://specifications.openehr.org/releases/RM/latest/ehr.html#_composition_class) and [VERSIONED_COMPOSITION](https://specifications.openehr.org/releases/RM/latest/ehr.htm
  name: Cadasto COMPOSITION API
  phrasing_intents:
  - id: composition_create
    intent: Create a composition in an EHR
    question: How do I add a new composition to an electronic health record?
  - id: composition_get
    intent: Get a composition by its versioned object ID
    question: How do I read a composition using its versioned object ID?
  - id: composition_update
    intent: Update a composition by its versioned object ID
    question: How do I edit a composition using its versioned object ID?
  - id: composition_delete
    intent: Delete a composition by its versioned object ID
    question: How do I delete a composition using its versioned object ID?
  - id: versioned_composition_get
    intent: Get a versioned composition by its object ID
    question: How do I fetch a versioned composition by its object ID?
  - id: versioned_composition_revision_history
    intent: Get a versioned composition's revision history
    question: How do I see the revision history of a composition?
  - id: versioned_composition_version_get_at_time
    intent: Get a versioned composition at a point in time
    question: How do I see a composition as it was at a past moment?
  - id: versioned_composition_version_get_by_id
    intent: Get a versioned composition version by its UID
    question: How do I fetch one specific version of a composition?
  phrasing_ops: 8
  slug: cadasto-composition-api
- baseURL: https://{mycompany}.api.prod.cadasto.io/openehr/v1
  baseurl_source: declared
  description: Management of [CONTRIBUTION](https://specifications.openehr.org/releases/RM/latest/common.html#_contribution_class) class.
  name: Cadasto CONTRIBUTION API
  phrasing_intents:
  - id: contribution_create
    intent: Contribute demographic data
    question: How do I contribute demographic information to a repository?
  - id: contribution_get
    intent: Get a demographic contribution
    question: How do I look up a demographic contribution by its uid?
  - id: postEhrByEhrIdContribution
    intent: Create a contribution on an EHR
    question: How do I add a contribution to an existing EHR?
  - id: getEhrByEhrIdContributionByContributionUid
    intent: Get a contribution on an EHR
    question: How do I read a contribution attached to a specific EHR?
  phrasing_ops: 4
  slug: cadasto-contribution-api
- baseURL: https://{mycompany}.api.prod.cadasto.io/openehr/v1
  baseurl_source: declared
  description: Management of datamap definitions (XML). Defines what data is available and how it can be mapped/queried for Cadasto-specific integrations.
  name: Cadasto Datamap Definition API
  phrasing_intents:
  - id: getExtraV1DefinitionDatamap
    intent: List datamap definitions
    question: Which datamap definitions are available for mapping openEHR data?
  - id: getExtraV1DefinitionDatamapByDatamapName
    intent: Get a datamap definition
    question: What does the XML of a specific datamap definition look like?
  - id: putExtraV1DefinitionDatamapByDatamapName
    intent: Create or update a datamap definition
    question: How do I register a new datamap definition for mapping?
  - id: deleteExtraV1DefinitionDatamapByDatamapName
    intent: Delete a datamap definition
    question: Can I remove a datamap definition I no longer use?
  - id: headExtraV1DefinitionDatamapByDatamapName
    intent: Check a datamap definition exists
    question: Is a particular datamap definition already registered?
  - id: getExtraV1DefinitionDatamapByDatamapNameSchema
    intent: Get a datamap's JSON schema
    question: What JSON schema validates the data a datamap maps?
  phrasing_ops: 6
  slug: cadasto-datamap-definition-api
- baseURL: https://{mycompany}.api.prod.cadasto.io/openehr/v1
  baseurl_source: declared
  description: Run datamap queries and manage datamap data. Supports ad-hoc XML queries and CRUD via JSON for Cadasto.
  name: Cadasto Datamap Query API
  phrasing_intents:
  - id: postExtraV1Datamap
    intent: Run an ad-hoc datamap query from XML
    question: How do I run a one-off datamap query from an XML body?
  - id: getExtraV1DatamapByDatamapName
    intent: List data from a datamap
    question: How do I get all the data a datamap returns for one EHR?
  - id: postExtraV1DatamapByDatamapName
    intent: Create data with a datamap
    question: How do I create new data using a datamap?
  - id: getExtraV1DatamapByDatamapNameByUidBasedId
    intent: Get one datamap data item by UID
    question: How do I fetch a single data item from a datamap by its UID?
  - id: putExtraV1DatamapByDatamapNameByUidBasedId
    intent: Update one datamap data item by UID
    question: How do I update a single data item in a datamap by its UID?
  - id: deleteExtraV1DatamapByDatamapNameByUidBasedId
    intent: Delete one datamap data item by UID
    question: How do I delete a single data item from a datamap by its UID?
  - id: headExtraV1DatamapByDatamapNameByUidBasedId
    intent: Check a datamap data item exists by UID
    question: How do I check whether a datamap data item by UID exists?
  phrasing_ops: 7
  slug: cadasto-datamap-query-api
- baseURL: https://{mycompany}.api.prod.cadasto.io/openehr/v1
  baseurl_source: declared
  description: Management of the [directory](https://specifications.openehr.org/releases/RM/latest/ehr.html#_directory) [FOLDER](https://specifications.openehr.org/releases/RM/latest/common.html#_folder_class) resou
  name: Cadasto DIRECTORY API
  phrasing_intents:
  - id: directory_create
    intent: Create an EHR directory (not implemented)
    question: Is creating an EHR directory implemented yet?
  - id: directory_update
    intent: Update an EHR directory
    question: How do I change the folder structure of an EHR's directory?
  - id: directory_delete
    intent: Delete an EHR directory (not implemented)
    question: Is deleting an EHR directory supported by the server?
  - id: directory_get_at_time
    intent: Get a version of an EHR directory
    question: How do I see the directory structure of an EHR as it was at a past time?
  - id: directory_get_by_version_id
    intent: Get an EHR directory version
    question: How do I read a specific version of an EHR directory by its version UID?
  phrasing_ops: 5
  slug: cadasto-directory-api
- baseURL: https://{mycompany}.api.prod.cadasto.io/openehr/v1
  baseurl_source: declared
  description: Admin management of [EHRs](https://specifications.openehr.org/releases/RM/latest/ehr.html#_ehr_class).
  name: Cadasto EHR API
  phrasing_intents:
  - id: admin_ehr_delete
    intent: Permanently delete an EHR and all its resources
    question: How do I permanently delete an EHR and everything in it, like compositions and contributions?
  - id: admin_ehr_delete_all
    intent: Delete many EHRs at once
    question: Can I delete several EHRs in one request?
  - id: admin_ehr_merge
    intent: Merge one EHR into another
    question: How do I merge a patient's old EHR into their current one?
  - id: admin_ehr_delete_composition
    intent: Delete a composition within an EHR
    question: How do I remove a single composition from an EHR?
  - id: admin_template_delete
    intent: Delete an archetype template
    question: How do I delete an archetype template?
  - id: ehr_create
    intent: Create a new EHR
    question: How do I create a new electronic health record?
  - id: ehr_get_by_subject
    intent: Find an EHR by patient subject
    question: Which EHR belongs to a patient with a given subject id and namespace?
  - id: ehr_create_with_id
    intent: Create an EHR with a given ID
    question: How do I create an Electronic Health Record that I name myself?
  phrasing_ops: 9
  slug: cadasto-ehr-api
- baseURL: https://{mycompany}.api.prod.cadasto.io/openehr/v1
  baseurl_source: declared
  description: Management of [EHR_STATUS](https://specifications.openehr.org/releases/RM/latest/ehr.html#_ehr_status_class) and [VERSIONED_EHR_STATUS](https://specifications.openehr.org/releases/RM/latest/ehr.html#_
  name: Cadasto EHR STATUS API
  phrasing_intents:
  - id: ehr_status_get_by_version_id
    intent: Get a version of an EHR status
    question: How do I read a specific version of an EHR status by its version UID?
  - id: ehr_status_get_at_time
    intent: Get the latest or EHR_STATUS at a time
    question: What is the current status of an EHR?
  - id: ehr_status_update
    intent: Update an EHR_STATUS
    question: How do I update the status of an EHR?
  - id: versioned_ehr_status_get
    intent: Get the versioned EHR_STATUS
    question: What is the current versioned EHR_STATUS of an EHR?
  - id: versioned_ehr_status_revision_history
    intent: Get the EHR_STATUS revision history
    question: Who changed the EHR_STATUS and when?
  - id: versioned_ehr_status_version_get_at_time
    intent: Get a VERSION from versioned EHR_STATUS at time
    question: What version of the EHR_STATUS existed at a given time?
  - id: versioned_ehr_status_version_get_by_id
    intent: Get a VERSION from versioned EHR_STATUS by id
    question: How do I fetch one version of the EHR_STATUS by its version uid?
  phrasing_ops: 7
  slug: cadasto-ehr-status-api
- baseURL: https://{mycompany}.api.prod.cadasto.io/openehr/v1
  baseurl_source: declared
  description: CRUD on episodes within an EHR and status changes (activate/deactivate). Episodes group medical data around a clinical problem or episode of care across time and encounters.
  name: Cadasto Episode API
  phrasing_intents:
  - id: getExtraV1EhrByEhrUidEpisode
    intent: List episodes in an EHR
    question: Which episodes group related medical data in an EHR?
  - id: postExtraV1EhrByEhrUidEpisode
    intent: Create an episode
    question: How do I group related clinical records by episode?
  - id: getExtraV1EhrByEhrUidEpisodeByUid
    intent: Get one episode in an EHR
    question: What urgency and care circuit does a specific episode have?
  - id: putExtraV1EhrByEhrUidEpisodeByUid
    intent: Update an episode
    question: Can I change the care circuit on an existing episode?
  - id: deleteExtraV1EhrByEhrUidEpisodeByUid
    intent: Delete an episode from an EHR
    question: How do I remove an episode from an EHR?
  - id: putExtraV1EhrByEhrUidEpisodeByUidActivate
    intent: Activate an episode
    question: How do I set an episode's status to active?
  - id: putExtraV1EhrByEhrUidEpisodeByUidDeactivate
    intent: Deactivate an episode
    question: How do I set an episode's status to inactive?
  phrasing_ops: 7
  slug: cadasto-episode-api
- baseURL: https://{mycompany}.api.prod.cadasto.io/openehr/v1
  baseurl_source: declared
  description: Management of the [GROUP](https://specifications.openehr.org/releases/RM/latest/demographic.html#_group_class) class.
  name: Cadasto GROUP API
  phrasing_intents:
  - id: group_create
    intent: Create a demographic GROUP
    question: How do I create a new demographic GROUP with identities and archetype details?
  - id: group_get
    intent: Get a demographic GROUP
    question: How do I read a demographic GROUP by its versioned object ID?
  - id: group_update
    intent: Update a demographic GROUP
    question: How do I change the identities on an existing demographic GROUP?
  - id: group_delete
    intent: Delete a demographic GROUP
    question: How do I delete a demographic GROUP?
  phrasing_ops: 4
  slug: cadasto-group-api
- baseURL: https://{mycompany}.api.prod.cadasto.io/openehr/v1
  baseurl_source: declared
  description: Health checks for monitoring and orchestration. Used for startup, liveness, and readiness probes.
  name: Cadasto Health API
  phrasing_intents:
  - id: getExtraHealthStartup
    intent: Check that the application started
    question: Is the application up and running after a restart?
  - id: getExtraHealthLive
    intent: Check that the application is alive
    question: Is the application process still running?
  - id: getExtraHealthReady
    intent: Check that the application is ready to serve
    question: Is the application ready to accept traffic?
  phrasing_ops: 3
  slug: cadasto-health-api
- baseURL: https://{mycompany}.api.prod.cadasto.io/openehr/v1
  baseurl_source: declared
  description: Management of [ITEM_TAG](https://specifications.openehr.org/releases/RM/latest/common.html#_item_tag_class) resources attached to demographic versioned objects (PERSON, AGENT, GROUP, ORGANISATION, ROL
  name: Cadasto ITEM TAG API
  phrasing_intents:
  - id: demographic_tags_get
    intent: List demographic ITEM_TAGs
    question: Which tags are set on demographic targets like people, agents and organisations?
  - id: agent_tags_get
    intent: List an agent's ITEM_TAGs
    question: What tags are set on a particular agent?
  - id: agent_tags_update
    intent: Replace an agent's tags
    question: How do I replace all the tags on an agent record?
  - id: agent_tags_delete
    intent: Delete an agent's ITEM_TAG by key
    question: How do I remove all tags with a given key from an agent?
  - id: group_tags_get
    intent: List a group's ITEM_TAGs
    question: What tags are attached to a group?
  - id: group_tags_update
    intent: Replace a group's tags
    question: How do I overwrite the tags on a group?
  - id: group_tags_delete
    intent: Delete a group's ITEM_TAG by key
    question: How do I remove all tags with a given key from a group?
  - id: organisation_tags_get
    intent: List an organisation's ITEM_TAGs
    question: What tags are set on an organisation?
  phrasing_ops: 23
  slug: cadasto-item-tag-api
- baseURL: https://{mycompany}.api.prod.cadasto.io/openehr/v1
  baseurl_source: declared
  description: The Options API from Cadasto — 1 operation(s) for options.
  name: Cadasto Options API
  phrasing_intents:
  - id: options
    intent: Get system options and conformance
    question: What does the system accept and require before I make requests?
  phrasing_ops: 1
  slug: cadasto-options-api
- baseURL: https://{mycompany}.api.prod.cadasto.io/openehr/v1
  baseurl_source: declared
  description: Management of the [ORGANISATION](https://specifications.openehr.org/releases/RM/latest/demographic.html#_organisation_class) class.
  name: Cadasto ORGANISATION API
  phrasing_intents:
  - id: organisation_create
    intent: Create an organisation
    question: How do I create a new organisation with its identities?
  - id: organisation_get
    intent: Get an organisation by versioned ID
    question: Can I fetch an organisation by its versioned object ID?
  - id: organisation_update
    intent: Update an organisation
    question: How do I update an organisation's details?
  - id: organisation_delete
    intent: Delete an organisation
    question: How do I delete an organisation?
  phrasing_ops: 4
  slug: cadasto-organisation-api
- baseURL: https://{mycompany}.api.prod.cadasto.io/openehr/v1
  baseurl_source: declared
  description: Management of the [PERSON](https://specifications.openehr.org/releases/RM/latest/demographic.html#_person_class) class.
  name: Cadasto PERSON API
  phrasing_intents:
  - id: person_create
    intent: Create a demographic person record
    question: How do I create a new person record with names and identities?
  - id: person_get
    intent: Get a demographic person record
    question: How do I read a person record by its versioned object id?
  - id: person_update
    intent: Update a demographic person record
    question: How do I update a person's details or relationships?
  - id: person_delete
    intent: Delete a demographic person record
    question: How do I delete a person record?
  phrasing_ops: 4
  slug: cadasto-person-api
- baseURL: https://{mycompany}.api.prod.cadasto.io/openehr/v1
  baseurl_source: declared
  description: Management of [stored (registered) queries](https://specifications.openehr.org/releases/SM/latest/openehr_platform.html#_registered_queries) in the system. Actions upon resources of this group are als
  name: Cadasto Query API
  phrasing_intents:
  - id: definition_query_list
    intent: List stored AQL queries
    question: Which AQL queries are stored in Cadasto?
  - id: definition_query_store.yaml
    intent: Store or update a stored AQL query
    question: How do I save a reusable AQL query?
  - id: definition_query_version_store.yaml
    intent: Store a version of a stored AQL query
    question: Can I store a specific version of a query?
  - id: definition_query_version_get
    intent: Get a stored AQL query at a version
    question: What did a stored query look like at a specific version?
  - id: query_execute_adhoc_query
    intent: Run an ad-hoc AQL query
    question: How do I run an AQL query on the fly without saving it?
  - id: query_execute_adhoc_query_body
    intent: Run an ad-hoc AQL query with a POST body
    question: Can I send an ad-hoc AQL query in a POST body?
  - id: query_execute_stored_query
    intent: Run a stored AQL query
    question: How do I run a stored query by name and page through the results?
  - id: query_execute_stored_query_body
    intent: Run a stored AQL query with a POST body
    question: Can I run a stored query by name in a POST body?
  phrasing_ops: 10
  slug: cadasto-query-api
- baseURL: https://{mycompany}.api.prod.cadasto.io/openehr/v1
  baseurl_source: declared
  description: Management of the [ROLE](https://specifications.openehr.org/releases/RM/latest/demographic.html#_role_class) class.
  name: Cadasto ROLE API
  phrasing_intents:
  - id: role_create
    intent: Create a demographic ROLE
    question: How do I create a new role for a person in a demographic record?
  - id: role_get
    intent: Get a demographic ROLE
    question: How do I look up a role by its versioned object id?
  - id: role_update
    intent: Update a demographic ROLE
    question: How do I change the identities on an existing role?
  - id: role_delete
    intent: Delete a demographic ROLE
    question: How do I delete a role from a demographic record?
  phrasing_ops: 4
  slug: cadasto-role-api
- baseURL: https://{mycompany}.api.prod.cadasto.io/openehr/v1
  baseurl_source: declared
  description: Terminology helpers, such as retrieving FHIR ValueSet URLs.
  name: Cadasto Terminology API
  phrasing_intents:
  - id: getExtraV1TerminologyCode24
    intent: Get the FHIR ValueSet URL for a terminology subset
    question: Which FHIR ValueSet URL corresponds to a given terminology subset?
  phrasing_ops: 1
  slug: cadasto-terminology-api
- baseURL: https://{mycompany}.api.prod.cadasto.io/openehr/v1
  baseurl_source: declared
  description: User information and caseload for the authenticated user.
  name: Cadasto User API
  phrasing_intents:
  - id: getExtraV1UserInfo
    intent: Look up a user by identifier
    question: How do I find a patient or practitioner by their identifier?
  - id: getExtraV1UserCaseload
    intent: Get my caseload
    question: What patients are assigned to me?
  phrasing_ops: 2
  slug: cadasto-user-api
- baseURL: https://{mycompany}.api.prod.cadasto.io/openehr/v1
  baseurl_source: declared
  description: Management of the [VERSIONED_PARTY](https://specifications.openehr.org/releases/RM/latest/demographic.html#_versioned_party_class) class.
  name: Cadasto VERSIONED PARTY API
  phrasing_intents:
  - id: versioned_party_get
    intent: Get a demographic versioned party
    question: How do I look up a person's demographic record by its versioned object ID?
  - id: versioned_party_revision_history
    intent: List a demographic versioned party's revisions
    question: What changes have been made to a demographic versioned party over time?
  - id: versioned_party_version_get_at_time
    intent: Get a demographic versioned party as of a time
    question: How do I see what a demographic versioned party looked like at a past moment?
  - id: versioned_party_version_get_by_id
    intent: Get one version of a demographic versioned party
    question: How do I fetch a specific version of a demographic versioned party?
  phrasing_ops: 4
  slug: cadasto-versioned-party-api
artifact_total: 43
common:
- group: other
  href: https://artifacts.apis.io/cadasto/overlays/cadasto-ehr-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cadasto-ehr-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cadasto/overlays/cadasto-query-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cadasto-query-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cadasto/overlays/cadasto-definition-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cadasto-definition-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cadasto/overlays/cadasto-demographic-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cadasto-demographic-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cadasto/overlays/cadasto-admin-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cadasto-admin-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cadasto/overlays/cadasto-system-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cadasto-system-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/cadasto/overlays/cadasto-extra-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cadasto-extra-api-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.cadasto.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.cadasto.io/docs/overview
- group: docs
  title: ''
  type: Documentation
  url: https://docs.cadasto.io/docs/overview
- group: docs
  title: ''
  type: APIReference
  url: https://docs.cadasto.io/ehr-api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.cadasto.io/docs/quick-start
- group: auth
  href: https://artifacts.apis.io/cadasto/authentication/cadasto-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cadasto-authentication.yml
- group: auth
  href: https://artifacts.apis.io/cadasto/scopes/cadasto-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/cadasto-scopes.yml
- group: operate
  title: ''
  type: FAQ
  url: https://docs.cadasto.io/docs/faq
- group: operate
  title: ''
  type: Support
  url: https://www.cadasto.com/contact/
- group: company
  title: ''
  type: Blog
  url: https://www.cadasto.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.cadasto.com/feed/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Cadasto
- group: start
  title: ''
  type: SignUp
  url: https://www.cadasto.com/get-started/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cadasto.com/privacy-and-cookie-statement/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/cadasto/
- group: agent
  href: https://artifacts.apis.io/cadasto/mcp/cadasto-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/cadasto-mcp.yml
- group: build
  href: https://artifacts.apis.io/cadasto/mcp/cadasto-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/cadasto-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/cadasto/llms/cadasto-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cadasto-llms.txt
- group: agent
  href: https://artifacts.apis.io/cadasto/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/cadasto/packages/cadasto-packages.yml
  title: ''
  type: Packages
  url: packages/cadasto-packages.yml
- group: build
  href: https://artifacts.apis.io/cadasto/packages/cadasto-packages.yml
  title: ''
  type: SDKs
  url: packages/cadasto-packages.yml
- group: agent
  href: https://artifacts.apis.io/cadasto/well-known/cadasto-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cadasto-well-known.yml
- group: auth
  href: https://artifacts.apis.io/cadasto/well-known/cadasto-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cadasto-security.txt
- group: auth
  href: https://artifacts.apis.io/cadasto/security/cadasto-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/cadasto-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/cadasto/security/cadasto-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cadasto-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/cadasto/security/cadasto-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/cadasto-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/cadasto/security/cadasto-trust-center.yml
  title: ''
  type: Compliance
  url: security/cadasto-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/cadasto/security/cadasto-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cadasto-domain-security.yml
- group: design
  href: https://artifacts.apis.io/cadasto/conformance/cadasto-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cadasto-conformance.yml
- group: design
  href: https://artifacts.apis.io/cadasto/conventions/cadasto-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cadasto-conventions.yml
- group: design
  href: https://artifacts.apis.io/cadasto/errors/cadasto-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cadasto-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cadasto/lifecycle/cadasto-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cadasto-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cadasto/data-model/cadasto-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cadasto-data-model.yml
- group: commercial
  href: https://artifacts.apis.io/cadasto/plans/cadasto-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cadasto-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/cadasto/rate-limits/cadasto-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cadasto-rate-limits.yml
- group: start
  href: https://artifacts.apis.io/cadasto/sandbox/cadasto-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/cadasto-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/cadasto/changelog/cadasto-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/cadasto-changelog.yml
- group: other
  href: https://artifacts.apis.io/cadasto/privacy/cadasto-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cadasto-privacy-policy.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/cadasto/openehr-assistant-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/cadasto/pgsql-coding-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/cadasto/php-coding-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/cadasto/go-coding-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/cadasto/sdd-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/cadasto/docs-editing-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/cadasto/openehr-assistant-dev-plugin
created: '2026-09-02'
description: 'Cadasto B.V. is a Dutch health-IT company (Alkmaar, Netherlands) that builds a vendor-neutral Clinical Data Repository on the openEHR standard. The Cadasto CDR stores structured care data as openEHR compositions and exposes the openEHR ITS-REST 1.0.3 API surface — EHR, Query (AQL), Definition, Demographic, Admin and System — plus a Cadasto-specific Additional API for Datamap (a simplified JSON projection of openEHR paths), episodes of care and terminology helpers, a bidirectional FHIR R3 facade, and SMART-on-openEHR app launch. Access is OAuth 2.0 client-credentials per tenant. Cadasto also publishes an unusually strong agent surface for its size: a live anonymous MCP server for openEHR modelling knowledge, eight packaged Agent Skills, a Claude Code plugin marketplace, an llms.txt, and a public openEHR conformance statement naming every specification version it does and does not implement.'
finops:
- has_sources: true
  method: derived
  name: Cadasto Finops
  primary_unit: ''
  service_category: ''
  slug: cadasto-finops
  template: true
image: https://www.cadasto.com/wp-content/uploads/2025/11/cropped-cadasto-favicon-192x192.png
layout: provider
mcp_servers:
- description: Cadasto B.V. publishes two MCP servers. The openEHR ASSISTANT server is live, hosted and anonymous — it serves the openEHR knowledge surface (CKM archetypes and templates, openEHR terminology, BMM typ
  name: Cadasto MCP Server
  slug: cadasto-mcp-yml
modified: '2026-09-02'
name: Cadasto
nav: Providers
network: true
overview: 'Cadasto publishes 8 API contracts, indexed on the [APIs.io](https://apis.io/) network as 24 APIs, including ADL1.4 API, ADL2 API, Admin API, and 21 more. Tagged areas include Healthcare, Health IT, openEHR, Electronic Health Records, and Clinical Data Repository.


  The Cadasto catalog on APIs.io includes 1 Spectral governance ruleset.


  Cadasto''s developer surface includes documentation, API reference, getting-started guide, authentication, FAQ, support, engineering blog, and 45 more developer resources.'
plans:
- name: Cadasto Plans Pricing
  plan_count: 0
  slug: cadasto-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 0
  name: Cadasto Rate Limits
  slug: cadasto-rate-limits
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Cadasto API Rules
  rule_count: 63
  severity_counts:
    error: 43
    hint: 0
    info: 5
    warn: 15
  slug: cadasto-rules
scopes:
- name: Cadasto Scopes
  scope_count: 2
  slug: cadasto-scopes
  summary_line: 2 scopes · clientCredentials
score:
  band: strong
  composite: 57.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.1
      facet: regulatory
      mean: 12.1
      score: 39.4
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 52.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.87
  coverage:
    artifact_dirs: 33
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 31.8
    contract_quality: 56.6
    developer_ergonomics: 76.7
    discoverability: 80.0
    operational_transparency: 28.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - netherlands
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - benelux
    - europe
  previous_composite: 57.9
  provenance:
    conformance: first-party
    contracts:
      callable: 68.2
      derived: 0
      marker_coverage: 0.0
      total: 23
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 39.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/cadasto/cadasto-2026-10-11T102639.png
security:
- kind: authentication
  name: Cadasto Authentication
  slug: cadasto-authentication
  summary_line: oauth2/http · 3 schemes
- kind: domain-security
  name: Cadasto Domain Security
  slug: cadasto-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Cadasto Vulnerability Disclosure
  slug: cadasto-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
- kind: trust-center
  name: Cadasto Trust Center
  slug: cadasto-trust-center
  summary_line: ISO 9001, ISO/IEC 27001, NEN 7510
skill_count: 9
skills:
- name: aql-authoring
  slug: cadasto-aql-authoring
  url: https://artifacts.apis.io/cadasto/skills/cadasto-aql-authoring.md
- name: archetype-authoring
  slug: cadasto-archetype-authoring
  url: https://artifacts.apis.io/cadasto/skills/cadasto-archetype-authoring.md
- name: archetype-lint
  slug: cadasto-archetype-lint
  url: https://artifacts.apis.io/cadasto/skills/cadasto-archetype-lint.md
- name: cadasto-cdr-clinical-write-flow
  slug: cadasto-cdr-clinical-write-flow
  url: https://artifacts.apis.io/cadasto/skills/cadasto-cdr-clinical-write-flow.md
- name: composition-builder
  slug: cadasto-composition-builder
  url: https://artifacts.apis.io/cadasto/skills/cadasto-composition-builder.md
- name: demographic-modeling
  slug: cadasto-demographic-modeling
  url: https://artifacts.apis.io/cadasto/skills/cadasto-demographic-modeling.md
- name: openehr-assistant
  slug: cadasto-openehr-assistant
  url: https://artifacts.apis.io/cadasto/skills/cadasto-openehr-assistant.md
- name: semantic-diff
  slug: cadasto-semantic-diff
  url: https://artifacts.apis.io/cadasto/skills/cadasto-semantic-diff.md
- name: template-authoring
  slug: cadasto-template-authoring
  url: https://artifacts.apis.io/cadasto/skills/cadasto-template-authoring.md
slug: cadasto
tags:
- Healthcare
- Health IT
- openEHR
- Electronic Health Records
- Clinical Data Repository
- Interoperability
- FHIR
- Vendor Neutral Archive
- Clinical Data
- AQL
- MCP
- Agent Skills
- Netherlands
website: https://www.cadasto.com/
---
