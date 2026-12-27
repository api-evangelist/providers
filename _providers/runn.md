---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 34.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 104
  human_in_the_loop: 0
  name: Runn Agentic Access
  operation_count: 196
  slug: runn-agentic-access
  summary_line: 196 operations · 104 acting
api_count: 1
apis:
- baseURL: https://api.runn.io
  baseurl_source: declared
  description: The Activity Log API from Runn — 1 operation(s) for activity log.
  name: Runn Activity Log API
  phrasing_intents:
  - id: listActivityLog
    intent: List events in the activity log
    question: What has happened in my Runn account recently?
  phrasing_ops: 1
  slug: runn-activity-log-api
- baseURL: https://api.runn.io
  baseurl_source: declared
  description: The Actuals API from Runn — 4 operation(s) for actuals.
  name: Runn Actuals API
  phrasing_intents:
  - id: listActuals
    intent: List time actuals
    question: How do I see the hours people logged on a project?
  - id: createActual
    intent: Record a full day's actuals
    question: How do I record a person's billable and non-billable hours for a day?
  - id: createActualTimeEntry
    intent: Add minutes to an existing actual
    question: How do I add a few hours to an actual that already exists?
  - id: deleteActual
    intent: Delete an actual
    question: How do I remove a recorded actual?
  - id: createActualsBulk
    intent: Record many actuals at once
    question: Can I upload hours for several people in one call?
  phrasing_ops: 5
  slug: runn-actuals-api
- baseURL: https://api.runn.io
  baseurl_source: declared
  description: The Assignments API from Runn — 2 operation(s) for assignments.
  name: Runn Assignments API
  phrasing_intents:
  - id: createAssignment
    intent: Assign a person to a role over a period
    question: How do I assign a person to a role for every working day between two dates?
  - id: listAssignments
    intent: List assignments
    question: Which assignments have been made to a person?
  - id: deleteAssignment
    intent: Delete an assignment
    question: How do I remove an assignment from a person?
  phrasing_ops: 3
  slug: runn-assignments-api
- baseURL: https://api.runn.io
  baseurl_source: declared
  description: The Budget Roles API from Runn — 1 operation(s) for budget roles.
  name: Runn Budget Roles API
  phrasing_intents:
  - id: listBudgetRoles
    intent: List budget roles across projects
    question: Which budget roles exist across all my projects?
  phrasing_ops: 1
  slug: runn-budget-roles-api
- baseURL: https://api.runn.io
  baseurl_source: declared
  description: The Clients API from Runn — 4 operation(s) for clients.
  name: Runn Clients API
  phrasing_intents:
  - id: listClients
    intent: List clients
    question: How do I find a client by name?
  - id: createClient
    intent: Create a client
    question: How do I add a new client to Runn?
  - id: getClient
    intent: Get a client
    question: How do I look up one client's details?
  - id: updateClient
    intent: Update a client
    question: How do I change a client's website or name?
  - id: listClientProjects
    intent: List a client's projects
    question: Which projects belong to a given client?
  - id: createClientsBulk
    intent: Create clients in bulk
    question: Can I create many clients in one request?
  phrasing_ops: 6
  slug: runn-clients-api
- baseURL: https://api.runn.io
  baseurl_source: declared
  description: The Contracts API from Runn — 2 operation(s) for contracts.
  name: Runn Contracts API
  phrasing_intents:
  - id: listContracts
    intent: List contracts
    question: Which contracts have been modified since a date?
  - id: updateContract
    intent: Update a contract
    question: How do I change the start date of a contract?
  phrasing_ops: 2
  slug: runn-contracts-api
- baseURL: https://api.runn.io
  baseurl_source: declared
  description: The Custom Fields API from Runn — 10 operation(s) for custom fields.
  name: Runn Custom Fields API
  phrasing_intents:
  - id: listCheckboxCustomFields
    intent: List checkbox custom fields
    question: Which checkbox custom fields exist in my Runn account?
  - id: createCheckboxCustomField
    intent: Create a checkbox custom field
    question: How do I add a checkbox field to a form?
  - id: updateCheckboxCustomField
    intent: Update a checkbox custom field
    question: Can I make an existing checkbox field optional?
  - id: deleteCheckboxCustomField
    intent: Delete a checkbox custom field
    question: Can I remove a checkbox field I no longer use?
  - id: createDateCustomField
    intent: Create a date custom field
    question: How do I add a date picker field to a form?
  - id: listDateCustomFields
    intent: List date custom fields
    question: Which date custom fields are set up in my account?
  - id: deleteDateCustomField
    intent: Delete a date custom field
    question: Can I delete a date custom field?
  - id: updateDateCustomField
    intent: Update a date custom field
    question: Can I change the name of an existing date field?
  phrasing_ops: 19
  slug: runn-custom-fields-api
