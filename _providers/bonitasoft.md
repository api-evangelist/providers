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
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
    openapi_examples: verified
    operation_distinctiveness: distinct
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
  score: 32.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://{subscription}.bonitacloud.com/bonita
  baseurl_source: declared
  description: Activity
  name: Bonitasoft Activity API
  phrasing_intents:
  - id: searchActivities
    intent: Find running process activities
    question: Which activities are running in my process instance right now?
  - id: getActivityById
    intent: Get a running activity
    question: What state is a particular running activity in?
  - id: updateActivityById
    intent: Complete or skip an activity
    question: How do I complete a running activity?
  phrasing_ops: 3
  slug: bonitasoft-activity-api
- baseURL: https://{subscription}.bonitacloud.com/bonita
  baseurl_source: declared
  description: ActivityVariable
  name: Bonitasoft Activity Variable API
  phrasing_intents:
  - id: getActivityVariableById
    intent: Get a variable value from an activity
    question: How do I read the value of a variable from a specific activity in a process?
  phrasing_ops: 1
  slug: bonitasoft-activityvariable-api
- baseURL: https://{subscription}.bonitacloud.com/bonita
  baseurl_source: declared
  description: Actor
  name: Bonitasoft Actor API
  phrasing_intents:
  - id: searchActors
    intent: Find actors (users or groups)
    question: How do I list all actors in Bonita?
  - id: getActorById
    intent: Get an actor by ID
    question: What are the details of a single actor?
  - id: updateActorById
    intent: Update an actor's display name or description
    question: How do I rename an actor?
  phrasing_ops: 3
  slug: bonitasoft-actor-api
- baseURL: https://{subscription}.bonitacloud.com/bonita
  baseurl_source: declared
  description: ActorMember
  name: Bonitasoft Actor Member API
  phrasing_intents:
  - id: searchActorMembers
    intent: Find members of an actor
    question: Who are the members of a given actor?
  - id: getActorMemberById
    intent: Get an actor member
    question: What type and ID does a specific actor member have?
  - id: deleteActorMemberById
    intent: Remove an actor member
    question: How do I remove someone from an actor?
  phrasing_ops: 3
  slug: bonitasoft-actormember-api
- baseURL: https://{subscription}.bonitacloud.com/bonita
  baseurl_source: declared
  description: Manage applications. This enables you to build a consistent functional applicative environment for users to interact with business processes and business data from one place.
  name: Bonitasoft Application API
  phrasing_intents:
  - id: searchApplications
    intent: Find living applications
    question: Which living applications are available to a given user?
  - id: createApplication
    intent: Create a living application
    question: How do I create a new living application?
  - id: getApplicationById
    intent: Get a living application
    question: What are the details of one living application?
  - id: deleteApplicationById
    intent: Delete a living application
    question: How do I delete a living application?
  - id: updateApplicationById
    intent: Update a living application
    question: How do I rename a living application?
  - id: importApplication
    intent: Import a living application
    question: How do I import a living application from a file?
  - id: uploadApplication
    intent: Upload an application file
    question: How do I upload an application file through the portal?
  - id: uploadApplicationConfiguration
    intent: Upload an application configuration file
    question: How do I upload an application configuration file in bconf format?
  phrasing_ops: 8
  slug: bonitasoft-application-api
- baseURL: https://{subscription}.bonitacloud.com/bonita
  baseurl_source: declared
  description: 'Manage the set of menus in an application. This set of menus enables a user to navigate to the application pages. There are two types of menu item: A top-level item appears in the navigation bar of th'
  name: Bonitasoft Application Menu API
  phrasing_intents:
  - id: searchApplicationMenus
    intent: List application navigation menus
    question: How do I list the menus in an application's navigation?
  - id: createApplicationMenu
    intent: Create an application menu item
    question: How do I add a new menu item to an application?
  - id: geApplicationMenuById
    intent: Get an application menu
    question: How do I read one application menu by ID?
  - id: deleteApplicationMenuById
    intent: Delete an application menu
    question: How do I remove a menu from an application?
  - id: updateApplicationMenuById
    intent: Update an application menu
    question: How do I change an existing application menu?
  phrasing_ops: 5
  slug: bonitasoft-applicationmenu-api
- baseURL: https://{subscription}.bonitacloud.com/bonita
  baseurl_source: declared
  description: An application page is a custom page that has been associated with an application. Use this resource to manage application pages and define the paths used to access them. This list of pages will be us
  name: Bonitasoft Application Page API
  phrasing_intents:
  - id: searchApplicationPages
    intent: Find application pages
    question: How do I find the pages of an application?
  - id: createApplicationPage
    intent: Create an application page
    question: How do I create a page that users can open with a token?
  - id: getApplicationPageById
    intent: Get an application page
    question: How do I fetch one application page by ID?
  - id: deleteApplicationPageById
    intent: Delete an application page
    question: How do I remove an application page?
  phrasing_ops: 4
  slug: bonitasoft-applicationpage-api
- baseURL: https://{subscription}.bonitacloud.com/bonita
  baseurl_source: declared
  description: ArchivedActivity
  name: Bonitasoft Archived Activity API
  phrasing_intents:
  - id: searchArchivedActivities
    intent: Search archived process activities
    question: Which archived activities were completed, cancelled or aborted?
  - id: getArchivedActivityById
    intent: Get an archived activity
    question: How do I look up one archived activity by ID?
  phrasing_ops: 2
  slug: bonitasoft-archivedactivity-api
- baseURL: https://{subscription}.bonitacloud.com/bonita
  baseurl_source: declared
  description: ArchivedActivityVariable
  name: Bonitasoft Archived Activity Variable API
  phrasing_intents:
  - id: getArchivedActivityInstanceVariable
    intent: Get a variable value from an archived activity
    question: How do I read the value of a variable from an archived case activity?
  phrasing_ops: 1
  slug: bonitasoft-archivedactivityvariable-api
- baseURL: https://{subscription}.bonitacloud.com/bonita
  baseurl_source: declared
  description: ArchivedConnectorInstance
  name: Bonitasoft Archived Connector Instance API
  phrasing_intents:
  - id: searchArchivedConnectorInstances
    intent: Find archived connector instances
    question: Which connector instances were archived in a process?
  phrasing_ops: 1
  slug: bonitasoft-archivedconnectorinstance-api
- baseURL: https://{subscription}.bonitacloud.com/bonita
  baseurl_source: declared
  description: Archived version of the Failure leading a BPM entity instance to a failed state. This Web REST API is available in **Enterprise editions only**, since version 10.3 (2025.1).
  name: Bonitasoft Archived Failure API
  phrasing_intents:
  - id: getArchivedBPMFailuresByFlowNodeInstanceId
    intent: Get archived failures for a flow node
    question: What errors did an archived flow node instance fail with?
  phrasing_ops: 1
  slug: bonitasoft-archivedfailure-api
- baseURL: https://{subscription}.bonitacloud.com/bonita
  baseurl_source: declared
  description: ArchivedFlowNode
  name: Bonitasoft Archived Flow Node API
  phrasing_intents:
  - id: searchArchivedFlowNodes
    intent: Search archived flow nodes
    question: Which flow nodes were archived in a process?
  - id: getArchivedFlowNodeById
    intent: Get an archived flow node
    question: What state and type did a specific archived flow node have?
  phrasing_ops: 2
  slug: bonitasoft-archivedflownode-api
