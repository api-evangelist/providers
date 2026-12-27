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
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 33.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 87
  human_in_the_loop: 2
  name: SonarSource Agentic Access
  operation_count: 156
  slug: sonarsource-agentic-access
  summary_line: 156 operations · 87 acting · 2 human-in-the-loop
api_count: 33
apis:
- baseURL: https://sonarcloud.io/api
  baseurl_source: declared
  conformant_ops: 0
  description: Handle authentication.
  name: SonarSource Authentication API
  phrasing_intents:
  - id: authenticationLogout
    intent: Log out the current user
    question: How do I log out of the web UI?
  - id: authenticationValidate
    intent: Check whether I'm logged in
    question: Am I still logged in to the web app?
  phrasing_ops: 2
  slug: sonarsource-authentication-api
- baseURL: https://sonarcloud.io/api
  baseurl_source: declared
  description: Get information on Compute Engine tasks.
  name: SonarSource Ce API
  phrasing_intents:
  - id: ceActivity
    intent: Search Compute Engine analysis tasks
    question: Which analysis tasks are still running on my project?
  - id: ceActivityStatus
    intent: Get Compute Engine task activity metrics
    question: How many analysis tasks are currently running across my projects?
  - id: ceComponent
    intent: Get pending, in-progress and last task for a project
    question: What analysis tasks are still pending or in progress for a project?
  - id: ceTask
    intent: Get Compute Engine task details
    question: What type, status and duration did a specific analysis task have?
  phrasing_ops: 4
  slug: sonarsource-ce-api
- baseURL: https://sonarcloud.io/api
  baseurl_source: declared
  conformant_ops: 0
  description: Get information about a component (file, directory, project, ...) and its ancestors or descendants. Update a project or module key.
  name: SonarSource Components API
  phrasing_intents:
  - id: componentsSearch
    intent: Search projects by name or key
    question: How do I find a project by its name in SonarQube Cloud?
  - id: componentsShow
    intent: Get a component and its ancestors
    question: How do I see which files belong to a given component?
  - id: componentsTree
    intent: Browse a component's children
    question: Can I browse the children of a component?
  phrasing_ops: 3
  slug: sonarsource-components-api
- baseURL: https://sonarcloud.io/api
  baseurl_source: declared
  description: Get duplication information for a project.
  name: SonarSource Duplications API
  phrasing_intents:
  - id: duplicationsShow
    intent: Get duplicate code blocks in a file
    question: Which code blocks are duplicated in a file on a branch?
  phrasing_ops: 1
  slug: sonarsource-duplications-api
- baseURL: https://sonarcloud.io/api
  baseurl_source: declared
  description: Manage user favorites
  name: SonarSource Favorites API
  phrasing_intents:
  - id: favoritesAdd
    intent: Add a project to my favorites
    question: How do I mark a project as a favorite so it shows up first in my dashboard?
  - id: favoritesRemove
    intent: Remove a favorite
    question: How do I remove a project from my favorites?
  - id: favoritesSearch
    intent: List my favorites
    question: Which projects do I have favorited?
  phrasing_ops: 3
  slug: sonarsource-favorites-api
- baseURL: https://sonarcloud.io/api
  baseurl_source: declared
  description: Removed since 6.3, please use api/favorites instead
  name: SonarSource Favourites API
  phrasing_intents:
  - id: favouritesIndex
    intent: Get the web favourites endpoint
    question: Is the old favourites web service still available?
  phrasing_ops: 1
  slug: sonarsource-favourites-api
- baseURL: https://sonarcloud.io/api
  baseurl_source: declared
  description: Read and update Security Hotspots. Hotspots are deprecated and replaced by security issues (software quality) and vulnerabilities (type). Please use the API of security issues / vulnerabilities instea
  name: SonarSource Hotspots API
  phrasing_intents:
  - id: hotspotsChangeStatus
    intent: Change a security hotspot's status
    question: How do I mark a security hotspot as reviewed or closed?
  - id: hotspotsSearch
    intent: Search security hotspots
    question: Which security hotspots are open in my project?
  - id: hotspotsShow
    intent: Get a security hotspot's details
    question: What are the details of one security hotspot?
  phrasing_ops: 3
  slug: sonarsource-hotspots-api