- baseURL: https://api.runn.io
  baseurl_source: declared
  description: The Holiday Groups API from Runn — 3 operation(s) for holiday groups.
  name: Runn Holiday Groups API
  phrasing_intents:
  - id: listHolidayGroups
    intent: List holiday groups
    question: Which holiday groups exist in my account?
  - id: getHolidayGroup
    intent: Get a holiday group
    question: How do I look up one holiday group by ID?
  - id: listHolidayGroupHolidays
    intent: List holidays in a holiday group
    question: What holidays are in a given holiday group?
  phrasing_ops: 3
  slug: runn-holiday-groups-api
- baseURL: https://api.runn.io
  baseurl_source: declared
  description: The Invitations API from Runn — 2 operation(s) for invitations.
  name: Runn Invitations API
  phrasing_intents:
  - id: listInvitations
    intent: List team invitations
    question: Which team invitations have been sent out?
  - id: createInvitation
    intent: Invite a user to the team
    question: How do I invite a new teammate to Runn?
  - id: deleteInvitation
    intent: Cancel a pending invitation
    question: Can I withdraw an invitation that hasn't been accepted yet?
  phrasing_ops: 3
  slug: runn-invitations-api
- baseURL: https://api.runn.io
  baseurl_source: declared
  description: The Legacy Id API from Runn — 1 operation(s) for legacy id.
  name: Runn Legacy Id API
  phrasing_intents:
  - id: getLegacyId
    intent: Convert a legacy v0 ID to a new ID
    question: How do I turn an old API v0 ID into a current Runn ID?
  phrasing_ops: 1
  slug: runn-legacy-id-api
- baseURL: https://api.runn.io
  baseurl_source: declared
  description: The Me API from Runn — 1 operation(s) for me.
  name: Runn Me API
  phrasing_intents:
  - id: getMe
    intent: Get the currently authenticated Runn user
    question: Who am I signed in as in Runn?
  phrasing_ops: 1
  slug: runn-me-api
- baseURL: https://api.runn.io
  baseurl_source: declared
  description: The Milestones API from Runn — 1 operation(s) for milestones.
  name: Runn Milestones API
  phrasing_intents:
  - id: listMilestones
    intent: List project milestones
    question: What milestones exist across all my projects?
  phrasing_ops: 1
  slug: runn-milestones-api
- baseURL: https://api.runn.io
  baseurl_source: declared
  description: The Other Expenses API from Runn — 1 operation(s) for other expenses.
  name: Runn Other Expenses API
  phrasing_intents:
  - id: listOtherExpenses
    intent: List other expenses across projects
    question: Which other expenses have been added across all projects?
  phrasing_ops: 1
  slug: runn-other-expenses-api
- baseURL: https://api.runn.io
  baseurl_source: declared
  description: The People API from Runn — 24 operation(s) for people.
  name: Runn People API
  phrasing_intents:
  - id: getPerson
    intent: Get a person or placeholder
    question: How do I look up a person's profile by ID?
  - id: updatePerson
    intent: Update a person or placeholder
    question: How do I change a person's email or team?
  - id: deletePerson
    intent: Delete a person or placeholder
    question: How do I delete a person from Runn?
  - id: listPeople
    intent: List people
    question: Who are the people in my account?
  - id: createPerson
    intent: Create a person and contract
    question: How do I add a new person to Runn?
  - id: listPeopleSkills
    intent: List people skills
    question: What skills do my people have?
  - id: listPeopleNotes
    intent: List notes on all people
    question: Where are the notes on every person?
  - id: listPeopleCurrentContracts
    intent: List current contracts across people
    question: Which people have current contracts?
  phrasing_ops: 32
  slug: runn-people-api