- baseURL: https://{subscription}.bonitacloud.com/bonita
  baseurl_source: declared
  description: ArchivedHumanTask
  name: Bonitasoft Archived Human Task API
  phrasing_intents:
  - id: searchArchivedHumanTasks
    intent: List archived human tasks
    question: Which human tasks has a user completed in Bonita?
  - id: getArchivedHumanTaskById
    intent: Get an archived human task
    question: What happened in a specific archived human task?
  phrasing_ops: 2
  slug: bonitasoft-archivedhumantask-api
- baseURL: https://{subscription}.bonitacloud.com/bonita
  baseurl_source: declared
  description: ArchivedManualTask
  name: Bonitasoft Archived Manual Task API
  phrasing_intents:
  - id: searchArchivedManualTasks
    intent: List archived manual tasks
    question: Which manual tasks have been completed in a process?
  - id: getArchivedManualTaskById
    intent: Get an archived manual task
    question: What happened in a specific manual task that was completed?
  phrasing_ops: 2
  slug: bonitasoft-archivedmanualtask-api
- baseURL: https://{subscription}.bonitacloud.com/bonita
  baseurl_source: declared
  description: ArchivedProcessInstance
  name: Bonitasoft Archived Process Instance API
  phrasing_intents:
  - id: searchArchivedProcessInstances
    intent: Search archived process instances
    question: How do I find archived process instances by process definition?
  - id: getArchivedProcessInstanceById
    intent: Get an archived process instance
    question: How do I look up one archived process instance by ID?
  - id: deleteArchivedProcessInstanceById
    intent: Delete an archived process instance
    question: How do I permanently delete an archived process instance?
  - id: getContextByArchivedProcessInstanceId
    intent: Get the context of an archived case
    question: How do I retrieve the context of an archived process instance?
  phrasing_ops: 4
  slug: bonitasoft-archivedprocessinstance-api
- baseURL: https://{subscription}.bonitacloud.com/bonita
  baseurl_source: declared
  description: ArchivedProcessInstanceComment
  name: Bonitasoft Archived Process Instance Comment API
  phrasing_intents:
  - id: searchArchivedProcessInstanceComments
    intent: List comments on archived process instances
    question: Can I see the comments left on archived process instances?
  phrasing_ops: 1
  slug: bonitasoft-archivedprocessinstancecomment-api
- baseURL: https://{subscription}.bonitacloud.com/bonita
  baseurl_source: declared
  description: ArchivedProcessInstanceDocument
  name: Bonitasoft Archived Process Instance Document API
  phrasing_intents:
  - id: searchArchivedProcessInstanceDocuments
    intent: Search archived case documents
    question: How do I see all past documents submitted during a case?
  - id: deleteArchivedProcessInstanceDocumentById
    intent: Delete an archived case document
    question: How do I delete an archived case document?
  phrasing_ops: 2
  slug: bonitasoft-archivedprocessinstancedocument-api
- baseURL: https://{subscription}.bonitacloud.com/bonita
  baseurl_source: declared
  description: ArchivedProcessInstanceVariable
  name: Bonitasoft Archived Process Instance Variable API
  phrasing_intents:
  - id: getArchivedProcessInstanceVariables
    intent: List archived case variables
    question: How do I read archived variables from a case before it was archived?
  - id: getArchivedVariableByProcessInstance
    intent: Get an archived variable by process instance
    question: How do I read one archived variable from a process instance?
  phrasing_ops: 2
  slug: bonitasoft-archivedprocessinstancevariable-api
- baseURL: https://{subscription}.bonitacloud.com/bonita
  baseurl_source: declared
  description: ArchivedTask
  name: Bonitasoft Archived Task API
  phrasing_intents:
  - id: searchArchivedTasks
    intent: List archived tasks
    question: Which tasks have been archived in my process?
  - id: getArchivedTaskById
    intent: Get an archived task
    question: What state and type does one archived task have?
  phrasing_ops: 2
  slug: bonitasoft-archivedtask-api
- baseURL: https://{subscription}.bonitacloud.com/bonita
  baseurl_source: declared
  description: ArchivedUserTask
  name: Bonitasoft Archived User Task API
  phrasing_intents:
  - id: searchArchivedUserTasks
    intent: List a user's archived tasks
    question: Which tasks has a user completed or skipped in Bonita?
  - id: getArchivedUserTaskById
    intent: Get an archived user task
    question: How do I look up one completed user task by ID?
  phrasing_ops: 2
  slug: bonitasoft-archivedusertask-api
- baseURL: https://{subscription}.bonitacloud.com/bonita
  baseurl_source: declared
  description: Authentication
  name: Bonitasoft Authentication API
  phrasing_intents:
  - id: login
    intent: Log in to Bonita and get a session
    question: How do I log in to Bonita and get a JSESSIONID cookie?
  - id: logout
    intent: Log out the current user
    question: How do I log out of Bonita?
  phrasing_ops: 2
  slug: bonitasoft-authentication-api
- baseURL: https://{subscription}.bonitacloud.com/bonita
  baseurl_source: declared
  description: 'Show status or install or update the Business Data Model. Installing or updating a BDM needs to be done in two successive steps: 1. Upload a BDM file 2. Install/Update the previously uploaded file **T'
  name: Bonitasoft BDM API
  phrasing_intents:
  - id: searchBusinessDataByIds
    intent: Find business data by a list of IDs
    question: How do I fetch several business data records of one type by their IDs at once?
  - id: searchBusinessDataById
    intent: Get one business data record by ID
    question: How do I read a single business data instance by its ID?
  - id: searchBusinessDataAttributeById
    intent: Get one attribute of business data
    question: How do I read just one field of a business data record?
  - id: uploadFile
    intent: Upload a file for the BDM
    question: How do I upload a file to the BDM upload endpoint?
  - id: getBdm
    intent: Get the current BDM status
    question: What is the current status of the business data model?
  - id: installBDM
    intent: Install a business data model
    question: How do I install a new business data model?
  phrasing_ops: 6
  slug: bonitasoft-bdm-api
- baseURL: https://{subscription}.bonitacloud.com/bonita
  baseurl_source: declared
  description: BDM Access control is available to protect the BDM. You can use this API to get the access control status (lastUpdatedBy, lastUpdateDate...).
  name: Bonitasoft BDM Access Control API
  phrasing_intents:
  - id: getBDMAccessControlStatus
    intent: Check the BDM access control status
    question: Is BDM access control enabled in my tenant?
  - id: deleteBDMAccessControl
    intent: Remove the BDM access control
    question: How do I turn off BDM access control entirely?
  - id: uploadBDMAccessControl
    intent: Upload a BDM access control file
    question: How do I upload a BDM access control file through the portal?
  - id: importBDMAccessControl
    intent: Import a BDM access control file
    question: How do I install a BDM access control file I previously uploaded?
  phrasing_ops: 4
  slug: bonitasoft-bdmaccesscontrol-api