- baseURL: https://sonarcloud.io/api
  baseurl_source: declared
  conformant_ops: 0
  description: Read and update issues.
  name: SonarSource Issues API
  phrasing_intents:
  - id: issuesAddComment
    intent: Comment on an issue
    question: How do I leave a comment on a SonarQube issue?
  - id: issuesAssign
    intent: Assign or unassign an issue
    question: How do I assign an issue to a teammate?
  - id: issuesAuthors
    intent: Find SCM authors matching a query
    question: Which developers match a name when searching issue authors?
  - id: issuesBulkChange
    intent: Bulk change issues
    question: How do I change the severity of many issues at once?
  - id: issuesChangelog
    intent: View an issue's changelog
    question: What has changed on an issue over time?
  - id: issuesDeleteComment
    intent: Delete an issue comment
    question: How do I remove a comment I posted on an issue?
  - id: issuesDoTransition
    intent: Move an issue through its workflow
    question: How do I accept or close an issue with a workflow transition?
  - id: issuesEditComment
    intent: Edit a comment
    question: How do I correct a typo in a comment I already posted?
  phrasing_ops: 13
  slug: sonarsource-issues-api
- baseURL: https://sonarcloud.io/api
  baseurl_source: declared
  conformant_ops: 0
  description: Get the list of programming languages supported in this instance.
  name: SonarSource Languages API
  phrasing_intents:
  - id: languagesList
    intent: List supported programming languages
    question: Which programming languages does SonarQube support?
  phrasing_ops: 1
  slug: sonarsource-languages-api
- baseURL: https://sonarcloud.io/api
  baseurl_source: declared
  conformant_ops: 0
  description: Get components or children with specified measures.
  name: SonarSource Measures API
  phrasing_intents:
  - id: measuresComponent
    intent: Get measures for a component
    question: How do I get a component's coverage, bugs and code smells in one call?
  - id: measuresComponentTree
    intent: Get measures for a component tree
    question: Can I get the code coverage of every file in a directory?
  - id: measuresSearchHistory
    intent: Get a component's measure history
    question: How has a component's coverage changed over time?
  phrasing_ops: 3
  slug: sonarsource-measures-api
- baseURL: https://sonarcloud.io/api
  baseurl_source: declared
  conformant_ops: 0
  description: Get information on automatic metrics, and manage custom metrics. See also api/custom_measures.
  name: SonarSource Metrics API
  phrasing_intents:
  - id: metricsDomains
    intent: List custom metric domains
    question: What custom metric domains are defined in my SonarQube Cloud instance?
  - id: metricsSearch
    intent: Search metrics
    question: How do I find a custom metric by name?
  - id: metricsTypes
    intent: List metric types
    question: What metric types are available for custom metrics?
  phrasing_ops: 3
  slug: sonarsource-metrics-api
- baseURL: https://sonarcloud.io/api
  baseurl_source: declared
  description: Manage notifications of the authenticated user
  name: SonarSource Notifications API
  phrasing_intents:
  - id: notificationsAdd
    intent: Subscribe a user to a notification
    question: How do I get a user's SonarQube notifications sent to a channel?
  - id: notificationsList
    intent: List a user's notifications
    question: Which notifications has the current user subscribed to?
  - id: notificationsRemove
    intent: Unsubscribe a user from a notification
    question: How do I stop a user from receiving a notification?
  phrasing_ops: 3
  slug: sonarsource-notifications-api
- baseURL: https://sonarcloud.io/api
  baseurl_source: declared
  description: Manage permission templates, and the granting and revoking of permissions at the global and project levels.
  name: SonarSource Permissions API
  phrasing_intents:
  - id: permissionsAddGroup
    intent: Add a permission to a group
    question: How do I give a group a permission on a project?
  - id: permissionsAddGroupToTemplate
    intent: Add a group to a permission template
    question: How do I add a group to a permission template?
  - id: permissionsAddProjectCreatorToTemplate
    intent: Add a project creator to a permission template
    question: How do I make a user a project creator in a permission template?
  - id: permissionsAddUser
    intent: Add a permission to a user
    question: How do I give a user a permission on a project?
  - id: permissionsAddUserToTemplate
    intent: Add a user to a permission template
    question: How do I add a user to a permission template?
  - id: permissionsApplyTemplate
    intent: Apply a permission template to one project
    question: How do I apply a permission template to a single project?
  - id: permissionsBulkApplyTemplate
    intent: Apply a permission template to several projects
    question: How do I apply a permission template to all projects matching a pattern?
  - id: permissionsCreateTemplate
    intent: Create a permission template
    question: How do I create a permission template for a project key pattern?
  phrasing_ops: 17
  slug: sonarsource-permissions-api