- baseURL: https://api.runn.io
  baseurl_source: declared
  description: The People Tags API from Runn — 2 operation(s) for people tags.
  name: Runn People Tags API
  phrasing_intents:
  - id: listPeopleTags
    intent: List people tags
    question: What people tags have been created in Runn?
  - id: createPeopleTag
    intent: Create a people tag
    question: How do I create a new tag for people?
  - id: getPeopleTag
    intent: Show a people tag
    question: What is the name of a people tag?
  - id: updatePeopleTag
    intent: Archive or unarchive a people tag
    question: How do I archive a people tag?
  - id: deletePeopleTag
    intent: Delete a people tag
    question: How do I delete a people tag?
  phrasing_ops: 5
  slug: runn-people-tags-api
- baseURL: https://api.runn.io
  baseurl_source: declared
  description: The Person Requests API from Runn — 1 operation(s) for person requests.
  name: Runn Person Requests API
  phrasing_intents:
  - id: listPersonRequests
    intent: List person requests across projects
    question: Which person requests have been created across all my projects?
  phrasing_ops: 1
  slug: runn-person-requests-api
- baseURL: https://api.runn.io
  baseurl_source: declared
  description: The Phases API from Runn — 1 operation(s) for phases.
  name: Runn Phases API
  phrasing_intents:
  - id: listPhases
    intent: List all phases across projects
    question: What phases exist across all my projects?
  phrasing_ops: 1
  slug: runn-phases-api
- baseURL: https://api.runn.io
  baseurl_source: declared
  description: The Placeholders API from Runn — 5 operation(s) for placeholders.
  name: Runn Placeholders API
  phrasing_intents:
  - id: listPlaceholders
    intent: List placeholders
    question: Which placeholders have been added to my account?
  - id: createPlaceholder
    intent: Create a placeholder
    question: How do I add a placeholder for a new role?
  - id: createPlaceholderSkill
    intent: Add a skill to a placeholder
    question: How do I add a skill to an existing placeholder?
  - id: deletePlaceholderSkill
    intent: Remove a skill from a placeholder
    question: How do I remove a skill from a placeholder?
  - id: createPlaceholderTeam
    intent: Add a placeholder to a team
    question: How do I put a placeholder on a team?
  - id: deletePlaceholderTeam
    intent: Remove a placeholder from a team
    question: How do I take a placeholder off a team?
  phrasing_ops: 6
  slug: runn-placeholders-api
- baseURL: https://api.runn.io
  baseurl_source: declared
  description: The Project Members API from Runn — 1 operation(s) for project members.
  name: Runn Project Members API
  phrasing_intents:
  - id: listProjectMembers
    intent: List members of projects
    question: Who are the members of a project?
  phrasing_ops: 1
  slug: runn-project-members-api
- baseURL: https://api.runn.io
  baseurl_source: declared
  description: The Project Notes API from Runn — 1 operation(s) for project notes.
  name: Runn Project Notes API
  phrasing_intents:
  - id: listProjectNotes
    intent: List project notes across all projects
    question: How do I pull every project note from all my projects?
  phrasing_ops: 1
  slug: runn-project-notes-api
- baseURL: https://api.runn.io
  baseurl_source: declared
  description: The Project Rates API from Runn — 1 operation(s) for project rates.
  name: Runn Project Rates API
  phrasing_intents:
  - id: listProjectRates
    intent: List role rates across projects
    question: What hourly rates are set for roles across my projects?
  phrasing_ops: 1
  slug: runn-project-rates-api
- baseURL: https://api.runn.io
  baseurl_source: declared
  description: The Project Tags API from Runn — 3 operation(s) for project tags.
  name: Runn Project Tags API
  phrasing_intents:
  - id: getProjectTag
    intent: Get a project tag
    question: What does a particular project tag contain?
  - id: updateProjectTag
    intent: Archive or unarchive a project tag
    question: How do I archive a project tag?
  - id: listProjectTags
    intent: List project tags
    question: Which tags exist for my projects?
  - id: createProjectTag
    intent: Create a project tag
    question: How do I create a new tag for my projects?
  - id: createProjectTagProject
    intent: Add a tag to a project
    question: How do I tag a project with an existing tag?
  - id: deleteProjectTagProject
    intent: Remove a tag from a project
    question: How do I remove a tag from a project?
  phrasing_ops: 6
  slug: runn-project-tags-api