- baseURL: https://{subscription}.bonitacloud.com/bonita
  baseurl_source: declared
  description: BDM Rest APIs allow to create / update / delete / import in bulk Bonita Business Data.
  name: Bonitasoft Business Data Operations API
  phrasing_intents:
  - id: insertBusinessData
    intent: Create business data
    question: How do I create a new employee record in a business data type?
  - id: importBusinessData
    intent: Import business data from a CSV file
    question: Can I bulk import employees into business data from a CSV?
  - id: updateBusinessData
    intent: Update business data
    question: How do I change an existing employee record?
  - id: deleteBusinessData
    intent: Delete a business data record
    question: How do I delete an employee record from business data?
  phrasing_ops: 4
  slug: bonitasoft-business-data-operations-api
- baseURL: https://{subscription}.bonitacloud.com/bonita
  baseurl_source: declared
  description: BDM Rest APIs allow to query Bonita Business Data.
  name: Bonitasoft Business Data Query API
  phrasing_intents:
  - id: searchBusinessData
    intent: Query business data with a named query
    question: How do I run a named query on a business data type?
  phrasing_ops: 1
  slug: bonitasoft-businessdataquery-api
- baseURL: https://{subscription}.bonitacloud.com/bonita
  baseurl_source: declared
  description: ConnectorFailure
  name: Bonitasoft Connector Failure API
  phrasing_intents:
  - id: getConnectorFailureById
    intent: Get a connector failure by ID
    question: What happened when a connector failed, given its ID?
  phrasing_ops: 1
  slug: bonitasoft-connectorfailure-api
- baseURL: https://{subscription}.bonitacloud.com/bonita
  baseurl_source: declared
  description: ConnectorInstance
  name: Bonitasoft Connector Instance API
  phrasing_intents:
  - id: searchConnectorInstances
    intent: List connector instances on a process
    question: Which connectors are attached to a process instance?
  phrasing_ops: 1
  slug: bonitasoft-connectorinstance-api
- baseURL: https://{subscription}.bonitacloud.com/bonita
  baseurl_source: declared
  description: CustomUser
  name: Bonitasoft Custom User API
  phrasing_intents:
  - id: searchCustomUsers
    intent: Find custom users
    question: How do I find custom users by a filter?
  phrasing_ops: 1
  slug: bonitasoft-customuser-api
- baseURL: https://{subscription}.bonitacloud.com/bonita
  baseurl_source: declared
  description: CustomUserDefinition
  name: Bonitasoft Custom User Definition API
  phrasing_intents:
  - id: searchCustomUserDefinitions
    intent: List custom user field definitions
    question: Which custom user fields are defined in Bonita?
  - id: createCustomUserDefinition
    intent: Create a custom user field definition
    question: How do I add a custom field to the user profile?
  - id: getCustomUserDefinitionById
    intent: Get a custom user field definition
    question: What type and settings does one custom user field have?
  - id: deleteCustomUserDefinitionById
    intent: Delete a custom user field definition
    question: How do I remove a custom user field from the profile?
  phrasing_ops: 4
  slug: bonitasoft-customuserdefinition-api
- baseURL: https://{subscription}.bonitacloud.com/bonita
  baseurl_source: declared
  description: CustomUserValue
  name: Bonitasoft Custom User Value API
  phrasing_intents:
  - id: searchCustomUserValues
    intent: Find custom user values
    question: How do I read custom user values for a user?
  - id: updateCustomUserValueById
    intent: Update a custom user value
    question: How do I change a custom user value for a user?
  phrasing_ops: 2
  slug: bonitasoft-customuservalue-api
- baseURL: https://{subscription}.bonitacloud.com/bonita
  baseurl_source: declared
  description: Delegate human tasks from one user (the delegator) to another (the delegate) for a bounded period and a whitelist of processes. Delegation grants the delegate visibility and execution rights on the de
  name: Bonitasoft Delegation API
  phrasing_intents:
  - id: searchDelegationRules
    intent: Search delegation rules
    question: Which users are delegating their tasks to someone else?
  - id: createDelegationRule
    intent: Delegate a user's tasks for a period
    question: How do I let a colleague take over my tasks for a while?
  - id: updateDelegationRuleById
    intent: Change an existing delegation rule
    question: Can I extend the end date of a delegation rule?
  - id: deleteDelegationRuleById
    intent: Delete a delegation rule
    question: How do I stop a delegation without deleting the tasks?
  - id: searchDelegatedTasks
    intent: List tasks a delegate can act on
    question: Which tasks has a delegate been allowed to act on?
  phrasing_ops: 5
  slug: bonitasoft-delegation-api
- baseURL: https://{subscription}.bonitacloud.com/bonita
  baseurl_source: declared
  description: Diagram
  name: Bonitasoft Diagram API
  phrasing_intents:
  - id: getProcessDiagramById
    intent: Get a process diagram by ID
    question: How do I get the XML representation of a process diagram?
  phrasing_ops: 1
  slug: bonitasoft-diagram-api
- baseURL: https://{subscription}.bonitacloud.com/bonita
  baseurl_source: declared
  description: Failure leading a BPM entity instance to a failed state This Web REST API is available in **Enterprise editions only**, since version 10.3 (2025.1).
  name: Bonitasoft Failure API
  phrasing_intents:
  - id: getBPMFailuresByFlowNodeInstanceId
    intent: Get failures of a flow node instance
    question: What errors occurred on a specific flow node instance?
  - id: getBPMFailuresByCaseId
    intent: Get failures of a process instance
    question: Which activities failed in a running process instance?
  - id: getArchivedBPMFailuresByCaseId
    intent: Get archived failures of an archived case
    question: Can I still see the errors from a case that was archived?
  - id: getBPMFailuresByRootCaseId
    intent: Get failures of child cases of a root case
    question: Which child cases of a root case failed?
  - id: getArchivedBPMFailuresByRootCaseId
    intent: List archived failures of a root case's archived children
    question: Where can I see past errors from archived child cases spawned by call activities of a root case?
  phrasing_ops: 5
  slug: bonitasoft-failure-api
- baseURL: https://{subscription}.bonitacloud.com/bonita
  baseurl_source: declared
  description: FlowNode
  name: Bonitasoft Flow Node API
  phrasing_intents:
  - id: searchFlowNodes
    intent: Find activities in process instances
    question: How do I list the activities in a process instance?
  - id: getFlowNodeById
    intent: Get a flow node by ID
    question: What state is a particular flow node in?
  - id: updateFlowNodeById
    intent: Set a flow node's state
    question: How do I replay an activity in a process instance?
  phrasing_ops: 3
  slug: bonitasoft-flownode-api
- baseURL: https://{subscription}.bonitacloud.com/bonita
  baseurl_source: declared
  description: Supports any type of files, used to upload a file before submitting a process or task form with a document in its contract.
  name: Bonitasoft Form File Upload API
  phrasing_intents:
  - id: formFileUpload
    intent: Upload a file for a form
    question: How do I upload a file to attach to a process or task form?
  phrasing_ops: 1
  slug: bonitasoft-formfileupload-api