- baseURL: https://sonarcloud.io/api
  baseurl_source: declared
  conformant_ops: 0
  description: Manage project analyses.
  name: SonarSource Project Analyses API
  phrasing_intents:
  - id: projectAnalysesCreateEvent
    intent: Create a project analysis event
    question: How do I add a version or other event to a project analysis?
  - id: projectAnalysesDelete
    intent: Delete a project analysis
    question: How do I remove an old project analysis?
  - id: projectAnalysesDeleteEvent
    intent: Delete a project analysis event
    question: How do I remove an old project analysis event?
  - id: projectAnalysesSearch
    intent: Search project analyses and events
    question: Which analyses exist for a project?
  - id: projectAnalysesSetBaseline
    intent: Set an analysis as the New Code Period baseline
    question: How do I set an analysis as the New Code Period baseline?
  - id: projectAnalysesUnsetBaseline
    intent: Unset the New Code Period baseline
    question: How do I restore the leak period setting by removing the manual baseline?
  - id: projectAnalysesUpdateEvent
    intent: Update a project analysis event
    question: How do I rename an existing analysis event?
  phrasing_ops: 7
  slug: sonarsource-project-analyses-api
- baseURL: https://sonarcloud.io/api
  baseurl_source: declared
  description: Generate badges based on quality gates or measures
  name: SonarSource Project Badges API
  phrasing_intents:
  - id: projectBadgesAiCodeAssurance
    intent: Get an AI code assurance badge for a project
    question: Can I get an AI code assurance badge for my project?
  - id: projectBadgesMeasure
    intent: Get a project measure badge as an SVG
    question: How do I get a badge showing a project's metric value?
  - id: projectBadgesQualityGate
    intent: Get a quality gate badge as an SVG
    question: Can I get a quality gate badge for a project?
  phrasing_ops: 3
  slug: sonarsource-project-badges-api
- baseURL: https://sonarcloud.io/api
  baseurl_source: declared
  description: Manage branch (only available when the Branch plugin is installed)
  name: SonarSource Project Branches API
  phrasing_intents:
  - id: projectBranchesDelete
    intent: Delete a non-main branch
    question: How do I delete a branch that is not the main branch?
  - id: projectBranchesList
    intent: List a project's branches
    question: What branches exist in my project?
  - id: projectBranchesRename
    intent: Rename a project's main branch
    question: How do I rename the main branch of a project?
  phrasing_ops: 3
  slug: sonarsource-project-branches-api
- baseURL: https://sonarcloud.io/api
  baseurl_source: declared
  description: Manage projects links.
  name: SonarSource Project Links API
  phrasing_intents:
  - id: projectLinksCreate
    intent: Add a link to a project
    question: How do I add a link to a project's sidebar?
  - id: projectLinksDelete
    intent: Remove a project link
    question: How do I remove a link from a project?
  - id: projectLinksSearch
    intent: List a project's links
    question: What links are configured on a project?
  phrasing_ops: 3
  slug: sonarsource-project-links-api
- baseURL: https://sonarcloud.io/api
  baseurl_source: declared
  conformant_ops: 0
  description: Manage pull request (only available when the Branch plugin is installed)
  name: SonarSource Project Pull Requests API
  phrasing_intents:
  - id: projectPullRequestsDelete
    intent: Delete a pull request
    question: How do I delete a pull request from a project?
  - id: projectPullRequestsList
    intent: List a project's pull requests
    question: Which pull requests exist on a project?
  phrasing_ops: 2
  slug: sonarsource-project-pull-requests-api
- baseURL: https://sonarcloud.io/api
  baseurl_source: declared
  conformant_ops: 0
  description: Manage project tags
  name: SonarSource Project Tags API
  phrasing_intents:
  - id: projectTagsSearch
    intent: Search project tags
    question: How do I find tags used across my SonarQube Cloud projects?
  - id: projectTagsSet
    intent: Set tags on a project
    question: How do I add tags to a project?
  phrasing_ops: 2
  slug: sonarsource-project-tags-api
- baseURL: https://sonarcloud.io/api
  baseurl_source: declared
  description: Manage project existence.
  name: SonarSource Projects API
  phrasing_intents:
  - id: projectsBulkDelete
    intent: Delete several projects at once
    question: How do I delete a batch of old projects in one call?
  - id: projectsBulkUpdateKey
    intent: Bulk rename project keys
    question: How do I rename a project and all its sub-modules in one go?
  - id: projectsCreate
    intent: Create a project
    question: How do I create a new project in an organization?
  - id: projectsDelete
    intent: Delete a project
    question: How do I delete one project?
  - id: projectsSearch
    intent: Search projects
    question: Which projects exist in an organization?
  - id: projectsUpdateKey
    intent: Rename a project and its sub-components
    question: How do I rename a project and keep its sub-modules' keys consistent?
  - id: projectsUpdateVisibility
    intent: Change a project's visibility
    question: How do I make a project private instead of public?
  phrasing_ops: 7
  slug: sonarsource-projects-api