- baseURL: https://api.runn.io
  baseurl_source: declared
  description: The Project Workstreams API from Runn — 1 operation(s) for project workstreams.
  name: Runn Project Workstreams API
  phrasing_intents:
  - id: listProjectWorkstreams
    intent: List project workstreams
    question: Which workstreams exist across all my projects?
  phrasing_ops: 1
  slug: runn-project-workstreams-api
- baseURL: https://api.runn.io
  baseurl_source: declared
  description: The Projects API from Runn — 27 operation(s) for projects.
  name: Runn Projects API
  phrasing_intents:
  - id: getProject
    intent: Get a project
    question: How do I look up one project by its ID?
  - id: updateProject
    intent: Update a project
    question: How do I change a project's name or budget?
  - id: listProjects
    intent: List projects
    question: Which projects do I have in Runn?
  - id: createProject
    intent: Create a new project
    question: How do I set up a new project in Runn?
  - id: listProjectCustomFields
    intent: List project custom fields
    question: What custom fields are defined across all projects?
  - id: deleteProject
    intent: Delete a project
    question: How do I delete a project?
  - id: listProjectActuals
    intent: List actuals for a project
    question: How much time has been logged against a project?
  - id: listProjectAssignments
    intent: List assignments for a project
    question: Who is assigned to a project?
  phrasing_ops: 44
  slug: runn-projects-api
- baseURL: https://api.runn.io
  baseurl_source: declared
  description: The Rate Cards API from Runn — 2 operation(s) for rate cards.
  name: Runn Rate Cards API
  phrasing_intents:
  - id: listRateCards
    intent: List rate cards
    question: Which rate cards are available for my projects?
  - id: createRateCard
    intent: Create a rate card
    question: How do I create a blended rate card for a project?
  - id: getRateCard
    intent: Show a rate card
    question: What are the details of one rate card?
  - id: deleteRateCard
    intent: Delete a rate card
    question: Can I delete a rate card that is still in use by projects?
  - id: updateRateCard
    intent: Update a rate card
    question: How do I change the blended rate on an existing rate card?
  phrasing_ops: 5
  slug: runn-rate-cards-api
- baseURL: https://api.runn.io
  baseurl_source: declared
  description: The Reports API from Runn — 6 operation(s) for reports.
  name: Runn Reports API
  phrasing_intents:
  - id: getPersonHoursReport
    intent: Get a person's daily hours entries
    question: How do I see a person's daily hours entries with assignments and actuals?
  - id: getProjectHoursReport
    intent: List a project's daily hours with assignments and actuals
    question: How do I see who worked on a project each day?
  - id: getPersonReport
    intent: Get a person's overview metrics
    question: Can I get a person's overview metrics report?
  - id: getProjectReport
    intent: Get a project's metrics report
    question: Where can I get monthly or quarterly revenue metrics for a project?
  - id: listProjectTotalsReports
    intent: List project totals across projects
    question: How do I get totals for all projects in one list?
  - id: getProjectTotalsReport
    intent: Get totals for one project
    question: How do I get the totals for a single project?
  phrasing_ops: 6
  slug: runn-reports-api
- baseURL: https://api.runn.io
  baseurl_source: declared
  description: The Roles API from Runn — 2 operation(s) for roles.
  name: Runn Roles API
  phrasing_intents:
  - id: listRoles
    intent: List roles
    question: Which roles are defined in my Runn account?
  - id: createRole
    intent: Create a role
    question: How do I add a new role with a standard hourly rate?
  - id: getRole
    intent: Get a role
    question: What are the details of a specific role?
  - id: updateRole
    intent: Update a role
    question: How do I change the standard rate of an existing role?
  phrasing_ops: 4
  slug: runn-roles-api
- baseURL: https://api.runn.io
  baseurl_source: declared
  description: The Skills API from Runn — 3 operation(s) for skills.
  name: Runn Skills API
  phrasing_intents:
  - id: listSkills
    intent: List skills
    question: Which skills are tracked in Runn?
  - id: createSkill
    intent: Create a skill
    question: How do I add a new skill to Runn?
  - id: getSkill
    intent: Show a skill
    question: What is the name of a given skill?
  - id: updateSkill
    intent: Update a skill
    question: Can I rename an existing skill?
  - id: deleteSkill
    intent: Delete a skill
    question: How do I remove a skill I no longer track?
  - id: listSkillPeople
    intent: List people with a skill
    question: Who has a particular skill?
  - id: createSkillPerson
    intent: Add people to a skill
    question: How do I tag people as having a skill?
  phrasing_ops: 7
  slug: runn-skills-api