- baseURL: https://{subscription}.bonitacloud.com/bonita
  baseurl_source: declared
  description: The FormMapping API from Bonitasoft — 2 operation(s) for formmapping.
  name: Bonitasoft Form Mapping API
  phrasing_intents:
  - id: searchFormMappings
    intent: Find form mappings
    question: Which form mappings exist for a process definition?
  - id: updateFormMappingById
    intent: Update a form mapping
    question: Can I change the URL of an existing form mapping?
  phrasing_ops: 2
  slug: bonitasoft-formmapping-api
- baseURL: https://{subscription}.bonitacloud.com/bonita
  baseurl_source: declared
  description: The group a user belongs to. Groups have a hierarchy (subgroups can be created inside a group).
  name: Bonitasoft Group API
  phrasing_intents:
  - id: searchGroups
    intent: Find identity groups
    question: How do I find the groups in the identity directory?
  - id: createGroup
    intent: Create an identity group
    question: How do I create a new group under a parent group?
  - id: getGroupById
    intent: Get an identity group
    question: How do I look up one group by its ID?
  - id: updateGroupById
    intent: Update an identity group
    question: How do I rename an existing group?
  - id: deleteGroupById
    intent: Delete an identity group
    question: How do I delete a group?
  phrasing_ops: 5
  slug: bonitasoft-group-api
- baseURL: https://{subscription}.bonitacloud.com/bonita
  baseurl_source: declared
  description: HumanTask
  name: Bonitasoft Human Task API
  phrasing_intents:
  - id: searchHumanTasks
    intent: Find human tasks
    question: Can I list a user's assigned human tasks?
  - id: getHumanTaskById
    intent: Get a human task
    question: What is the state of a specific human task?
  - id: updateHumanTaskById
    intent: Assign or change a human task
    question: Can I reassign a human task to another user?
  phrasing_ops: 3
  slug: bonitasoft-humantask-api
- baseURL: https://{subscription}.bonitacloud.com/bonita
  baseurl_source: declared
  description: I18nlocale
  name: Bonitasoft I18nlocale API
  phrasing_intents:
  - id: searchI18nlocales
    intent: List available locales
    question: Which locales are available for the UI?
  phrasing_ops: 1
  slug: bonitasoft-i18nlocale-api
- baseURL: https://{subscription}.bonitacloud.com/bonita
  baseurl_source: declared
  description: I18nTranslation
  name: Bonitasoft I18ntranslation API
  phrasing_intents:
  - id: searchI18ntranslations
    intent: List product translations
    question: Which product translations are available in a given locale?
  phrasing_ops: 1
  slug: bonitasoft-i18ntranslation-api
- baseURL: https://{subscription}.bonitacloud.com/bonita
  baseurl_source: declared
  description: Handle the platform information. This Web REST API is available since version 10.2 (2024.3). Most of the information returned is only for Subscription editions.
  name: Bonitasoft Information API
  phrasing_intents:
  - id: getSystemInformation
    intent: Get platform system information
    question: What version and build number is the platform running?
  phrasing_ops: 1
  slug: bonitasoft-information-api
- baseURL: https://{subscription}.bonitacloud.com/bonita
  baseurl_source: declared
  description: Handle the license information. This requires a platform session. Log in using the platform login service. This Web REST API is available in **Enterprise editions only**, since version 7.11.
  name: Bonitasoft License API
  phrasing_intents:
  - id: getPlatformLicense
    intent: Get the platform license (deprecated)
    question: Is there a deprecated call to get the platform license?
  - id: getLicense
    intent: Get the current server license
    question: What license is the server currently running?
  phrasing_ops: 2
  slug: bonitasoft-license-api
- baseURL: https://{subscription}.bonitacloud.com/bonita
  baseurl_source: declared
  description: 'Access log entries recorded by the Bonita Engine during execution. Logs capture actions performed on the platform such as process deployments, task executions, or configuration changes. This Web REST '
  name: Bonitasoft Log API
  phrasing_intents:
  - id: searchLogs
    intent: Search the server log
    question: How do I find log entries with a particular message?
  - id: getLogById
    intent: Get one server log entry
    question: How do I read a single log entry by its ID?
  phrasing_ops: 2
  slug: bonitasoft-log-api
- baseURL: https://{subscription}.bonitacloud.com/bonita
  baseurl_source: declared
  description: The Maintenance API from Bonitasoft — 1 operation(s) for maintenance.
  name: Bonitasoft Maintenance API
  phrasing_intents:
  - id: getMaintenanceDetails
    intent: Get the platform maintenance state
    question: Is the platform currently in maintenance mode?
  - id: updateMaintenanceDetails
    intent: Set the platform maintenance state
    question: How do I put the platform into maintenance mode?
  phrasing_ops: 2
  slug: bonitasoft-maintenance-api
- baseURL: https://{subscription}.bonitacloud.com/bonita
  baseurl_source: declared
  description: ManualTask
  name: Bonitasoft Manual Task API
  phrasing_intents:
  - id: searchManualTasks
    intent: List manual tasks
    question: Which manual tasks are assigned to a given user?
  - id: createManualTask
    intent: Create a manual task
    question: How do I create a manual task assigned to a specific user?
  - id: getManualTaskById
    intent: Get a manual task
    question: What is the state and due date of a specific manual task?
  - id: updateManualTaskById
    intent: Complete a manual task
    question: How do I mark a manual task as completed?
  phrasing_ops: 4
  slug: bonitasoft-manualtask-api
- baseURL: https://{subscription}.bonitacloud.com/bonita
  baseurl_source: declared
  description: Manage membership of users. There is a membership when a user belongs to a group and a role. Use this resource to add, search, and delete memberships.
  name: Bonitasoft Membership API
  phrasing_intents:
  - id: searchMemberships
    intent: Find user group and role memberships
    question: Which roles and groups is a given user a member of?
  - id: createMembership
    intent: Add a user to a group and role
    question: How do I give a user a role in a specific group?
  - id: deleteMembershipById
    intent: Remove a user's membership
    question: How do I take a user out of a group and role?
  phrasing_ops: 3
  slug: bonitasoft-membership-api
- baseURL: https://{subscription}.bonitacloud.com/bonita
  baseurl_source: declared
  description: Message
  name: Bonitasoft Message API
  phrasing_intents:
  - id: createMessage
    intent: Send a BPM message event
    question: How do I trigger a process by sending a message event?
  phrasing_ops: 1
  slug: bonitasoft-message-api
- baseURL: https://{subscription}.bonitacloud.com/bonita
  baseurl_source: declared
  description: The Organization API from Bonitasoft — 2 operation(s) for organization.
  name: Bonitasoft Organization API
  phrasing_intents:
  - id: uploadOrganization
    intent: Upload an organization file for import
    question: How do I upload an organization file to the portal?
  - id: importOrganization
    intent: Import an organization into the platform
    question: How do I import an organization into Bonita?
  phrasing_ops: 2
  slug: bonitasoft-organization-api