- baseURL: https://sonarcloud.io/api
  baseurl_source: declared
  conformant_ops: 0
  description: This web service is deprecated, please use api/settings instead.
  name: SonarSource Properties API
  phrasing_intents:
  - id: propertiesIndex
    intent: Get a setting value (deprecated)
    question: How do I read a single setting value with the deprecated properties index?
  phrasing_ops: 1
  slug: sonarsource-properties-api
- baseURL: https://sonarcloud.io/api
  baseurl_source: declared
  description: Manage quality profiles.
  name: SonarSource Qualityprofiles API
  phrasing_intents:
  - id: qualityprofilesActivateRule
    intent: Activate one rule on a quality profile
    question: How do I turn on a single rule in a quality profile?
  - id: qualityprofilesActivateRules
    intent: Activate security rules on a quality profile
    question: How do I turn on security rules for a quality profile in one go?
  - id: qualityprofilesAddProject
    intent: Associate a project with a quality profile
    question: How do I attach a project to a quality profile?
  - id: qualityprofilesBackup
    intent: Backup a quality profile as XML
    question: How do I export a quality profile to XML?
  - id: qualityprofilesChangeParent
    intent: Change a quality profile's parent
    question: How do I make a quality profile inherit from another profile?
  - id: qualityprofilesChangelog
    intent: Get a quality profile's change history
    question: Who changed rules on a quality profile and when?
  - id: qualityprofilesCopy
    intent: Copy a quality profile
    question: How do I duplicate a quality profile?
  - id: qualityprofilesCreate
    intent: Create a quality profile
    question: How do I create a new quality profile for a language?
  phrasing_ops: 22
  slug: sonarsource-qualityprofiles-api
- baseURL: https://sonarcloud.io/api
  baseurl_source: declared
  description: Get and update some details of automatic rules, and manage custom rules.
  name: SonarSource Rules API
  phrasing_intents:
  - id: rulesRepositories
    intent: List rule repositories
    question: Which rule repositories are available for a given language?
  - id: rulesSearch
    intent: Search rules
    question: How do I find rules that check for a specific CWE?
  - id: rulesShow
    intent: Get a rule's details
    question: What are the details of a specific rule?
  - id: rulesTags
    intent: List rule tags
    question: What tags are used on rules?
  - id: rulesUpdate
    intent: Update a rule
    question: How do I change the description of a custom rule?
  phrasing_ops: 5
  slug: sonarsource-rules-api
- baseURL: https://sonarcloud.io/api
  baseurl_source: declared
  description: Manage settings.
  name: SonarSource Settings API
  phrasing_intents:
  - id: settingsListDefinitions
    intent: List the settings definitions
    question: Which settings can be configured on a project?
  - id: settingsReset
    intent: Reset a setting value
    question: How do I clear a custom setting value back to its default?
  - id: settingsSet
    intent: Update a setting value
    question: How do I change a project's setting value?
  - id: settingsValues
    intent: List settings values
    question: What values are currently set for a project's settings?
  phrasing_ops: 4
  slug: sonarsource-settings-api
- baseURL: https://sonarcloud.io/api
  baseurl_source: declared
  description: Get details on source files. See also api/tests.
  name: SonarSource Sources API
  phrasing_intents:
  - id: sourcesRaw
    intent: Get a file's raw source text
    question: How do I fetch the raw source code of a file?
  - id: sourcesScm
    intent: Get SCM blame information for a file
    question: Who committed each line of a file and when?
  - id: sourcesShow
    intent: Get formatted source lines of a file
    question: How do I read the formatted source lines of a file?
  phrasing_ops: 3
  slug: sonarsource-sources-api