- baseURL: https://api.runn.io
  baseurl_source: declared
  description: The Teams API from Runn — 3 operation(s) for teams.
  name: Runn Teams API
  phrasing_intents:
  - id: listTeams
    intent: List teams
    question: Which teams exist in my account?
  - id: createTeam
    intent: Create a team
    question: How do I create a new team?
  - id: getTeam
    intent: Show a team
    question: What is the name of a specific team?
  - id: updateTeam
    intent: Rename a team
    question: Can I rename an existing team?
  - id: deleteTeam
    intent: Delete a team
    question: How do I delete a team?
  - id: listTeamPeople
    intent: List the people in a team
    question: Who are the members of a team?
  phrasing_ops: 6
  slug: runn-teams-api
- baseURL: https://api.runn.io
  baseurl_source: declared
  description: The Time Offs API from Runn — 6 operation(s) for time offs.
  name: Runn Time Offs API
  phrasing_intents:
  - id: listHolidays
    intent: List holidays
    question: Which holidays are on the company calendar?
  - id: listLeave
    intent: List leave time off
    question: What leave time off has a team member taken?
  - id: createLeave
    intent: Request leave time off
    question: How do I request a vacation day?
  - id: getLeave
    intent: Show a leave time off
    question: What are the details of a leave time off?
  - id: deleteLeave
    intent: Delete a leave time off
    question: Can I cancel a leave request?
  - id: createLeaveBulk
    intent: Request leave for many people
    question: Can I bulk request leave for a team?
  - id: deleteLeaveBulk
    intent: Delete leave time off records in bulk
    question: How do I clear several leave time off entries at once?
  - id: listRosteredOff
    intent: List rostered time off
    question: Who is rostered off on a given day?
  phrasing_ops: 9
  slug: runn-time-offs-api
- baseURL: https://api.runn.io
  baseurl_source: declared
  description: The Users API from Runn — 5 operation(s) for users.
  name: Runn Users API
  phrasing_intents:
  - id: listUsers
    intent: List users
    question: Who are the users in my Runn account?
  - id: getUser
    intent: Get a user
    question: What are the details of one user?
  - id: updateUser
    intent: Update a user's team access
    question: Can I grant a restricted people manager access to certain teams?
  - id: deleteUser
    intent: Delete a user
    question: How do I remove a user from my account?
  - id: listUserViews
    intent: List views allocated to a user
    question: Which views are assigned to a particular user?
  - id: createUserView
    intent: Allocate a view to a user
    question: How do I give a user access to a specific view?
  - id: deleteUserView
    intent: Remove a view from a user
    question: How do I take a view away from a user?
  phrasing_ops: 7
  slug: runn-users-api
- baseURL: https://api.runn.io
  baseurl_source: declared
  description: The Views API from Runn — 1 operation(s) for views.
  name: Runn Views API
  phrasing_intents:
  - id: listViews
    intent: List saved views
    question: Which saved views do I have in Runn?
  phrasing_ops: 1
  slug: runn-views-api
- baseURL: https://api.runn.io
  baseurl_source: declared
  description: The Workstreams API from Runn — 2 operation(s) for workstreams.
  name: Runn Workstreams API
  phrasing_intents:
  - id: listWorkstreams
    intent: List workstreams
    question: What workstreams exist in my Runn account?
  - id: createWorkstream
    intent: Create a workstream
    question: How do I create a new workstream?
  - id: getWorkstream
    intent: Show a workstream
    question: What are the details of one workstream?
  - id: updateWorkstream
    intent: Update a workstream
    question: Can I rename an existing workstream?
  - id: deleteWorkstream
    intent: Delete a workstream
    question: How do I delete a workstream?
  phrasing_ops: 5
  slug: runn-workstreams-api