- baseURL: https://{subscription}.bonitacloud.com/bonita
  baseurl_source: declared
  description: Use the page resource to access custom pages, UI Designer pages, layouts or forms and REST API extensions.
  name: Bonitasoft Page API
  phrasing_intents:
  - id: uploadPage
    intent: Upload a portal page ZIP
    question: How do I upload a custom page for my portal?
  - id: searchPages
    intent: Find portal pages
    question: Which custom pages exist in my portal?
  - id: createPage
    intent: Create a portal page from a ZIP
    question: How do I create a new custom page from a ZIP file?
  - id: getPageById
    intent: Get a portal page by ID
    question: How do I fetch one custom page by its ID?
  - id: updatePageById
    intent: Update a portal page by ID
    question: How do I replace an existing custom page's content?
  - id: deletePageById
    intent: Delete a portal page by ID
    question: How do I delete a custom page from my portal?
  phrasing_ops: 6
  slug: bonitasoft-page-api
- baseURL: https://{subscription}.bonitacloud.com/bonita
  baseurl_source: declared
  description: The Platform API resources require a platform session. In order to get one, log in as the platform administrator using the platform login service.
  name: Bonitasoft Platform API
  phrasing_intents:
  - id: platformLogin
    intent: Log in to the Bonita Platform
    question: How do I log in to the Bonita Platform with a username and password?
  - id: platformLogout
    intent: Log out of the Bonita Platform
    question: How do I log out of the Bonita Platform?
  - id: getPlatformById
    intent: Get the current platform node
    question: What state is the current platform node in?
  - id: updatePlatformById
    intent: Start or stop the current platform node
    question: How do I start or stop the current platform node?
  phrasing_ops: 4
  slug: bonitasoft-platform-api
- baseURL: https://{subscription}.bonitacloud.com/bonita
  baseurl_source: declared
  description: Platform Authentication
  name: Bonitasoft Platform Authentication API
  phrasing_intents:
  - id: platformLogin
    intent: Log in to the Bonita Platform
    question: How do I log in to the Bonita Platform with a username and password?
  - id: platformLogout
    intent: Log out of the Bonita Platform
    question: How do I log out of the Bonita Platform?
  phrasing_ops: 2
  slug: bonitasoft-platformauthentication-api
- baseURL: https://{subscription}.bonitacloud.com/bonita
  baseurl_source: declared
  description: Deploy and manage process definitions. In addition, you can instantiate a process, which will create a new process instance (case).
  name: Bonitasoft Process API
  phrasing_intents:
  - id: searchProcesses
    intent: List deployed process definitions
    question: Which process definitions are deployed in Bonita?
  - id: createProcess
    intent: Deploy a process from a .bar file
    question: How do I deploy a new process definition from a .bar file?
  - id: deleteProcessByIds
    intent: Delete several process definitions at once
    question: Can I delete multiple process definitions in one call?
  - id: getProcessById
    intent: Get a process definition
    question: What is the activation state of a specific process definition?
  - id: updateProcessById
    intent: Update a process definition
    question: Can I rename a process definition or change its activation state?
  - id: deleteProcessById
    intent: Delete one process definition
    question: Can I delete a single process definition by ID?
  - id: getProcessDesignById
    intent: Get a process definition's design
    question: Can I download the design of a process definition?
  - id: getProcessContractById
    intent: Get a process definition's contract
    question: What are the input parameters a process definition accepts?
  phrasing_ops: 12
  slug: bonitasoft-process-api
- baseURL: https://{subscription}.bonitacloud.com/bonita
  baseurl_source: declared
  description: ProcessConnectorDependency
  name: Bonitasoft Process Connector Dependency API
  phrasing_intents:
  - id: searchProcessConnectorDependencies
    intent: Find process connector dependencies
    question: Which process connectors depend on a particular connector?
  phrasing_ops: 1
  slug: bonitasoft-processconnectordependency-api
- baseURL: https://{subscription}.bonitacloud.com/bonita
  baseurl_source: declared
  description: ProcessInfo
  name: Bonitasoft Process Info API
  phrasing_intents:
  - id: getProcessInfoById
    intent: Get a process definition
    question: What is the definition of a process by its ID?
  phrasing_ops: 1
  slug: bonitasoft-processinfo-api
- baseURL: https://{subscription}.bonitacloud.com/bonita
  baseurl_source: declared
  description: ProcessInstance
  name: Bonitasoft Process Instance API
  phrasing_intents:
  - id: searchProcessInstances
    intent: List case process instances
    question: Which cases have I started?
  - id: createProcessInstance
    intent: Start a process instance
    question: How do I start a new process instance without a contract?
  - id: deleteProcessInstanceByIds
    intent: Delete process instances by ID
    question: Can I delete several process instances in one call?
  - id: getProcessInstanceById
    intent: Get a process instance
    question: What state is a particular process instance in?
  - id: updateProcessInstanceById
    intent: Cancel a process instance
    question: Can I cancel a running process instance?
  - id: deleteProcessInstanceById
    intent: Delete a process instance
    question: How do I delete a single process instance?
  - id: getContextByProcessInstanceId
    intent: Get a process instance's context
    question: Where can I read the context of a process instance?
  phrasing_ops: 7
  slug: bonitasoft-processinstance-api
- baseURL: https://{subscription}.bonitacloud.com/bonita
  baseurl_source: declared
  description: ProcessInstanceComment
  name: Bonitasoft Process Instance Comment API
  phrasing_intents:
  - id: searchProcessInstanceComments
    intent: List comments on process instances
    question: What comments have been posted on a process instance?
  - id: createProcessInstanceComment
    intent: Comment on a process instance
    question: How do I add a comment to a process instance?
  phrasing_ops: 2
  slug: bonitasoft-processinstancecomment-api
- baseURL: https://{subscription}.bonitacloud.com/bonita
  baseurl_source: declared
  description: ProcessInstanceDocument
  name: Bonitasoft Process Instance Document API
  phrasing_intents:
  - id: searchProcessInstanceDocuments
    intent: Search process instance documents
    question: Which documents were submitted by a particular user in a process instance?
  - id: createProcessInstanceDocument
    intent: Add a document to a process instance
    question: How do I upload a file to a process instance?
  - id: getProcessInstanceDocumentById
    intent: Get a process instance document
    question: How do I download a document attached to a process instance?
  - id: updateProcessInstanceDocumentById
    intent: Replace a process instance document
    question: How do I replace an existing document on a process instance?
  - id: deleteProcessInstanceDocumentById
    intent: Delete a process instance document
    question: How do I remove a document from a process instance?
  phrasing_ops: 5
  slug: bonitasoft-processinstancedocument-api
- baseURL: https://{subscription}.bonitacloud.com/bonita
  baseurl_source: declared
  description: ProcessInstanceInfo
  name: Bonitasoft Process Instance Info API
  phrasing_intents:
  - id: getProcessInstanceInfoById
    intent: Get a case's process instance info
    question: How do I look up the process instance info for a case?
  phrasing_ops: 1
  slug: bonitasoft-processinstanceinfo-api
- baseURL: https://{subscription}.bonitacloud.com/bonita
  baseurl_source: declared
  description: ProcessInstanceVariable
  name: Bonitasoft Process Instance Variable API
  phrasing_intents:
  - id: searchProcessInstanceVariables
    intent: List case variables across process instances
    question: Which variables are stored across all process instances?
  - id: getVariableByProcessInstanceId
    intent: Get a variable value from a process instance
    question: What is the value of a specific variable in a running process instance?
  - id: updateVariableByProcessInstanceId
    intent: Update a variable in a process instance
    question: How do I change a variable's value in a running process instance?
  phrasing_ops: 3
  slug: bonitasoft-processinstancevariable-api