- baseURL: https://sonarcloud.io/api
  baseurl_source: declared
  description: Manage user groups.
  name: SonarSource User Groups API
  phrasing_intents:
  - id: userGroupsAddUser
    intent: Add a user to a user group
    question: How do I add a user to a group in SonarQube Cloud?
  - id: userGroupsCreate
    intent: Create a user group
    question: How do I create a new group of users in an organization?
  - id: userGroupsDelete
    intent: Delete a user group
    question: How do I delete a user group?
  - id: userGroupsRemoveUser
    intent: Remove a user from a user group
    question: How do I take a user out of a group?
  - id: userGroupsSearch
    intent: Search user groups in an organization
    question: Which user groups exist in my organization?
  - id: userGroupsUpdate
    intent: Update a user group
    question: How do I rename a user group?
  - id: userGroupsUsers
    intent: List users in a group
    question: Who are the members of a particular user group?
  phrasing_ops: 7
  slug: sonarsource-user-groups-api
- baseURL: https://sonarcloud.io/api
  baseurl_source: declared
  description: Removed since 6.3, please use api/favorites and api/notifications instead
  name: SonarSource User Properties API
  phrasing_intents:
  - id: userPropertiesIndex
    intent: List user properties (removed)
    question: Is the user properties web service still available?
  phrasing_ops: 1
  slug: sonarsource-user-properties-api
- baseURL: https://sonarcloud.io/api
  baseurl_source: declared
  description: List, create, and delete a user's access tokens.
  name: SonarSource User Tokens API
  phrasing_intents:
  - id: userTokensGenerate
    intent: Generate a user access token
    question: How do I generate a personal access token for SonarQube Cloud?
  - id: userTokensRevoke
    intent: Revoke a user access token
    question: How do I revoke a personal access token I no longer use?
  - id: userTokensSearch
    intent: List a user's access tokens
    question: Which personal access tokens does my user account hold?
  phrasing_ops: 3
  slug: sonarsource-user-tokens-api
- baseURL: https://sonarcloud.io/api
  baseurl_source: declared
  description: Manage users.
  name: SonarSource Users API
  phrasing_intents:
  - id: usersGroups
    intent: List the groups a user belongs to
    question: Which groups does a particular user belong to in an organization?
  phrasing_ops: 1
  slug: sonarsource-users-api
- baseURL: https://sonarcloud.io/api
  baseurl_source: declared
  description: Webhooks allow to notify external services when a project analysis is done
  name: SonarSource Webhooks API
  phrasing_intents:
  - id: webhooksCreate
    intent: Create a webhook
    question: How do I send a webhook to my own server when a project changes?
  - id: webhooksDelete
    intent: Delete a webhook
    question: How do I stop a webhook from firing?
  - id: webhooksDeliveries
    intent: List recent webhook deliveries
    question: Did my webhooks successfully deliver to my server?
  - id: webhooksDelivery
    intent: Get one webhook delivery
    question: What happened when a particular webhook delivery failed?
  - id: webhooksList
    intent: List webhooks
    question: Which webhooks are configured in my organization?
  - id: webhooksUpdate
    intent: Update a webhook
    question: How do I point an existing webhook at a new URL?
  phrasing_ops: 6
  slug: sonarsource-webhooks-api
- baseURL: https://sonarcloud.io/api
  baseurl_source: declared
  conformant_ops: 0
  description: Manage quality gates, including conditions and project association.
  name: SonarSource Quality Gates API
  phrasing_intents:
  - id: qualitygatesCopy
    intent: Copy a quality gate
    question: How do I duplicate a quality gate with a new name?
  - id: qualitygatesCreate
    intent: Create a quality gate
    question: How do I create a new quality gate?
  - id: qualitygatesCreateCondition
    intent: Add a condition to a quality gate
    question: How do I add a condition to a quality gate?
  - id: qualitygatesDeleteCondition
    intent: Delete a condition from a quality gate
    question: How do I remove a condition from a quality gate?
  - id: qualitygatesDeselect
    intent: Remove a project from a quality gate
    question: How do I detach a project from a quality gate?
  - id: qualitygatesDestroy
    intent: Delete a quality gate
    question: How do I delete a quality gate?
  - id: qualitygatesGetByProject
    intent: Get a project's quality gate
    question: Which quality gate is a project currently using?
  - id: qualitygatesList
    intent: List quality gates
    question: What quality gates exist in my organization?
  phrasing_ops: 16
  slug: sonarsource-quality-gates-api
- baseURL: https://sonarcloud.io/api
  baseurl_source: declared
  description: Removed since 6.3, please use api/measures/search_history instead
  name: SonarSource Time Machine API
  phrasing_intents:
  - id: timemachineIndex
    intent: Get the time machine index (deprecated)
    question: Is the old time machine web service still available?
  phrasing_ops: 1
  slug: sonarsource-time-machine-api