artifact_total: 81
common:
- group: other
  href: https://artifacts.apis.io/runn/capabilities/runn-capability-edges.yml
  title: Runn Business Capability Map
  type: CapabilityMap
  url: capabilities/runn-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/runn/agentic-access/runn-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/runn-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/runn/rate-limits/runn-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/runn-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/runn/plans/runn-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/runn-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/runn/rules/runn-rules.yml
  title: ''
  type: Spectral
  url: rules/runn-rules.yml
- group: design
  href: https://artifacts.apis.io/runn/json-ld/runn-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/runn-context.jsonld
- group: design
  href: https://artifacts.apis.io/runn/vocabulary/runn-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/runn-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/runn/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/runn/data-model/runn-data-model.yml
  title: ''
  type: DataModel
  url: data-model/runn-data-model.yml
- group: design
  href: https://artifacts.apis.io/runn/conventions/runn-conventions.yml
  title: ''
  type: Conventions
  url: conventions/runn-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.runn.io/
- group: auth
  href: https://artifacts.apis.io/runn/security/runn-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/runn-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/runn/lifecycle/runn-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/runn-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/runn/errors/runn-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/runn-problem-types.yml
- group: design
  href: https://artifacts.apis.io/runn/conformance/runn-conformance.yml
  title: ''
  type: Conformance
  url: conformance/runn-conformance.yml
- group: agent
  href: https://artifacts.apis.io/runn/llms/runn-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/runn-llms.txt
- group: auth
  href: https://artifacts.apis.io/runn/well-known/runn-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/runn-help-security.txt
- group: agent
  href: https://artifacts.apis.io/runn/well-known/runn-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/runn-well-known.yml
- group: other
  href: https://artifacts.apis.io/runn/hosts/runn-hosts.yml
  title: ''
  type: Hosts
  url: hosts/runn-hosts.yml
- group: other
  href: https://artifacts.apis.io/runn/vendors/runn-vendors.yml
  title: ''
  type: Vendors
  url: vendors/runn-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.runn.io/
- group: other
  title: ''
  type: Leadership
  url: https://www.runn.io/team/iryna-viter
- group: auth
  href: https://artifacts.apis.io/runn/authentication/runn-authentication.yml
  title: ''
  type: Authentication
  url: authentication/runn-authentication.yml
- group: auth
  href: https://artifacts.apis.io/runn/security/runn-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/runn-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/runn/security/runn-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/runn-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/runn/security/runn-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/runn-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.runn.io
- group: docs
  title: ''
  type: Documentation
  url: https://www.runn.io/features/api-integrations
- group: docs
  title: ''
  type: APIReference
  url: https://www.runn.io/features/api-integrations
- group: start
  title: ''
  type: GettingStarted
  url: https://www.runn.io/what-is-runn
- group: operate
  title: ''
  type: Support
  url: https://www.runn.io/security
- group: company
  title: ''
  type: Blog
  url: https://www.runn.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.runn.io/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.runn.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.runn.io/privacy
- group: commercial
  href: https://artifacts.apis.io/runn/terms/runn-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/runn-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/runn/privacy/runn-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/runn-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/runn/compliance/runn-compliance.yml
  title: ''
  type: Attestations
  url: compliance/runn-compliance.yml
- group: other
  href: https://artifacts.apis.io/runn/eligibility/runn-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/runn-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/runn/data-license/runn-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/runn-data-license.yml
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://developer.runn.io/mcp
  - status: 200
    url: https://www.runn.io
  reason: partner-login
  state: gated
created: '2026-10-14'
description: Runn provides resource management and capacity planning software for teams handling technical projects. It helps organizations forecast staffing needs, schedule resources, track project progress, and analyze financials. Runn integrates with various tools and offers APIs for automating workflows, making it suitable for engineering, consulting, and agency environments. The platform emphasizes capacity planning, resource allocation, and data-driven decision making to improve efficiency and avoid burnout.
finops:
- has_sources: true
  method: derived
  name: Runn Finops
  primary_unit: seat
  service_category: ''
  slug: runn-finops
  template: false
json_schemas:
- name: ActualTimeEntry
  property_count: 10
  slug: runn-actual-time-entry
- name: Assignment
  property_count: 17
  slug: runn-assignment
- name: CollectionPerson
  property_count: 12
  slug: runn-collection-person
- name: Competency
  property_count: 4
  slug: runn-competency