- baseURL: https://{subscription}.bonitacloud.com/bonita
  baseurl_source: declared
  description: ProcessParameter
  name: Bonitasoft Process Parameter API
  phrasing_intents:
  - id: searchProcessParameters
    intent: Find process parameters
    question: Which process parameters are defined in my Bonita processes?
  - id: getProcessParameterById
    intent: Get a process parameter by name
    question: What is the value of a process parameter?
  - id: updateProcessParameterById
    intent: Update a process parameter
    question: How do I change the value of a process parameter?
  phrasing_ops: 3
  slug: bonitasoft-processparameter-api
- baseURL: https://{subscription}.bonitacloud.com/bonita
  baseurl_source: declared
  description: ProcessResolutionProblem
  name: Bonitasoft Process Resolution Problem API
  phrasing_intents:
  - id: searchProcessResolutionProblems
    intent: List process resolution problems
    question: Which process resolution problems must be solved before a process can be used?
  phrasing_ops: 1
  slug: bonitasoft-processresolutionproblem-api
- baseURL: https://{subscription}.bonitacloud.com/bonita
  baseurl_source: declared
  description: ProcessSupervisor
  name: Bonitasoft Process Supervisor API
  phrasing_intents:
  - id: searchProcessSupervisors
    intent: Find process supervisors
    question: Who supervises a particular process?
  - id: createProcessSupervisor
    intent: Add a supervisor to a process
    question: How do I make a user the supervisor of a process?
  - id: deleteProcessSupervisorById
    intent: Delete a process supervisor
    question: How do I delete an old process supervisor from the process user manager?
  phrasing_ops: 3
  slug: bonitasoft-processsupervisor-api
- baseURL: https://{subscription}.bonitacloud.com/bonita
  baseurl_source: declared
  description: ProfessionalContactData
  name: Bonitasoft Professional Contact Data API
  phrasing_intents:
  - id: searchProfessionalContactDatas
    intent: Search professional contact data
    question: How do I find a user's professional contact details by name?
  - id: createProfessionalContactData
    intent: Create a professional contact record
    question: How do I add a user's professional contact details like phone and fax?
  - id: getProfessionalContactDataById
    intent: Get a user's professional contact data
    question: What phone and email are on a user's professional contact record?
  - id: updateProfessionalContactDataById
    intent: Update a user's professional contact data
    question: How do I change a user's professional phone number or email?
  - id: getPersonalContactDataById
    intent: Get a user's personal contact data
    question: What personal phone and email are on a user's personal contact record?
  - id: updatePersonalContactDataById
    intent: Update a user's personal contact details
    question: How do I update a user's phone number, fax and address?
  phrasing_ops: 6
  slug: bonitasoft-professionalcontactdata-api
- baseURL: https://{subscription}.bonitacloud.com/bonita
  baseurl_source: declared
  description: Profile
  name: Bonitasoft Profile API
  phrasing_intents:
  - id: searchProfiles
    intent: Find portal profiles
    question: Which portal profiles exist?
  - id: createProfile
    intent: Create a portal profile (deprecated)
    question: Can I still create portal profiles through the API?
  - id: getProfileById
    intent: Get a portal profile
    question: What is the name of a portal profile?
  - id: updateProfileById
    intent: Update a portal profile (deprecated)
    question: Can I still update a portal profile through the API?
  - id: deleteProfileById
    intent: Delete a portal profile
    question: How do I delete a portal profile?
  - id: uploadprofiles
    intent: Upload portal profiles (deprecated)
    question: Can I still upload portal profiles through the portal?
  - id: importProfiles
    intent: Import portal profiles
    question: How do I import portal profiles from a file?
  phrasing_ops: 7
  slug: bonitasoft-profile-api
- baseURL: https://{subscription}.bonitacloud.com/bonita
  baseurl_source: declared
  description: ProfileEntry
  name: Bonitasoft Profile Entry API
  phrasing_intents:
  - id: searchProfileEntries
    intent: List portal profile entries
    question: How do I list the menu items and folders in a Bonita portal?
  - id: createProfileEntry
    intent: Create a portal profile entry
    question: How do I add a new menu item or folder to a Bonita portal?
  - id: getProfileEntryById
    intent: Get a portal profile entry
    question: How do I look up one portal menu item by its ID?
  - id: updateProfileEntryById
    intent: Update a portal profile entry
    question: How do I rename or move an existing portal menu item?
  - id: deleteProfileEntryById
    intent: Delete a portal profile entry
    question: How do I remove a menu item from a Bonita portal?
  phrasing_ops: 5
  slug: bonitasoft-profileentry-api
- baseURL: https://{subscription}.bonitacloud.com/bonita
  baseurl_source: declared
  description: ProfileMember
  name: Bonitasoft Profile Member API
  phrasing_intents:
  - id: searchProfileMembers
    intent: Find members of a profile
    question: Which users, roles or groups are members of a given profile?
  - id: createProfileMember
    intent: Add a user, role or group to a profile
    question: How do I give a user access to a profile by adding them as a member?
  - id: getProfileMemberById
    intent: Get a profile member
    question: How do I look up one member of a profile by its ID?
  - id: deleteProfileMemberById
    intent: Remove a profile member
    question: How do I remove a user, role or group from a profile?
  phrasing_ops: 4
  slug: bonitasoft-profilemember-api
- baseURL: https://{subscription}.bonitacloud.com/bonita
  baseurl_source: declared
  description: Role
  name: Bonitasoft Role API
  phrasing_intents:
  - id: searchRoles
    intent: Find roles by name or display name
    question: How do I find roles whose name matches a string?
  - id: createRole
    intent: Create a role
    question: How do I create a new role with a display name and description?
  - id: getRoleById
    intent: Get a role by ID
    question: How do I look up one role's details from its ID?
  - id: updateRoleById
    intent: Update a role's name or icon
    question: How do I rename an existing role?
  - id: deleteRoleById
    intent: Delete a role by ID
    question: How do I remove a role from the identity model?
  phrasing_ops: 5
  slug: bonitasoft-role-api
- baseURL: https://{subscription}.bonitacloud.com/bonita
  baseurl_source: declared
  description: Session
  name: Bonitasoft Session API
  phrasing_intents:
  - id: getSession
    intent: Get the current user session
    question: What session is the current user signed in with?
  phrasing_ops: 1
  slug: bonitasoft-session-api
- baseURL: https://{subscription}.bonitacloud.com/bonita
  baseurl_source: declared
  description: The Signal API from Bonitasoft — 1 operation(s) for signal.
  name: Bonitasoft Signal API
  phrasing_intents:
  - id: broadcastSignal
    intent: Broadcast a BPM signal event
    question: How do I broadcast a signal event to catchable processes?
  phrasing_ops: 1
  slug: bonitasoft-signal-api