- baseURL: https://sonarcloud.io/api
  baseurl_source: declared
  description: Get information on the web api supported on this instance.
  name: SonarSource Web Services API
  phrasing_intents:
  - id: webservicesList
    intent: List the web services available
    question: Which web services does the SonarQube Cloud API expose?
  - id: webservicesResponseExample
    intent: Show an example response for a web service
    question: What does the response example look like for a given web service action?
  phrasing_ops: 2
  slug: sonarsource-web-services-api
artifact_total: 78
collections:
- collection_type: open
  name: SonarQube Cloud Web authentication API
  slug: open-sonarsource-authentication-api
- collection_type: open
  name: SonarQube Cloud Web authentication ce API
  slug: open-sonarsource-ce-api
- collection_type: open
  name: SonarQube Cloud Web authentication components API
  slug: open-sonarsource-components-api
- collection_type: open
  name: SonarQube Cloud Web authentication duplications API
  slug: open-sonarsource-duplications-api
- collection_type: open
  name: SonarQube Cloud Web authentication favorites API
  slug: open-sonarsource-favorites-api
- collection_type: open
  name: SonarQube Cloud Web authentication favourites API
  slug: open-sonarsource-favourites-api
- collection_type: open
  name: SonarQube Cloud Web authentication hotspots API
  slug: open-sonarsource-hotspots-api
- collection_type: open
  name: SonarQube Cloud Web authentication issues API
  slug: open-sonarsource-issues-api
- collection_type: open
  name: SonarQube Cloud Web authentication languages API
  slug: open-sonarsource-languages-api
- collection_type: open
  name: SonarQube Cloud Web authentication measures API
  slug: open-sonarsource-measures-api
- collection_type: open
  name: SonarQube Cloud Web authentication metrics API
  slug: open-sonarsource-metrics-api
- collection_type: open
  name: SonarQube Cloud Web authentication notifications API
  slug: open-sonarsource-notifications-api
- collection_type: open
  name: SonarQube Cloud Web authentication permissions API
  slug: open-sonarsource-permissions-api
- collection_type: open
  name: SonarQube Cloud Web authentication project_analyses API
  slug: open-sonarsource-project-analyses-api
- collection_type: open
  name: SonarQube Cloud Web authentication project_badges API
  slug: open-sonarsource-project-badges-api
- collection_type: open
  name: SonarQube Cloud Web authentication project_branches API
  slug: open-sonarsource-project-branches-api
- collection_type: open
  name: SonarQube Cloud Web authentication project_links API
  slug: open-sonarsource-project-links-api
- collection_type: open
  name: SonarQube Cloud Web authentication project_pull_requests API
  slug: open-sonarsource-project-pull-requests-api
- collection_type: open
  name: SonarQube Cloud Web authentication project_tags API
  slug: open-sonarsource-project-tags-api
- collection_type: open
  name: SonarQube Cloud Web authentication projects API
  slug: open-sonarsource-projects-api
- collection_type: open
  name: SonarQube Cloud Web authentication properties API
  slug: open-sonarsource-properties-api
- collection_type: open
  name: SonarQube Cloud Web authentication qualitygates API
  slug: open-sonarsource-qualitygates-api
- collection_type: open
  name: SonarQube Cloud Web authentication qualityprofiles API
  slug: open-sonarsource-qualityprofiles-api
- collection_type: open
  name: SonarQube Cloud Web authentication rules API
  slug: open-sonarsource-rules-api
- collection_type: open
  name: SonarQube Cloud Web authentication settings API
  slug: open-sonarsource-settings-api
- collection_type: open
  name: SonarQube Cloud Web authentication sources API
  slug: open-sonarsource-sources-api
- collection_type: open
  name: SonarQube Cloud Web authentication timemachine API
  slug: open-sonarsource-timemachine-api
- collection_type: open
  name: SonarQube Cloud Web authentication user_groups API
  slug: open-sonarsource-user-groups-api
- collection_type: open
  name: SonarQube Cloud Web authentication user_properties API
  slug: open-sonarsource-user-properties-api
- collection_type: open
  name: SonarQube Cloud Web authentication user_tokens API
  slug: open-sonarsource-user-tokens-api
- collection_type: open
  name: SonarQube Cloud Web authentication users API
  slug: open-sonarsource-users-api
- collection_type: open
  name: SonarQube Cloud Web authentication webhooks API
  slug: open-sonarsource-webhooks-api