- name: Contract
  property_count: 12
  slug: runn-contract
- name: CustomFieldCheckbox
  property_count: 8
  slug: runn-custom-field-checkbox
- name: CustomFieldDate
  property_count: 8
  slug: runn-custom-field-date
- name: CustomFieldSelect
  property_count: 10
  slug: runn-custom-field-select
- name: CustomFieldText
  property_count: 8
  slug: runn-custom-field-text
- name: Event
  property_count: 0
  slug: runn-event
- name: HolidayGroup
  property_count: 6
  slug: runn-holiday-group
- name: Holiday
  property_count: 5
  slug: runn-holiday
- name: Invitation
  property_count: 15
  slug: runn-invitation
- name: Milestone
  property_count: 8
  slug: runn-milestone
- name: PersonRequest
  property_count: 8
  slug: runn-person-request
- name: Person
  property_count: 15
  slug: runn-person
- name: PlaceholderInput
  property_count: 7
  slug: runn-placeholder-input
- name: Placeholder
  property_count: 8
  slug: runn-placeholder
- name: ProjectBudgetRole
  property_count: 6
  slug: runn-project-budget-role
- name: ProjectNote
  property_count: 7
  slug: runn-project-note
- name: Project Other Expense
  property_count: 8
  slug: runn-project-other-expense
- name: Project Phase
  property_count: 9
  slug: runn-project-phase
- name: ProjectRate
  property_count: 6
  slug: runn-project-rate
- name: Project
  property_count: 19
  slug: runn-project
- name: ProjectTag
  property_count: 6
  slug: runn-project-tag
- name: RateCard
  property_count: 12
  slug: runn-rate-card
- name: Reference
  property_count: 2
  slug: runn-reference
- name: ReportsHoursPeople
  property_count: 11
  slug: runn-reports-hours-people
- name: ReportsHoursProjects
  property_count: 11
  slug: runn-reports-hours-projects
- name: Role
  property_count: 9
  slug: runn-role
- name: Skill
  property_count: 4
  slug: runn-skill
- name: Team
  property_count: 4
  slug: runn-team
- name: TimeOffLeaveInput
  property_count: 5
  slug: runn-time-off-leave-input
- name: TimeOff
  property_count: 8
  slug: runn-time-off
- name: User
  property_count: 9
  slug: runn-user
- name: View
  property_count: 5
  slug: runn-view
- name: Workstream
  property_count: 5
  slug: runn-workstream
jsonld:
- class_count: 75
  name: Runn Context
  property_count: 133
  slug: runn-context
layout: provider
modified: '2026-10-14'
name: Runn
nav: Providers
network: true
overview: 'Runn publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 33 APIs, including Activity Log API, Actuals API, Assignments API, and 30 more. Tagged areas include Company, Resource Management, Capacity-Planning, and Project Management.


  The Runn catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Runn''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 33 more developer resources.'
plans:
- name: Runn Plans Pricing
  plan_count: 3
  slug: runn-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 1
  name: Runn Rate Limits
  slug: runn-rate-limits
rules:
- authorship: generated
  effective_rule_count: 55
  extends:
  - spectral:oas
  name: Runn API Rules
  rule_count: 14
  severity_counts:
    error: 12
    hint: 0
    info: 1
    warn: 1
  slug: runn-rules
score:
  band: strong
  composite: 63.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 60.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.05
  coverage:
    artifact_dirs: 39
    catalog_earned: 78.8
    catalog_earned_first_party: 20.0
    catalog_gap: 36.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 22.0
    contract_quality: 72.5
    developer_ergonomics: 48.3
    discoverability: 73.2
    operational_transparency: 47.6
  previous_composite: 63.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 33
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/runn/runn-2026-11-03T142541.png
security:
- kind: authentication
  name: Runn Authentication
  slug: runn-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Runn Domain Security
  slug: runn-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Runn Vulnerability Disclosure
  slug: runn-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Runn Trust Center
  slug: runn-trust-center
  summary_line: SOC 2
skill_count: 1
skills:
- name: runn-create-client
  slug: runn-create-client
  url: https://artifacts.apis.io/runn/skills/runn-create-client.md
slug: runn
tags:
- Company
- Resource Management
- Capacity-Planning
- Project Management
website: https://www.runn.io
---