- baseURL: https://{subscription}.bonitacloud.com/bonita
  baseurl_source: declared
  description: Task
  name: Bonitasoft Task API
  phrasing_intents:
  - id: searchTasks
    intent: Find tasks assigned to a user
    question: Which tasks are assigned to me right now?
  - id: getTaskById
    intent: Get a task by ID
    question: What is the state of a specific task?
  - id: updateTaskById
    intent: Update a task's state or name
    question: How do I complete a task by changing its state?
  phrasing_ops: 3
  slug: bonitasoft-task-api
- baseURL: https://{subscription}.bonitacloud.com/bonita
  baseurl_source: declared
  description: Theme
  name: Bonitasoft Theme API
  phrasing_intents:
  - id: createTheme
    intent: Create a portal theme from a ZIP
    question: How do I upload a custom theme for my Bonita portal?
  - id: restoreTheme
    intent: Restore the default portal theme
    question: How do I reset the portal theme to the default?
  phrasing_ops: 2
  slug: bonitasoft-theme-api
- baseURL: https://{subscription}.bonitacloud.com/bonita
  baseurl_source: declared
  description: TimerEventTrigger
  name: Bonitasoft Timer Event Trigger API
  phrasing_intents:
  - id: searchTimerEventTriggers
    intent: Find timer event triggers
    question: Which timer event triggers are scheduled in a process instance?
  - id: getTimerEventTriggerById
    intent: Get a timer event trigger
    question: What are the details of one timer event trigger?
  - id: updateTimerEventTriggerById
    intent: Reschedule a timer event trigger
    question: How do I change when a scheduled timer event runs?
  phrasing_ops: 3
  slug: bonitasoft-timereventtrigger-api
- baseURL: https://{subscription}.bonitacloud.com/bonita
  baseurl_source: declared
  description: The Upload API from Bonitasoft — 7 operation(s) for upload.
  name: Bonitasoft Upload API
  phrasing_intents:
  - id: uploadApplication
    intent: Upload a living application
    question: How do I upload a living application through the portal?
  - id: uploadBDMAccessControl
    intent: Upload a BDM access control file
    question: How do I upload a BDM access control file?
  - id: uploadProcess
    intent: Upload a BAR file
    question: How do I upload a BAR file of a process?
  - id: uploadPage
    intent: Upload a page
    question: How do I upload a page to the portal?
  - id: uploadFile
    intent: Upload a file
    question: How do I upload a file to the portal?
  - id: uploadOrganization
    intent: Import an organization
    question: How do I import an organization into the portal?
  - id: uploadprofiles
    intent: Upload profiles
    question: How do I upload profiles through the portal?
  phrasing_ops: 7
  slug: bonitasoft-upload-api
- baseURL: https://{subscription}.bonitacloud.com/bonita
  baseurl_source: declared
  description: User
  name: Bonitasoft User API
  phrasing_intents:
  - id: searchUsers
    intent: Find users with full details
    question: How do I find a user by name and page through the results?
  - id: createUser
    intent: Create a new user
    question: How do I add a new employee to the identity directory?
  - id: getUserById
    intent: Get a user by ID
    question: What are the details of a specific user?
  - id: updateUserById
    intent: Update a user's details
    question: How do I deactivate a user without deleting them?
  - id: deleteUserById
    intent: Delete a user
    question: How do I permanently remove a user from the directory?
  - id: searchUserSummaries
    intent: Find lightweight user summaries
    question: How do I get a quick list of users for a picker without full details?
  phrasing_ops: 6
  slug: bonitasoft-user-api
- baseURL: https://{subscription}.bonitacloud.com/bonita
  baseurl_source: declared
  description: UserTask
  name: Bonitasoft User Task API
  phrasing_intents:
  - id: searchUserTasks
    intent: Find user tasks
    question: Which user tasks are assigned to me?
  - id: getUserTaskById
    intent: Get a user task
    question: What state is a particular user task in?
  - id: updateUserTaskById
    intent: Assign or skip a user task
    question: How do I assign a user task to someone?
  - id: getContractByUserTaskId
    intent: Get a user task's contract
    question: What contract does a user task require?
  - id: executeUserTask
    intent: Complete a user task
    question: How do I complete a user task with its contract values?
  - id: getContextByUserTaskId
    intent: Get a user task's context
    question: What context is available for a user task?
  phrasing_ops: 6
  slug: bonitasoft-usertask-api
- baseURL: https://{subscription}.bonitacloud.com/bonita
  baseurl_source: declared
  description: Configure how Bonita automatically deletes obsolete business data. A retention rule applies to a specific business object type and defines when its instances become eligible for deletion based on a re
  name: Bonitasoft Data Retention API
  phrasing_intents:
  - id: findObjectsWithRetentionRules
    intent: List business object types with retention rules
    question: Which business object types have data retention rules set up?
  - id: getRetentionSchedule
    intent: Get the data retention job schedule
    question: When does the data retention job run?
  - id: createRetentionRule
    intent: Create a data retention rule for a business object type
    question: How do I automatically delete old instances of a business object type?
  - id: updateRetentionRuleById
    intent: Update a data retention rule
    question: Can I change the retention period of an existing rule?
  - id: deleteRetentionRuleById
    intent: Delete a data retention rule
    question: How do I stop data retention for a business object type?
  phrasing_ops: 5
  slug: bonitasoft-data-retention-api
artifact_total: 88
common:
- group: commercial
  title: GPL-2.0
  type: License
  url: https://github.com/bonitasoft/bonita-openapi/blob/master/LICENSE
- group: other
  href: https://artifacts.apis.io/bonitasoft/capabilities/bonitasoft-capability-edges.yml
  title: Bonitasoft Business Capability Map
  type: CapabilityMap
  url: capabilities/bonitasoft-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/bonitasoft/overlays/bonitasoft-bonita-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/bonitasoft-bonita-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.ofelia.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://documentation.ofelia.com/bonita/latest/
- group: docs
  title: ''
  type: Documentation
  url: https://documentation.ofelia.com/bonita/latest/api/api-index
- group: docs
  title: ''
  type: APIReference
  url: https://api-documentation.ofelia.com/latest/
- group: start
  title: ''
  type: GettingStarted
  url: https://documentation.ofelia.com/bonita/latest/getting-started/getting-started-index
- group: operate
  title: ''
  type: Support
  url: https://community.ofelia.com/
- group: company
  title: ''
  type: Blog
  url: https://www.ofelia.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/bonitasoft
- group: commercial
  title: ''
  type: Pricing
  url: https://www.ofelia.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.ofelia.com/downloads
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ofelia.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ofelia.com/personal-data-protection-policy
- group: build
  title: ''
  type: Postman
  url: https://api-documentation.ofelia.com/latest/postman.json
- group: operate
  title: ''
  type: ChangeLog
  url: https://documentation.ofelia.com/bonita/latest/release-notes
- group: build
  href: https://artifacts.apis.io/bonitasoft/packages/bonitasoft-packages.yml
  title: ''
  type: Packages
  url: packages/bonitasoft-packages.yml
- group: build
  href: https://artifacts.apis.io/bonitasoft/packages/bonitasoft-packages.yml
  title: ''
  type: SDKs
  url: packages/bonitasoft-packages.yml