- collection_type: open
  name: SonarQube Cloud Web authentication webservices API
  slug: open-sonarsource-webservices-api
common:
- group: design
  href: https://artifacts.apis.io/sonarsource/rules/sonarsource-rules.yml
  title: ''
  type: Spectral
  url: rules/sonarsource-rules.yml
- group: other
  href: https://artifacts.apis.io/sonarsource/hosts/sonarsource-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sonarsource-hosts.yml
- group: build
  href: https://artifacts.apis.io/sonarsource/integrations/sonarsource-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/sonarsource-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/sonarsource/vendors/sonarsource-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sonarsource-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.sonarsource.com/
- group: auth
  title: ''
  type: Security
  url: https://www.sonarsource.com/solutions/security/
- group: company
  title: ''
  type: Newsroom
  url: https://www.sonarsource.com/company/newsroom/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.sonarsource.com/developers/
- group: commercial
  href: https://artifacts.apis.io/sonarsource/finops/sonarsource-finops.yml
  title: ''
  type: FinOps
  url: finops/sonarsource-finops.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/sonar/overview
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sonarsource
- group: design
  href: https://artifacts.apis.io/sonarsource/vocabulary/sonarsource-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sonarsource-vocabulary.yml
- group: build
  title: ''
  type: Integrations
  url: https://www.sonarsource.com/integrations/
- group: agent
  title: ''
  type: MCPServer
  url: https://github.com/SonarSource/sonarqube-mcp-server
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.sonarsource.com/llms.txt
- group: operate
  href: https://artifacts.apis.io/sonarsource/rate-limits/sonarsource-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sonarsource-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/sonarsource/plans/sonarsource-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sonarsource-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://www.sonarsource.com/
- group: other
  href: https://artifacts.apis.io/sonarsource/capabilities/sonarsource-capability-edges.yml
  title: SonarSource Business Capability Map
  type: CapabilityMap
  url: capabilities/sonarsource-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/sonarsource/security/sonarsource-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sonarsource-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/sonarsource/agentic-access/sonarsource-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sonarsource-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/sonarsource/authentication/sonarsource-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sonarsource-authentication.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.sonarsource.com/sonarqube-cloud/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.sonarsource.com/sonarqube-cloud/advanced-setup/web-api/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.sonarsource.com/sonarqube-cloud/getting-started/
- group: operate
  title: ''
  type: Support
  url: https://community.sonarsource.com/
- group: company
  title: ''
  type: Blog
  url: https://www.sonarsource.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SonarSource
- group: operate
  title: ''
  type: Roadmap
  url: https://www.sonarsource.com/products/sonarcloud/roadmap/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.sonarsource.com/plans-and-pricing/
- group: start
  title: ''
  type: SignUp
  url: https://sonarcloud.io/sessions/new
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sonarsource.com/legal/website-terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sonarsource.com/company/privacy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.sonarcloud.io/
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.sonarsource.com/sonarqube-cloud/deprecations-and-removals/
- group: build
  href: https://artifacts.apis.io/sonarsource/packages/sonarsource-packages.yml
  title: ''
  type: Packages
  url: packages/sonarsource-packages.yml
- group: build
  href: https://artifacts.apis.io/sonarsource/packages/sonarsource-packages.yml
  title: ''
  type: SDKs
  url: packages/sonarsource-packages.yml
- group: build
  href: https://artifacts.apis.io/sonarsource/cli/sonarsource-cli.yml
  title: ''
  type: CLI
  url: cli/sonarsource-cli.yml
- group: design
  href: https://artifacts.apis.io/sonarsource/conventions/sonarsource-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sonarsource-conventions.yml
- group: design
  href: https://artifacts.apis.io/sonarsource/lifecycle/sonarsource-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/sonarsource-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/sonarsource/changelog/sonarsource-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/sonarsource-changelog.yml
- group: agent
  href: https://artifacts.apis.io/sonarsource/llms/sonarsource-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sonarsource-llms.txt
- group: agent
  href: https://artifacts.apis.io/sonarsource/well-known/sonarsource-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sonarsource-well-known.yml
- group: agent
  href: https://artifacts.apis.io/sonarsource/mcp/sonarsource-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/sonarsource-mcp.yml
- group: design
  href: https://artifacts.apis.io/sonarsource/errors/sonarsource-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sonarsource-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sonarsource/conformance/sonarsource-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sonarsource-conformance.yml
- group: other
  href: https://artifacts.apis.io/sonarsource/overlays/sonarsource-web-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/sonarsource-web-api-overlay.yaml