- group: agent
  href: https://artifacts.apis.io/bonitasoft/mcp/bonitasoft-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/bonitasoft-mcp.yml
- group: agent
  href: https://artifacts.apis.io/bonitasoft/llms/bonitasoft-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bonitasoft-llms.txt
- group: design
  href: https://artifacts.apis.io/bonitasoft/conformance/bonitasoft-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bonitasoft-conformance.yml
- group: design
  href: https://artifacts.apis.io/bonitasoft/errors/bonitasoft-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/bonitasoft-problem-types.yml
- group: design
  href: https://artifacts.apis.io/bonitasoft/lifecycle/bonitasoft-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/bonitasoft-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/bonitasoft/authentication/bonitasoft-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bonitasoft-authentication.yml
- group: auth
  href: https://artifacts.apis.io/bonitasoft/security/bonitasoft-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bonitasoft-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/bonitasoft/security/bonitasoft-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/bonitasoft-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://documentation.ofelia.com/bonita/latest/contributing/vulnerability-reporting-policy
- group: auth
  title: ''
  type: Compliance
  url: https://www.ofelia.com/about
- group: build
  href: https://artifacts.apis.io/bonitasoft/cli/bonitasoft-cli.yml
  title: ''
  type: CLI
  url: cli/bonitasoft-cli.yml
- group: design
  href: https://artifacts.apis.io/bonitasoft/conventions/bonitasoft-conventions.yml
  title: ''
  type: Conventions
  url: conventions/bonitasoft-conventions.yml
- group: operate
  href: https://artifacts.apis.io/bonitasoft/changelog/bonitasoft-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/bonitasoft-changelog.yml
- group: design
  href: https://artifacts.apis.io/bonitasoft/components/bonitasoft-components.yml
  title: ''
  type: Components
  url: components/bonitasoft-components.yml
- group: design
  href: https://artifacts.apis.io/bonitasoft/data-model/bonitasoft-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bonitasoft-data-model.yml
- group: start
  href: https://artifacts.apis.io/bonitasoft/sandbox/bonitasoft-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/bonitasoft-sandbox.yml
- group: commercial
  href: https://artifacts.apis.io/bonitasoft/plans/bonitasoft-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bonitasoft-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/bonitasoft/rate-limits/bonitasoft-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bonitasoft-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/bonitasoft/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/bonitasoft/terms/bonitasoft-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bonitasoft-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bonitasoft/privacy/bonitasoft-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bonitasoft-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bonitasoft/compliance/bonitasoft-compliance.yml
  title: ''
  type: Attestations
  url: compliance/bonitasoft-compliance.yml
- group: other
  href: https://artifacts.apis.io/bonitasoft/eligibility/bonitasoft-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bonitasoft-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/bonitasoft/ai-preferences/bonitasoft-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bonitasoft-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/bonitasoft/data-license/bonitasoft-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bonitasoft-data-license.yml
created: '2026-08-17'
description: Bonitasoft is the French open-source company behind Bonita, a business process management and process automation platform used to model BPMN processes, build living applications, and orchestrate work across an organization. Bonita ships as Bonita Studio, Bonita Fabric (Process Designer, BPA Studio, UI Builder), Bonita Work Hub and the Bonita Runtime, in a free Community Edition and a commercial Enterprise Edition, plus a managed Bonita Cloud offering. Every Bonita feature reachable over HTTP is described by a single first-party OpenAPI 3.0.2 document — the Bonita Web REST API, 153 paths and 224 operations across BPM, identity, application, BDM and platform resources — published as an open-source repository, a versioned release asset and a live ReDoc reference. In June 2026 the company rebranded to Ofelia and moved its web, documentation and community properties from bonitasoft.com to ofelia.com, adding a governed agentic AI orchestration line (Ofelia Assistant, Ofelia Workflow,
  Ofelia Agentic) alongside the Bonita BPM platform.
finops:
- has_sources: true
  method: derived
  name: Bonitasoft Finops
  primary_unit: ''
  service_category: ''
  slug: bonitasoft-finops
  template: true
image: https://cdn.prod.website-files.com/69babab287a7d4136d9c544a/69babbfcdec6f9319562e4b1_Opengraph.png
layout: provider
modified: '2026-08-17'
name: Bonitasoft
nav: Providers
network: true
overview: 'Bonitasoft publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 76 APIs, including Activity API, Activity Variable API, Actor API, and 73 more. Tagged areas include Company, Software-as-a-Service, Business Process Management, Process Automation, and Workflows.


  The Bonitasoft catalog on APIs.io includes 1 Spectral governance ruleset.


  Bonitasoft''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 37 more developer resources.'
plans:
- name: Bonitasoft Plans Pricing
  plan_count: 2
  slug: bonitasoft-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 1
  name: Bonitasoft Rate Limits
  slug: bonitasoft-rate-limits
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Bonitasoft API Rules
  rule_count: 63
  severity_counts:
    error: 47
    hint: 0
    info: 2
    warn: 14
  slug: bonitasoft-rules
score:
  band: exemplar
  composite: 69.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.17
      facet: regulatory
      mean: 15.1
      score: 36.2
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 64.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 69.79
  coverage:
    artifact_dirs: 40
    catalog_earned: 57.5
    catalog_earned_first_party: 16.0
    catalog_gap: 57.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 31.8
    contract_quality: 58.2
    developer_ergonomics: 85.5
    discoverability: 66.1
    operational_transparency: 47.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 69.8
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 76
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
    score: 36.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/bonitasoft/bonitasoft-2026-09-02T144932.png
security:
- kind: authentication
  name: Bonitasoft Authentication
  slug: bonitasoft-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: Bonitasoft Domain Security
  slug: bonitasoft-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Bonitasoft Vulnerability Disclosure
  slug: bonitasoft-vulnerability-disclosure
  summary_line: Hackerone · contact published
skill_count: 5
skills:
- name: Authenticate against a Bonita runtime and make a first call
  slug: bonitasoft-authenticate-and-call
  url: https://artifacts.apis.io/bonitasoft/skills/bonitasoft-authenticate-and-call.md
- name: Diagnose and recover a failed Bonita process
  slug: bonitasoft-diagnose-and-recover-failures
  url: https://artifacts.apis.io/bonitasoft/skills/bonitasoft-diagnose-and-recover-failures.md
- name: Provision a Bonita organization member and grant them work
  slug: bonitasoft-provision-organization
  url: https://artifacts.apis.io/bonitasoft/skills/bonitasoft-provision-organization.md
- name: Read Bonita case history from the archive
  slug: bonitasoft-read-case-history
  url: https://artifacts.apis.io/bonitasoft/skills/bonitasoft-read-case-history.md
- name: Start a Bonita case and drive it to completion
  slug: bonitasoft-start-and-complete-a-case
  url: https://artifacts.apis.io/bonitasoft/skills/bonitasoft-start-and-complete-a-case.md
slug: bonitasoft
tags:
- Company
- Software-as-a-Service
- Business Process Management
- Process Automation
- Workflows
- BPMN
- Low-Code
- Open Source
- Orchestration
- AI Agents
- Case Management
- Java
- Artificial Intelligence
- Enterprise
- Automation
- Platform
website: https://www.ofelia.com/
---