- group: design
  href: https://artifacts.apis.io/sonarsource/data-model/sonarsource-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sonarsource-data-model.yml
- group: agent
  href: https://artifacts.apis.io/sonarsource/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/sonarsource/terms/sonarsource-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sonarsource-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sonarsource/privacy/sonarsource-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sonarsource-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/sonarsource/deprecation/sonarsource-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/sonarsource-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/sonarsource/compliance/sonarsource-compliance.yml
  title: ''
  type: Attestations
  url: compliance/sonarsource-compliance.yml
- group: other
  href: https://artifacts.apis.io/sonarsource/eligibility/sonarsource-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sonarsource-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/sonarsource/ai-preferences/sonarsource-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/sonarsource-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/sonarsource/data-license/sonarsource-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/sonarsource-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/sonarsource/sonar-scanner-jenkins
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/sonarsource/sonarqube-agent-plugins
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/sonarsource/sonarqube-gh-agent-apps-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/sonarsource/sonarlint-intellij
created: '2026-07-17'
description: SonarSource (Sonar) builds the industry-standard tooling for code quality and code security, trusted by large engineering organizations to keep code Clean. Its product line spans SonarQube Cloud (formerly SonarCloud, the hosted SaaS analysis service), SonarQube Server (self-managed), SonarQube for IDE (formerly SonarLint), and the SonarQube Community Build. SonarQube Cloud exposes a REST Web API for programmatically managing projects, issues, quality gates, quality profiles, rules, measures, hotspots, permissions, webhooks, and user tokens, plus a family of first-party scanners (npm, PyPI, Maven, Gradle, .NET, and Docker) for wiring analysis into CI/CD pipelines.
finops:
- has_sources: true
  method: derived
  name: SonarSource Finops
  primary_unit: organization
  service_category: ''
  slug: sonarsource-finops
  template: false
image: https://avatars.githubusercontent.com/u/545988?v=4
layout: provider
mcp_servers:
- description: ''
  name: SonarSource MCP Server
  slug: sonarqube-mcp-server
modified: '2026-07-21'
name: SonarSource
nav: Providers
network: true
overview: 'SonarSource is listed with 33 APIs on the [APIs.io](https://apis.io/) network, including Authentication API, Ce API, Components API, and 30 more. Tagged areas include Company, Code Quality, Static Analysis, Code Security, and SAST.


  The SonarSource catalog on APIs.io includes 1 Spectral governance ruleset.


  SonarSource''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 53 more developer resources.'
plans:
- name: SonarSource Plans Pricing
  plan_count: 5
  slug: sonarsource-plans-pricing
- name: SonarSource Price Estimates
  plan_count: 0
  slug: sonarsource-price-estimates
random_paper: 4
rate_limits:
- limit_count: 0
  name: SonarSource Rate Limits
  slug: sonarsource-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: SonarSource API Rules
  rule_count: 55
  severity_counts:
    error: 46
    hint: 0
    info: 3
    warn: 6
  slug: sonarsource-rules
score:
  band: strong
  composite: 57.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.57
      facet: regulatory
      mean: 15.1
      score: 32.2
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 54.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.31
  coverage:
    artifact_dirs: 44
    catalog_earned: 60.8
    catalog_earned_first_party: 12.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 22.0
    contract_quality: 17.3
    developer_ergonomics: 75.0
    discoverability: 80.4
    operational_transparency: 59.5
  previous_composite: 57.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 34
      marker_coverage: 100.0
      total: 34
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/sonarsource/sonarsource-2026-08-17T082000.png
security:
- kind: authentication
  name: SonarSource Authentication
  slug: sonarsource-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: SonarSource Domain Security
  slug: sonarsource-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: sonarsource-check-quality-gate
  slug: sonarsource-check-quality-gate
  url: https://artifacts.apis.io/sonarsource/skills/sonarsource-check-quality-gate.md
- name: sonarsource-provision-project
  slug: sonarsource-provision-project
  url: https://artifacts.apis.io/sonarsource/skills/sonarsource-provision-project.md
- name: sonarsource-triage-issues
  slug: sonarsource-triage-issues
  url: https://artifacts.apis.io/sonarsource/skills/sonarsource-triage-issues.md
slug: sonarsource
tags:
- Company
- Code Quality
- Static Analysis
- Code Security
- SAST
- Developer Tools
- DevOps
- Code Review
- SonarQube
- CI/CD
- Security
- Sonar Cloud
website: https://www.sonarsource.com/
---
