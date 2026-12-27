---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 47.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 567
  human_in_the_loop: 10
  name: Atlassian Agentic Access
  operation_count: 1121
  slug: atlassian-agentic-access
  summary_line: 1121 operations · 567 acting · 10 human-in-the-loop
api_count: 124
apis:
- description: The Atlassian Jira Software Backlog API enables managing backlog items within Jira Software boards.
  name: Atlassian Jira Software Backlog API
  slug: atlassian-jira-software-backlog-api
- description: The Atlassian Jira Software Board API enables managing Scrum and Kanban boards within Jira Software.
  name: Atlassian Jira Software Board API
  slug: atlassian-jira-software-board-api
- description: The Atlassian Jira Software Epic API enables managing epics in Jira Software for organizing large bodies of work.
  name: Atlassian Jira Software Epic API
  slug: atlassian-jira-software-epic-api
- description: The Atlassian Jira Software Sprint API enables managing sprints within Jira Software Scrum boards.
  name: Atlassian Jira Software Sprint API
  slug: atlassian-jira-software-sprint-api
- description: The Atlassian Jira Software Development Information API enables sending development data like commits, branches, and pull requests to Jira.
  name: Atlassian Jira Software Development Information API
  slug: atlassian-jira-software-development-information-api
- description: The Atlassian Jira Software Feature Flags API enables sending feature flag information to Jira Software for release coordination.
  name: Atlassian Jira Software Feature Flags API
  slug: atlassian-jira-software-feature-flags-api
- description: The Atlassian Jira Software Deployments API enables sending deployment information to Jira Software for CI/CD visibility.
  name: Atlassian Jira Software Deployments API
  slug: atlassian-jira-software-deployments-api
- description: The Atlassian Jira Software Builds API enables sending build information to Jira Software for CI/CD visibility.
  name: Atlassian Jira Software Builds API
  slug: atlassian-jira-software-builds-api
- description: The Atlassian Jira Software Remote Links API enables connecting Jira issues to external resources and tools.
  name: Atlassian Jira Software Remote Links API
  slug: atlassian-jira-software-remote-links-api
- description: The Atlassian Jira Software Security Information API enables sending vulnerability information to Jira for security tracking.
  name: Atlassian Jira Software Security Information API
  slug: atlassian-jira-software-security-information-api
- description: The Atlassian Jira Service Management Customer API enables managing customer accounts and access to service desks.
  name: Atlassian Jira Service Management Customer API
  slug: atlassian-jira-service-management-customer-api
- description: The Atlassian Jira Service Management Info API provides runtime and version information about the JSM instance.
  name: Atlassian Jira Service Management Info API
  slug: atlassian-jira-service-management-info-api
- description: The Atlassian Jira Service Management Knowledgebase API enables searching knowledge base articles for resolving customer requests.
  name: Atlassian Jira Service Management Knowledgebase API
  slug: atlassian-jira-service-management-knowledgebase-api
- description: The Atlassian Jira Service Management Organization API enables managing organizations for grouping customers within JSM.
  name: Atlassian Jira Service Management Organization API
  slug: atlassian-jira-service-management-organization-api
- description: The Atlassian Jira Service Management Request API enables creating and managing service requests within JSM.
  name: Atlassian Jira Service Management Request API
  slug: atlassian-jira-service-management-request-api
- description: The Atlassian Jira Service Management Request Type API enables managing request types within JSM service desks.
  name: Atlassian Jira Service Management Request Type API
  slug: atlassian-jira-service-management-requesttype-api
- description: The Atlassian Jira Service Management Servicedesk API enables managing service desks, queues, and configurations within JSM.
  name: Atlassian Jira Service Management Servicedesk API
  slug: atlassian-jira-service-management-servicedesk-api
- description: The Atlassian Jira Service Management Assets API enables managing IT assets and CMDB within JSM.
  name: Atlassian Jira Service Management Assets API
  slug: atlassian-jira-service-management-assets-api
- description: The Atlassian Bitbucket Branch Restrictions API enables managing branch restrictions for repositories in Bitbucket Cloud.
  name: Atlassian Bitbucket Branch Restrictions API
  slug: atlassian-bitbucket-branch-restrictions-api
- description: The Atlassian Bitbucket Branching Model API enables managing branching model configurations for repositories.
  name: Atlassian Bitbucket Branching Model API
  slug: atlassian-bitbucket-branching-model-api
- description: The Atlassian Bitbucket Commit Statuses API enables managing build statuses associated with commits.
  name: Atlassian Bitbucket Commit Statuses API
  slug: atlassian-bitbucket-commit-statuses-api
- description: The Atlassian Bitbucket Commits API enables interacting with commits in Bitbucket Cloud repositories.
  name: Atlassian Bitbucket Commits API
  slug: atlassian-bitbucket-commits-api
- description: The Atlassian Bitbucket Deployments API enables managing deployment information for Bitbucket Cloud repositories.
  name: Atlassian Bitbucket Deployments API
  slug: atlassian-bitbucket-deployments-api
- description: The Atlassian Bitbucket Downloads API enables managing download artifacts for Bitbucket Cloud repositories.
  name: Atlassian Bitbucket Downloads API
  slug: atlassian-bitbucket-downloads-api
- description: The Atlassian Bitbucket Pipelines API enables managing Bitbucket Pipelines CI/CD configurations and builds.
  name: Atlassian Bitbucket Pipelines API
  slug: atlassian-bitbucket-pipelines-api
- description: The Atlassian Bitbucket Projects API enables managing projects for grouping related repositories within workspaces.
  name: Atlassian Bitbucket Projects API
  slug: atlassian-bitbucket-projects-api
- description: The Atlassian Bitbucket Refs API enables managing branches and tags within Bitbucket Cloud repositories.
  name: Atlassian Bitbucket Refs API
  slug: atlassian-bitbucket-refs-api
- description: The Atlassian Bitbucket Source API enables browsing and retrieving source code files from Bitbucket repositories.
  name: Atlassian Bitbucket Source API
  slug: atlassian-bitbucket-source-api
- description: The Atlassian Bitbucket Issue Tracker API enables managing the built-in issue tracker within Bitbucket repositories.
  name: Atlassian Bitbucket Issue Tracker API
  slug: atlassian-bitbucket-issue-tracker-api
- description: The Atlassian Bitbucket Reports API enables creating code insight reports with annotations for commits.
  name: Atlassian Bitbucket Reports API
  slug: atlassian-bitbucket-reports-api
- description: The Atlassian Bitbucket SSH API enables managing SSH keys for secure Git operations in Bitbucket Cloud.
  name: Atlassian Bitbucket SSH API
  slug: atlassian-bitbucket-ssh-api
- description: The Atlassian Trello API enables programmatic interaction with Trello boards, cards, lists, and other resources.
  name: Atlassian Trello API
  slug: atlassian-trello-api
- description: The Atlassian Compass API enables interacting with the Compass developer experience platform for managing software component health.
  name: Atlassian Compass API
  slug: atlassian-compass-api
- description: The Atlassian Statuspage API enables programmatic management of status pages, components, incidents, and subscribers.
  name: Atlassian Statuspage API
  slug: atlassian-statuspage-api
- description: The Atlassian Forge Platform REST API provides programmatic access to the Forge serverless cloud app development platform.
  name: Atlassian Forge Platform REST API
  slug: atlassian-forge-platform-rest-api
- description: The Atlassian Jira Service Management Operations Alerts API enables managing alerts for proactive incident management within JSM.
  name: Atlassian Jira Service Management Operations Alerts API
  slug: atlassian-jira-service-management-ops-alerts-api
- description: The Atlassian Jira Service Management Operations Incidents API enables managing incident lifecycle operations within JSM.
  name: Atlassian Jira Service Management Operations Incidents API
  slug: atlassian-jira-service-management-ops-incidents-api
- description: The Atlassian Incidents REST API enables managing major incidents across Atlassian products.
  name: Atlassian Incidents REST API
  slug: atlassian-incidents-rest-api
- description: The Atlassian Forge App REST API enables Forge apps to expose custom REST API endpoints for external system integration.
  name: Atlassian Forge App REST API
  slug: atlassian-forge-app-rest-api
- baseURL: https://api.bitbucket.org/2.0
  baseurl_source: spec
  description: The Addon API from Atlassian — 5 operation(s) for addon.
  name: Atlassian Addon API
  phrasing_intents:
  - id: atlassianDeleteAnApp
    intent: Uninstall a Bitbucket Connect app
    question: Can a Bitbucket Connect app remove itself for a user?
  - id: atlassianUpdateAnInstalledApp
    intent: Update a Bitbucket Connect app installation
    question: How does a Bitbucket Connect app update its own installation?
  - id: atlassianListLinkersForAnApp
    intent: List my app's linkers
    question: Which linkers has my Bitbucket app registered?
  - id: atlassianGetALinkerForAnApp
    intent: Get one linker for my app
    question: What's configured on a specific linker of my Bitbucket app?
  - id: atlassianDeleteAllLinkerValues
    intent: Delete every value on a linker
    question: Can I wipe all values from a linker at once?
  - id: atlassianListLinkerValuesForALinker
    intent: List values for a linker
    question: Which values are feeding a linker's regular expression?
  - id: atlassianCreateALinkerValue
    intent: Add a value to a linker
    question: How do I add a single new value to my app's linker?
  - id: atlassianUpdateALinkerValue
    intent: Bulk replace a linker's values
    question: Can I replace all of a linker's values in one bulk update?
  phrasing_ops: 10
  slug: atlassian-addon-api
- baseURL: //your-domain.atlassian.net
  baseurl_source: spec
  conformant_ops: 2
  description: The Analytics API from Atlassian — 2 operation(s) for analytics.
  name: Atlassian Analytics API
  phrasing_intents:
  - id: atlassianGetviews
    intent: Count total views of a page
    question: How many times has a Confluence page been viewed?
  - id: atlassianGetviewers
    intent: Count distinct viewers of a page
    question: How many different people have looked at a Confluence page?
  phrasing_ops: 2
  slug: atlassian-analytics-api
- baseURL: https://your-domain.atlassian.net
  baseurl_source: spec
  description: The Announcement Banner API from Atlassian — 1 operation(s) for announcement banner.
  name: Atlassian Announcement Banner API
  phrasing_intents:
  - id: atlassianGetbanner
    intent: Get the announcement banner settings
    question: What message is the site-wide announcement banner showing right now?
  - id: atlassianSetbanner
    intent: Update the announcement banner
    question: How do I post a maintenance notice in the announcement banner?
  phrasing_ops: 2
  slug: atlassian-announcement-banner-api
- baseURL: https://your-domain.atlassian.net
  baseurl_source: spec
  description: The App Data Policies (EAP) API from Atlassian — 2 operation(s) for app data policies (eap).
  name: Atlassian App Data Policies (EAP) API
  phrasing_intents:
  - id: atlassianGetpolicy
    intent: Get the workspace's app data policy
    question: Does my Jira workspace's data policy block apps from accessing content?
  - id: atlassianGetpolicies
    intent: Get app data policies for specific projects
    question: Which Jira projects restrict app access to their data?
  phrasing_ops: 2
  slug: atlassian-app-data-policies-eap-api
- baseURL: https://your-domain.atlassian.net
  baseurl_source: spec
  description: The App Migration API from Atlassian — 3 operation(s) for app migration.
  name: Atlassian App Migration API
  phrasing_intents:
  - id: atlassianAppissuefieldvalueupdateresourceUpdateissuefieldsPut
    intent: Bulk update app custom field values during migration
    question: How does a Connect app set its custom field values on many issues during a server-to-cloud migration?
  - id: atlassianMigrationresourceUpdateentitypropertiesvaluePut
    intent: Bulk update entity properties during app migration
    question: How does my app restore entity properties in bulk after migrating to cloud?
  - id: atlassianMigrationresourceWorkflowrulesearchPost
    intent: Look up migrated workflow transition rule configs
    question: Which workflow transition rule configurations did my app bring over from server?
  phrasing_ops: 3
  slug: atlassian-app-migration-api
- baseURL: https://your-domain.atlassian.net
  baseurl_source: spec
  description: The App Properties API from Atlassian — 3 operation(s) for app properties.
  name: Atlassian App Properties API
  phrasing_intents:
  - id: atlassianAddonpropertiesresourceGetaddonpropertiesGet
    intent: List a Connect app's properties
    question: What custom data has my Connect app stored in Jira?
  - id: atlassianAddonpropertiesresourceDeleteaddonpropertyDelete
    intent: Delete a Connect app property
    question: How do I clear a value my Connect app no longer needs?
  - id: atlassianAddonpropertiesresourceGetaddonpropertyGet
    intent: Get one Connect app property
    question: How do I read back a value my Connect app stored?
  - id: atlassianAddonpropertiesresourcePutaddonpropertyPut
    intent: Set a Connect app property
    question: Where can my Connect app store its own configuration data in Jira?
  - id: atlassianAddonpropertiesresourceDeleteapppropertyDelete
    intent: Delete a Forge app property
    question: How do I remove a property my Forge app stored?
  - id: atlassianAddonpropertiesresourcePutapppropertyPut
    intent: Set a Forge app property
    question: How does a Forge app store a value it can read in Jira expressions?
  phrasing_ops: 6
  slug: atlassian-app-properties-api
- baseURL: https://your-domain.atlassian.net
  baseurl_source: spec
  description: The Application Roles API from Atlassian — 2 operation(s) for application roles.
  name: Atlassian Application Roles API
  phrasing_intents:
  - id: atlassianGetallapplicationroles
    intent: List Jira application roles
    question: What application roles exist on my Jira site, like Software or Service Management?
  - id: atlassianGetapplicationrole
    intent: Get one application role
    question: How do I get the details of a single Jira application role by key?
  phrasing_ops: 2
  slug: atlassian-application-roles-api
- baseURL: //your-domain.atlassian.net
  baseurl_source: spec
  conformant_ops: 3
  description: The Audit API from Atlassian — 4 operation(s) for audit.
  name: Atlassian Audit API
  phrasing_intents:
  - id: atlassianGetauditrecords
    intent: List Confluence audit records for a date range
    question: What admin events like space exports or app installs happened between two dates?
  - id: atlassianCreateauditrecord
    intent: Write a record to the audit log
    question: Can an app add its own entry to the Confluence audit log?
  - id: atlassianExportauditrecords
    intent: Export audit records as CSV or ZIP
    question: How do I download the audit log as a CSV file?
  - id: atlassianGetretentionperiod
    intent: Get the audit log retention period
    question: How long are audit records kept before they are deleted?
  - id: atlassianSetretentionperiod
    intent: Change the audit log retention period
    question: Can I keep audit records for longer than the default?
  - id: atlassianGetauditrecordsfortimeperiod
    intent: List audit records from the last N days, weeks or months
    question: What happened in the audit log over the last three months?
  phrasing_ops: 6
  slug: atlassian-audit-api
- baseURL: https://your-domain.atlassian.net
  baseurl_source: spec
  description: The Audit Records API from Atlassian — 1 operation(s) for audit records.
  name: Atlassian Audit Records API
  phrasing_intents:
  - id: atlassianGetauditrecords
    intent: List Jira audit records
    question: Who changed permissions or settings in Jira last week?
  phrasing_ops: 1
  slug: atlassian-audit-records-api
- baseURL: https://your-domain.atlassian.net
  baseurl_source: spec
  description: The Avatars API from Atlassian — 6 operation(s) for avatars.
  name: Atlassian Avatars API
  phrasing_intents:
  - id: atlassianGetallsystemavatars
    intent: List the built-in system avatars by type
    question: What built-in avatars can I choose from for projects, issue types or users?
  - id: atlassianGetavatars
    intent: List avatars available to a project or issue type
    question: Which system and custom avatars can a specific project use?
  - id: atlassianStoreavatar
    intent: Upload a custom avatar for a project or issue type
    question: How do I upload my own image as a project avatar?
  - id: atlassianDeleteavatar
    intent: Delete a custom avatar
    question: How do I remove a custom avatar from a project?
  - id: atlassianGetavatarimagebytype
    intent: Get the default avatar image for a type
    question: What does the default project avatar image look like?
  - id: atlassianGetavatarimagebyid
    intent: Get an avatar image by its ID
    question: Can I download the image file for a specific avatar ID?
  - id: atlassianGetavatarimagebyowner
    intent: Get the current avatar image of a project or issue type
    question: What avatar image is a specific project currently showing?
  phrasing_ops: 7
  slug: atlassian-avatars-api
- baseURL: https://api.bitbucket.org/2.0
  baseurl_source: spec
  description: The Branch Restrictions API from Atlassian — 2 operation(s) for branch restrictions.
  name: Atlassian Branch Restrictions API
  phrasing_intents:
  - id: atlassianListBranchRestrictions
    intent: List a repository's branch restrictions
    question: Which branch permissions are set on my Bitbucket repository?
  - id: atlassianCreateABranchRestrictionRule
    intent: Add a branch restriction rule
    question: How do I stop people from force-pushing to main?
  - id: atlassianDeleteABranchRestrictionRule
    intent: Delete a branch restriction rule
    question: Can I lift a branch restriction so anyone can push again?
  - id: atlassianGetABranchRestrictionRule
    intent: Get one branch restriction rule
    question: What does a specific branch restriction rule enforce?
  - id: atlassianUpdateABranchRestrictionRule
    intent: Change a branch restriction rule
    question: Can I add more users to an existing branch restriction?
  phrasing_ops: 5
  slug: atlassian-branch-restrictions-api
- baseURL: https://api.bitbucket.org/2.0
  baseurl_source: spec
  description: The Branching Model API from Atlassian — 5 operation(s) for branching model.
  name: Atlassian Branching Model API
  phrasing_intents:
  - id: atlassianGetTheBranchingModelForARepository
    intent: View a repository's branching model
    question: What development and production branches and branch prefixes does my repo use?
  - id: atlassianGetTheBranchingModelConfigForARepository
    intent: Get a repository's branching model settings
    question: Which raw branching model settings are configured on a repository, including disabled branch types?
  - id: atlassianUpdateTheBranchingModelConfigForARepository
    intent: Change a repository's branching model
    question: How do I set the development branch or change branch prefixes for a repository?
  - id: atlassianGetTheEffective,OrCurrentlyApplied,BranchingModelForARepository
    intent: See the branching model actually in effect
    question: Is my repository using its own branching model or inheriting the project's?
  - id: atlassianGetTheBranchingModelForAProject
    intent: View a project's branching model
    question: What branching model is set at the project level in Bitbucket?
  - id: atlassianGetTheBranchingModelConfigForAProject
    intent: Get a project's branching model settings
    question: Which branching model settings are configured on a project, including disabled branch types?
  - id: atlassianUpdateTheBranchingModelConfigForAProject
    intent: Change a project's branching model
    question: How do I set a default branching model for every repo in a project?
  phrasing_ops: 7
  slug: atlassian-branching-model-api
- baseURL: https://your-domain.atlassian.net
  baseurl_source: spec
  description: The Classification Levels API from Atlassian — 1 operation(s) for classification levels.
  name: Atlassian Classification Levels API
  phrasing_intents:
  - id: atlassianGetalluserdataclassificationlevels
    intent: List data classification levels
    question: What data classification levels are defined in my Atlassian site?
  phrasing_ops: 1
  slug: atlassian-classification-levels-api
- baseURL: https://api.bitbucket.org/2.0
  baseurl_source: spec
  description: The Commit Statuses API from Atlassian — 3 operation(s) for commit statuses.
  name: Atlassian Commit Statuses API
  phrasing_intents:
  - id: atlassianListCommitStatusesForACommit
    intent: List build statuses on a commit
    question: Did CI pass on this commit?
  - id: atlassianCreateABuildStatusForACommit
    intent: Report a build status on a commit
    question: How does my CI server post a build result to a commit?
  - id: atlassianGetABuildStatusForACommit
    intent: Get one build status on a commit
    question: What's the state of a specific CI build key on a commit?
  - id: atlassianUpdateABuildStatusForACommit
    intent: Update an existing build status on a commit
    question: How do I flip a commit's in-progress build to successful when CI finishes?
  phrasing_ops: 4
  slug: atlassian-commit-statuses-api
- baseURL: https://api.bitbucket.org/2.0
  baseurl_source: spec
  description: The Commits API from Atlassian — 19 operation(s) for commits.
  name: Atlassian Commits API
  phrasing_intents:
  - id: atlassianGetACommit
    intent: Get a single commit
    question: How do I look up the author and message of one commit in a Bitbucket repo?
  - id: atlassianUnapproveACommit
    intent: Withdraw my approval of a commit
    question: Can I take back an approval I gave a commit?
  - id: atlassianApproveACommit
    intent: Approve a commit
    question: How do I sign off on a specific commit as approved?
  - id: atlassianListACommitSComments
    intent: List comments on a commit
    question: What review comments have been left on this commit, inline ones included?
  - id: atlassianCreateCommentForACommit
    intent: Comment on a commit
    question: How do I leave a review comment on a commit?
  - id: atlassianDeleteACommitComment
    intent: Delete a comment on a commit
    question: How do I delete a comment I left on a commit?
  - id: atlassianGetACommitComment
    intent: Get one comment on a commit
    question: How do I fetch a single commit comment by id?
  - id: atlassianUpdateACommitComment
    intent: Edit a comment on a commit
    question: Can I change the wording of a comment I left on a commit?
  phrasing_ops: 16
  slug: atlassian-commits-api
- baseURL: //your-domain.atlassian.net
  baseurl_source: spec
  conformant_ops: 3
  description: The Content API from Atlassian — 26 operation(s) for content.
  name: Atlassian Content API
  phrasing_intents:
  - id: atlassianGetcontent
    intent: List Confluence pages and blog posts
    question: Can I list all the pages in a particular Confluence space?
  - id: atlassianCreatecontent
    intent: Create a Confluence page or blog post
    question: How do I create a new Confluence page under a parent page?
  - id: atlassianArchivepages
    intent: Archive Confluence pages in bulk
    question: Can I archive a batch of old Confluence pages at once?
  - id: atlassianPublishshareddraft
    intent: Publish a shared blueprint draft
    question: How do I publish a shared draft that was created from a blueprint?
  - id: atlassianPublishlegacydraft
    intent: Publish a legacy blueprint draft
    question: My blueprint page is an older legacy draft — how do I publish it?
  - id: atlassianSearchcontentbycql
    intent: Search Confluence content with CQL
    question: How do I search Confluence with a CQL query like type=page and text~'roadmap'?
  - id: atlassianGetcontentbyid
    intent: Get a Confluence page or post by ID
    question: Can I fetch one Confluence page with its body by content ID?
  - id: atlassianUpdatecontent
    intent: Update a Confluence page's title or body
    question: How do I edit the body of an existing Confluence page?
  phrasing_ops: 10
  slug: atlassian-content-api
- baseURL: //your-domain.atlassian.net
  baseurl_source: spec
  conformant_ops: 1
  description: The Content - Attachments API from Atlassian — 4 operation(s) for content - attachments.
  name: Atlassian Content - Attachments API
  phrasing_intents:
  - id: atlassianGetattachments
    intent: List attachments on a Confluence page
    question: What files are attached to a Confluence page?
  - id: atlassianCreateorupdateattachments
    intent: Upload or replace a page attachment
    question: How do I upload a file to a Confluence page, replacing it if it already exists?
  - id: atlassianCreateattachment
    intent: Add a new attachment to a page
    question: Can I attach a brand-new file to a Confluence page without overwriting existing ones?
  - id: atlassianUpdateattachmentproperties
    intent: Rename or move an attachment
    question: Can I rename an attachment or change its media type without re-uploading it?
  - id: atlassianUpdateattachmentdata
    intent: Replace an attachment's file contents
    question: How do I upload a new version of an existing attachment by its ID?
  - id: atlassianDownloadattatchment
    intent: Download a page attachment
    question: Where can I download the file behind a Confluence attachment?
  phrasing_ops: 6
  slug: atlassian-content-attachments-api
- baseURL: //your-domain.atlassian.net
  baseurl_source: spec
  description: The Content Body API from Atlassian — 3 operation(s) for content body.
  name: Atlassian Content Body API
  phrasing_intents:
  - id: atlassianConvertcontentbody
    intent: Convert page content between formats
    question: How do I turn Confluence storage format into rendered HTML?
  - id: atlassianAsyncconvertcontentbodyrequest
    intent: Start an async content body conversion
    question: Can I convert a large page body to export view in the background?
  - id: atlassianAsyncconvertcontentbodyresponse
    intent: Get an async conversion result
    question: Has my asynchronous content conversion finished yet?
  phrasing_ops: 3
  slug: atlassian-content-body-api
- baseURL: //your-domain.atlassian.net
  baseurl_source: spec
  conformant_ops: 2
  description: The Content - Children and Descendants API from Atlassian — 7 operation(s) for content - children and descendants.
  name: Atlassian Content - Children and Descendants API
  phrasing_intents:
  - id: atlassianGetcontentchildren
    intent: Get a page's direct children by type (legacy)
    question: 'What sits directly under a Confluence page: child pages, comments and attachments?'
  - id: atlassianMovepage
    intent: Move a Confluence page relative to another page
    question: How do I move a Confluence page under a different parent page?
  - id: atlassianGetcontentchildrenbytype
    intent: List a page's direct children of one type
    question: Which pages are immediate children of a given Confluence page?
  - id: atlassianGetcontentdescendants
    intent: Get all descendants of a page, every level
    question: How do I get every page nested anywhere below a Confluence page, not just direct children?
  - id: atlassianGetdescendantsoftype
    intent: List descendants of one type under a page
    question: Can I list every nested child page under a page down to all levels?
  - id: atlassianCopypagehierarchy
    intent: Copy a page and its whole subtree
    question: How do I duplicate a Confluence page together with all its child pages?
  - id: atlassianCopypage
    intent: Copy a single Confluence page
    question: How do I make a copy of just one Confluence page without its children?
  phrasing_ops: 7
  slug: atlassian-content-children-and-descendants-api
- baseURL: //your-domain.atlassian.net
  baseurl_source: spec
  conformant_ops: 1
  description: The Content Comments API from Atlassian — 1 operation(s) for content comments.
  name: Atlassian Content Comments API
  phrasing_intents:
  - id: atlassianGetcontentcomments
    intent: List comments on a Confluence page
    question: What comments have people left on a Confluence page?
  phrasing_ops: 1
  slug: atlassian-content-comments-api
- baseURL: //your-domain.atlassian.net
  baseurl_source: spec
  conformant_ops: 1
  description: The Content Labels API from Atlassian — 2 operation(s) for content labels.
  name: Atlassian Content Labels API
  phrasing_intents:
  - id: atlassianGetlabelsforcontent
    intent: List labels on a Confluence page
    question: Which labels are attached to a Confluence page?
  - id: atlassianAddlabelstocontent
    intent: Add labels to a Confluence page
    question: How do I tag a Confluence page with new labels without losing the existing ones?
  - id: atlassianRemovelabelfromcontentusingqueryparameter
    intent: Remove a label by name via query
    question: Can I remove a label that contains a slash from a Confluence page?
  - id: atlassianRemovelabelfromcontent
    intent: Remove a label from a page
    question: How do I take a single label off a Confluence page?
  phrasing_ops: 4
  slug: atlassian-content-labels-api
- baseURL: //your-domain.atlassian.net
  baseurl_source: spec
  description: The Content - Macro Body API from Atlassian — 3 operation(s) for content - macro body.
  name: Atlassian Content - Macro Body API
  phrasing_intents:
  - id: atlassianGetmacrobodybymacroid
    intent: Get a macro's body in storage format
    question: How can my app read a Confluence macro's body and parameters?
  - id: atlassianGetandconvertmacrobodybymacroid
    intent: Get a macro body converted to another format
    question: Can I get a macro's body rendered as view HTML right away?
  - id: atlassianGetandasyncconvertmacrobodybymacroid
    intent: Start an async macro body conversion
    question: Can I convert a large macro body in the background and fetch it later?
  phrasing_ops: 3
  slug: atlassian-content-macro-body-api
- baseURL: //your-domain.atlassian.net
  baseurl_source: spec
  description: The Content Permissions API from Atlassian — 1 operation(s) for content permissions.
  name: Atlassian Content Permissions API
  phrasing_intents:
  - id: atlassianCheckcontentpermission
    intent: Check if a user or group can act on content
    question: Can this user edit a particular Confluence page?
  phrasing_ops: 1
  slug: atlassian-content-permissions-api
- baseURL: //your-domain.atlassian.net
  baseurl_source: spec
  conformant_ops: 1
  description: The Content Properties API from Atlassian — 2 operation(s) for content properties.
  name: Atlassian Content Properties API
  phrasing_intents:
  - id: atlassianGetcontentproperties
    intent: List properties stored on a page
    question: What custom properties has my app stored on a Confluence page?
  - id: atlassianCreatecontentproperty
    intent: Add a property to a page, key in the body
    question: How do I store my own JSON metadata on a Confluence page?
  - id: atlassianGetcontentproperty
    intent: Get one property on a page
    question: What value is stored under a particular property key on a page?
  - id: atlassianUpdatecontentproperty
    intent: Update a page property's value
    question: How do I change the value of an existing content property?
  - id: atlassianCreatecontentpropertyforkey
    intent: Add a property to a page under a key in the URL
    question: Is there a create-property call where the key goes in the URL path?
  - id: atlassianDeletecontentproperty
    intent: Delete a property from a page
    question: How do I remove metadata my app stored on a page?
  phrasing_ops: 6
  slug: atlassian-content-properties-api
- baseURL: //your-domain.atlassian.net
  baseurl_source: spec
  conformant_ops: 1
  description: The Content Restrictions API from Atlassian — 6 operation(s) for content restrictions.
  name: Atlassian Content Restrictions API
  phrasing_intents:
  - id: atlassianGetrestrictions
    intent: List the restrictions on a page
    question: Who is allowed to view or edit a restricted Confluence page?
  - id: atlassianUpdaterestrictions
    intent: Replace the restrictions on a page
    question: Can I overwrite all existing view and edit restrictions on a page at once?
  - id: atlassianAddrestrictions
    intent: Add restrictions to a page
    question: Can I add more restrictions to a page without wiping the current ones?
  - id: atlassianDeleterestrictions
    intent: Remove all restrictions from a page
    question: How do I make a restricted page open to everyone again?
  - id: atlassianGetrestrictionsbyoperation
    intent: Get a page's restrictions grouped by operation
    question: Can I see a page's read and update restrictions keyed by operation?
  - id: atlassianGetrestrictionsforoperation
    intent: Get a page's restrictions for one operation
    question: Who is restricted from editing a particular page?
  - id: atlassianGetcontentrestrictionstatusforgroup
    intent: Check a group's page restriction by name (deprecated)
    question: Does a restriction apply to a group I know only by its group name?
  - id: atlassianAddgrouptocontentrestriction
    intent: Add a group to a page restriction by name (deprecated)
    question: Can I still grant a group page access using its name instead of its ID?
  phrasing_ops: 15
  slug: atlassian-content-restrictions-api
- baseURL: //your-domain.atlassian.net
  baseurl_source: spec
  conformant_ops: 1
  description: The Content States API from Atlassian — 8 operation(s) for content states.
  name: Atlassian Content States API
  phrasing_intents:
  - id: atlassianGetcontentstate
    intent: Get a page's content state
    question: What status label, like In progress or Ready for review, is on a Confluence page?
  - id: atlassianSetcontentstate
    intent: Set the content state on a page
    question: How do I mark a single Confluence page as Ready for review?
  - id: atlassianRemovecontentstate
    intent: Clear the content state from a page
    question: How do I remove the status label from one Confluence page?
  - id: atlassianGetavailablecontentstates
    intent: List content states available for a page
    question: Which status labels can I choose from for this particular page?
  - id: atlassianBulksetcontentstates
    intent: Set a content state on many pages at once
    question: How do I mark a batch of Confluence pages as Verified in one go?
  - id: atlassianGetcustomcontentstates
    intent: List my custom content states
    question: Which custom content states have I created in Confluence?
  - id: atlassianBulkremovecontentstates
    intent: Remove content states from many pages
    question: Can I clear status labels from a whole set of pages at once?
  - id: atlassianGettaskupdate
    intent: Check a bulk content state task's progress
    question: Has my bulk content state update finished yet?
  phrasing_ops: 11
  slug: atlassian-content-states-api
- baseURL: //your-domain.atlassian.net
  baseurl_source: spec
  conformant_ops: 1
  description: The Content Versions API from Atlassian — 2 operation(s) for content versions.
  name: Atlassian Content Versions API
  phrasing_intents:
  - id: atlassianGetcontentversions
    intent: List a page's version history
    question: What's the edit history of a Confluence page?
  - id: atlassianRestorecontentversion
    intent: Restore an older page version
    question: How do I roll a Confluence page back to an earlier version?
  - id: atlassianGetcontentversion
    intent: Get one version of a page
    question: Can I see who made a specific version of a page and when?
  - id: atlassianDeletecontentversion
    intent: Delete a historical page version
    question: Can I delete the current version of a Confluence page?
  phrasing_ops: 4
  slug: atlassian-content-versions-api
- baseURL: //your-domain.atlassian.net
  baseurl_source: spec
  conformant_ops: 3
  description: The Content Watches API from Atlassian — 6 operation(s) for content watches.
  name: Atlassian Content Watches API
  phrasing_intents:
  - id: atlassianGetwatchesforpage
    intent: List who watches a page
    question: Who is watching this Confluence page and will be notified when it changes?
  - id: atlassianGetwatchesforspace
    intent: List space watches for a page's space
    question: Who watches the whole space that a given page lives in?
  - id: atlassianGetwatchersforspace
    intent: List watchers of a space by key
    question: Which users are watching a Confluence space?
  - id: atlassianGetcontentwatchstatus
    intent: Check if a user watches a piece of content
    question: Am I watching this Confluence page?
  - id: atlassianAddcontentwatcher
    intent: Add a watcher to a piece of content
    question: How do I start watching a Confluence page?
  - id: atlassianRemovecontentwatcher
    intent: Remove a watcher from a piece of content
    question: How do I stop watching a Confluence page?
  - id: atlassianIswatchinglabel
    intent: Check if a user watches a label
    question: Am I following a particular Confluence label?
  - id: atlassianAddlabelwatcher
    intent: Watch a label
    question: How do I get notified about content tagged with a certain label?
  phrasing_ops: 12
  slug: atlassian-content-watches-api
- baseURL: https://your-domain.atlassian.net
  baseurl_source: spec
  conformant_ops: 2
  description: The Dashboards API from Atlassian — 10 operation(s) for dashboards.
  name: Atlassian Dashboards API
  phrasing_intents:
  - id: atlassianGetalldashboards
    intent: List dashboards I own or that are shared with me
    question: How do I list all the Jira dashboards I own or that were shared with me?
  - id: atlassianCreatedashboard
    intent: Create a dashboard
    question: How do I create a new Jira dashboard and decide who can see and edit it?
  - id: atlassianBulkeditdashboards
    intent: Bulk edit up to 100 dashboards
    question: Can I change the owner or permissions of many dashboards at once?
  - id: atlassianGetallavailabledashboardgadgets
    intent: List gadgets available for dashboards
    question: Which gadgets can be added to Jira dashboards on this site?
  - id: atlassianGetdashboardspaginated
    intent: Search dashboards by name, owner or group
    question: How do I find dashboards with a particular name?
  - id: atlassianGetallgadgets
    intent: List gadgets on a dashboard
    question: What gadgets are currently on a given dashboard?
  - id: atlassianAddgadget
    intent: Add a gadget to a dashboard
    question: How do I put a new gadget on a dashboard?
  - id: atlassianRemovegadget
    intent: Remove a gadget from a dashboard
    question: How do I take a gadget off a dashboard?
  phrasing_ops: 17
  slug: atlassian-dashboards-api
- baseURL: https://api.bitbucket.org/2.0
  baseurl_source: spec
  description: The Deployments API from Atlassian — 9 operation(s) for deployments.
  name: Atlassian Deployments API
  phrasing_intents:
  - id: atlassianListRepositoryDeployKeys
    intent: List a repository's deploy keys
    question: Which SSH deploy keys have access to this Bitbucket repository?
  - id: atlassianAddARepositoryDeployKey
    intent: Add a deploy key to a repository
    question: How do I give a build server SSH access to one repository with a deploy key?
  - id: atlassianDeleteARepositoryDeployKey
    intent: Remove a deploy key from a repository
    question: How do I revoke a deploy key's access to one repository?
  - id: atlassianGetARepositoryDeployKey
    intent: Get a repository deploy key
    question: What label and comment does a particular repository deploy key have?
  - id: atlassianUpdateARepositoryDeployKey
    intent: Relabel a repository deploy key
    question: Can I change the label or comment on an existing repository deploy key?
  - id: atlassianGetdeploymentsforrepository
    intent: List deployments for a repository
    question: What deployments have been run from this repository's pipelines?
  - id: atlassianGetdeploymentforrepository
    intent: Get a deployment
    question: What's the state of one specific deployment?
  - id: atlassianGetenvironmentsforrepository
    intent: List deployment environments for a repo
    question: Which deployment environments like staging and production are set up for this repo?
  phrasing_ops: 16
  slug: atlassian-deployments-api
- baseURL: https://api.atlassian.com
  baseurl_source: spec
  description: Manage verified domains for an organization.
  name: Atlassian Domains API
  phrasing_intents:
  - id: getOrganizationDomains
    intent: List an organization's claimed domains
    question: Which email domains has our Atlassian organization claimed?
  - id: getDomainById
    intent: Get details of one organization domain
    question: What is the verification status of a specific domain in our org?
  phrasing_ops: 2
  slug: atlassian-domains-api
- baseURL: https://api.bitbucket.org/2.0
  baseurl_source: spec
  description: The Downloads API from Atlassian — 2 operation(s) for downloads.
  name: Atlassian Downloads API
  phrasing_intents:
  - id: atlassianListDownloadArtifacts
    intent: List a repository's download artifacts
    question: What files are published in a Bitbucket repo's Downloads section?
  - id: atlassianUploadADownloadArtifact
    intent: Upload a file to a repository's downloads
    question: How do I publish a release binary to a Bitbucket repository's Downloads?
  - id: atlassianDeleteADownloadArtifact
    intent: Delete a repository download artifact
    question: How do I remove an old file from a repo's Downloads?
  - id: atlassianGetADownloadArtifactLink
    intent: Download a repository download artifact
    question: How do I fetch the actual contents of a file in a repo's Downloads?
  phrasing_ops: 4
  slug: atlassian-downloads-api
- baseURL: //your-domain.atlassian.net
  baseurl_source: spec
  description: The Dynamic Modules API from Atlassian — 2 operation(s) for dynamic modules.
  name: Atlassian Dynamic Modules API
  phrasing_intents:
  - id: atlassianGetmodules
    intent: List my Connect app's dynamic modules (Confluence)
    question: Which modules has my Connect app registered dynamically in Confluence?
  - id: atlassianRegistermodules
    intent: Register dynamic modules (Confluence)
    question: How does my Connect app register modules at runtime in Confluence?
  - id: atlassianRemovemodules
    intent: Remove dynamic modules (Confluence)
    question: How do I unregister a dynamic module my app added in Confluence?
  - id: atlassianDynamicmodulesresourceRemovemodulesDelete
    intent: Remove dynamic modules (Jira)
    question: How do I unregister all the dynamic modules my app added in Jira?
  - id: atlassianDynamicmodulesresourceGetmodulesGet
    intent: List my Connect app's dynamic modules (Jira)
    question: What modules has my Connect app registered dynamically in Jira?
  - id: atlassianDynamicmodulesresourceRegistermodulesPost
    intent: Register dynamic modules (Jira)
    question: How does my Connect app register modules at runtime in Jira?
  phrasing_ops: 6
  slug: atlassian-dynamic-modules-api
- baseURL: https://api.atlassian.com
  baseurl_source: spec
  description: Retrieve organization audit events.
  name: Atlassian Events API
  phrasing_intents:
  - id: getOrganizationEvents
    intent: Search an organization's audit log
    question: What admin actions happened in my Atlassian organization last week?
  - id: getEventById
    intent: Get one audit log event
    question: What exactly changed in a particular audit event?
  phrasing_ops: 2
  slug: atlassian-events-api
- baseURL: //your-domain.atlassian.net
  baseurl_source: spec
  description: The Experimental API from Atlassian — 2 operation(s) for experimental.
  name: Atlassian Experimental API
  phrasing_intents:
  - id: atlassianDeletepagetree
    intent: Trash a page and all its descendants
    question: How do I move a Confluence page and every child page under it to the trash?
  - id: atlassianGetlabelsforspace
    intent: List labels on a space
    question: What labels are attached to a Confluence space?
  - id: atlassianAddlabelstospace
    intent: Add labels to a space
    question: How do I tag a Confluence space with labels?
  - id: atlassianDeletelabelfromspace
    intent: Remove a label from a space
    question: How do I remove a label from a Confluence space?
  phrasing_ops: 4
  slug: atlassian-experimental-api
- baseURL: https://your-domain.atlassian.net
  baseurl_source: spec
  description: The Filter Sharing API from Atlassian — 3 operation(s) for filter sharing.
  name: Atlassian Filter Sharing API
  phrasing_intents:
  - id: atlassianGetdefaultsharescope
    intent: Get my default share scope for filters
    question: Are my new Jira filters and dashboards private or shared by default?
  - id: atlassianSetdefaultsharescope
    intent: Set my default share scope for filters
    question: How do I make new filters private by default?
  - id: atlassianGetsharepermissions
    intent: List a filter's share permissions
    question: Who is a saved Jira filter shared with?
  - id: atlassianAddsharepermission
    intent: Share a filter with a group, project or user
    question: How do I share a saved filter with a group or project?
  - id: atlassianDeletesharepermission
    intent: Unshare a filter
    question: How do I stop sharing a filter with a group?
  - id: atlassianGetsharepermission
    intent: Get one share permission on a filter
    question: Can I look up a single share entry on a filter by its ID?
  phrasing_ops: 6
  slug: atlassian-filter-sharing-api
- baseURL: https://your-domain.atlassian.net
  baseurl_source: spec
  conformant_ops: 1
  description: The Filters API from Atlassian — 8 operation(s) for filters.
  name: Atlassian Filters API
  phrasing_intents:
  - id: atlassianCreatefilter
    intent: Create a saved Jira filter
    question: How do I save a JQL query as a new Jira filter?
  - id: atlassianGetfavouritefilters
    intent: List my favorite filters
    question: Which Jira filters have I starred as favorites?
  - id: atlassianGetmyfilters
    intent: List filters I own
    question: What Jira filters have I created myself?
  - id: atlassianGetfilterspaginated
    intent: Search filters by name, owner or project
    question: Can I search Jira filters by a word in their name?
  - id: atlassianDeletefilter
    intent: Delete a saved filter
    question: Who is allowed to delete a Jira filter?
  - id: atlassianGetfilter
    intent: Get a saved filter
    question: What JQL does a particular saved filter run?
  - id: atlassianUpdatefilter
    intent: Update a filter's name, JQL or sharing
    question: How do I change the JQL of a filter I already saved?
  - id: atlassianResetcolumns
    intent: Reset a filter's columns to default
    question: How do I undo custom columns on a filter?
  phrasing_ops: 13
  slug: atlassian-filters-api
- baseURL: https://your-domain.atlassian.net
  baseurl_source: spec
  description: The Group and User Picker API from Atlassian — 1 operation(s) for group and user picker.
  name: Atlassian Group and User Picker API
  phrasing_intents:
  - id: atlassianFindusersandgroups
    intent: Find users and groups matching text
    question: How do I search for both people and groups by name in one lookup?
  phrasing_ops: 1
  slug: atlassian-group-and-user-picker-api
- baseURL: //your-domain.atlassian.net
  baseurl_source: spec
  conformant_ops: 2
  description: The Group API from Atlassian — 10 operation(s) for group.
  name: Atlassian Group API
  phrasing_intents:
  - id: atlassianGetgroups
    intent: List Confluence user groups
    question: How do I list all the user groups on my Confluence site?
  - id: atlassianCreategroup
    intent: Create a Confluence user group
    question: How do I create a new user group in Confluence?
  - id: atlassianRemovegroup
    intent: Delete a group by name
    question: How do I delete a Confluence group when I only know its name?
  - id: atlassianGetgroupbyqueryparam
    intent: Look up a group by name
    question: How do I get a Confluence group's details from its name?
  - id: atlassianGetgroupbygroupid
    intent: Look up a group by id
    question: How do I fetch a Confluence group using its group id?
  - id: atlassianRemovegroupbyid
    intent: Delete a group by id
    question: How do I delete a Confluence group using its id?
  - id: atlassianGetgroupbyname
    intent: Get a group by name (older path form)
    question: Is there a deprecated lookup that returns group details from a name placed in the URL?
  - id: atlassianGetmembersbyqueryparam
    intent: List group members by group name
    question: Who are the members of a Confluence group I know by name?
  phrasing_ops: 15
  slug: atlassian-group-api
- baseURL: https://api.atlassian.com
  baseurl_source: spec
  description: Manage groups within an organization.
  name: Atlassian Groups API
  phrasing_intents:
  - id: getOrganizationGroups
    intent: List the groups in an Atlassian organization
    question: Which groups exist in my Atlassian organization?
  - id: atlassianRemovegroup
    intent: Delete a Jira group
    question: Can I delete a Jira group and move its permissions to another group?
  - id: atlassianGetgroup
    intent: Get a Jira group's members (deprecated)
    question: Is there an older Jira call that returns a group along with its users?
  - id: atlassianCreategroup
    intent: Create a Jira group
    question: How do I create a new user group in Jira?
  - id: atlassianBulkgetgroups
    intent: Bulk look up Jira groups
    question: Can I fetch several Jira groups at once by their IDs or names?
  - id: atlassianGetusersfromgroup
    intent: List the members of a Jira group
    question: Who are all the users in a given Jira group?
  - id: atlassianRemoveuserfromgroup
    intent: Remove a user from a Jira group
    question: Can I take a user out of a Jira group without deactivating them?
  - id: atlassianAddusertogroup
    intent: Add a user to a Jira group
    question: How do I put a user into a Jira group?
  phrasing_ops: 9
  slug: atlassian-groups-api
- baseURL: //your-domain.atlassian.net
  baseurl_source: spec
  conformant_ops: 1
  description: The Inline Tasks API from Atlassian — 2 operation(s) for inline tasks.
  name: Atlassian Inline Tasks API
  phrasing_intents:
  - id: atlassianSearchtasks
    intent: Search Confluence inline tasks
    question: Which Confluence tasks are assigned to me and still incomplete?
  - id: atlassianGettaskbyid
    intent: Get a Confluence inline task
    question: Can I look up one inline task by its global ID?
  - id: atlassianUpdatetaskbyid
    intent: Complete or reopen a Confluence inline task
    question: How do I mark a Confluence task as complete?
  phrasing_ops: 3
  slug: atlassian-inline-tasks-api
- baseURL: https://your-domain.atlassian.net
  baseurl_source: spec
  conformant_ops: 1
  description: The Issue Attachments API from Atlassian — 7 operation(s) for issue attachments.
  name: Atlassian Issue Attachments API
  phrasing_intents:
  - id: atlassianGetattachmentcontent
    intent: Download an attachment's contents
    question: How do I download the actual file attached to a Jira issue?
  - id: atlassianGetattachmentmeta
    intent: Get Jira attachment settings
    question: Are attachments enabled in my Jira site?
  - id: atlassianGetattachmentthumbnail
    intent: Get an attachment's thumbnail image
    question: Can I get a small preview image of an issue attachment?
  - id: atlassianRemoveattachment
    intent: Delete an attachment from an issue
    question: How do I remove a file someone attached to a Jira issue?
  - id: atlassianGetattachment
    intent: Get an attachment's metadata
    question: Who uploaded an attachment and when, and how big is it?
  - id: atlassianExpandattachmentforhumans
    intent: List a ZIP attachment's contents, human-readable
    question: What files are inside a ZIP attached to an issue, with readable sizes?
  - id: atlassianExpandattachmentformachines
    intent: List a ZIP attachment's contents as raw data
    question: Is there a raw, machine-oriented listing of files inside a ZIP attachment?
  - id: atlassianAddattachment
    intent: Attach files to a Jira issue
    question: How do I upload a file to a Jira issue?
  phrasing_ops: 8
  slug: atlassian-issue-attachments-api
- baseURL: https://your-domain.atlassian.net
  baseurl_source: spec
  description: The Issue Comment Properties API from Atlassian — 2 operation(s) for issue comment properties.
  name: Atlassian Issue Comment Properties API
  phrasing_intents:
  - id: atlassianGetcommentpropertykeys
    intent: List the property keys on a comment
    question: What custom properties are stored on a particular issue comment?
  - id: atlassianDeletecommentproperty
    intent: Delete a property from a comment
    question: How do I remove stored data from an issue comment?
  - id: atlassianGetcommentproperty
    intent: Get the value of a comment property
    question: What value is saved in a specific property on a comment?
  - id: atlassianSetcommentproperty
    intent: Set a property on a comment
    question: How do I store custom JSON data on an issue comment?
  phrasing_ops: 4
  slug: atlassian-issue-comment-properties-api
- baseURL: https://your-domain.atlassian.net
  baseurl_source: spec
  description: The Issue Comments API from Atlassian — 3 operation(s) for issue comments.
  name: Atlassian Issue Comments API
  phrasing_intents:
  - id: atlassianGetcommentsbyids
    intent: Fetch Jira comments by a list of ids
    question: Can I fetch a batch of Jira comments when I already know their ids?
  - id: atlassianGetcomments
    intent: List the comments on a Jira issue
    question: What comments have been left on this Jira issue?
  - id: atlassianAddcomment
    intent: Add a comment to a Jira issue
    question: How do I post a comment on a Jira issue?
  - id: atlassianDeletecomment
    intent: Delete a comment from a Jira issue
    question: How do I delete a comment from a Jira issue?
  - id: atlassianGetcomment
    intent: Get one comment on a Jira issue
    question: How do I read a single comment on a Jira issue by its id?
  - id: atlassianUpdatecomment
    intent: Edit a comment on a Jira issue
    question: How do I edit a comment I already posted on a Jira issue?
  phrasing_ops: 6
  slug: atlassian-issue-comments-api
- baseURL: https://your-domain.atlassian.net
  baseurl_source: spec
  description: The Issue Custom Field Configuration (Apps) API from Atlassian — 1 operation(s) for issue custom field configuration (apps).
  name: Atlassian Issue Custom Field Configuration (Apps) API
  phrasing_intents:
  - id: atlassianGetcustomfieldconfiguration
    intent: Get Forge custom field configurations
    question: What configuration does my Forge app's custom field have per context?
  - id: atlassianUpdatecustomfieldconfiguration
    intent: Update Forge custom field configurations
    question: How does my Forge app update its custom field's context configuration?
  phrasing_ops: 2
  slug: atlassian-issue-custom-field-configuration-apps-api
- baseURL: https://your-domain.atlassian.net
  baseurl_source: spec
  description: The Issue Custom Field Contexts API from Atlassian — 10 operation(s) for issue custom field contexts.
  name: Atlassian Issue Custom Field Contexts API
  phrasing_intents:
  - id: atlassianGetcontextsforfield
    intent: List the contexts of a custom field
    question: Which contexts are configured for a particular custom field?
  - id: atlassianCreatecustomfieldcontext
    intent: Create a context for a custom field
    question: How do I scope a custom field to certain projects and issue types?
  - id: atlassianGetdefaultvalues
    intent: Get a custom field's default values per context
    question: What default value does a custom field fill in for each context?
  - id: atlassianSetdefaultvalues
    intent: Set default values for custom field contexts
    question: How do I set the default value a custom field gets in new issues?
  - id: atlassianGetissuetypemappingsforcontexts
    intent: List issue types mapped to a field's contexts
    question: Which issue types does each context of a custom field cover?
  - id: atlassianGetcustomfieldcontextsforprojectsandissuetypes
    intent: Find which field context applies to project/type pairs
    question: Which context of a custom field applies to a given project and issue type combination?
  - id: atlassianGetprojectcontextmapping
    intent: List projects mapped to a field's contexts
    question: Which projects use each context of a custom field?
  - id: atlassianDeletecustomfieldcontext
    intent: Delete a custom field context
    question: How do I delete a context from a custom field?
  phrasing_ops: 13
  slug: atlassian-issue-custom-field-contexts-api
- baseURL: https://your-domain.atlassian.net
  baseurl_source: spec
  description: The Issue Custom Field Options API from Atlassian — 4 operation(s) for issue custom field options.
  name: Atlassian Issue Custom Field Options API
  phrasing_intents:
  - id: atlassianGetcustomfieldoption
    intent: Get a custom field option by ID
    question: What value does a given select list option ID hold?
  - id: atlassianGetoptionsforcontext
    intent: List a custom field's options in a context
    question: Which dropdown options does a custom field offer in a particular context?
  - id: atlassianCreatecustomfieldoption
    intent: Add new options to a custom select field
    question: Can I add new choices, including cascading ones, to a select field?
  - id: atlassianUpdatecustomfieldoption
    intent: Edit existing custom field options
    question: How do I rename or disable existing options in a select field?
  - id: atlassianReordercustomfieldoptions
    intent: Reorder custom field options
    question: How do I move select options to the top or bottom of the list?
  - id: atlassianDeletecustomfieldoption
    intent: Delete a custom field option
    question: Can I delete a select option that still has cascading children?
  phrasing_ops: 6
  slug: atlassian-issue-custom-field-options-api
- baseURL: https://your-domain.atlassian.net
  baseurl_source: spec
  description: The Issue Custom Field Options (Apps) API from Atlassian — 5 operation(s) for issue custom field options (apps).
  name: Atlassian Issue Custom Field Options (Apps) API
  phrasing_intents:
  - id: atlassianGetallissuefieldoptions
    intent: List all options of an app's select-list field
    question: What options exist in my Connect app's select list issue field?
  - id: atlassianCreateissuefieldoption
    intent: Add an option to an app's select-list field
    question: How does my Connect app add a new choice to its select list issue field?
  - id: atlassianGetselectableissuefieldoptions
    intent: List options a user can select when editing
    question: Which app field options can the current user pick when editing an issue?
  - id: atlassianGetvisibleissuefieldoptions
    intent: List options a user can view
    question: Which app field options is the current user allowed to see, even if not select?
  - id: atlassianDeleteissuefieldoption
    intent: Delete an option from an app's select-list field
    question: How do I remove an option from my app's select list field?
  - id: atlassianGetissuefieldoption
    intent: Get one option of an app's select-list field
    question: How do I fetch a single app field option by id?
  - id: atlassianUpdateissuefieldoption
    intent: Update or upsert an app field option by id
    question: How do I change the label of an existing app field option?
  - id: atlassianReplaceissuefieldoption
    intent: Deselect an option on issues, optionally replacing it
    question: How do I swap one app field option for another across all issues?
  phrasing_ops: 8
  slug: atlassian-issue-custom-field-options-apps-api
- baseURL: https://your-domain.atlassian.net
  baseurl_source: spec
  description: The Issue Custom Field Values (Apps) API from Atlassian — 2 operation(s) for issue custom field values (apps).
  name: Atlassian Issue Custom Field Values (Apps) API
  phrasing_intents:
  - id: atlassianUpdatemultiplecustomfieldvalues
    intent: Update several app custom fields across issues
    question: Can my app set values for multiple custom fields on many issues in one request?
  - id: atlassianUpdatecustomfieldvalue
    intent: Update one app custom field on issues
    question: How does my app set the value of its single custom field on a few issues?
  phrasing_ops: 2
  slug: atlassian-issue-custom-field-values-apps-api
- baseURL: https://your-domain.atlassian.net
  baseurl_source: spec
  description: The Issue Field Configurations API from Atlassian — 9 operation(s) for issue field configurations.
  name: Atlassian Issue Field Configurations API
  phrasing_intents:
  - id: atlassianGetallfieldconfigurations
    intent: List field configurations
    question: What field configurations exist in my Jira site?
  - id: atlassianCreatefieldconfiguration
    intent: Create a field configuration
    question: How do I create a new field configuration for a classic project?
  - id: atlassianDeletefieldconfiguration
    intent: Delete a field configuration
    question: How do I remove a field configuration we no longer need?
  - id: atlassianUpdatefieldconfiguration
    intent: Rename or redescribe a field configuration
    question: Can I rename an existing field configuration?
  - id: atlassianGetfieldconfigurationitems
    intent: List fields in a field configuration
    question: Which fields are required or hidden in a particular field configuration?
  - id: atlassianUpdatefieldconfigurationitems
    intent: Change field settings in a field configuration
    question: How do I make a field required or hidden in a field configuration?
  - id: atlassianGetallfieldconfigurationschemes
    intent: List field configuration schemes
    question: What field configuration schemes are set up for classic projects?
  - id: atlassianCreatefieldconfigurationscheme
    intent: Create a field configuration scheme
    question: How do I create a field configuration scheme for company-managed projects?
  phrasing_ops: 15
  slug: atlassian-issue-field-configurations-api
- baseURL: https://your-domain.atlassian.net
  baseurl_source: spec
  conformant_ops: 1
  description: The Issue Fields API from Atlassian — 8 operation(s) for issue fields.
  name: Atlassian Issue Fields API
  phrasing_intents:
  - id: atlassianGetfields
    intent: List all system and custom issue fields
    question: What fields, system and custom, exist on Jira issues in my site?
  - id: atlassianCreatecustomfield
    intent: Create a custom field
    question: How do I add a new custom field to Jira issues?
  - id: atlassianGetfieldspaginated
    intent: Search fields with filters and paging
    question: Can I search Jira fields by name and only get custom ones?
  - id: atlassianGettrashedfieldspaginated
    intent: List custom fields in the trash
    question: Which custom fields are sitting in the trash right now?
  - id: atlassianUpdatecustomfield
    intent: Update a custom field's name or searcher
    question: How do I rename an existing custom field?
  - id: atlassianGetcontextsforfielddeprecated
    intent: List a field's contexts (deprecated)
    question: Which contexts is a custom field used in, using the older contexts endpoint?
  - id: atlassianDeletecustomfield
    intent: Permanently delete a custom field
    question: How do I permanently delete a custom field, even if it's not in the trash?
  - id: atlassianRestorecustomfield
    intent: Restore a custom field from trash
    question: Can I bring back a custom field I moved to the trash?
  phrasing_ops: 9
  slug: atlassian-issue-fields-api
- baseURL: https://your-domain.atlassian.net
  baseurl_source: spec
  conformant_ops: 0
  description: The Issue Link Types API from Atlassian — 2 operation(s) for issue link types.
  name: Atlassian Issue Link Types API
  phrasing_intents:
  - id: atlassianGetissuelinktypes
    intent: List issue link types
    question: What kinds of links, like blocks or duplicates, can I create between issues?
  - id: atlassianCreateissuelinktype
    intent: Create an issue link type
    question: How do I add a new kind of relationship between Jira issues?
  - id: atlassianDeleteissuelinktype
    intent: Delete an issue link type
    question: How do I remove a link type we don't use anymore?
  - id: atlassianGetissuelinktype
    intent: Get an issue link type
    question: What are the inward and outward descriptions for one link type?
  - id: atlassianUpdateissuelinktype
    intent: Update an issue link type
    question: How do I rename an issue link type?
  phrasing_ops: 5
  slug: atlassian-issue-link-types-api
- baseURL: https://your-domain.atlassian.net
  baseurl_source: spec
  description: The Issue Links API from Atlassian — 2 operation(s) for issue links.
  name: Atlassian Issue Links API
  phrasing_intents:
  - id: atlassianLinkissues
    intent: Link two Jira issues
    question: How do I mark one Jira issue as blocking another?
  - id: atlassianDeleteissuelink
    intent: Delete an issue link
    question: How do I unlink two Jira issues?
  - id: atlassianGetissuelink
    intent: Get an issue link
    question: Which two issues does a specific issue link connect, and how?
  phrasing_ops: 3
  slug: atlassian-issue-links-api
- baseURL: https://your-domain.atlassian.net
  baseurl_source: spec
  description: The Issue Navigator Settings API from Atlassian — 1 operation(s) for issue navigator settings.
  name: Atlassian Issue Navigator Settings API
  phrasing_intents:
  - id: atlassianGetissuenavigatordefaultcolumns
    intent: Get the default issue navigator columns
    question: Which columns does everyone see by default in Jira issue search results?
  - id: atlassianSetissuenavigatordefaultcolumns
    intent: Set the default issue navigator columns
    question: How do I change the default columns shown in issue search for everyone?
  phrasing_ops: 2
  slug: atlassian-issue-navigator-settings-api
- baseURL: https://your-domain.atlassian.net
  baseurl_source: spec
  description: The Issue Notification Schemes API from Atlassian — 6 operation(s) for issue notification schemes.
  name: Atlassian Issue Notification Schemes API
  phrasing_intents:
  - id: atlassianGetnotificationschemes
    intent: List notification schemes
    question: Which notification schemes are set up in Jira?
  - id: atlassianCreatenotificationscheme
    intent: Create a notification scheme
    question: How do I create a new Jira notification scheme with its events?
  - id: atlassianGetnotificationschemetoprojectmappings
    intent: Find projects using notification schemes
    question: Which projects use a given notification scheme?
  - id: atlassianGetnotificationscheme
    intent: Get a notification scheme's events and recipients
    question: Who gets notified for each event in a notification scheme?
  - id: atlassianUpdatenotificationscheme
    intent: Rename or redescribe a notification scheme
    question: How do I rename a notification scheme?
  - id: atlassianAddnotifications
    intent: Add notifications to a scheme
    question: Can I add more event notifications to an existing scheme?
  - id: atlassianDeletenotificationscheme
    intent: Delete a notification scheme
    question: How do I remove a notification scheme we no longer need?
  - id: atlassianRemovenotificationfromnotificationscheme
    intent: Remove one notification from a scheme
    question: Can I drop a single notification from a scheme without deleting the scheme?
  phrasing_ops: 8
  slug: atlassian-issue-notification-schemes-api
- baseURL: https://your-domain.atlassian.net
  baseurl_source: spec
  description: The Issue Priorities API from Atlassian — 5 operation(s) for issue priorities.
  name: Atlassian Issue Priorities API
  phrasing_intents:
  - id: atlassianGetpriorities
    intent: List all Jira issue priorities
    question: What issue priorities are available in our Jira site?
  - id: atlassianCreatepriority
    intent: Create an issue priority
    question: How do I add a new priority level like Urgent to Jira?
  - id: atlassianSetdefaultpriority
    intent: Set the default issue priority
    question: Which priority do new issues get by default, and can I change it?
  - id: atlassianMovepriorities
    intent: Reorder issue priorities
    question: Can I change the order priorities appear in?
  - id: atlassianSearchpriorities
    intent: Search priorities by name, ID or project
    question: Which priorities are used by a specific project?
  - id: atlassianDeletepriority
    intent: Delete a priority and reassign its issues
    question: What happens to issues using a priority when I delete it?
  - id: atlassianGetpriority
    intent: Get an issue priority
    question: What color and icon does a specific priority use?
  - id: atlassianUpdatepriority
    intent: Update an issue priority
    question: How do I rename an existing priority or change its color?
  phrasing_ops: 8
  slug: atlassian-issue-priorities-api
- baseURL: https://your-domain.atlassian.net
  baseurl_source: spec
  description: The Issue Properties API from Atlassian — 5 operation(s) for issue properties.
  name: Atlassian Issue Properties API
  phrasing_intents:
  - id: atlassianBulksetissuespropertieslist
    intent: Set the same properties on many issues
    question: Can I apply the same list of custom properties to thousands of issues at once?
  - id: atlassianBulksetissuepropertiesbyissue
    intent: Set different properties on each of many issues
    question: Can I set a different property value per issue in a single request?
  - id: atlassianBulkdeleteissueproperty
    intent: Delete a property from many issues
    question: How do I remove one property from lots of issues at once?
  - id: atlassianBulksetissueproperty
    intent: Set one property's value across filtered issues
    question: Can I set one property on all issues that match a filter?
  - id: atlassianGetissuepropertykeys
    intent: List the property keys on an issue
    question: What custom properties are stored on a given ticket?
  - id: atlassianDeleteissueproperty
    intent: Delete a property from a single issue
    question: How do I remove one stored property from a ticket?
  - id: atlassianGetissueproperty
    intent: Get the value of an issue property
    question: What value is stored in a specific property on a ticket?
  - id: atlassianSetissueproperty
    intent: Set a property on a single issue
    question: How do I store custom JSON data against one ticket?
  phrasing_ops: 8
  slug: atlassian-issue-properties-api
- baseURL: https://your-domain.atlassian.net
  baseurl_source: spec
  description: The Issue Remote Links API from Atlassian — 2 operation(s) for issue remote links.
  name: Atlassian Issue Remote Links API
  phrasing_intents:
  - id: atlassianDeleteremoteissuelinkbyglobalid
    intent: Delete a remote link by its global ID
    question: How do I remove an external link from an issue when I only know its global ID?
  - id: atlassianGetremoteissuelinks
    intent: List the remote links on an issue
    question: What external items, like support tickets or docs, are linked to a Jira issue?
  - id: atlassianCreateorupdateremoteissuelink
    intent: Create or upsert a remote link on an issue
    question: How do I link an issue to a page or record in another system?
  - id: atlassianDeleteremoteissuelinkbyid
    intent: Delete a remote issue link by its link ID
    question: How do I delete one remote link from an issue using its link ID?
  - id: atlassianGetremoteissuelinkbyid
    intent: Get a remote issue link by its link ID
    question: What does a specific remote link on an issue point to?
  - id: atlassianUpdateremoteissuelink
    intent: Update a remote issue link by its link ID
    question: How do I change the target or relationship of an existing remote link?
  phrasing_ops: 6
  slug: atlassian-issue-remote-links-api
- baseURL: https://your-domain.atlassian.net
  baseurl_source: spec
  description: The Issue Resolutions API from Atlassian — 5 operation(s) for issue resolutions.
  name: Atlassian Issue Resolutions API
  phrasing_intents:
  - id: atlassianGetresolutions
    intent: List all Jira issue resolutions
    question: What resolution values can a Jira issue be closed with?
  - id: atlassianCreateresolution
    intent: Create a Jira issue resolution
    question: How do I add a new resolution such as Duplicate to Jira?
  - id: atlassianSetdefaultresolution
    intent: Set the default issue resolution
    question: Can I change which resolution Jira applies by default?
  - id: atlassianMoveresolutions
    intent: Reorder Jira issue resolutions
    question: Can I change the order resolutions appear in?
  - id: atlassianSearchresolutions
    intent: Search and page through resolutions
    question: Can I filter resolutions to only the default one?
  - id: atlassianDeleteresolution
    intent: Delete a resolution and reassign issues
    question: What happens to issues using a resolution when I delete it?
  - id: atlassianGetresolution
    intent: Get one Jira resolution
    question: What's the name and description of a particular resolution ID?
  - id: atlassianUpdateresolution
    intent: Rename or describe a resolution
    question: Can I rename an existing Jira resolution?
  phrasing_ops: 8
  slug: atlassian-issue-resolutions-api
- baseURL: https://your-domain.atlassian.net
  baseurl_source: spec
  conformant_ops: 1
  description: The Issue Search API from Atlassian — 4 operation(s) for issue search.
  name: Atlassian Issue Search API
  phrasing_intents:
  - id: atlassianGetissuepickerresource
    intent: Suggest issues as a user types
    question: How do I build an autocomplete that suggests Jira issues as someone types?
  - id: atlassianMatchissues
    intent: Check which issues match JQL queries
    question: Would these specific issues be returned by a given JQL filter?
  - id: atlassianSearchforissuesusingjql
    intent: Search issues with a short JQL query
    question: How do I search Jira issues with JQL in a simple GET request?
  - id: atlassianSearchforissuesusingjqlpost
    intent: Search issues with a long JQL query in the body
    question: What do I do when my JQL is too long to fit in a URL?
  - id: atlassianSearchforissuesids
    intent: Get only the ids of issues matching JQL
    question: Is there a faster search that returns just issue ids for a JQL query?
  phrasing_ops: 5
  slug: atlassian-issue-search-api
- baseURL: https://your-domain.atlassian.net
  baseurl_source: spec
  description: The Issue Security Level API from Atlassian — 2 operation(s) for issue security level.
  name: Atlassian Issue Security Level API
  phrasing_intents:
  - id: atlassianGetissuesecuritylevelmembers
    intent: List members of an issue security scheme's levels
    question: Who can see issues at each security level in this scheme?
  - id: atlassianGetissuesecuritylevel
    intent: Get an issue security level
    question: How do I look up the name and description of an issue security level?
  phrasing_ops: 2
  slug: atlassian-issue-security-level-api
- baseURL: https://your-domain.atlassian.net
  baseurl_source: spec
  description: The Issue Security Schemes API from Atlassian — 12 operation(s) for issue security schemes.
  name: Atlassian Issue Security Schemes API
  phrasing_intents:
  - id: atlassianGetissuesecurityschemes
    intent: List all issue security schemes
    question: Which issue security schemes exist on my Jira site?
  - id: atlassianCreateissuesecurityscheme
    intent: Create an issue security scheme
    question: How do I set up a new issue security scheme with its levels?
  - id: atlassianGetsecuritylevels
    intent: List issue security levels
    question: What security levels are defined across my issue security schemes?
  - id: atlassianSetdefaultlevels
    intent: Set default issue security levels for schemes
    question: How do I change which security level a scheme applies by default?
  - id: atlassianGetsecuritylevelmembers
    intent: List members of issue security levels
    question: Who can see issues at a particular security level?
  - id: atlassianSearchprojectsusingsecurityschemes
    intent: Find projects using issue security schemes
    question: Which projects are using a given issue security scheme?
  - id: atlassianAssociateschemestoprojects
    intent: Associate a security scheme with a project
    question: How do I switch a project to a different issue security scheme?
  - id: atlassianSearchsecurityschemes
    intent: Search issue security schemes with paging
    question: Can I search issue security schemes by ID or project, page by page?
  phrasing_ops: 16
  slug: atlassian-issue-security-schemes-api
- baseURL: https://api.bitbucket.org/2.0
  baseurl_source: spec
  description: The Issue Tracker API from Atlassian — 19 operation(s) for issue tracker.
  name: Atlassian Issue Tracker API
  phrasing_intents:
  - id: atlassianListComponents
    intent: List issue tracker components in a repository
    question: What components are defined in my Bitbucket repository's issue tracker?
  - id: atlassianGetAComponentForIssues
    intent: Get one issue tracker component
    question: How do I look up a single issue tracker component by its id?
  - id: atlassianListIssues
    intent: List issues in a repository's issue tracker
    question: Which issues are open in my repository's issue tracker?
  - id: atlassianCreateAnIssue
    intent: Create an issue in a repository
    question: How do I file a new bug in a repository's issue tracker?
  - id: atlassianExportIssues
    intent: Start an export of a repository's issues
    question: How do I export all the issues in a repo to a zip archive?
  - id: atlassianCheckIssueExportStatus
    intent: Check an issue export job and download its zip
    question: Is my repository issue export finished yet?
  - id: atlassianCheckIssueImportStatus
    intent: Check the status of an issue import
    question: Has my issue import into the repository started or finished?
  - id: atlassianImportIssues
    intent: Import issues from a zip, replacing existing ones
    question: How do I import an exported issue zip into a repository?
  phrasing_ops: 33
  slug: atlassian-issue-tracker-api
- baseURL: https://your-domain.atlassian.net
  baseurl_source: spec
  description: The Issue Type Properties API from Atlassian — 2 operation(s) for issue type properties.
  name: Atlassian Issue Type Properties API
  phrasing_intents:
  - id: atlassianGetissuetypepropertykeys
    intent: List property keys stored on an issue type
    question: What custom data keys has my app stored on this Jira issue type?
  - id: atlassianDeleteissuetypeproperty
    intent: Delete an issue type property
    question: How do I remove app data stored on an issue type?
  - id: atlassianGetissuetypeproperty
    intent: Get an issue type property's value
    question: How do I read data my app saved against an issue type?
  - id: atlassianSetissuetypeproperty
    intent: Set an issue type property
    question: How do I store custom data against a Jira issue type?
  phrasing_ops: 4
  slug: atlassian-issue-type-properties-api
- baseURL: https://your-domain.atlassian.net
  baseurl_source: spec
  description: The Issue Type Schemes API from Atlassian — 7 operation(s) for issue type schemes.
  name: Atlassian Issue Type Schemes API
  phrasing_intents:
  - id: atlassianGetallissuetypeschemes
    intent: List issue type schemes
    question: What issue type schemes exist for classic projects?
  - id: atlassianCreateissuetypescheme
    intent: Create an issue type scheme
    question: How do I create a new set of allowed issue types for projects?
  - id: atlassianGetissuetypeschemesmapping
    intent: List the issue types inside schemes
    question: Which issue types belong to each issue type scheme?
  - id: atlassianGetissuetypeschemeforprojects
    intent: Find the issue type scheme used by projects
    question: Which issue type scheme does a given project use?
  - id: atlassianAssignissuetypeschemetoproject
    intent: Assign an issue type scheme to a project
    question: How do I switch a project to a different issue type scheme?
  - id: atlassianDeleteissuetypescheme
    intent: Delete an issue type scheme
    question: What happens to projects when I delete their issue type scheme?
  - id: atlassianUpdateissuetypescheme
    intent: Update an issue type scheme
    question: How do I rename an issue type scheme?
  - id: atlassianAddissuetypestoissuetypescheme
    intent: Add issue types to a scheme
    question: How do I allow a new issue type in an existing scheme?
  phrasing_ops: 10
  slug: atlassian-issue-type-schemes-api
- baseURL: https://your-domain.atlassian.net
  baseurl_source: spec
  description: The Issue Type Screen Schemes API from Atlassian — 8 operation(s) for issue type screen schemes.
  name: Atlassian Issue Type Screen Schemes API
  phrasing_intents:
  - id: atlassianGetissuetypescreenschemes
    intent: List issue type screen schemes
    question: Which issue type screen schemes exist in my Jira site?
  - id: atlassianCreateissuetypescreenscheme
    intent: Create an issue type screen scheme
    question: How do I create a new issue type screen scheme in Jira?
  - id: atlassianGetissuetypescreenschememappings
    intent: List issue type to screen scheme mappings
    question: Which screen scheme is mapped to each issue type?
  - id: atlassianGetissuetypescreenschemeprojectassociations
    intent: Find which issue type screen scheme a project uses
    question: Which issue type screen scheme does my project use?
  - id: atlassianAssignissuetypescreenschemetoproject
    intent: Assign an issue type screen scheme to a project
    question: How do I switch a classic project to a different issue type screen scheme?
  - id: atlassianDeleteissuetypescreenscheme
    intent: Delete an issue type screen scheme
    question: How do I delete an unused issue type screen scheme?
  - id: atlassianUpdateissuetypescreenscheme
    intent: Rename or redescribe an issue type screen scheme
    question: How do I rename an issue type screen scheme?
  - id: atlassianAppendmappingsforissuetypescreenscheme
    intent: Add issue type mappings to a screen scheme
    question: How do I map an additional issue type to a screen scheme?
  phrasing_ops: 11
  slug: atlassian-issue-type-screen-schemes-api
- baseURL: https://your-domain.atlassian.net
  baseurl_source: spec
  description: The Issue Types API from Atlassian — 5 operation(s) for issue types.
  name: Atlassian Issue Types API
  phrasing_intents:
  - id: atlassianGetissuealltypes
    intent: List all issue types
    question: What issue types exist across my Jira site?
  - id: atlassianCreateissuetype
    intent: Create an issue type
    question: How do I add a new issue type like Incident to Jira?
  - id: atlassianGetissuetypesforproject
    intent: List the issue types in a project
    question: Which issue types can I create in a specific project?
  - id: atlassianDeleteissuetype
    intent: Delete an issue type
    question: What happens to existing issues when I delete an issue type?
  - id: atlassianGetissuetype
    intent: Get an issue type
    question: What are the details of one issue type, like its hierarchy level and icon?
  - id: atlassianUpdateissuetype
    intent: Update an issue type
    question: How do I rename an issue type?
  - id: atlassianGetalternativeissuetypes
    intent: List replacement issue types for an issue type
    question: Which issue types could replace one I'm about to delete?
  - id: atlassianCreateissuetypeavatar
    intent: Upload an avatar for an issue type
    question: How do I upload a custom icon image for an issue type?
  phrasing_ops: 8
  slug: atlassian-issue-types-api
- baseURL: https://your-domain.atlassian.net
  baseurl_source: spec
  description: The Issue Votes API from Atlassian — 1 operation(s) for issue votes.
  name: Atlassian Issue Votes API
  phrasing_intents:
  - id: atlassianRemovevote
    intent: Remove my vote from an issue
    question: How do I take back my vote on a Jira issue?
  - id: atlassianGetvotes
    intent: See votes on an issue
    question: How many votes does a Jira issue have and who voted?
  - id: atlassianAddvote
    intent: Vote for an issue
    question: How do I vote for a Jira issue I care about?
  phrasing_ops: 3
  slug: atlassian-issue-votes-api
- baseURL: https://your-domain.atlassian.net
  baseurl_source: spec
  description: The Issue Watchers API from Atlassian — 2 operation(s) for issue watchers.
  name: Atlassian Issue Watchers API
  phrasing_intents:
  - id: atlassianGetiswatchingissuebulk
    intent: Check which issues I'm watching
    question: Am I watching any of these Jira issues?
  - id: atlassianRemovewatcher
    intent: Stop a user watching an issue
    question: Can I remove someone from an issue's watcher list?
  - id: atlassianGetissuewatchers
    intent: List who is watching an issue
    question: Who is watching a particular Jira issue?
  - id: atlassianAddwatcher
    intent: Start watching an issue
    question: How do I add myself or a teammate as a watcher on a Jira issue?
  phrasing_ops: 4
  slug: atlassian-issue-watchers-api
- baseURL: https://your-domain.atlassian.net
  baseurl_source: spec
  description: The Issue Worklog Properties API from Atlassian — 2 operation(s) for issue worklog properties.
  name: Atlassian Issue Worklog Properties API
  phrasing_intents:
  - id: atlassianGetworklogpropertykeys
    intent: List property keys on a worklog
    question: What custom properties are stored on a worklog?
  - id: atlassianDeleteworklogproperty
    intent: Delete a worklog property
    question: How do I remove custom data from a worklog?
  - id: atlassianGetworklogproperty
    intent: Get a worklog property's value
    question: How do I read custom data I stored on a worklog?
  - id: atlassianSetworklogproperty
    intent: Store custom data on a worklog
    question: Can I attach custom JSON data to a worklog entry?
  phrasing_ops: 4
  slug: atlassian-issue-worklog-properties-api
- baseURL: https://your-domain.atlassian.net
  baseurl_source: spec
  description: The Issue Worklogs API from Atlassian — 5 operation(s) for issue worklogs.
  name: Atlassian Issue Worklogs API
  phrasing_intents:
  - id: atlassianGetissueworklog
    intent: List worklogs on an issue
    question: How do I see all the time logged against a Jira issue?
  - id: atlassianAddworklog
    intent: Log time on an issue
    question: How do I log hours worked on a Jira issue?
  - id: atlassianDeleteworklog
    intent: Delete a worklog
    question: How do I remove a time entry from a Jira issue?
  - id: atlassianGetworklog
    intent: Get one worklog on an issue
    question: How do I look up a single worklog entry on an issue?
  - id: atlassianUpdateworklog
    intent: Edit a worklog
    question: How do I correct the time on a worklog I already logged?
  - id: atlassianGetidsofworklogsdeletedsince
    intent: List worklogs deleted since a time
    question: Which worklogs were deleted after a certain date?
  - id: atlassianGetworklogsforids
    intent: Get worklog details for a list of ids
    question: How do I fetch full worklog details for a batch of worklog ids?
  - id: atlassianGetidsofworklogsmodifiedsince
    intent: List worklogs updated since a time
    question: Which worklogs were created or changed after a given date?
  phrasing_ops: 8
  slug: atlassian-issue-worklogs-api
- baseURL: https://your-domain.atlassian.net
  baseurl_source: spec
  description: The Issues API from Atlassian — 32 operation(s) for issues.
  name: Atlassian Issues API
  phrasing_intents:
  - id: atlassianGetevents
    intent: List all Jira issue event types
    question: What issue events does Jira fire, like issue created or issue resolved?
  - id: atlassianCreateissue
    intent: Create a Jira issue or subtask
    question: How do I create a single new issue in Jira through the API?
  - id: atlassianArchiveissuesasync
    intent: Archive up to 100,000 issues matching a JQL query
    question: Can I archive every issue that matches a JQL search in one go?
  - id: atlassianArchiveissues
    intent: Archive up to 1,000 issues by ID or key
    question: Can an admin archive a specific list of issues by their keys?
  - id: atlassianCreateissues
    intent: Bulk create up to 50 issues
    question: Can I create many Jira issues in a single request?
  - id: atlassianGetcreateissuemeta
    intent: Get create-screen metadata across projects
    question: Which projects and issue types am I allowed to create issues in?
  - id: atlassianGetcreateissuemetaissuetypes
    intent: List creatable issue types for a project
    question: What issue types can I create in a given project?
  - id: atlassianGetcreateissuemetaissuetypeid
    intent: Get create fields for a project issue type
    question: Which fields are required when creating a particular issue type in a project?
  phrasing_ops: 20
  slug: atlassian-issues-api
- baseURL: https://your-domain.atlassian.net
  baseurl_source: spec
  description: The Jira Expressions API from Atlassian — 2 operation(s) for jira expressions.
  name: Atlassian Jira Expressions API
  phrasing_intents:
  - id: atlassianAnalyseexpression
    intent: Validate and type-check Jira expressions
    question: How do I check whether a Jira expression is syntactically valid before using it?
  - id: atlassianEvaluatejiraexpression
    intent: Evaluate a Jira expression
    question: How do I run a Jira expression and get its result?
  phrasing_ops: 2
  slug: atlassian-jira-expressions-api
- baseURL: https://your-domain.atlassian.net
  baseurl_source: spec
  description: The Jira Settings API from Atlassian — 4 operation(s) for jira settings.
  name: Atlassian Jira Settings API
  phrasing_intents:
  - id: atlassianGetapplicationproperty
    intent: Get Jira application properties
    question: What value is a particular Jira application property set to?
  - id: atlassianGetadvancedsettings
    intent: List Jira Advanced Settings
    question: Which properties appear on Jira's Advanced Settings page?
  - id: atlassianSetapplicationproperty
    intent: Change a Jira application property
    question: How do I change the clone prefix Jira adds to cloned issues?
  - id: atlassianGetconfiguration
    intent: Get Jira global feature settings
    question: Are subtasks and time tracking turned on in our Jira?
  phrasing_ops: 4
  slug: atlassian-jira-settings-api
- baseURL: https://your-domain.atlassian.net
  baseurl_source: spec
  description: The JQL API from Atlassian — 5 operation(s) for jql.
  name: Atlassian JQL API
  phrasing_intents:
  - id: atlassianGetautocomplete
    intent: Download JQL field and function reference
    question: Which fields, functions and reserved words can I use in a JQL query?
  - id: atlassianGetautocompletepost
    intent: Get JQL reference data scoped to projects
    question: Can I get JQL field reference data limited to the fields used in certain projects?
  - id: atlassianGetfieldautocompleteforquerystring
    intent: Suggest values for a JQL field
    question: What values can I type after a field name like status or assignee in JQL?
  - id: atlassianParsejqlqueries
    intent: Parse and validate JQL queries
    question: Is my JQL query syntactically valid before I run it?
  - id: atlassianMigratequeries
    intent: Convert usernames in JQL to account IDs
    question: My saved JQL filters use usernames; how do I rewrite them with account IDs for GDPR?
  - id: atlassianSanitisejqlqueries
    intent: Sanitize JQL to hide restricted details
    question: Can I strip project names a user can't see from a JQL query before showing it to them?
  phrasing_ops: 6
  slug: atlassian-jql-api
- baseURL: https://your-domain.atlassian.net
  baseurl_source: spec
  description: The JQL Functions (Apps) API from Atlassian — 1 operation(s) for jql functions (apps).
  name: Atlassian JQL Functions (Apps) API
  phrasing_intents:
  - id: atlassianGetprecomputations
    intent: List an app's JQL function precomputations
    question: What precomputed values does my app's custom JQL function have, and when were they last used?
  - id: atlassianUpdateprecomputations
    intent: Update an app's JQL function precomputations
    question: How does a Forge or Connect app refresh the precomputed value of its JQL function?
  phrasing_ops: 2
  slug: atlassian-jql-functions-apps-api
- baseURL: //your-domain.atlassian.net
  baseurl_source: spec
  description: The Label Info API from Atlassian — 1 operation(s) for label info.
  name: Atlassian Label Info API
  phrasing_intents:
  - id: atlassianGetalllabelcontent
    intent: Get a label and the content tagged with it
    question: Which Confluence pages and blog posts are tagged with a given label?
  phrasing_ops: 1
  slug: atlassian-label-info-api
- baseURL: https://your-domain.atlassian.net
  baseurl_source: spec
  description: The Labels API from Atlassian — 3 operation(s) for labels.
  name: Atlassian Labels API
  phrasing_intents:
  - id: atlassianGetalllabels
    intent: List all issue labels
    question: What labels are in use across our Jira issues?
  phrasing_ops: 1
  slug: atlassian-labels-api
- baseURL: https://your-domain.atlassian.net
  baseurl_source: spec
  description: The License Metrics API from Atlassian — 3 operation(s) for license metrics.
  name: Atlassian License Metrics API
  phrasing_intents:
  - id: atlassianGetlicense
    intent: Get the Jira instance's licensing details
    question: Which Jira products is our site licensed for?
  - id: atlassianGetapproximatelicensecount
    intent: Get the approximate user count across all licenses
    question: Roughly how many user accounts are counted against all of our Jira licenses?
  - id: atlassianGetapproximateapplicationlicensecount
    intent: Get the approximate user count for one product license
    question: How many users count against our Jira Service Management license specifically?
  phrasing_ops: 3
  slug: atlassian-license-metrics-api
- baseURL: //your-domain.atlassian.net
  baseurl_source: spec
  conformant_ops: 2
  description: The Long-Running Task API from Atlassian — 2 operation(s) for long-running task.
  name: Atlassian Long-Running Task API
  phrasing_intents:
  - id: atlassianGettasks
    intent: List running Confluence long tasks
    question: Which long-running jobs, like space exports, are running in Confluence right now?
  - id: atlassianGettask
    intent: Check progress of a long task
    question: How far along is my space export?
  phrasing_ops: 2
  slug: atlassian-long-running-task-api
- baseURL: https://your-domain.atlassian.net
  baseurl_source: spec
  description: The Myself API from Atlassian — 3 operation(s) for myself.
  name: Atlassian Myself API
  phrasing_intents:
  - id: atlassianRemovepreference
    intent: Delete one of my Jira preferences
    question: How do I reset a Jira preference back to its default?
  - id: atlassianGetpreference
    intent: Read one of my Jira preferences
    question: How do I read the value of one of my Jira user preferences?
  - id: atlassianSetpreference
    intent: Set one of my Jira preferences
    question: How do I create or change a personal preference in Jira?
  - id: atlassianDeletelocale
    intent: Reset my Jira locale (deprecated)
    question: How do I clear my Jira locale so it falls back to the default?
  - id: atlassianGetlocale
    intent: Get my Jira locale
    question: What language and locale is Jira using for me?
  - id: atlassianSetlocale
    intent: Set my Jira locale (deprecated)
    question: How do I change my Jira language through the older locale endpoint?
  - id: atlassianGetcurrentuser
    intent: Get my Jira user profile
    question: How do I find out who I'm authenticated as in Jira?
  phrasing_ops: 7
  slug: atlassian-myself-api
- baseURL: https://api.atlassian.com
  baseurl_source: spec
  description: Manage Atlassian organizations.
  name: Atlassian Organizations API
  phrasing_intents:
  - id: getOrganizations
    intent: List organizations my API key can access
    question: Which Atlassian organizations can my admin API key reach?
  - id: getOrganizationById
    intent: Get an organization's details
    question: What information is available about a single organization?
  phrasing_ops: 2
  slug: atlassian-organizations-api
- baseURL: https://your-domain.atlassian.net
  baseurl_source: spec
  description: The Permission Schemes API from Atlassian — 4 operation(s) for permission schemes.
  name: Atlassian Permission Schemes API
  phrasing_intents:
  - id: atlassianGetallpermissionschemes
    intent: List all permission schemes
    question: Which permission schemes are defined in my Jira site?
  - id: atlassianCreatepermissionscheme
    intent: Create a permission scheme
    question: How do I create a new Jira permission scheme?
  - id: atlassianDeletepermissionscheme
    intent: Delete a permission scheme
    question: How do I delete a permission scheme that's no longer used?
  - id: atlassianGetpermissionscheme
    intent: Get a permission scheme
    question: How do I look up a single permission scheme by id?
  - id: atlassianUpdatepermissionscheme
    intent: Update a permission scheme
    question: Will sending a permissions list overwrite all existing grants in the scheme?
  - id: atlassianGetpermissionschemegrants
    intent: List the grants in a permission scheme
    question: Who has which permission under this scheme?
  - id: atlassianCreatepermissiongrant
    intent: Add a permission grant to a scheme
    question: How do I give a group a permission inside a permission scheme?
  - id: atlassianDeletepermissionschemeentity
    intent: Remove a permission grant from a scheme
    question: How do I revoke one grant from a permission scheme?
  phrasing_ops: 9
  slug: atlassian-permission-schemes-api
- baseURL: https://your-domain.atlassian.net
  baseurl_source: spec
  description: The Permissions API from Atlassian — 17 operation(s) for permissions.
  name: Atlassian Permissions API
  phrasing_intents:
  - id: atlassianGetmypermissions
    intent: Check my own permissions
    question: Do I have permission to edit issues in a particular project?
  - id: atlassianGetallpermissions
    intent: List every permission Jira defines
    question: What global and project permissions exist in Jira, including app-added ones?
  - id: atlassianGetbulkpermissions
    intent: Bulk check a user's permissions
    question: Can I check several global and project permissions for a user in one call?
  - id: atlassianGetpermittedprojects
    intent: List projects where I hold given permissions
    question: In which projects am I allowed to create issues?
  phrasing_ops: 4
  slug: atlassian-permissions-api
- baseURL: https://api.bitbucket.org/2.0
  baseurl_source: spec
  description: The Pipelines API from Atlassian — 33 operation(s) for pipelines.
  name: Atlassian Pipelines API
  phrasing_intents:
  - id: atlassianGetdeploymentvariables
    intent: List a deployment environment's variables
    question: Which variables are set on a specific Bitbucket deployment environment like staging?
  - id: atlassianCreatedeploymentvariable
    intent: Add a variable to a deployment environment
    question: How do I add a secret variable to just my production deployment environment?
  - id: atlassianUpdatedeploymentvariable
    intent: Change a deployment environment variable
    question: Can I change the value of an existing variable on a deployment environment?
  - id: atlassianDeletedeploymentvariable
    intent: Delete a deployment environment variable
    question: Can I remove a variable from a single deployment environment without touching the repo variables?
  - id: atlassianGetpipelinesforrepository
    intent: List a repository's pipeline runs
    question: What pipelines have run recently in my Bitbucket repository?
  - id: atlassianCreatepipelineforrepository
    intent: Trigger a new pipeline run
    question: How do I kick off a Bitbucket pipeline run from the API?
  - id: atlassianGetrepositorypipelinecaches
    intent: List a repository's pipeline caches
    question: Which build caches does my repository's pipeline currently have stored?
  - id: atlassianDeleterepositorypipelinecaches
    intent: Delete all versions of a named cache
    question: Can I clear every version of a cache by its name, like the node cache?
  phrasing_ops: 58
  slug: atlassian-pipelines-api
- baseURL: https://api.atlassian.com
  baseurl_source: spec
  description: Manage organization-level policies.
  name: Atlassian Policies API
  phrasing_intents:
  - id: getOrganizationPolicies
    intent: List an organization's policies
    question: Which security and data residency policies are set up for my Atlassian organization?
  - id: getPolicyById
    intent: Get one organization policy
    question: How do I see the details of a single org policy?
  - id: updatePolicy
    intent: Update an organization policy
    question: How do I disable or rename an existing org policy?
  phrasing_ops: 3
  slug: atlassian-policies-api
- baseURL: https://your-domain.atlassian.net
  baseurl_source: spec
  description: The Project Avatars API from Atlassian — 4 operation(s) for project avatars.
  name: Atlassian Project Avatars API
  phrasing_intents:
  - id: atlassianUpdateprojectavatar
    intent: Set the avatar shown for a project
    question: How do I change which avatar is displayed for a Jira project?
  - id: atlassianDeleteprojectavatar
    intent: Delete a custom project avatar
    question: How do I delete a custom avatar I uploaded to a project?
  - id: atlassianCreateprojectavatar
    intent: Upload an avatar image to a project
    question: How do I upload a new image to use as a project avatar?
  - id: atlassianGetallprojectavatars
    intent: List a project's available avatars
    question: What avatars can I choose from for a project?
  phrasing_ops: 4
  slug: atlassian-project-avatars-api
- baseURL: https://your-domain.atlassian.net
  baseurl_source: spec
  description: The Project Categories API from Atlassian — 2 operation(s) for project categories.
  name: Atlassian Project Categories API
  phrasing_intents:
  - id: atlassianGetallprojectcategories
    intent: List all project categories
    question: What project categories have been set up in our Jira site?
  - id: atlassianCreateprojectcategory
    intent: Create a project category
    question: How do I add a new category to group related Jira projects?
  - id: atlassianRemoveprojectcategory
    intent: Delete a project category
    question: Can I delete a project category we no longer use?
  - id: atlassianGetprojectcategorybyid
    intent: Get a project category
    question: What's the name and description of a specific project category?
  - id: atlassianUpdateprojectcategory
    intent: Rename or redescribe a project category
    question: How do I rename an existing project category?
  phrasing_ops: 5
  slug: atlassian-project-categories-api
- baseURL: https://your-domain.atlassian.net
  baseurl_source: spec
  description: The Project Classification Levels API from Atlassian — 1 operation(s) for project classification levels.
  name: Atlassian Project Classification Levels API
  phrasing_intents:
  - id: atlassianRemovedefaultprojectclassification
    intent: Clear a project's default data classification
    question: Can I remove the default classification level from a Jira project?
  - id: atlassianGetdefaultprojectclassification
    intent: Get a project's default data classification
    question: What data classification level applies by default to issues in a Jira project?
  - id: atlassianUpdatedefaultprojectclassification
    intent: Set a project's default data classification
    question: How do I mark every new issue in a project as confidential by default?
  phrasing_ops: 3
  slug: atlassian-project-classification-levels-api
- baseURL: https://your-domain.atlassian.net
  baseurl_source: spec
  description: The Project Components API from Atlassian — 5 operation(s) for project components.
  name: Atlassian Project Components API
  phrasing_intents:
  - id: atlassianFindcomponentsforprojects
    intent: Search components across projects
    question: How do I find components across several Jira projects at once?
  - id: atlassianCreatecomponent
    intent: Create a project component
    question: How do I add a component to a Jira project?
  - id: atlassianDeletecomponent
    intent: Delete a project component
    question: How do I delete a component and move its issues to another component?
  - id: atlassianGetcomponent
    intent: Get a project component
    question: How do I look up a Jira component by id?
  - id: atlassianUpdatecomponent
    intent: Update a project component
    question: How do I change who leads a component?
  - id: atlassianGetcomponentrelatedissues
    intent: Count issues assigned to a component
    question: How many issues are filed under this component?
  - id: atlassianGetprojectcomponentspaginated
    intent: Page through a project's components
    question: How do I page through the components of one Jira project?
  - id: atlassianGetprojectcomponents
    intent: Get every component in a project, unpaginated
    question: Can I get all of a project's components in one unpaginated response?
  phrasing_ops: 8
  slug: atlassian-project-components-api
- baseURL: https://your-domain.atlassian.net
  baseurl_source: spec
  description: The Project Email API from Atlassian — 1 operation(s) for project email.
  name: Atlassian Project Email API
  phrasing_intents:
  - id: atlassianGetprojectemail
    intent: Get a project's sender email address
    question: Which email address does a Jira project send notifications from?
  - id: atlassianUpdateprojectemail
    intent: Set a project's sender email address
    question: How do I change the From address on a project's notification emails?
  phrasing_ops: 2
  slug: atlassian-project-email-api
- baseURL: https://your-domain.atlassian.net
  baseurl_source: spec
  description: The Project Features API from Atlassian — 2 operation(s) for project features.
  name: Atlassian Project Features API
  phrasing_intents:
  - id: atlassianGetfeaturesforproject
    intent: List a project's features
    question: Which features, like the backlog or sprints, are turned on in my project?
  - id: atlassianTogglefeatureforproject
    intent: Turn a project feature on or off
    question: How do I switch off a feature in one Jira project?
  phrasing_ops: 2
  slug: atlassian-project-features-api
- baseURL: https://your-domain.atlassian.net
  baseurl_source: spec
  description: The Project Key and Name Validation API from Atlassian — 3 operation(s) for project key and name validation.
  name: Atlassian Project Key and Name Validation API
  phrasing_intents:
  - id: atlassianValidateprojectkey
    intent: Check whether a project key is valid
    question: Is a Jira project key already taken?
  - id: atlassianGetvalidprojectkey
    intent: Get a valid project key suggestion
    question: Can Jira suggest an alternative project key if mine is taken?
  - id: atlassianGetvalidprojectname
    intent: Get a valid, unused project name
    question: Is a project name already in use in Jira?
  phrasing_ops: 3
  slug: atlassian-project-key-and-name-validation-api
- baseURL: https://your-domain.atlassian.net
  baseurl_source: spec
  description: The Project Permission Schemes API from Atlassian — 3 operation(s) for project permission schemes.
  name: Atlassian Project Permission Schemes API
  phrasing_intents:
  - id: atlassianGetprojectissuesecurityscheme
    intent: Get a project's issue security scheme
    question: Which issue security scheme controls who can see issues in a project?
  - id: atlassianGetassignedpermissionscheme
    intent: Get a project's permission scheme
    question: Which permission scheme is a project using?
  - id: atlassianAssignpermissionscheme
    intent: Assign a permission scheme to a project
    question: How do I switch a project to a different permission scheme?
  - id: atlassianGetsecuritylevelsforproject
    intent: List a project's issue security levels
    question: What security levels can I set on issues in a project?
  phrasing_ops: 4
  slug: atlassian-project-permission-schemes-api
- baseURL: https://your-domain.atlassian.net
  baseurl_source: spec
  description: The Project Properties API from Atlassian — 2 operation(s) for project properties.
  name: Atlassian Project Properties API
  phrasing_intents:
  - id: atlassianGetprojectpropertykeys
    intent: List property keys stored on a project
    question: What custom data keys are stored on this Jira project?
  - id: atlassianDeleteprojectproperty
    intent: Delete a project property
    question: How do I remove custom data stored on a Jira project?
  - id: atlassianGetprojectproperty
    intent: Get a project property's value
    question: How do I read custom data saved against a Jira project?
  - id: atlassianSetprojectproperty
    intent: Set a project property
    question: How do I store custom data on a Jira project?
  phrasing_ops: 4
  slug: atlassian-project-properties-api
- baseURL: https://your-domain.atlassian.net
  baseurl_source: spec
  description: The Project Role Actors API from Atlassian — 2 operation(s) for project role actors.
  name: Atlassian Project Role Actors API
  phrasing_intents:
  - id: atlassianDeleteactor
    intent: Remove a user or group from a project role
    question: How do I take a person out of a role in one project?
  - id: atlassianAddactorusers
    intent: Add users or groups to a project role
    question: How do I add someone to a project role without removing existing members?
  - id: atlassianSetactors
    intent: Replace all actors in a project role
    question: How do I overwrite everyone in a project's Developers role with a new list?
  - id: atlassianDeleteprojectroleactorsfromrole
    intent: Remove default actors from a project role
    question: How do I stop a user being a default role member in newly created projects?
  - id: atlassianGetprojectroleactorsforrole
    intent: List a project role's default actors
    question: Who gets added to a role by default when new projects are created?
  - id: atlassianAddprojectroleactorstorole
    intent: Add default actors to a project role
    question: How do I make a group a default member of a role for new projects?
  phrasing_ops: 6
  slug: atlassian-project-role-actors-api
- baseURL: https://your-domain.atlassian.net
  baseurl_source: spec
  description: The Project Roles API from Atlassian — 5 operation(s) for project roles.
  name: Atlassian Project Roles API
  phrasing_intents:
  - id: atlassianGetprojectroles
    intent: List the roles for a project
    question: Which project roles exist in a given Jira project?
  - id: atlassianGetprojectrole
    intent: See who holds a role in a project
    question: Who are the actors in a specific role on a project?
  - id: atlassianGetprojectroledetails
    intent: Get project role details for a project
    question: Which project roles am I a member of in a given project?
  - id: atlassianGetallprojectroles
    intent: List all project roles site-wide
    question: What project roles are defined across the whole Jira site?
  - id: atlassianCreateprojectrole
    intent: Create a new project role
    question: How do I add a new project role to Jira?
  - id: atlassianDeleteprojectrole
    intent: Delete a project role
    question: How do I delete a project role that's still in use?
  - id: atlassianGetprojectrolebyid
    intent: Get a project role and its default actors
    question: Who are the default actors on a given project role?
  - id: atlassianPartialupdateprojectrole
    intent: Change only a project role's name or description
    question: Can I rename a project role without touching its description?
  phrasing_ops: 9
  slug: atlassian-project-roles-api
- baseURL: https://your-domain.atlassian.net
  baseurl_source: spec
  description: The Project Types API from Atlassian — 4 operation(s) for project types.
  name: Atlassian Project Types API
  phrasing_intents:
  - id: atlassianGetallprojecttypes
    intent: List every Jira project type
    question: What project types exist in Jira, licensed or not?
  - id: atlassianGetallaccessibleprojecttypes
    intent: List licensed project types
    question: Which project types does my Jira site actually have a license for?
  - id: atlassianGetprojecttypebykey
    intent: Get a project type by key
    question: What are the details of the software project type?
  - id: atlassianGetaccessibleprojecttypebykey
    intent: Check if I can access a project type
    question: Is a particular project type available to me on this site?
  phrasing_ops: 4
  slug: atlassian-project-types-api
- baseURL: https://your-domain.atlassian.net
  baseurl_source: spec
  description: The Project Versions API from Atlassian — 11 operation(s) for project versions.
  name: Atlassian Project Versions API
  phrasing_intents:
  - id: atlassianGetprojectversionspaginated
    intent: Page through a Jira project's versions
    question: How do I page through the releases of a large Jira project?
  - id: atlassianGetprojectversions
    intent: Get every version in a project, unpaginated
    question: Can I get the full list of a Jira project's versions in one response?
  - id: atlassianCreateversion
    intent: Create a project version
    question: How do I add a new release version to a Jira project?
  - id: atlassianDeleteversion
    intent: Delete a version (deprecated endpoint)
    question: What's the older way to delete a Jira version and move its fix-version issues?
  - id: atlassianGetversion
    intent: Get a project version
    question: How do I look up one Jira version by its id?
  - id: atlassianUpdateversion
    intent: Update a project version
    question: How do I mark a Jira version as released?
  - id: atlassianMergeversions
    intent: Merge one version into another
    question: How do I merge two duplicate Jira versions into one?
  - id: atlassianMoveversion
    intent: Reorder a version within its project
    question: How do I change the display order of versions in a Jira project?
  phrasing_ops: 15
  slug: atlassian-project-versions-api
- baseURL: https://api.bitbucket.org/2.0
  baseurl_source: spec
  description: The Projects API from Atlassian — 22 operation(s) for projects.
  name: Atlassian Projects API
  phrasing_intents:
  - id: atlassianCreateAProjectInAWorkspace
    intent: Create a project in a Bitbucket workspace
    question: How do I group Bitbucket repositories under a new project in my workspace?
  - id: atlassianDeleteAProjectForAWorkspace
    intent: Delete a Bitbucket workspace project
    question: Why can't I delete a Bitbucket project that still has repositories in it?
  - id: atlassianUpdateAProjectForAWorkspace
    intent: Update or create a Bitbucket workspace project by key
    question: Can I rename an existing Bitbucket project or change its description?
  - id: atlassianListTheDefaultReviewersInAProject
    intent: List a Bitbucket project's default reviewers
    question: Who gets added automatically as a reviewer on pull requests in this Bitbucket project?
  - id: atlassianRemoveTheSpecificUserFromTheProjectSDefaultReviewers
    intent: Remove a default reviewer from a Bitbucket project
    question: How do I stop someone being auto-added as a reviewer on a project's pull requests?
  - id: atlassianGetADefaultReviewer
    intent: Check whether a user is a project default reviewer
    question: Is a specific person already a default reviewer on my Bitbucket project?
  - id: atlassianAddTheSpecificUserAsADefaultReviewerForTheProject
    intent: Add a default reviewer to a Bitbucket project
    question: How do I make someone review every pull request across a Bitbucket project?
  - id: atlassianListExplicitGroupPermissionsForAProject
    intent: List group permissions on a Bitbucket project
    question: Which groups have explicit access to my Bitbucket project?
  phrasing_ops: 28
  slug: atlassian-projects-api
- baseURL: https://api.bitbucket.org/2.0
  baseurl_source: spec
  description: The Projects - Workspaces API from Atlassian — 1 operation(s) for projects - workspaces.
  name: Atlassian Projects - Workspaces API
  phrasing_intents:
  - id: atlassianGetAProjectForAWorkspace
    intent: Get a Bitbucket project in a workspace
    question: What are the details of a project in my Bitbucket workspace?
  phrasing_ops: 1
  slug: atlassian-projects-workspaces-api
- baseURL: https://api.bitbucket.org/2.0
  baseurl_source: spec
  description: The Properties API from Atlassian — 7 operation(s) for properties.
  name: Atlassian Properties API
  phrasing_intents:
  - id: atlassianUpdatecommithostedpropertyvalue
    intent: Store an app property on a commit
    question: How can my app attach its own metadata to a commit?
  - id: atlassianDeletecommithostedpropertyvalue
    intent: Delete an app property from a commit
    question: Can my app remove the metadata it stored on a commit?
  - id: atlassianGetcommithostedpropertyvalue
    intent: Read an app property stored on a commit
    question: Can my Bitbucket app read back data it stored against a specific commit?
  - id: atlassianUpdaterepositoryhostedpropertyvalue
    intent: Store an app property on a repository
    question: How does an app save its own configuration against a repository?
  - id: atlassianDeleterepositoryhostedpropertyvalue
    intent: Delete an app property from a repository
    question: Can my app delete the data it stored on a repository when it's uninstalled?
  - id: atlassianGetrepositoryhostedpropertyvalue
    intent: Read an app property stored on a repository
    question: Can my app look up settings it saved at the repository level?
  - id: atlassianUpdatepullrequesthostedpropertyvalue
    intent: Store an app property on a pull request
    question: How can an app tag a pull request with its own data, like a review score?
  - id: atlassianDeletepullrequesthostedpropertyvalue
    intent: Delete an app property from a pull request
    question: Can my app remove data it stored on a pull request?
  phrasing_ops: 12
  slug: atlassian-properties-api
- baseURL: https://api.bitbucket.org/2.0
  baseurl_source: spec
  description: The Pullrequests - Commit Statuses API from Atlassian — 1 operation(s) for pullrequests - commit statuses.
  name: Atlassian Pullrequests - Commit Statuses API
  phrasing_intents:
  - id: atlassianListCommitStatusesForAPullRequest
    intent: List build statuses for a pull request
    question: Have the builds passed on a Bitbucket pull request?
  phrasing_ops: 1
  slug: atlassian-pullrequests-commit-statuses-api
- baseURL: https://api.bitbucket.org/2.0
  baseurl_source: spec
  description: The Refs API from Atlassian — 5 operation(s) for refs.
  name: Atlassian Refs API
  phrasing_intents:
  - id: atlassianListBranchesAndTags
    intent: List all branches and tags together
    question: Can I get every branch and tag in a repository in one list?
  - id: atlassianListOpenBranches
    intent: List open branches in a repository
    question: What branches currently exist in this repository?
  - id: atlassianCreateABranch
    intent: Create a branch
    question: How do I create a new branch from a specific commit hash?
  - id: atlassianDeleteABranch
    intent: Delete a branch
    question: How do I delete a merged feature branch?
  - id: atlassianGetABranch
    intent: Get a branch
    question: What commit is a given branch pointing at right now?
  - id: atlassianListTags
    intent: List tags in a repository
    question: Which release tags exist in this repository?
  - id: atlassianCreateATag
    intent: Create a tag
    question: How do I tag a release commit in a Bitbucket repository?
  - id: atlassianDeleteATag
    intent: Delete a tag
    question: How do I remove a tag that was created by mistake?
  phrasing_ops: 9
  slug: atlassian-refs-api
- baseURL: //your-domain.atlassian.net
  baseurl_source: spec
  description: The Relation API from Atlassian — 3 operation(s) for relation.
  name: Atlassian Relation API
  phrasing_intents:
  - id: atlassianFindtargetfromsource
    intent: Find entities a source is related to
    question: Which pages has a user marked as favourite in Confluence?
  - id: atlassianGetrelationship
    intent: Check whether a relationship exists between two entities
    question: Has this user already favourited a specific Confluence page?
  - id: atlassianCreaterelationship
    intent: Create a relationship between two entities
    question: How do I favourite a Confluence page on behalf of a user?
  - id: atlassianDeleterelationship
    intent: Remove a relationship between two entities
    question: How do I unfavourite a page for a Confluence user?
  - id: atlassianFindsourcesfortarget
    intent: Find entities related to a target entity
    question: Which users have favourited this Confluence page?
  phrasing_ops: 5
  slug: atlassian-relation-api
- baseURL: https://api.bitbucket.org/2.0
  baseurl_source: spec
  description: The Reports - Commits API from Atlassian — 4 operation(s) for reports - commits.
  name: Atlassian Reports - Commits API
  phrasing_intents:
  - id: atlassianGetreportsforcommit
    intent: List the code insight reports on a commit
    question: What test, security or coverage reports are attached to a commit?
  - id: atlassianCreateorupdatereport
    intent: Create or update a report on a commit
    question: How do I publish a test or security scan result against a commit?
  - id: atlassianGetreport
    intent: Get one report on a commit
    question: What is the result of a particular report on a commit?
  - id: atlassianDeletereport
    intent: Delete a report from a commit
    question: How do I remove a stale insight report from a commit?
  - id: atlassianGetannotationsforreport
    intent: List the annotations in a commit report
    question: What individual findings does a commit report contain?
  - id: atlassianBulkcreateorupdateannotations
    intent: Bulk upload annotations to a commit report
    question: Can I upload many code findings to a report in one request?
  - id: atlassianGetannotation
    intent: Get one annotation from a commit report
    question: What are the details and severity of one specific annotation?
  - id: atlassianCreateorupdateannotation
    intent: Create or update one annotation in a report
    question: How do I flag a single line of code in a commit report?
  phrasing_ops: 9
  slug: atlassian-reports-commits-api
- baseURL: https://api.bitbucket.org/2.0
  baseurl_source: spec
  description: The Repositories API from Atlassian — 27 operation(s) for repositories.
  name: Atlassian Repositories API
  phrasing_intents:
  - id: atlassianListPublicRepositories
    intent: List all public Bitbucket repositories
    question: What public repositories exist across all of Bitbucket?
  - id: atlassianListRepositoriesInAWorkspace
    intent: List the repositories in a workspace
    question: Which repositories does my team's workspace own?
  - id: atlassianDeleteARepository
    intent: Delete a repository permanently
    question: Does deleting a repository also remove its forks?
  - id: atlassianGetARepository
    intent: Get a repository's details
    question: What is the main branch, language and privacy setting of a specific repo?
  - id: atlassianCreateARepository
    intent: Create a new repository
    question: How do I create a new Bitbucket repository under a project?
  - id: atlassianUpdateARepository
    intent: Update a repository's settings
    question: How do I rename a repository or change its description?
  - id: atlassianListRepositoryForks
    intent: List the forks of a repository
    question: Who has forked a particular repository?
  - id: atlassianForkARepository
    intent: Fork a repository
    question: How do I fork a repo into a different workspace?
  phrasing_ops: 20
  slug: atlassian-repositories-api
- baseURL: https://api.bitbucket.org/2.0
  baseurl_source: spec
  description: The Repositories - Webhooks API from Atlassian — 2 operation(s) for repositories - webhooks.
  name: Atlassian Repositories - Webhooks API
  phrasing_intents:
  - id: atlassianListWebhooksForARepository
    intent: List a repository's webhooks
    question: Which webhooks are installed on my Bitbucket repository?
  - id: atlassianCreateAWebhookForARepository
    intent: Add a webhook to a repository
    question: How do I get notified at my URL whenever someone pushes to a repo?
  - id: atlassianDeleteAWebhookForARepository
    intent: Delete a repository webhook
    question: Can I remove a webhook I no longer use from a repository?
  - id: atlassianGetAWebhookForARepository
    intent: Get one repository webhook
    question: Which events and URL does a particular repository webhook use?
  - id: atlassianUpdateAWebhookForARepository
    intent: Edit a repository webhook
    question: Can I change a webhook's URL, events or secret without recreating it?
  phrasing_ops: 5
  slug: atlassian-repositories-webhooks-api
- baseURL: https://your-domain.atlassian.net
  baseurl_source: spec
  description: The Screen Schemes API from Atlassian — 2 operation(s) for screen schemes.
  name: Atlassian Screen Schemes API
  phrasing_intents:
  - id: atlassianGetscreenschemes
    intent: List screen schemes
    question: Which screen schemes exist for classic Jira projects?
  - id: atlassianCreatescreenscheme
    intent: Create a screen scheme
    question: How do I create a screen scheme mapping operations to screens?
  - id: atlassianDeletescreenscheme
    intent: Delete a screen scheme
    question: Why can't I delete a screen scheme that an issue type screen scheme uses?
  - id: atlassianUpdatescreenscheme
    intent: Update a screen scheme
    question: Can I change which screens a screen scheme uses?
  phrasing_ops: 4
  slug: atlassian-screen-schemes-api
- baseURL: https://your-domain.atlassian.net
  baseurl_source: spec
  description: The Screen Tab Fields API from Atlassian — 3 operation(s) for screen tab fields.
  name: Atlassian Screen Tab Fields API
  phrasing_intents:
  - id: atlassianGetallscreentabfields
    intent: List fields on a screen tab
    question: Which fields appear on a particular tab of a Jira screen?
  - id: atlassianAddscreentabfield
    intent: Add a field to a screen tab
    question: How do I put a custom field on a Jira screen tab?
  - id: atlassianRemovescreentabfield
    intent: Remove a field from a screen tab
    question: How do I take a field off a Jira screen tab?
  - id: atlassianMovescreentabfield
    intent: Reorder a field on a screen tab
    question: Can I move a field to the top of a screen tab?
  phrasing_ops: 4
  slug: atlassian-screen-tab-fields-api
- baseURL: https://your-domain.atlassian.net
  baseurl_source: spec
  description: The Screen Tabs API from Atlassian — 4 operation(s) for screen tabs.
  name: Atlassian Screen Tabs API
  phrasing_intents:
  - id: atlassianGetbulkscreentabs
    intent: List tabs across many screens
    question: How do I get the tabs for a batch of Jira screens in one call?
  - id: atlassianGetallscreentabs
    intent: List the tabs on one screen
    question: What tabs does a particular Jira screen have?
  - id: atlassianAddscreentab
    intent: Add a tab to a screen
    question: How do I add a new tab to a Jira screen?
  - id: atlassianDeletescreentab
    intent: Delete a screen tab
    question: How do I remove a tab from a Jira screen?
  - id: atlassianRenamescreentab
    intent: Rename a screen tab
    question: How do I rename an existing tab on a Jira screen?
  - id: atlassianMovescreentab
    intent: Reorder a tab on a screen
    question: How do I change the order of tabs on a Jira screen?
  phrasing_ops: 6
  slug: atlassian-screen-tabs-api
- baseURL: https://your-domain.atlassian.net
  baseurl_source: spec
  description: The Screens API from Atlassian — 5 operation(s) for screens.
  name: Atlassian Screens API
  phrasing_intents:
  - id: atlassianGetscreensforfield
    intent: List the screens a field appears on
    question: Which Jira screens is this custom field used on?
  - id: atlassianGetscreens
    intent: List or search screens
    question: What screens are configured in my Jira site?
  - id: atlassianCreatescreen
    intent: Create a screen
    question: How do I create a new Jira screen?
  - id: atlassianAddfieldtodefaultscreen
    intent: Add a field to the default screen
    question: How do I put a custom field on Jira's default screen?
  - id: atlassianDeletescreen
    intent: Delete a screen
    question: How do I delete a Jira screen I no longer need?
  - id: atlassianUpdatescreen
    intent: Rename or redescribe a screen
    question: How do I rename a Jira screen?
  - id: atlassianGetavailablescreenfields
    intent: List fields that can be added to a screen
    question: Which fields aren't on this screen yet and can be added?
  phrasing_ops: 7
  slug: atlassian-screens-api
- baseURL: https://api.bitbucket.org/2.0
  baseurl_source: spec
  description: The Search API from Atlassian — 6 operation(s) for search.
  name: Atlassian Search API
  phrasing_intents:
  - id: atlassianSearchteam
    intent: Search code in a team's repositories
    question: Can I search all of a Bitbucket team's repos for a code snippet?
  - id: atlassianSearchaccount
    intent: Search code in a user's repositories
    question: Can I grep a single Bitbucket user's repositories for some code?
  - id: atlassianSearchworkspace
    intent: Search code in a workspace
    question: How do I search code across every repository in a Bitbucket workspace?
  - id: atlassianSearchbycql
    intent: Search Confluence content with CQL
    question: How can I find Confluence pages using a CQL query?
  - id: atlassianSearchuser
    intent: Search Confluence users with CQL
    question: Can I find Confluence users with a user-specific CQL query?
  phrasing_ops: 5
  slug: atlassian-search-api
- baseURL: https://your-domain.atlassian.net
  baseurl_source: spec
  description: This resource provides information about the Jira instance.
  name: Atlassian Server Info API
  phrasing_intents:
  - id: atlassianGetserverinfo
    intent: Get Jira instance information
    question: What version and build is our Jira instance running?
  phrasing_ops: 1
  slug: atlassian-server-info-api
- baseURL: https://your-domain.atlassian.net
  baseurl_source: spec
  description: This resource represents a service registry. Use it to retrieve attributes related to a [service registry](https://support.atlassian.com/jira-service-management-cloud/docs/what-is-services/) in JSM.
  name: Atlassian Service Registry API
  phrasing_intents:
  - id: atlassianServiceregistryresourceServicesGet
    intent: Get attributes of service registries
    question: How does a Connect app read the attributes of registered services?
  phrasing_ops: 1
  slug: atlassian-service-registry-api
- baseURL: //your-domain.atlassian.net
  baseurl_source: spec
  conformant_ops: 2
  description: The Settings API from Atlassian — 5 operation(s) for settings.
  name: Atlassian Settings API
  phrasing_intents:
  - id: atlassianGetlookandfeelsettings
    intent: Get Confluence look and feel settings
    question: What colors and header styling does our Confluence site use?
  - id: atlassianUpdatelookandfeel
    intent: Choose global, custom or theme look for a space
    question: Can I switch a space to use its theme's look and feel instead of global settings?
  - id: atlassianUpdatelookandfeelsettings
    intent: Update custom look and feel styling
    question: How do I change the header, link and menu colors in Confluence?
  - id: atlassianResetlookandfeelsettings
    intent: Reset custom look and feel to defaults
    question: Can I wipe our custom Confluence styling back to the defaults?
  - id: atlassianSetlookandfeelsettings
    intent: Apply default or custom look and feel
    question: How do I turn on our custom look and feel for the whole site?
  - id: atlassianGetsysteminfo
    intent: Get Confluence Cloud system info
    question: What system details does our Confluence Cloud tenant report?
  phrasing_ops: 6
  slug: atlassian-settings-api
- baseURL: https://api.bitbucket.org/2.0
  baseurl_source: spec
  description: The Snippets API from Atlassian — 14 operation(s) for snippets.
  name: Atlassian Snippets API
  phrasing_intents:
  - id: atlassianListSnippets
    intent: List snippets I can access
    question: How do I see every Bitbucket snippet I have access to across my workspaces?
  - id: atlassianCreateASnippet
    intent: Create a snippet under my account
    question: How do I create a new code snippet under my own Bitbucket account?
  - id: atlassianListSnippetsInAWorkspace
    intent: List snippets owned by a workspace
    question: Which snippets does a specific workspace own?
  - id: atlassianCreateASnippetForAWorkspace
    intent: Create a snippet in a workspace
    question: How do I create a snippet that belongs to a team workspace rather than my account?
  - id: atlassianDeleteASnippet
    intent: Delete a snippet
    question: How do I permanently delete a snippet regardless of its revision?
  - id: atlassianGetASnippet
    intent: Get a snippet's current version
    question: How do I fetch the current contents and metadata of one snippet?
  - id: atlassianUpdateASnippet
    intent: Update a snippet's title or files
    question: How do I rename a snippet or add and remove its files?
  - id: atlassianListCommentsOnASnippet
    intent: List comments on a snippet
    question: How do I read all the comments people left on a snippet?
  phrasing_ops: 25
  slug: atlassian-snippets-api
- baseURL: https://api.bitbucket.org/2.0
  baseurl_source: spec
  description: The Source - Repositories API from Atlassian — 3 operation(s) for source - repositories.
  name: Atlassian Source - Repositories API
  phrasing_intents:
  - id: atlassianListCommitsThatModifiedAFile
    intent: List commits that changed a file
    question: Which commits touched a specific file in my Bitbucket repo, newest first?
  - id: atlassianGetTheRootDirectoryOfTheMainBranch
    intent: Browse the root folder of the main branch
    question: How do I see the top-level files of a repo's main branch without knowing its commit hash?
  - id: atlassianCreateACommitByUploadingAFile
    intent: Commit files by uploading them
    question: Can I commit a file to a Bitbucket repo without cloning it?
  - id: atlassianGetFileOrDirectoryContents
    intent: Read a file or directory at a revision
    question: How do I read the raw contents of a file at a given commit in Bitbucket?
  phrasing_ops: 4
  slug: atlassian-source-repositories-api
- baseURL: //your-domain.atlassian.net
  baseurl_source: spec
  conformant_ops: 1
  description: The Space API from Atlassian — 5 operation(s) for space.
  name: Atlassian Space API
  phrasing_intents:
  - id: atlassianGetspaces
    intent: List Confluence spaces
    question: Which Confluence spaces exist on my site?
  - id: atlassianCreatespace
    intent: Create a Confluence space
    question: How do I create a new team space in Confluence?
  - id: atlassianCreateprivatespace
    intent: Create a private Confluence space
    question: Can I make a Confluence space that only I can see?
  - id: atlassianGetspace
    intent: Get a Confluence space's details
    question: What are the name, description and permissions of a given space?
  - id: atlassianUpdatespace
    intent: Update a space's name, description or homepage
    question: How do I change a Confluence space's homepage?
  - id: atlassianDeletespace
    intent: Delete a Confluence space
    question: Is deleting a Confluence space immediate or a background task?
  - id: atlassianGetcontentforspace
    intent: List all content in a space
    question: What pages and blog posts live in a given space?
  - id: atlassianGetcontentbytypeforspace
    intent: List one type of content in a space
    question: Can I list only the blog posts in a Confluence space?
  phrasing_ops: 8
  slug: atlassian-space-api
- baseURL: //your-domain.atlassian.net
  baseurl_source: spec
  description: The Space Permissions API from Atlassian — 3 operation(s) for space permissions.
  name: Atlassian Space Permissions API
  phrasing_intents:
  - id: atlassianAddpermissiontospace
    intent: Grant a permission in a Confluence space
    question: How do I give a group edit rights in a Confluence space?
  - id: atlassianAddcustomcontentpermissions
    intent: Grant custom content permissions in a space
    question: How does an app grant permissions on its custom content type in a space?
  - id: atlassianRemovepermission
    intent: Remove a space permission
    question: How do I revoke someone's access to a Confluence space?
  phrasing_ops: 3
  slug: atlassian-space-permissions-api
- baseURL: //your-domain.atlassian.net
  baseurl_source: spec
  description: The Space Properties API from Atlassian — 2 operation(s) for space properties.
  name: Atlassian Space Properties API
  phrasing_intents:
  - id: atlassianGetspaceproperties
    intent: List a Confluence space's properties
    question: What key-value properties are stored on this Confluence space?
  - id: atlassianCreatespaceproperty
    intent: Create a space property with the key in the body
    question: How do I store a new key-value property on a Confluence space?
  - id: atlassianGetspaceproperty
    intent: Get one Confluence space property
    question: How do I read a single property value stored on a space?
  - id: atlassianUpdatespaceproperty
    intent: Update a space property's value
    question: How do I change the value of an existing space property?
  - id: atlassianCreatespacepropertyforkey
    intent: Create a space property with the key in the path
    question: Can I create a space property by putting its key in the URL instead of the body?
  - id: atlassianDeletespaceproperty
    intent: Delete a Confluence space property
    question: How do I remove a property from a Confluence space?
  phrasing_ops: 6
  slug: atlassian-space-properties-api
- baseURL: //your-domain.atlassian.net
  baseurl_source: spec
  description: The Space Settings API from Atlassian — 1 operation(s) for space settings.
  name: Atlassian Space Settings API
  phrasing_intents:
  - id: atlassianGetspacesettings
    intent: Get a Confluence space's settings
    question: Is route override enabled for this Confluence space?
  - id: atlassianUpdatespacesettings
    intent: Update a Confluence space's settings
    question: How do I turn route override on or off for a space?
  phrasing_ops: 2
  slug: atlassian-space-settings-api
- baseURL: https://api.bitbucket.org/2.0
  baseurl_source: spec
  description: The Ssh API from Atlassian — 3 operation(s) for ssh.
  name: Atlassian Ssh API
  phrasing_intents:
  - id: atlassianListSSHKeys
    intent: List a user's SSH keys
    question: Which SSH public keys are registered on a Bitbucket account?
  - id: atlassianAddANewSSHKey
    intent: Add an SSH key to a user account
    question: How do I register a new SSH public key on my Bitbucket account?
  - id: atlassianDeleteASSHKey
    intent: Delete an SSH key
    question: How do I revoke an SSH key from a lost laptop?
  - id: atlassianGetASSHKey
    intent: Get one SSH key
    question: What are the details of one specific SSH key on an account?
  - id: atlassianUpdateASSHKey
    intent: Update an SSH key's comment
    question: Can I change the label on an SSH key without re-adding it?
  phrasing_ops: 5
  slug: atlassian-ssh-api
- baseURL: https://your-domain.atlassian.net
  baseurl_source: spec
  description: The Status API from Atlassian — 11 operation(s) for status.
  name: Atlassian Status API
  phrasing_intents:
  - id: atlassianDeletestatusesbyid
    intent: Bulk delete statuses
    question: How do I delete Jira statuses I no longer need?
  - id: atlassianGetstatusesbyid
    intent: Get workflow statuses by id
    question: How do I look up several Jira statuses when I have their ids?
  - id: atlassianCreatestatuses
    intent: Bulk create statuses
    question: How do I add new workflow statuses to a project or globally?
  - id: atlassianUpdatestatuses
    intent: Bulk update statuses
    question: How do I rename or recategorize several Jira statuses at once?
  - id: atlassianSearch
    intent: Search statuses by name or project
    question: How do I find statuses whose name contains a word?
  phrasing_ops: 5
  slug: atlassian-status-api
- baseURL: https://your-domain.atlassian.net
  baseurl_source: spec
  description: The Tasks API from Atlassian — 5 operation(s) for tasks.
  name: Atlassian Tasks API
  phrasing_intents:
  - id: atlassianGettask
    intent: Check the status of a long-running task
    question: How do I check progress on a long-running Jira background task?
  - id: atlassianCanceltask
    intent: Cancel a long-running task
    question: How do I stop a Jira background task that's still running?
  phrasing_ops: 2
  slug: atlassian-tasks-api
- baseURL: //your-domain.atlassian.net
  baseurl_source: spec
  conformant_ops: 2
  description: The Template API from Atlassian — 4 operation(s) for template.
  name: Atlassian Template API
  phrasing_intents:
  - id: atlassianUpdatecontenttemplate
    intent: Update a Confluence content template
    question: How do I edit the body of an existing Confluence page template?
  - id: atlassianCreatecontenttemplate
    intent: Create a Confluence content template
    question: Can I create a reusable page template in a Confluence space?
  - id: atlassianGetblueprinttemplates
    intent: List blueprint templates
    question: Which blueprint templates are available in a Confluence space?
  - id: atlassianGetcontenttemplates
    intent: List content templates
    question: What custom page templates have been created in a space?
  - id: atlassianGetcontenttemplate
    intent: Get a content template
    question: What's in the body of a specific Confluence template?
  - id: atlassianRemovetemplate
    intent: Delete or revert a template
    question: What happens when I delete a modified blueprint template?
  phrasing_ops: 6
  slug: atlassian-template-api
- baseURL: //your-domain.atlassian.net
  baseurl_source: spec
  conformant_ops: 1
  description: The Themes API from Atlassian — 4 operation(s) for themes.
  name: Atlassian Themes API
  phrasing_intents:
  - id: atlassianGetthemes
    intent: List the installed Confluence themes
    question: Which themes are installed on our Confluence site besides the default?
  - id: atlassianGetglobaltheme
    intent: Get the site-wide theme
    question: What theme is applied globally across the whole site?
  - id: atlassianGettheme
    intent: Get a theme's details by key
    question: What is the name, description and icon of a particular theme?
  - id: atlassianGetspacetheme
    intent: Get the theme set on a space
    question: Which theme is a particular space using?
  - id: atlassianSetspacetheme
    intent: Apply a theme to a space
    question: How do I give one space a different theme from the rest of the site?
  - id: atlassianResetspacetheme
    intent: Reset a space to the global theme
    question: How do I make a space go back to the site's default look and feel?
  phrasing_ops: 6
  slug: atlassian-themes-api
- baseURL: https://your-domain.atlassian.net
  baseurl_source: spec
  description: The Time Tracking API from Atlassian — 3 operation(s) for time tracking.
  name: Atlassian Time Tracking API
  phrasing_intents:
  - id: atlassianGetselectedtimetrackingimplementation
    intent: Get the active time tracking provider
    question: Which time tracking provider is currently active on our site?
  - id: atlassianSelecttimetrackingimplementation
    intent: Switch the time tracking provider
    question: How do I switch time tracking to a Marketplace app?
  - id: atlassianGetavailabletimetrackingimplementations
    intent: List the available time tracking providers
    question: What time tracking providers are installed and available to choose from?
  - id: atlassianGetsharedtimetrackingconfiguration
    intent: Get the time tracking settings
    question: How many hours make a working day in our time tracking settings?
  - id: atlassianSetsharedtimetrackingconfiguration
    intent: Update the time tracking settings
    question: Can I change a working day to 7.5 hours for time tracking?
  phrasing_ops: 5
  slug: atlassian-time-tracking-api
- baseURL: https://your-domain.atlassian.net
  baseurl_source: spec
  description: The UI Modifications (Apps) API from Atlassian — 2 operation(s) for ui modifications (apps).
  name: Atlassian UI Modifications (Apps) API
  phrasing_intents:
  - id: atlassianGetuimodifications
    intent: List my Forge app's UI modifications
    question: Which UI modifications has my Forge app defined in Jira?
  - id: atlassianCreateuimodification
    intent: Create a UI modification
    question: How does a Forge app create a UI modification for Jira screens?
  - id: atlassianDeleteuimodification
    intent: Delete a UI modification
    question: How do I remove a UI modification from my Forge app?
  - id: atlassianUpdateuimodification
    intent: Update a UI modification
    question: How do I change the contexts or data of an existing UI modification?
  phrasing_ops: 4
  slug: atlassian-ui-modifications-apps-api
- baseURL: //your-domain.atlassian.net
  baseurl_source: spec
  description: The User Properties API from Atlassian — 4 operation(s) for user properties.
  name: Atlassian User Properties API
  phrasing_intents:
  - id: atlassianGetuserproperties
    intent: List a Confluence user's property keys
    question: Which properties has my app stored on a Confluence user?
  - id: atlassianGetuserproperty
    intent: Get a Confluence user property by key
    question: What value is stored in a particular Confluence user property?
  - id: atlassianUpdateuserproperty
    intent: Update a Confluence user property's value
    question: Can I change the value of an existing Confluence user property?
  - id: atlassianCreateuserproperty
    intent: Create a Confluence user property
    question: How do I store custom data on a Confluence user?
  - id: atlassianDeleteuserproperty
    intent: Delete a Confluence user property
    question: Can I remove a property from a Confluence user?
  - id: atlassianGetuserpropertykeys
    intent: List a Jira user's property keys
    question: Which custom properties are stored against a Jira user?
  - id: deleteRestApi3UserPropertiesByPropertyKey
    intent: Delete a Jira user property
    question: Can I remove a custom property from a Jira user?
  - id: getRestApi3UserPropertiesByPropertyKey
    intent: Get a Jira user property's value
    question: What value does a specific property hold on a Jira user?
  phrasing_ops: 9
  slug: atlassian-user-properties-api
- baseURL: https://your-domain.atlassian.net
  baseurl_source: spec
  description: The User Search API from Atlassian — 8 operation(s) for user search.
  name: Atlassian User Search API
  phrasing_intents:
  - id: atlassianFindbulkassignableusers
    intent: Find users assignable across several projects
    question: Who can be assigned issues in all of these Jira projects?
  - id: atlassianFindassignableusers
    intent: Find users assignable to an issue
    question: Who can I assign this particular issue to?
  - id: atlassianFinduserswithallpermissions
    intent: Find users holding specific permissions
    question: Which users have both edit and transition permission on a project?
  - id: atlassianFindusersforpicker
    intent: Search users for a picker with highlights
    question: How do I build a user autocomplete that highlights the matched text?
  - id: atlassianFindusers
    intent: Find active users by name, email or property
    question: Is there a Jira user with this email address?
  - id: atlassianFindusersbyquery
    intent: Find user details with a structured query
    question: Can I search users with a structured query such as is assignee of a project?
  - id: atlassianFinduserkeysbyquery
    intent: Find user keys with a structured query
    question: Can a structured user query return only account keys instead of full profiles?
  - id: atlassianFinduserswithbrowsepermission
    intent: Find users who can browse issues
    question: Who is able to view this issue?
  phrasing_ops: 8
  slug: atlassian-user-search-api
- baseURL: https://api.atlassian.com
  baseurl_source: spec
  description: Manage users within an organization.
  name: Atlassian Users API
  phrasing_intents:
  - id: getOrganizationUsers
    intent: List managed accounts in an organization
    question: Which user accounts does my Atlassian organization manage?
  - id: getDirectoryUsers
    intent: List users in an organization directory
    question: Who are the users in a specific directory of my organization?
  - id: getDirectoryUser
    intent: Get one user's details in a directory
    question: What details does the org directory hold for a single user account?
  - id: removeDirectoryUser
    intent: Remove a user from a directory
    question: How do I take someone out of a directory in my Atlassian organization?
  - id: getDirectoryUserCount
    intent: Count the users in a directory
    question: How many users are in one of my organization's directories?
  - id: inviteUsers
    intent: Invite people to an organization
    question: Can I invite several people to my organization by email at once?
  - id: suspendUser
    intent: Suspend a user's access in a directory
    question: How do I temporarily cut off a user's access without removing them?
  - id: restoreUser
    intent: Restore a suspended user's access
    question: How do I give a suspended user their access back?
  phrasing_ops: 37
  slug: atlassian-users-api
- baseURL: https://api.bitbucket.org/2.0
  baseurl_source: spec
  description: The Webhooks API from Atlassian — 9 operation(s) for webhooks.
  name: Atlassian Webhooks API
  phrasing_intents:
  - id: atlassianGetAWebhookResource
    intent: List Bitbucket webhook subject types
    question: What kinds of Bitbucket resources can I register webhooks on?
  - id: atlassianListSubscribableWebhookTypes
    intent: List webhook events for a subject type
    question: Which webhook events can a Bitbucket workspace emit?
  - id: atlassianDeletewebhookbyid
    intent: Delete my app's Jira webhooks by ID
    question: How do I unregister Jira webhooks my app created?
  - id: atlassianGetdynamicwebhooksforapp
    intent: List my app's Jira dynamic webhooks
    question: Which Jira webhooks has my app registered?
  - id: atlassianRegisterdynamicwebhooks
    intent: Register Jira dynamic webhooks
    question: How does my app subscribe to Jira issue events with a webhook?
  - id: atlassianGetfailedwebhooks
    intent: List recently failed webhook deliveries
    question: Which Jira webhooks failed to reach my app after all retries?
  - id: atlassianRefreshwebhooks
    intent: Extend the life of Jira webhooks
    question: Do Jira webhooks registered by API expire?
  phrasing_ops: 7
  slug: atlassian-webhooks-api
- baseURL: https://your-domain.atlassian.net
  baseurl_source: spec
  description: The Workflow Scheme Drafts API from Atlassian — 6 operation(s) for workflow scheme drafts.
  name: Atlassian Workflow Scheme Drafts API
  phrasing_intents:
  - id: atlassianCreateworkflowschemedraftfromparent
    intent: Create a draft from an active workflow scheme
    question: How do I start editing an active Jira workflow scheme without affecting projects yet?
  - id: atlassianDeleteworkflowschemedraft
    intent: Discard a workflow scheme draft
    question: How do I throw away unpublished changes to a workflow scheme?
  - id: atlassianGetworkflowschemedraft
    intent: Get the draft of a workflow scheme
    question: What does the pending draft of an active workflow scheme currently contain?
  - id: atlassianUpdateworkflowschemedraft
    intent: Update a workflow scheme draft
    question: Can I change the name, description or issue type mappings of a workflow scheme draft in one call?
  - id: atlassianDeletedraftdefaultworkflow
    intent: Reset a scheme draft's default to Jira workflow
    question: Can I revert the draft scheme's default workflow back to Jira's system workflow?
  - id: atlassianGetdraftdefaultworkflow
    intent: Get the default workflow in a scheme draft
    question: Which workflow will unmapped issue types use in the draft scheme?
  - id: atlassianUpdatedraftdefaultworkflow
    intent: Set the default workflow in a scheme draft
    question: How do I change the fallback workflow in a draft workflow scheme?
  - id: atlassianDeleteworkflowschemedraftissuetype
    intent: Unmap an issue type in a scheme draft
    question: Can I remove an issue type's specific workflow mapping from the draft scheme?
  phrasing_ops: 14
  slug: atlassian-workflow-scheme-drafts-api
- baseURL: https://your-domain.atlassian.net
  baseurl_source: spec
  description: The Workflow Scheme Project Associations API from Atlassian — 1 operation(s) for workflow scheme project associations.
  name: Atlassian Workflow Scheme Project Associations API
  phrasing_intents:
  - id: atlassianGetworkflowschemeprojectassociations
    intent: Find which workflow scheme projects use
    question: Which workflow scheme is a given project using?
  - id: atlassianAssignschemetoproject
    intent: Assign a workflow scheme to a project
    question: How do I switch a classic project to a different workflow scheme?
  phrasing_ops: 2
  slug: atlassian-workflow-scheme-project-associations-api
- baseURL: https://your-domain.atlassian.net
  baseurl_source: spec
  description: The Workflow Schemes API from Atlassian — 8 operation(s) for workflow schemes.
  name: Atlassian Workflow Schemes API
  phrasing_intents:
  - id: atlassianGetallworkflowschemes
    intent: List all workflow schemes
    question: What workflow schemes exist in my Jira site?
  - id: atlassianCreateworkflowscheme
    intent: Create a workflow scheme
    question: How do I create a new workflow scheme for my company-managed projects?
  - id: atlassianReadworkflowschemes
    intent: Look up workflow schemes by scheme or project IDs
    question: Which workflow scheme is a given set of projects using?
  - id: atlassianUpdateschemes
    intent: Update a workflow scheme immediately, without drafts
    question: Is there a way to change a team-managed project's workflow scheme with no draft step?
  - id: atlassianUpdateworkflowschememappings
    intent: Preview status mappings needed for a scheme change
    question: Which status mappings will I need to provide before changing a workflow scheme?
  - id: atlassianDeleteworkflowscheme
    intent: Delete an unused workflow scheme
    question: Can I delete a workflow scheme that a project is still using?
  - id: atlassianGetworkflowscheme
    intent: Get a workflow scheme
    question: What workflows and issue types are configured in one workflow scheme?
  - id: atlassianUpdateworkflowscheme
    intent: Edit a company-managed workflow scheme (draft if active)
    question: How do I rename a workflow scheme that projects are already using?
  phrasing_ops: 17
  slug: atlassian-workflow-schemes-api
- baseURL: https://your-domain.atlassian.net
  baseurl_source: spec
  description: The Workflow Status Categories API from Atlassian — 2 operation(s) for workflow status categories.
  name: Atlassian Workflow Status Categories API
  phrasing_intents:
  - id: atlassianGetstatuscategories
    intent: List Jira status categories
    question: What status categories, like To Do, In Progress and Done, does Jira use?
  - id: atlassianGetstatuscategory
    intent: Get one status category
    question: Which category does a given status category key like done refer to?
  phrasing_ops: 2
  slug: atlassian-workflow-status-categories-api
- baseURL: https://your-domain.atlassian.net
  baseurl_source: spec
  description: The Workflow Statuses API from Atlassian — 2 operation(s) for workflow statuses.
  name: Atlassian Workflow Statuses API
  phrasing_intents:
  - id: atlassianGetstatuses
    intent: List all workflow statuses
    question: What statuses are used by active Jira workflows?
  - id: atlassianGetstatus
    intent: Get a workflow status by ID or name
    question: Can I look up a status by its name instead of its ID?
  phrasing_ops: 2
  slug: atlassian-workflow-statuses-api
- baseURL: https://your-domain.atlassian.net
  baseurl_source: spec
  description: The Workflow Transition Properties API from Atlassian — 1 operation(s) for workflow transition properties.
  name: Atlassian Workflow Transition Properties API
  phrasing_intents:
  - id: atlassianDeleteworkflowtransitionproperty
    intent: Remove a property from a workflow transition
    question: How do I delete a property from a workflow transition?
  - id: atlassianGetworkflowtransitionproperties
    intent: List the properties on a workflow transition
    question: What properties are set on a transition in a workflow?
  - id: atlassianCreateworkflowtransitionproperty
    intent: Add a property to a workflow transition
    question: How do I add a new property to change how a workflow transition behaves?
  - id: atlassianUpdateworkflowtransitionproperty
    intent: Change a workflow transition property's value
    question: How do I change the value of an existing property on a workflow transition?
  phrasing_ops: 4
  slug: atlassian-workflow-transition-properties-api
- baseURL: https://your-domain.atlassian.net
  baseurl_source: spec
  description: The Workflow Transition Rules API from Atlassian — 2 operation(s) for workflow transition rules.
  name: Atlassian Workflow Transition Rules API
  phrasing_intents:
  - id: atlassianGetworkflowtransitionruleconfigurations
    intent: List workflows with transition rules
    question: Which workflows use my app's post functions or validators on transitions?
  - id: atlassianUpdateworkflowtransitionruleconfigurations
    intent: Update transition rule configurations
    question: How do I change the configuration of my app's conditions or post functions on a workflow?
  - id: atlassianDeleteworkflowtransitionruleconfigurations
    intent: Delete transition rules from workflows
    question: How do I remove my app's transition rules from workflows?
  phrasing_ops: 3
  slug: atlassian-workflow-transition-rules-api
- baseURL: https://your-domain.atlassian.net
  baseurl_source: spec
  description: The Workflows API from Atlassian — 9 operation(s) for workflows.
  name: Atlassian Workflows API
  phrasing_intents:
  - id: atlassianGetallworkflows
    intent: List all workflows (deprecated endpoint)
    question: Is there an older call that returns every Jira workflow in one unpaginated array?
  - id: atlassianCreateworkflow
    intent: Create a single company-managed workflow
    question: How do I create one Jira workflow with its statuses and transitions?
  - id: atlassianGetworkflowspaginated
    intent: Search published classic workflows
    question: How do I page through the published classic workflows in Jira?
  - id: atlassianDeleteinactiveworkflow
    intent: Delete an inactive workflow
    question: How do I delete a Jira workflow that's no longer used?
  - id: atlassianReadworkflows
    intent: Bulk get workflows and their statuses
    question: How do I fetch several workflows and their statuses at once by id or name?
  - id: atlassianWorkflowcapabilities
    intent: Get the rules and capabilities a workflow supports
    question: What transition rules and capabilities are available for a given workflow?
  - id: atlassianCreateworkflows
    intent: Bulk create workflows and statuses
    question: How do I create several workflows and their statuses in one request?
  - id: atlassianValidatecreateworkflows
    intent: Validate a bulk workflow create payload
    question: Can I check a bulk workflow creation payload for errors before submitting it?
  phrasing_ops: 10
  slug: atlassian-workflows-api
- baseURL: https://api.bitbucket.org/2.0
  baseurl_source: spec
  description: The Workspaces API from Atlassian — 27 operation(s) for workspaces.
  name: Atlassian Workspaces API
  phrasing_intents:
  - id: atlassianListWorkspacesForTheCurrentUser
    intent: List my workspace memberships and roles
    question: Which Bitbucket workspaces am I a member of and what's my highest role in each?
  - id: atlassianListWorkspacesForUser
    intent: List workspaces I can access
    question: What workspaces can I access?
  - id: atlassianGetAWorkspace
    intent: Get a workspace
    question: How do I fetch details about a Bitbucket workspace?
  - id: atlassianListUsersInAWorkspace
    intent: List members of a workspace
    question: Who are the members of a workspace?
  - id: atlassianGetUserMembershipForAWorkspace
    intent: Get one user's membership in a workspace
    question: Is a particular user a member of this workspace?
  - id: atlassianListUserPermissionsInAWorkspace
    intent: List members' permission levels in a workspace
    question: What permission level does each member have in a workspace?
  - id: atlassianListAllRepositoryPermissionsForAWorkspace
    intent: List repo permissions across a workspace
    question: Who has access to which repositories across my whole workspace?
  - id: atlassianListARepositoryPermissionsForAWorkspace
    intent: List user permissions on one repository
    question: Who can read or write a specific repository?
  phrasing_ops: 9
  slug: atlassian-workspaces-api
- baseURL: https://api.bitbucket.org/2.0
  baseurl_source: spec
  description: The Workspaces - Webhooks API from Atlassian — 2 operation(s) for workspaces - webhooks.
  name: Atlassian Workspaces - Webhooks API
  phrasing_intents:
  - id: atlassianListWebhooksForAWorkspace
    intent: List webhooks on a workspace
    question: Which webhooks are installed on our Bitbucket workspace?
  - id: atlassianCreateAWebhookForAWorkspace
    intent: Create a workspace webhook
    question: How do I get notified of events from every repository in a workspace?
  - id: atlassianDeleteAWebhookForAWorkspace
    intent: Delete a workspace webhook
    question: How do I stop a workspace webhook from firing permanently?
  - id: atlassianGetAWebhookForAWorkspace
    intent: Get a workspace webhook
    question: What URL and events is a specific workspace webhook subscribed to?
  - id: atlassianUpdateAWebhookForAWorkspace
    intent: Update a workspace webhook
    question: How do I change the URL or events of an existing workspace webhook?
  phrasing_ops: 5
  slug: atlassian-workspaces-webhooks-api
- baseURL: https://api.bitbucket.org/2.0
  baseurl_source: spec
  description: The GPG resource allows you to manage GPG keys.
  name: Atlassian GPG API
  phrasing_intents:
  - id: getUsersBySelectedUserGpgKeys
    intent: List a user's GPG keys
    question: Which GPG public keys are on a user's Bitbucket account?
  - id: postUsersBySelectedUserGpgKeys
    intent: Add a GPG public key to a user
    question: How do I add a new GPG public key to a user's account?
  - id: deleteUsersBySelectedUserGpgKeysByFingerprint
    intent: Delete a GPG key from a user
    question: How do I remove a GPG public key from a user's account?
  - id: getUsersBySelectedUserGpgKeysByFingerprint
    intent: Get one GPG key by fingerprint
    question: How do I look up a single GPG key on a user's account by fingerprint?
  phrasing_ops: 4
  slug: atlassian-gpg-api
- baseURL: https://api.bitbucket.org/2.0
  baseurl_source: spec
  description: Code insights provides reports, annotations, and metrics to help you and your team improve code quality in pull requests throughout the code review process. Some of the available code insights are sta
  name: Atlassian Reports API
  phrasing_intents:
  - id: getReportsForCommit
    intent: List reports attached to a commit
    question: Which security or quality reports are attached to a commit?
  - id: createOrUpdateReport
    intent: Create or update a report on a commit
    question: How do I attach a security scan report to a commit?
  - id: getReport
    intent: Get a report attached to a commit
    question: What title and details does a specific report on a commit have?
  - id: deleteReport
    intent: Delete a report from a commit
    question: Can I remove a report from a commit?
  - id: getAnnotationsForReport
    intent: List annotations on a report
    question: Which lines of code does a report highlight?
  - id: bulkCreateOrUpdateAnnotations
    intent: Upload many annotations to a report
    question: How do I bulk upload findings like vulnerabilities to a report?
  - id: getAnnotation
    intent: Get one annotation on a report
    question: What severity and summary does a specific report annotation have?
  - id: createOrUpdateAnnotation
    intent: Create or update one annotation on a report
    question: How do I mark a line of code as a vulnerability in a report?
  phrasing_ops: 9
  slug: atlassian-reports-api
- baseURL: https://api.bitbucket.org/2.0
  baseurl_source: spec
  description: Browse the source code in the repository and create new commits by uploading.
  name: Atlassian Source API
  phrasing_intents:
  - id: getRepositoriesByWorkspaceByRepoSlugFilehistoryByCommitByPath
    intent: List commits that touched a file
    question: Which commits changed a particular file in my repo?
  - id: getRepositoriesByWorkspaceByRepoSlugSrc
    intent: Open the root of the main branch
    question: How do I browse the root of my main branch?
  - id: postRepositoriesByWorkspaceByRepoSlugSrc
    intent: Upload a file to create a commit
    question: How do I upload a file to create a new commit?
  - id: getRepositoriesByWorkspaceByRepoSlugSrcByCommitByPath
    intent: Get a file or directory at a revision
    question: How do I read a file's contents at a specific commit?
  phrasing_ops: 4
  slug: atlassian-source-api
- baseURL: https://api.bitbucket.org/2.0
  baseurl_source: spec
  description: The Pull Requests API from Atlassian — 27 operation(s) for pull requests.
  name: Atlassian Pull Requests API
  phrasing_intents:
  - id: atlassianListPullRequestsForAUser
    intent: List pull requests authored by a user
    question: Can I see every pull request a particular teammate has opened across Bitbucket?
  - id: atlassianGetpullrequestsforcommit
    intent: Find the pull requests that contain a commit
    question: Which pull request was this commit reviewed in?
  - id: atlassianListDefaultReviewers
    intent: List a repository's default reviewers
    question: Who gets added automatically as a reviewer on new pull requests in this repo?
  - id: atlassianRemoveAUserFromTheDefaultReviewers
    intent: Remove a user from a repo's default reviewers
    question: Can I stop someone from being auto-added as a reviewer on this repository's pull requests?
  - id: atlassianGetADefaultReviewer
    intent: Check whether a user is a default reviewer
    question: Is a specific person already on the default reviewers list for my repository?
  - id: atlassianAddAUserToTheDefaultReviewers
    intent: Add a user to a repo's default reviewers
    question: How do I make someone a default reviewer so they're added to every new pull request?
  - id: atlassianListEffectiveDefaultReviewers
    intent: List effective default reviewers incl. project
    question: Which default reviewers actually apply to my repo once project-level reviewers are included?
  - id: atlassianListPullRequests
    intent: List pull requests on a repository
    question: What pull requests are currently open in this Bitbucket repository?
  phrasing_ops: 36
  slug: atlassian-pull-requests-api
arazzos:
- description: Create a Jira issue, assign it to a user, then read it back to confirm the assignee.
  name: Atlassian Jira Create and Assign Issue
  slug: atlassian-create-and-assign-issue-workflow
- description: Create a Confluence page, read its version, then publish an updated body.
  name: Atlassian Confluence Create and Update Page
  slug: atlassian-create-and-update-page-workflow
- description: Confirm a parent page, create a child page under it, then read the child back.
  name: Atlassian Confluence Create Child Page
  slug: atlassian-create-child-page-workflow
- description: Create a Jira issue, read it back, then add an opening comment.
  name: Atlassian Jira Create Issue and Comment
  slug: atlassian-create-issue-and-comment-workflow
- description: Create a Jira issue, list its available transitions, then move it to a new status.
  name: Atlassian Jira Create Issue and Transition
  slug: atlassian-create-issue-and-transition-workflow
- description: Create a Confluence page, tag it with a label, then read it back.
  name: Atlassian Confluence Create Page with Label
  slug: atlassian-create-page-with-label-workflow
- description: Create a Confluence page in a space and read it back to confirm it.
  name: Atlassian Confluence Create Page
  slug: atlassian-create-page-workflow
- description: Stand up a new Jira project and seed it with its first issue.
  name: Atlassian Jira Create Project and First Issue
  slug: atlassian-create-project-and-first-issue-workflow
- description: Create a Jira project and read it back to confirm its details.
  name: Atlassian Jira Create Project
  slug: atlassian-create-project-workflow
- description: Create a Confluence space, confirm it, then add a first page to it.
  name: Atlassian Confluence Create Space and Page
  slug: atlassian-create-space-and-page-workflow
- description: Read an issue, edit its summary and description, then confirm the changes.
  name: Atlassian Jira Edit Issue Fields
  slug: atlassian-edit-issue-fields-workflow
- description: Create a Confluence space, confirm it, then list the content it contains.
  name: Atlassian Confluence Create Space and Inventory Content
  slug: atlassian-inventory-space-content-workflow
- description: Read a Confluence page and then list the comments attached to it.
  name: Atlassian Confluence Page and Comments
  slug: atlassian-page-comments-workflow
- description: Search Confluence content with CQL and fetch the first matching result.
  name: Atlassian Confluence Search Content with CQL
  slug: atlassian-search-content-cql-workflow
- description: Run a JQL search and fetch the full detail of the first matching issue.
  name: Atlassian Jira Search Issues with JQL
  slug: atlassian-search-issues-jql-workflow
- description: List an issue's transitions, move it to a new status, then record why with a comment.
  name: Atlassian Jira Transition Issue with Comment
  slug: atlassian-transition-issue-with-comment-workflow
- description: Read an existing issue, comment on it, then transition it to a triaged status.
  name: Atlassian Jira Triage Issue
  slug: atlassian-triage-issue-workflow
artifact_total: 3565
asyncapis:
- description: ''
  name: Atlassian Webhooks
  slug: atlassian-webhooks
collections:
- collection_type: postman
  name: Atlassian Admin API
  slug: postman-atlassian-admin-api
- collection_type: postman
  name: atlassian-connect/1/app/module/
  slug: postman-atlassian-atlassian-connect-1-app-module--openapi-original
- collection_type: postman
  name: Atlassian hook events/
  slug: postman-atlassian-hook-events--openapi-original
- collection_type: postman
  name: Atlassian pullrequests/{selected user}/
  slug: postman-atlassian-pullrequests-selected-user--openapi-original
- collection_type: postman
  name: Atlassian repositories/
  slug: postman-atlassian-repositories--openapi-original
- collection_type: postman
  name: Atlassian Bit Bucket Workspaces API
  slug: postman-atlassian-rest-api-3-announcementbanner--openapi-original
- collection_type: postman
  name: Atlassian rest/api/3/app/
  slug: postman-atlassian-rest-api-3-app--openapi-original
- collection_type: postman
  name: Atlassian rest/api/3/application-properties/
  slug: postman-atlassian-rest-api-3-application-properties--openapi-original
- collection_type: postman
  name: Atlassian rest/api/3/applicationrole/
  slug: postman-atlassian-rest-api-3-applicationrole--openapi-original
- collection_type: postman
  name: Atlassian rest/api/3/attachment/
  slug: postman-atlassian-rest-api-3-attachment--openapi-original
- collection_type: postman
  name: Atlassian rest/api/3/auditing/
  slug: postman-atlassian-rest-api-3-auditing--openapi-original
- collection_type: postman
  name: Atlassian rest/api/3/avatar/
  slug: postman-atlassian-rest-api-3-avatar--openapi-original
- collection_type: postman
  name: Atlassian rest/api/3/classification-levels/
  slug: postman-atlassian-rest-api-3-classification-levels--openapi-original
- collection_type: postman
  name: Atlassian rest/api/3/comment/
  slug: postman-atlassian-rest-api-3-comment--openapi-original
- collection_type: postman
  name: Atlassian rest/api/3/component/
  slug: postman-atlassian-rest-api-3-component--openapi-original
- collection_type: postman
  name: Atlassian rest/api/3/configuration/
  slug: postman-atlassian-rest-api-3-configuration--openapi-original
- collection_type: postman
  name: Atlassian rest/api/3/customFieldOption/
  slug: postman-atlassian-rest-api-3-customfieldoption--openapi-original
- collection_type: postman
  name: Atlassian rest/api/3/dashboard/
  slug: postman-atlassian-rest-api-3-dashboard--openapi-original
- collection_type: postman
  name: Atlassian rest/api/3/data-policy/
  slug: postman-atlassian-rest-api-3-data-policy--openapi-original
- collection_type: postman
  name: Atlassian rest/api/3/events/
  slug: postman-atlassian-rest-api-3-events--openapi-original
- collection_type: postman
  name: Atlassian rest/api/3/expression/
  slug: postman-atlassian-rest-api-3-expression--openapi-original
- collection_type: postman
  name: Atlassian rest/api/3/field/
  slug: postman-atlassian-rest-api-3-field--openapi-original
- collection_type: postman
  name: Atlassian rest/api/3/fieldconfiguration/
  slug: postman-atlassian-rest-api-3-fieldconfiguration--openapi-original
- collection_type: postman
  name: Atlassian rest/api/3/fieldconfigurationscheme/
  slug: postman-atlassian-rest-api-3-fieldconfigurationscheme--openapi-original
- collection_type: postman
  name: Atlassian rest/api/3/filter/
  slug: postman-atlassian-rest-api-3-filter--openapi-original
- collection_type: postman
  name: Atlassian rest/api/3/group/
  slug: postman-atlassian-rest-api-3-group--openapi-original
- collection_type: postman
  name: Atlassian rest/api/3/groups/
  slug: postman-atlassian-rest-api-3-groups--openapi-original
- collection_type: postman
  name: Atlassian rest/api/3/groupuserpicker/
  slug: postman-atlassian-rest-api-3-groupuserpicker--openapi-original
- collection_type: postman
  name: Atlassian rest/api/3/instance/
  slug: postman-atlassian-rest-api-3-instance--openapi-original
- collection_type: postman
  name: Atlassian rest/api/3/issue/
  slug: postman-atlassian-rest-api-3-issue--openapi-original
- collection_type: postman
  name: Atlassian rest/api/3/issueLink/
  slug: postman-atlassian-rest-api-3-issuelink--openapi-original
- collection_type: postman
  name: Atlassian rest/api/3/issueLinkType/
  slug: postman-atlassian-rest-api-3-issuelinktype--openapi-original
- collection_type: postman
  name: Atlassian rest/api/3/issues/
  slug: postman-atlassian-rest-api-3-issues--openapi-original
- collection_type: postman
  name: Atlassian rest/api/3/issuesecurityschemes/
  slug: postman-atlassian-rest-api-3-issuesecurityschemes--openapi-original
- collection_type: postman
  name: Atlassian rest/api/3/issuetype/
  slug: postman-atlassian-rest-api-3-issuetype--openapi-original
- collection_type: postman
  name: Atlassian rest/api/3/issuetypescheme/
  slug: postman-atlassian-rest-api-3-issuetypescheme--openapi-original
- collection_type: postman
  name: Atlassian rest/api/3/issuetypescreenscheme/
  slug: postman-atlassian-rest-api-3-issuetypescreenscheme--openapi-original
- collection_type: postman
  name: Atlassian rest/api/3/jql/
  slug: postman-atlassian-rest-api-3-jql--openapi-original
- collection_type: postman
  name: Atlassian rest/api/3/label/
  slug: postman-atlassian-rest-api-3-label--openapi-original
- collection_type: postman
  name: Atlassian rest/api/3/license/
  slug: postman-atlassian-rest-api-3-license--openapi-original
- collection_type: postman
  name: Atlassian rest/api/3/mypermissions/
  slug: postman-atlassian-rest-api-3-mypermissions--openapi-original
- collection_type: postman
  name: Atlassian rest/api/3/mypreferences/
  slug: postman-atlassian-rest-api-3-mypreferences--openapi-original
- collection_type: postman
  name: Atlassian rest/api/3/myself/
  slug: postman-atlassian-rest-api-3-myself--openapi-original
- collection_type: postman
  name: Atlassian rest/api/3/notificationscheme/
  slug: postman-atlassian-rest-api-3-notificationscheme--openapi-original
- collection_type: postman
  name: Atlassian rest/api/3/permissions/
  slug: postman-atlassian-rest-api-3-permissions--openapi-original
- collection_type: postman
  name: Atlassian rest/api/3/permissionscheme/
  slug: postman-atlassian-rest-api-3-permissionscheme--openapi-original
- collection_type: postman
  name: Atlassian rest/api/3/priority/
  slug: postman-atlassian-rest-api-3-priority--openapi-original
- collection_type: postman
  name: Atlassian rest/api/3/project/
  slug: postman-atlassian-rest-api-3-project--openapi-original
- collection_type: postman
  name: Atlassian rest/api/3/projectCategory/
  slug: postman-atlassian-rest-api-3-projectcategory--openapi-original
- collection_type: postman
  name: Atlassian rest/api/3/projectvalidate/
  slug: postman-atlassian-rest-api-3-projectvalidate--openapi-original
- collection_type: postman
  name: Atlassian rest/api/3/resolution/
  slug: postman-atlassian-rest-api-3-resolution--openapi-original
- collection_type: postman
  name: Atlassian rest/api/3/role/
  slug: postman-atlassian-rest-api-3-role--openapi-original
- collection_type: postman
  name: Atlassian rest/api/3/screens/
  slug: postman-atlassian-rest-api-3-screens--openapi-original
- collection_type: postman
  name: Atlassian rest/api/3/screenscheme/
  slug: postman-atlassian-rest-api-3-screenscheme--openapi-original
- collection_type: postman
  name: Atlassian rest/api/3/search/
  slug: postman-atlassian-rest-api-3-search--openapi-original
- collection_type: postman
  name: Atlassian rest/api/3/securitylevel/
  slug: postman-atlassian-rest-api-3-securitylevel--openapi-original
- collection_type: postman
  name: Atlassian rest/api/3/serverInfo/
  slug: postman-atlassian-rest-api-3-serverinfo--openapi-original
- collection_type: postman
  name: Atlassian rest/api/3/settings/
  slug: postman-atlassian-rest-api-3-settings--openapi-original
- collection_type: postman
  name: Atlassian rest/api/3/status/
  slug: postman-atlassian-rest-api-3-status--openapi-original
- collection_type: postman
  name: Atlassian rest/api/3/statuscategory/
  slug: postman-atlassian-rest-api-3-statuscategory--openapi-original
- collection_type: postman
  name: Atlassian rest/api/3/statuses/
  slug: postman-atlassian-rest-api-3-statuses--openapi-original
- collection_type: postman
  name: Atlassian rest/api/3/task/
  slug: postman-atlassian-rest-api-3-task--openapi-original
- collection_type: postman
  name: Atlassian rest/api/3/uiModifications/
  slug: postman-atlassian-rest-api-3-uimodifications--openapi-original
- collection_type: postman
  name: Atlassian rest/api/3/universal avatar/
  slug: postman-atlassian-rest-api-3-universal-avatar--openapi-original
- collection_type: postman
  name: Atlassian rest/api/3/user/
  slug: postman-atlassian-rest-api-3-user--openapi-original
- collection_type: postman
  name: Atlassian rest/api/3/users/
  slug: postman-atlassian-rest-api-3-users--openapi-original
- collection_type: postman
  name: Atlassian rest/api/3/version/
  slug: postman-atlassian-rest-api-3-version--openapi-original
- collection_type: postman
  name: Atlassian rest/api/3/webhook/
  slug: postman-atlassian-rest-api-3-webhook--openapi-original
- collection_type: postman
  name: Atlassian rest/api/3/workflow/
  slug: postman-atlassian-rest-api-3-workflow--openapi-original
- collection_type: postman
  name: Atlassian rest/api/3/workflows/
  slug: postman-atlassian-rest-api-3-workflows--openapi-original
- collection_type: postman
  name: Atlassian rest/api/3/workflowscheme/
  slug: postman-atlassian-rest-api-3-workflowscheme--openapi-original
- collection_type: postman
  name: Atlassian rest/api/3/worklog/
  slug: postman-atlassian-rest-api-3-worklog--openapi-original
- collection_type: postman
  name: Atlassian rest/atlassian-connect/1/addons/
  slug: postman-atlassian-rest-atlassian-connect-1-addons--openapi-original
- collection_type: postman
  name: Atlassian rest/atlassian-connect/1/app/
  slug: postman-atlassian-rest-atlassian-connect-1-app--openapi-original
- collection_type: postman
  name: Atlassian rest/atlassian-connect/1/migration/
  slug: postman-atlassian-rest-atlassian-connect-1-migration--openapi-original
- collection_type: postman
  name: Atlassian rest/atlassian-connect/1/service-registry/
  slug: postman-atlassian-rest-atlassian-connect-1-service-registry--openapi-original
- collection_type: postman
  name: Atlassian rest/forge/1/app/
  slug: postman-atlassian-rest-forge-1-app--openapi-original
- collection_type: postman
  name: Atlassian snippets/
  slug: postman-atlassian-snippets--openapi-original
- collection_type: postman
  name: Atlassian teams/
  slug: postman-atlassian-teams--openapi-original
- collection_type: postman
  name: Atlassian user
  slug: postman-atlassian-user-openapi-original
- collection_type: postman
  name: Atlassian wiki/rest/api/analytics/
  slug: postman-atlassian-wiki-rest-api-analytics--openapi-original
- collection_type: postman
  name: Atlassian wiki/rest/api/audit/
  slug: postman-atlassian-wiki-rest-api-audit--openapi-original
- collection_type: postman
  name: Atlassian wiki/rest/api/content/
  slug: postman-atlassian-wiki-rest-api-content--openapi-original
- collection_type: postman
  name: Atlassian wiki/rest/api/content-states/
  slug: postman-atlassian-wiki-rest-api-content-states--openapi-original
- collection_type: postman
  name: Atlassian wiki/rest/api/contentbody/
  slug: postman-atlassian-wiki-rest-api-contentbody--openapi-original
- collection_type: postman
  name: Atlassian wiki/rest/api/group/
  slug: postman-atlassian-wiki-rest-api-group--openapi-original
- collection_type: postman
  name: Atlassian wiki/rest/api/inlinetasks/
  slug: postman-atlassian-wiki-rest-api-inlinetasks--openapi-original
- collection_type: postman
  name: Atlassian wiki/rest/api/label/
  slug: postman-atlassian-wiki-rest-api-label--openapi-original
- collection_type: postman
  name: Atlassian wiki/rest/api/longtask/
  slug: postman-atlassian-wiki-rest-api-longtask--openapi-original
- collection_type: postman
  name: Atlassian wiki/rest/api/relation/
  slug: postman-atlassian-wiki-rest-api-relation--openapi-original
- collection_type: postman
  name: Atlassian wiki/rest/api/search/
  slug: postman-atlassian-wiki-rest-api-search--openapi-original
- collection_type: postman
  name: Atlassian wiki/rest/api/settings/
  slug: postman-atlassian-wiki-rest-api-settings--openapi-original
- collection_type: postman
  name: Atlassian wiki/rest/api/space/
  slug: postman-atlassian-wiki-rest-api-space--openapi-original
- collection_type: postman
  name: Atlassian wiki/rest/api/template/
  slug: postman-atlassian-wiki-rest-api-template--openapi-original
- collection_type: postman
  name: Atlassian wiki/rest/api/user/
  slug: postman-atlassian-wiki-rest-api-user--openapi-original
- collection_type: postman
  name: Atlassian workspaces/
  slug: postman-atlassian-workspaces--openapi-original
- collection_type: open
  name: Atlassian Admin Account API
  slug: open-atlassian-account-api
- collection_type: open
  name: Atlassian Admin Account Activity API
  slug: open-atlassian-activity-api
- collection_type: open
  name: Atlassian Admin Account Add API
  slug: open-atlassian-add-api
- collection_type: open
  name: Atlassian Admin Account Addon API
  slug: open-atlassian-addon-api
- collection_type: open
  name: Atlassian Admin Account Addons API
  slug: open-atlassian-addons-api
- collection_type: open
  name: Atlassian Admin Account Address API
  slug: open-atlassian-address-api
- collection_type: open
  name: Atlassian Admin Account Addresses API
  slug: open-atlassian-addresses-api
- collection_type: open
  name: Atlassian Admin API
  slug: open-atlassian-admin-api
- collection_type: open
  name: Atlassian Admin Account All API
  slug: open-atlassian-all-api
- collection_type: open
  name: Atlassian Admin Account Analytics API
  slug: open-atlassian-analytics-api
- collection_type: open
  name: Atlassian Admin Account Ancestor API
  slug: open-atlassian-ancestor-api
- collection_type: open
  name: Atlassian Admin Account Annotations API
  slug: open-atlassian-annotations-api
- collection_type: open
  name: Atlassian Admin Account Announcement Banner API
  slug: open-atlassian-announcement-banner-api
- collection_type: open
  name: Atlassian Admin Account App Data Policies (EAP) API
  slug: open-atlassian-app-data-policies-eap-api
- collection_type: open
  name: Atlassian Admin Account App Migration API
  slug: open-atlassian-app-migration-api
- collection_type: open
  name: Atlassian Admin Account App Properties API
  slug: open-atlassian-app-properties-api
- collection_type: open
  name: Atlassian Admin Account Application Roles API
  slug: open-atlassian-application-roles-api
- collection_type: open
  name: Atlassian Admin Account Applications API
  slug: open-atlassian-applications-api
- collection_type: open
  name: Atlassian Admin Account Approve API
  slug: open-atlassian-approve-api
- collection_type: open
  name: Atlassian Admin Account Archive API
  slug: open-atlassian-archive-api
- collection_type: open
  name: Atlassian Admin Account Artifacts API
  slug: open-atlassian-artifacts-api
- collection_type: open
  name: Atlassian Admin Account Asynchronously API
  slug: open-atlassian-asynchronously-api
- collection_type: open
  name: Atlassian Admin Account Attachments API
  slug: open-atlassian-attachments-api
- collection_type: open
  name: Atlassian Admin Account Audit API
  slug: open-atlassian-audit-api
- collection_type: open
  name: Atlassian Admin Account Audit Records API
  slug: open-atlassian-audit-records-api
- collection_type: open
  name: Atlassian Admin Account Available API
  slug: open-atlassian-available-api
- collection_type: open
  name: Atlassian Admin Account Avatars API
  slug: open-atlassian-avatars-api
- collection_type: open
  name: Atlassian Admin Account Between API
  slug: open-atlassian-between-api
- collection_type: open
  name: Atlassian Bit Bucket Addon API
  slug: open-atlassian-bitbucket-addon-api
- collection_type: open
  name: Atlassian Bit Bucket Hook Events API
  slug: open-atlassian-bitbucket-hook-events-api
- collection_type: open
  name: Atlassian Bit Bucket Pull Requests API
  slug: open-atlassian-bitbucket-pull-requests-api
- collection_type: open
  name: Atlassian Bit Bucket Repositories API
  slug: open-atlassian-bitbucket-repositories-api
- collection_type: open
  name: Atlassian Bit Bucket Snippets API
  slug: open-atlassian-bitbucket-snippets-api
- collection_type: open
  name: Atlassian Bit Bucket Teams API
  slug: open-atlassian-bitbucket-teams-api
- collection_type: open
  name: Atlassian Bit Bucket User API
  slug: open-atlassian-bitbucket-user-api
- collection_type: open
  name: Atlassian Bit Bucket Workspaces API
  slug: open-atlassian-bitbucket-workspaces-api
- collection_type: open
  name: Atlassian Admin Account Bodies API
  slug: open-atlassian-bodies-api
- collection_type: open
  name: Atlassian Admin Account Body API
  slug: open-atlassian-body-api
- collection_type: open
  name: Atlassian Admin Account Branch Restrictions API
  slug: open-atlassian-branch-restrictions-api
- collection_type: open
  name: Atlassian Admin Account Branches API
  slug: open-atlassian-branches-api
- collection_type: open
  name: Atlassian Admin Account Branching API
  slug: open-atlassian-branching-api
- collection_type: open
  name: Atlassian Admin Account Branching Model API
  slug: open-atlassian-branching-model-api
- collection_type: open
  name: Atlassian Admin Account Builds API
  slug: open-atlassian-builds-api
- collection_type: open
  name: Atlassian Admin Account Bulk API
  slug: open-atlassian-bulk-api
- collection_type: open
  name: Atlassian Admin Account Cache API
  slug: open-atlassian-cache-api
- collection_type: open
  name: Atlassian Admin Account Caches API
  slug: open-atlassian-caches-api
- collection_type: open
  name: Atlassian Admin Account Case API
  slug: open-atlassian-case-api
- collection_type: open
  name: Atlassian Admin Account Cases API
  slug: open-atlassian-cases-api
- collection_type: open
  name: Atlassian Admin Account Change API
  slug: open-atlassian-change-api
- collection_type: open
  name: Atlassian Admin Account Changes API
  slug: open-atlassian-changes-api
- collection_type: open
  name: Atlassian Admin Account Checks API
  slug: open-atlassian-checks-api
- collection_type: open
  name: Atlassian Admin Account Children API
  slug: open-atlassian-children-api
- collection_type: open
  name: Atlassian Admin Account Classification Levels API
  slug: open-atlassian-classification-levels-api
- collection_type: open
  name: Atlassian Admin Account Code API
  slug: open-atlassian-code-api
- collection_type: open
  name: Atlassian Admin Account Comments API
  slug: open-atlassian-comments-api
- collection_type: open
  name: Atlassian Admin Account Commit Statuses API
  slug: open-atlassian-commit-statuses-api
- collection_type: open
  name: Atlassian Admin Account Commits API
  slug: open-atlassian-commits-api
- collection_type: open
  name: Atlassian Admin Account Common API
  slug: open-atlassian-common-api
- collection_type: open
  name: Atlassian Admin Account Compare API
  slug: open-atlassian-compare-api
- collection_type: open
  name: Atlassian Admin Account Components API
  slug: open-atlassian-components-api
- collection_type: open
  name: Atlassian Admin Account Configuration API
  slug: open-atlassian-configuration-api
- collection_type: open
  name: Atlassian Confluence Analytics API
  slug: open-atlassian-confluence-analytics-api
- collection_type: open
  name: Atlassian Confluence Audit API
  slug: open-atlassian-confluence-audit-api
- collection_type: open
  name: Atlassian Confluence Connect App Module API
  slug: open-atlassian-confluence-connect-app-module-api
- collection_type: open
  name: Atlassian Confluence Content API
  slug: open-atlassian-confluence-content-api
- collection_type: open
  name: Atlassian Confluence Content Body API
  slug: open-atlassian-confluence-content-body-api
- collection_type: open
  name: Atlassian Confluence Content States API
  slug: open-atlassian-confluence-content-states-api
- collection_type: open
  name: Atlassian Confluence Group API
  slug: open-atlassian-confluence-group-api
- collection_type: open
  name: Atlassian Confluence Inline Tasks API
  slug: open-atlassian-confluence-inline-tasks-api
- collection_type: open
  name: Atlassian Confluence Label API
  slug: open-atlassian-confluence-label-api
- collection_type: open
  name: Atlassian Confluence Longtask API
  slug: open-atlassian-confluence-longtask-api
- collection_type: open
  name: Atlassian Confluence Relation API
  slug: open-atlassian-confluence-relation-api
- collection_type: open
  name: Atlassian Confluence Search API
  slug: open-atlassian-confluence-search-api
- collection_type: open
  name: Atlassian Confluence Settings API
  slug: open-atlassian-confluence-settings-api
- collection_type: open
  name: Atlassian Confluence Space API
  slug: open-atlassian-confluence-space-api
- collection_type: open
  name: Atlassian Confluence Template API
  slug: open-atlassian-confluence-template-api
- collection_type: open
  name: Atlassian Confluence User API
  slug: open-atlassian-confluence-user-api
- collection_type: open
  name: Atlassian Admin Account Contain API
  slug: open-atlassian-contain-api
- collection_type: open
  name: Atlassian Admin Account Containers API
  slug: open-atlassian-containers-api
- collection_type: open
  name: Atlassian Admin Account Content API
  slug: open-atlassian-content-api
- collection_type: open
  name: Atlassian Admin Account Content - Attachments API
  slug: open-atlassian-content-attachments-api
- collection_type: open
  name: Atlassian Admin Account Content Body API
  slug: open-atlassian-content-body-api
- collection_type: open
  name: Atlassian Admin Account Content - Children and Descendants API
  slug: open-atlassian-content-children-and-descendants-api
- collection_type: open
  name: Atlassian Admin Account Content Comments API
  slug: open-atlassian-content-comments-api
- collection_type: open
  name: Atlassian Admin Account Content Labels API
  slug: open-atlassian-content-labels-api
- collection_type: open
  name: Atlassian Admin Account Content - Macro Body API
  slug: open-atlassian-content-macro-body-api
- collection_type: open
  name: Atlassian Admin Account Content Permissions API
  slug: open-atlassian-content-permissions-api
- collection_type: open
  name: Atlassian Admin Account Content Properties API
  slug: open-atlassian-content-properties-api
- collection_type: open
  name: Atlassian Admin Account Content Restrictions API
  slug: open-atlassian-content-restrictions-api
- collection_type: open
  name: Atlassian Admin Account Content States API
  slug: open-atlassian-content-states-api
- collection_type: open
  name: Atlassian Admin Account Content Versions API
  slug: open-atlassian-content-versions-api
- collection_type: open
  name: Atlassian Admin Account Content Watches API
  slug: open-atlassian-content-watches-api
- collection_type: open
  name: Atlassian Admin Account Convert API
  slug: open-atlassian-convert-api
- collection_type: open
  name: Atlassian Admin Account Converted API
  slug: open-atlassian-converted-api
- collection_type: open
  name: Atlassian Admin Account Copy API
  slug: open-atlassian-copy-api
- collection_type: open
  name: Atlassian Admin Account Create API
  slug: open-atlassian-create-api
- collection_type: open
  name: Atlassian Admin Account Current API
  slug: open-atlassian-current-api
- collection_type: open
  name: Atlassian Admin Account Currently API
  slug: open-atlassian-currently-api
- collection_type: open
  name: Atlassian Admin Account Dashboards API
  slug: open-atlassian-dashboards-api
- collection_type: open
  name: Atlassian Admin Account Data API
  slug: open-atlassian-data-api
- collection_type: open
  name: Atlassian Admin Account Decline API
  slug: open-atlassian-decline-api
- collection_type: open
  name: Atlassian Admin Account Defined API
  slug: open-atlassian-defined-api
- collection_type: open
  name: Atlassian Admin Account Delete API
  slug: open-atlassian-delete-api
- collection_type: open
  name: Atlassian Admin Account Deploy API
  slug: open-atlassian-deploy-api
- collection_type: open
  name: Atlassian Admin Account Deployments API
  slug: open-atlassian-deployments-api
- collection_type: open
  name: Atlassian Admin Account Descendants API
  slug: open-atlassian-descendants-api
- collection_type: open
  name: Atlassian Admin Account Directories API
  slug: open-atlassian-directories-api
- collection_type: open
  name: Atlassian Admin Account Domains API
  slug: open-atlassian-domains-api
- collection_type: open
  name: Atlassian Admin Account Download API
  slug: open-atlassian-download-api
- collection_type: open
  name: Atlassian Admin Account Downloads API
  slug: open-atlassian-downloads-api
- collection_type: open
  name: Atlassian Admin Account Drafts API
  slug: open-atlassian-drafts-api
- collection_type: open
  name: Atlassian Admin Account Dynamic Modules API
  slug: open-atlassian-dynamic-modules-api
- collection_type: open
  name: Atlassian Admin Account Effective API
  slug: open-atlassian-effective-api
- collection_type: open
  name: Atlassian Admin Account Email API
  slug: open-atlassian-email-api
- collection_type: open
  name: Atlassian Admin Account Emails API
  slug: open-atlassian-emails-api
- collection_type: open
  name: Atlassian Admin Account Environments API
  slug: open-atlassian-environments-api
- collection_type: open
  name: Atlassian Admin Account Events API
  slug: open-atlassian-events-api
- collection_type: open
  name: Atlassian Admin Account Executions API
  slug: open-atlassian-executions-api
- collection_type: open
  name: Atlassian Admin Account Experimental API
  slug: open-atlassian-experimental-api
- collection_type: open
  name: Atlassian Admin Account Explicit API
  slug: open-atlassian-explicit-api
- collection_type: open
  name: Atlassian Admin Account Exports API
  slug: open-atlassian-exports-api
- collection_type: open
  name: Atlassian Admin Account Files API
  slug: open-atlassian-files-api
- collection_type: open
  name: Atlassian Admin Account Filter Sharing API
  slug: open-atlassian-filter-sharing-api
- collection_type: open
  name: Atlassian Admin Account Filters API
  slug: open-atlassian-filters-api
- collection_type: open
  name: Atlassian Admin Account Forks API
  slug: open-atlassian-forks-api
- collection_type: open
  name: Atlassian Admin Account Get API
  slug: open-atlassian-get-api
- collection_type: open
  name: Atlassian Admin Account Given API
  slug: open-atlassian-given-api
- collection_type: open
  name: Atlassian Admin Account Group and User Picker API
  slug: open-atlassian-group-and-user-picker-api
- collection_type: open
  name: Atlassian Admin Account Group API
  slug: open-atlassian-group-api
- collection_type: open
  name: Atlassian Admin Account Groups API
  slug: open-atlassian-groups-api
- collection_type: open
  name: Atlassian Admin Account Head API
  slug: open-atlassian-head-api
- collection_type: open
  name: Atlassian Admin Account Hierarchy API
  slug: open-atlassian-hierarchy-api
- collection_type: open
  name: Atlassian Admin Account History API
  slug: open-atlassian-history-api
- collection_type: open
  name: Atlassian Admin Account Hosts API
  slug: open-atlassian-hosts-api
- collection_type: open
  name: Atlassian Admin Account Identifiers API
  slug: open-atlassian-identifiers-api
- collection_type: open
  name: Atlassian Admin Account Import API
  slug: open-atlassian-import-api
- collection_type: open
  name: Atlassian Admin Account Inheritance API
  slug: open-atlassian-inheritance-api
- collection_type: open
  name: Atlassian Admin Account Inline Tasks API
  slug: open-atlassian-inline-tasks-api
- collection_type: open
  name: Atlassian Admin Account Issue Attachments API
  slug: open-atlassian-issue-attachments-api
- collection_type: open
  name: Atlassian Admin Account Issue Comment Properties API
  slug: open-atlassian-issue-comment-properties-api
- collection_type: open
  name: Atlassian Admin Account Issue Comments API
  slug: open-atlassian-issue-comments-api
- collection_type: open
  name: Atlassian Admin Account Issue Custom Field Configuration (Apps) API
  slug: open-atlassian-issue-custom-field-configuration-apps-api
- collection_type: open
  name: Atlassian Admin Account Issue Custom Field Contexts API
  slug: open-atlassian-issue-custom-field-contexts-api
- collection_type: open
  name: Atlassian Admin Account Issue Custom Field Options API
  slug: open-atlassian-issue-custom-field-options-api
- collection_type: open
  name: Atlassian Admin Account Issue Custom Field Options (Apps) API
  slug: open-atlassian-issue-custom-field-options-apps-api
- collection_type: open
  name: Atlassian Admin Account Issue Custom Field Values (Apps) API
  slug: open-atlassian-issue-custom-field-values-apps-api
- collection_type: open
  name: Atlassian Admin Account Issue Field Configurations API
  slug: open-atlassian-issue-field-configurations-api
- collection_type: open
  name: Atlassian Admin Account Issue Fields API
  slug: open-atlassian-issue-fields-api
- collection_type: open
  name: Atlassian Admin Account Issue Link Types API
  slug: open-atlassian-issue-link-types-api
- collection_type: open
  name: Atlassian Admin Account Issue Links API
  slug: open-atlassian-issue-links-api
- collection_type: open
  name: Atlassian Admin Account Issue Navigator Settings API
  slug: open-atlassian-issue-navigator-settings-api
- collection_type: open
  name: Atlassian Admin Account Issue Notification Schemes API
  slug: open-atlassian-issue-notification-schemes-api
- collection_type: open
  name: Atlassian Admin Account Issue Priorities API
  slug: open-atlassian-issue-priorities-api
- collection_type: open
  name: Atlassian Admin Account Issue Properties API
  slug: open-atlassian-issue-properties-api
- collection_type: open
  name: Atlassian Admin Account Issue Remote Links API
  slug: open-atlassian-issue-remote-links-api
- collection_type: open
  name: Atlassian Admin Account Issue Resolutions API
  slug: open-atlassian-issue-resolutions-api
- collection_type: open
  name: Atlassian Admin Account Issue Search API
  slug: open-atlassian-issue-search-api
- collection_type: open
  name: Atlassian Admin Account Issue Security Level API
  slug: open-atlassian-issue-security-level-api
- collection_type: open
  name: Atlassian Admin Account Issue Security Schemes API
  slug: open-atlassian-issue-security-schemes-api
- collection_type: open
  name: Atlassian Admin Account Issue Tracker API
  slug: open-atlassian-issue-tracker-api
- collection_type: open
  name: Atlassian Admin Account Issue Type Properties API
  slug: open-atlassian-issue-type-properties-api
- collection_type: open
  name: Atlassian Admin Account Issue Type Schemes API
  slug: open-atlassian-issue-type-schemes-api
- collection_type: open
  name: Atlassian Admin Account Issue Type Screen Schemes API
  slug: open-atlassian-issue-type-screen-schemes-api
- collection_type: open
  name: Atlassian Admin Account Issue Types API
  slug: open-atlassian-issue-types-api
- collection_type: open
  name: Atlassian Admin Account Issue Votes API
  slug: open-atlassian-issue-votes-api
- collection_type: open
  name: Atlassian Admin Account Issue Watchers API
  slug: open-atlassian-issue-watchers-api
- collection_type: open
  name: Atlassian Admin Account Issue Worklog Properties API
  slug: open-atlassian-issue-worklog-properties-api
- collection_type: open
  name: Atlassian Admin Account Issue Worklogs API
  slug: open-atlassian-issue-worklogs-api
- collection_type: open
  name: Atlassian Admin Account Issues API
  slug: open-atlassian-issues-api
- collection_type: open
  name: Atlassian Admin Account Jira Expressions API
  slug: open-atlassian-jira-expressions-api
- collection_type: open
  name: Atlassian Admin Account Jira Settings API
  slug: open-atlassian-jira-settings-api
- collection_type: open
  name: Atlassian Admin Account JQL API
  slug: open-atlassian-jql-api
- collection_type: open
  name: Atlassian Admin Account JQL Functions (Apps) API
  slug: open-atlassian-jql-functions-apps-api
- collection_type: open
  name: Atlassian Admin Account Keys API
  slug: open-atlassian-keys-api
- collection_type: open
  name: Atlassian Admin Account Known API
  slug: open-atlassian-known-api
- collection_type: open
  name: Atlassian Admin Account Label Info API
  slug: open-atlassian-label-info-api
- collection_type: open
  name: Atlassian Admin Account Labels API
  slug: open-atlassian-labels-api
- collection_type: open
  name: Atlassian Admin Account Legacy API
  slug: open-atlassian-legacy-api
- collection_type: open
  name: Atlassian Admin Account License Metrics API
  slug: open-atlassian-license-metrics-api
- collection_type: open
  name: Atlassian Admin Account Link API
  slug: open-atlassian-link-api
- collection_type: open
  name: Atlassian Admin Account Linkers API
  slug: open-atlassian-linkers-api
- collection_type: open
  name: Atlassian Admin Account Lists API
  slug: open-atlassian-lists-api
- collection_type: open
  name: Atlassian Admin Account Location API
  slug: open-atlassian-location-api
- collection_type: open
  name: Atlassian Admin Account Log API
  slug: open-atlassian-log-api
- collection_type: open
  name: Atlassian Admin Account Logs API
  slug: open-atlassian-logs-api
- collection_type: open
  name: Atlassian Admin Account Long-Running Task API
  slug: open-atlassian-long-running-task-api
- collection_type: open
  name: Atlassian Admin Account Macro API
  slug: open-atlassian-macro-api
- collection_type: open
  name: Atlassian Admin Account Macros API
  slug: open-atlassian-macros-api
- collection_type: open
  name: Atlassian Admin Account Main API
  slug: open-atlassian-main-api
- collection_type: open
  name: Atlassian Admin Account Memberships API
  slug: open-atlassian-memberships-api
- collection_type: open
  name: Atlassian Admin Account Merge API
  slug: open-atlassian-merge-api
- collection_type: open
  name: Atlassian Admin Account Milestones API
  slug: open-atlassian-milestones-api
- collection_type: open
  name: Atlassian Admin Account Model API
  slug: open-atlassian-model-api
- collection_type: open
  name: Atlassian Admin Account Models API
  slug: open-atlassian-models-api
- collection_type: open
  name: Atlassian Admin Account Modified API
  slug: open-atlassian-modified-api
- collection_type: open
  name: Atlassian Admin Account Modify API
  slug: open-atlassian-modify-api
- collection_type: open
  name: Atlassian Admin Account Modules API
  slug: open-atlassian-modules-api
- collection_type: open
  name: Atlassian Admin Account Move API
  slug: open-atlassian-move-api
- collection_type: open
  name: Atlassian Admin Account Myself API
  slug: open-atlassian-myself-api
- collection_type: open
  name: Atlassian Admin Account Next API
  slug: open-atlassian-next-api
- collection_type: open
  name: Atlassian Admin Account Number API
  slug: open-atlassian-number-api
- collection_type: open
  name: Atlassian Admin Account Objects API
  slug: open-atlassian-objects-api
- collection_type: open
  name: Atlassian Admin Account Open API
  slug: open-atlassian-open-api
- collection_type: open
  name: Atlassian Admin Account Openid Connect API
  slug: open-atlassian-openid-connect-api
- collection_type: open
  name: Atlassian Admin Account Operations API
  slug: open-atlassian-operations-api
- collection_type: open
  name: Atlassian Admin Account Organizations API
  slug: open-atlassian-organizations-api
- collection_type: open
  name: Atlassian Admin Account Output API
  slug: open-atlassian-output-api
- collection_type: open
  name: Atlassian Admin Account Page API
  slug: open-atlassian-page-api
- collection_type: open
  name: Atlassian Admin Account Pages API
  slug: open-atlassian-pages-api
- collection_type: open
  name: Atlassian Admin Account Pairs API
  slug: open-atlassian-pairs-api
- collection_type: open
  name: Atlassian Admin Account Parameter API
  slug: open-atlassian-parameter-api
- collection_type: open
  name: Atlassian Admin Account Patch API
  slug: open-atlassian-patch-api
- collection_type: open
  name: Atlassian Admin Account Period API
  slug: open-atlassian-period-api
- collection_type: open
  name: Atlassian Admin Account Permission Schemes API
  slug: open-atlassian-permission-schemes-api
- collection_type: open
  name: Atlassian Admin Account Permissions API
  slug: open-atlassian-permissions-api
- collection_type: open
  name: Atlassian Admin Account Pipeline API
  slug: open-atlassian-pipeline-api
- collection_type: open
  name: Atlassian Admin Account Pipelines API
  slug: open-atlassian-pipelines-api
- collection_type: open
  name: Atlassian Admin Account Policies API
  slug: open-atlassian-policies-api
- collection_type: open
  name: Atlassian Admin Account Post API
  slug: open-atlassian-post-api
- collection_type: open
  name: Atlassian Admin Account Previous API
  slug: open-atlassian-previous-api
- collection_type: open
  name: Atlassian Admin Account Project Avatars API
  slug: open-atlassian-project-avatars-api
- collection_type: open
  name: Atlassian Admin Account Project Categories API
  slug: open-atlassian-project-categories-api
- collection_type: open
  name: Atlassian Admin Account Project Classification Levels API
  slug: open-atlassian-project-classification-levels-api
- collection_type: open
  name: Atlassian Admin Account Project Components API
  slug: open-atlassian-project-components-api
- collection_type: open
  name: Atlassian Admin Account Project Email API
  slug: open-atlassian-project-email-api
- collection_type: open
  name: Atlassian Admin Account Project Features API
  slug: open-atlassian-project-features-api
- collection_type: open
  name: Atlassian Admin Account Project Key and Name Validation API
  slug: open-atlassian-project-key-and-name-validation-api
- collection_type: open
  name: Atlassian Admin Account Project Permission Schemes API
  slug: open-atlassian-project-permission-schemes-api
- collection_type: open
  name: Atlassian Admin Account Project Properties API
  slug: open-atlassian-project-properties-api
- collection_type: open
  name: Atlassian Admin Account Project Role Actors API
  slug: open-atlassian-project-role-actors-api
- collection_type: open
  name: Atlassian Admin Account Project Roles API
  slug: open-atlassian-project-roles-api
- collection_type: open
  name: Atlassian Admin Account Project Types API
  slug: open-atlassian-project-types-api
- collection_type: open
  name: Atlassian Admin Account Project Versions API
  slug: open-atlassian-project-versions-api
- collection_type: open
  name: Atlassian Admin Account Projects API
  slug: open-atlassian-projects-api
- collection_type: open
  name: Atlassian Admin Account Projects - Workspaces API
  slug: open-atlassian-projects-workspaces-api
- collection_type: open
  name: Atlassian Admin Account Properties API
  slug: open-atlassian-properties-api
- collection_type: open
  name: Atlassian Admin Account Property API
  slug: open-atlassian-property-api
- collection_type: open
  name: Atlassian Admin Account Publish API
  slug: open-atlassian-publish-api
- collection_type: open
  name: Atlassian Admin Account Publishes API
  slug: open-atlassian-publishes-api
- collection_type: open
  name: Atlassian Admin Account Pull API
  slug: open-atlassian-pull-api
- collection_type: open
  name: Atlassian Admin Account Pullrequests API
  slug: open-atlassian-pullrequests-api
- collection_type: open
  name: Atlassian Admin Account Pullrequests - Commit Statuses API
  slug: open-atlassian-pullrequests-commit-statuses-api
- collection_type: open
  name: Atlassian Admin Account Put API
  slug: open-atlassian-put-api
- collection_type: open
  name: Atlassian Admin Account Query API
  slug: open-atlassian-query-api
- collection_type: open
  name: Atlassian Admin Account Raw API
  slug: open-atlassian-raw-api
- collection_type: open
  name: Atlassian Admin Account Reasons API
  slug: open-atlassian-reasons-api
- collection_type: open
  name: Atlassian Admin Account Records API
  slug: open-atlassian-records-api
- collection_type: open
  name: Atlassian Admin Account Refs API
  slug: open-atlassian-refs-api
- collection_type: open
  name: Atlassian Admin Account Register API
  slug: open-atlassian-register-api
- collection_type: open
  name: Atlassian Admin Account Relation API
  slug: open-atlassian-relation-api
- collection_type: open
  name: Atlassian Admin Account Relative API
  slug: open-atlassian-relative-api
- collection_type: open
  name: Atlassian Admin Account Remove API
  slug: open-atlassian-remove-api
- collection_type: open
  name: Atlassian Admin Account Reopen API
  slug: open-atlassian-reopen-api
- collection_type: open
  name: Atlassian Admin Account Reports API
  slug: open-atlassian-reports-api
- collection_type: open
  name: Atlassian Admin Account Reports - Commits API
  slug: open-atlassian-reports-commits-api
- collection_type: open
  name: Atlassian Admin Account Repositories API
  slug: open-atlassian-repositories-api
- collection_type: open
  name: Atlassian Admin Account Repositories - Webhooks API
  slug: open-atlassian-repositories-webhooks-api
- collection_type: open
  name: Atlassian Admin Account Representations API
  slug: open-atlassian-representations-api
- collection_type: open
  name: Atlassian Admin Account Requests API
  slug: open-atlassian-requests-api
- collection_type: open
  name: Atlassian Admin Account Resolve API
  slug: open-atlassian-resolve-api
- collection_type: open
  name: Atlassian Admin Account Restore API
  slug: open-atlassian-restore-api
- collection_type: open
  name: Atlassian Admin Account Restriction API
  slug: open-atlassian-restriction-api
- collection_type: open
  name: Atlassian Admin Account Restrictions API
  slug: open-atlassian-restrictions-api
- collection_type: open
  name: Atlassian Admin Account Retention API
  slug: open-atlassian-retention-api
- collection_type: open
  name: Atlassian Admin Account Retrieve API
  slug: open-atlassian-retrieve-api
- collection_type: open
  name: Atlassian Admin Account Revisions API
  slug: open-atlassian-revisions-api
- collection_type: open
  name: Atlassian Admin Account Root API
  slug: open-atlassian-root-api
- collection_type: open
  name: Atlassian Admin Account Rules API
  slug: open-atlassian-rules-api
- collection_type: open
  name: Atlassian Admin Account Runs API
  slug: open-atlassian-runs-api
- collection_type: open
  name: Atlassian Admin Account Schedule API
  slug: open-atlassian-schedule-api
- collection_type: open
  name: Atlassian Admin Account Schedules API
  slug: open-atlassian-schedules-api
- collection_type: open
  name: Atlassian Admin Account Screen Schemes API
  slug: open-atlassian-screen-schemes-api
- collection_type: open
  name: Atlassian Admin Account Screen Tab Fields API
  slug: open-atlassian-screen-tab-fields-api
- collection_type: open
  name: Atlassian Admin Account Screen Tabs API
  slug: open-atlassian-screen-tabs-api
- collection_type: open
  name: Atlassian Admin Account Screens API
  slug: open-atlassian-screens-api
- collection_type: open
  name: Atlassian Admin Account Search API
  slug: open-atlassian-search-api
- collection_type: open
  name: Atlassian Admin Account Server Info API
  slug: open-atlassian-server-info-api
- collection_type: open
  name: Atlassian Admin Account Service Registry API
  slug: open-atlassian-service-registry-api
- collection_type: open
  name: Atlassian Admin Account Sets API
  slug: open-atlassian-sets-api
- collection_type: open
  name: Atlassian Admin Account Settings API
  slug: open-atlassian-settings-api
- collection_type: open
  name: Atlassian Admin Account Shared API
  slug: open-atlassian-shared-api
- collection_type: open
  name: Atlassian Admin Account Single API
  slug: open-atlassian-single-api
- collection_type: open
  name: Atlassian Admin Account Snippets API
  slug: open-atlassian-snippets-api
- collection_type: open
  name: Atlassian Admin Account Source - Repositories API
  slug: open-atlassian-source-repositories-api
- collection_type: open
  name: Atlassian Admin Account Space API
  slug: open-atlassian-space-api
- collection_type: open
  name: Atlassian Admin Account Space Permissions API
  slug: open-atlassian-space-permissions-api
- collection_type: open
  name: Atlassian Admin Account Space Properties API
  slug: open-atlassian-space-properties-api
- collection_type: open
  name: Atlassian Admin Account Space Settings API
  slug: open-atlassian-space-settings-api
- collection_type: open
  name: Atlassian Admin Account Spaces API
  slug: open-atlassian-spaces-api
- collection_type: open
  name: Atlassian Admin Account Specific API
  slug: open-atlassian-specific-api
- collection_type: open
  name: Atlassian Admin Account Ssh API
  slug: open-atlassian-ssh-api
- collection_type: open
  name: Atlassian Admin Account State API
  slug: open-atlassian-state-api
- collection_type: open
  name: Atlassian Admin Account States API
  slug: open-atlassian-states-api
- collection_type: open
  name: Atlassian Admin Account Status API
  slug: open-atlassian-status-api
- collection_type: open
  name: Atlassian Admin Account Statuses API
  slug: open-atlassian-statuses-api
- collection_type: open
  name: Atlassian Admin Account Step API
  slug: open-atlassian-step-api
- collection_type: open
  name: Atlassian Admin Account Steps API
  slug: open-atlassian-steps-api
- collection_type: open
  name: Atlassian Admin Account Stop API
  slug: open-atlassian-stop-api
- collection_type: open
  name: Atlassian Admin Account Subscribable API
  slug: open-atlassian-subscribable-api
- collection_type: open
  name: Atlassian Admin Account Summaries API
  slug: open-atlassian-summaries-api
- collection_type: open
  name: Atlassian Admin Account Synchronously API
  slug: open-atlassian-synchronously-api
- collection_type: open
  name: Atlassian Admin Account Target API
  slug: open-atlassian-target-api
- collection_type: open
  name: Atlassian Admin Account Task API
  slug: open-atlassian-task-api
- collection_type: open
  name: Atlassian Admin Account Tasks API
  slug: open-atlassian-tasks-api
- collection_type: open
  name: Atlassian Admin Account Teams API
  slug: open-atlassian-teams-api
- collection_type: open
  name: Atlassian Admin Account Template API
  slug: open-atlassian-template-api
- collection_type: open
  name: Atlassian Admin Account Tests API
  slug: open-atlassian-tests-api
- collection_type: open
  name: Atlassian Admin Account Themes API
  slug: open-atlassian-themes-api
- collection_type: open
  name: Atlassian Admin Account Threads API
  slug: open-atlassian-threads-api
- collection_type: open
  name: Atlassian Admin Account Time API
  slug: open-atlassian-time-api
- collection_type: open
  name: Atlassian Admin Account Time Tracking API
  slug: open-atlassian-time-tracking-api
- collection_type: open
  name: Atlassian Admin Account Trees API
  slug: open-atlassian-trees-api
- collection_type: open
  name: Atlassian Admin Account Type API
  slug: open-atlassian-type-api
- collection_type: open
  name: Atlassian Admin Account Types API
  slug: open-atlassian-types-api
- collection_type: open
  name: Atlassian Admin Account UI Modifications (Apps) API
  slug: open-atlassian-ui-modifications-apps-api
- collection_type: open
  name: Atlassian Admin Account Unapprove API
  slug: open-atlassian-unapprove-api
- collection_type: open
  name: Atlassian Admin Account Update API
  slug: open-atlassian-update-api
- collection_type: open
  name: Atlassian Admin Account Upload API
  slug: open-atlassian-upload-api
- collection_type: open
  name: Atlassian Admin Account Uploading API
  slug: open-atlassian-uploading-api
- collection_type: open
  name: Atlassian Admin Account User Properties API
  slug: open-atlassian-user-properties-api
- collection_type: open
  name: Atlassian Admin Account User Search API
  slug: open-atlassian-user-search-api
- collection_type: open
  name: Atlassian Admin Account Users API
  slug: open-atlassian-users-api
- collection_type: open
  name: Atlassian Admin Account Value API
  slug: open-atlassian-value-api
- collection_type: open
  name: Atlassian Admin Account Variables API
  slug: open-atlassian-variables-api
- collection_type: open
  name: Atlassian Admin Account Versions API
  slug: open-atlassian-versions-api
- collection_type: open
  name: Atlassian Admin Account Viewers API
  slug: open-atlassian-viewers-api
- collection_type: open
  name: Atlassian Admin Account Views API
  slug: open-atlassian-views-api
- collection_type: open
  name: Atlassian Admin Account Voted API
  slug: open-atlassian-voted-api
- collection_type: open
  name: Atlassian Admin Account Votes API
  slug: open-atlassian-votes-api
- collection_type: open
  name: Atlassian Admin Account Watch API
  slug: open-atlassian-watch-api
- collection_type: open
  name: Atlassian Admin Account Watchers API
  slug: open-atlassian-watchers-api
- collection_type: open
  name: Atlassian Admin Account Watches API
  slug: open-atlassian-watches-api
- collection_type: open
  name: Atlassian Admin Account Watching API
  slug: open-atlassian-watching-api
- collection_type: open
  name: Atlassian Admin Account Webhooks API
  slug: open-atlassian-webhooks-api
- collection_type: open
  name: Atlassian Admin Account Workflow Scheme Drafts API
  slug: open-atlassian-workflow-scheme-drafts-api
- collection_type: open
  name: Atlassian Admin Account Workflow Scheme Project Associations API
  slug: open-atlassian-workflow-scheme-project-associations-api
- collection_type: open
  name: Atlassian Admin Account Workflow Schemes API
  slug: open-atlassian-workflow-schemes-api
- collection_type: open
  name: Atlassian Admin Account Workflow Status Categories API
  slug: open-atlassian-workflow-status-categories-api
- collection_type: open
  name: Atlassian Admin Account Workflow Statuses API
  slug: open-atlassian-workflow-statuses-api
- collection_type: open
  name: Atlassian Admin Account Workflow Transition Properties API
  slug: open-atlassian-workflow-transition-properties-api
- collection_type: open
  name: Atlassian Admin Account Workflow Transition Rules API
  slug: open-atlassian-workflow-transition-rules-api
- collection_type: open
  name: Atlassian Admin Account Workflows API
  slug: open-atlassian-workflows-api
- collection_type: open
  name: Atlassian Admin Account Workspaces API
  slug: open-atlassian-workspaces-api
- collection_type: open
  name: Atlassian Admin Account Workspaces - Webhooks API
  slug: open-atlassian-workspaces-webhooks-api
common:
- group: commercial
  href: https://artifacts.apis.io/atlassian/finops/atlassian-finops.yml
  title: ''
  type: FinOps
  url: finops/atlassian-finops.yml
- group: operate
  href: https://artifacts.apis.io/atlassian/rate-limits/atlassian-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/atlassian-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/atlassian/plans/atlassian-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/atlassian-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/atlassian/rules/atlassian-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/atlassian-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/atlassian/rules/atlassian-rules.yml
  title: ''
  type: Spectral
  url: rules/atlassian-rules.yml
- group: design
  href: https://artifacts.apis.io/atlassian/rules/atlassian-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/atlassian-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/atlassian/vocabulary/atlassian-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/atlassian-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/atlassian/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/atlassian/asyncapi/atlassian-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/atlassian-webhooks.yml
- group: design
  href: https://artifacts.apis.io/atlassian/data-model/atlassian-data-model.yml
  title: ''
  type: DataModel
  url: data-model/atlassian-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.atlassian.com/trust
- group: design
  href: https://artifacts.apis.io/atlassian/errors/atlassian-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/atlassian-problem-types.yml
- group: design
  href: https://artifacts.apis.io/atlassian/conformance/atlassian-conformance.yml
  title: ''
  type: Conformance
  url: conformance/atlassian-conformance.yml
- group: agent
  href: https://artifacts.apis.io/atlassian/llms/atlassian-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/atlassian-llms.txt
- group: auth
  href: https://artifacts.apis.io/atlassian/well-known/atlassian-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/atlassian-status-security.txt
- group: auth
  href: https://artifacts.apis.io/atlassian/well-known/atlassian-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/atlassian-security.txt
- group: auth
  href: https://artifacts.apis.io/atlassian/well-known/atlassian-developer-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/atlassian-developer-security.txt
- group: auth
  href: https://artifacts.apis.io/atlassian/well-known/atlassian-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/atlassian-api-security.txt
- group: auth
  href: https://artifacts.apis.io/atlassian/well-known/atlassian-analytics-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/atlassian-analytics-security.txt
- group: auth
  href: https://artifacts.apis.io/atlassian/well-known/atlassian-admin-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/atlassian-admin-security.txt
- group: agent
  href: https://artifacts.apis.io/atlassian/well-known/atlassian-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/atlassian-well-known.yml
- group: other
  href: https://artifacts.apis.io/atlassian/hosts/atlassian-hosts.yml
  title: ''
  type: Hosts
  url: hosts/atlassian-hosts.yml
- group: other
  href: https://artifacts.apis.io/atlassian/vendors/atlassian-vendors.yml
  title: ''
  type: Vendors
  url: vendors/atlassian-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.atlassian.com/software/jira/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.atlassian.com/company/news/press-kit
- group: docs
  title: ''
  type: Documentation
  url: https://developer.atlassian.com/
- group: company
  title: ''
  type: Website
  url: https://www.atlassian.com/
- group: other
  href: https://artifacts.apis.io/atlassian/capabilities/atlassian-capability-edges.yml
  title: Atlassian Business Capability Map
  type: CapabilityMap
  url: capabilities/atlassian-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/atlassian/agentic-access/atlassian-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/atlassian-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/atlassian/security/atlassian-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/atlassian-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/atlassian/security/atlassian-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/atlassian-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/atlassian/security/atlassian-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/atlassian-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/atlassian/authentication/atlassian-authentication.yml
  title: ''
  type: Authentication
  url: authentication/atlassian-authentication.yml
- group: auth
  href: https://artifacts.apis.io/atlassian/scopes/atlassian-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/atlassian-scopes.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/atlassian/overview
- group: design
  href: https://artifacts.apis.io/atlassian/arazzo/atlassian-create-and-assign-issue-workflow.yml
  title: Atlassian Jira Create and Assign Issue
  type: Arazzo
  url: arazzo/atlassian-create-and-assign-issue-workflow.yml
- group: design
  href: https://artifacts.apis.io/atlassian/arazzo/atlassian-create-and-update-page-workflow.yml
  title: Atlassian Confluence Create and Update Page
  type: Arazzo
  url: arazzo/atlassian-create-and-update-page-workflow.yml
- group: design
  href: https://artifacts.apis.io/atlassian/arazzo/atlassian-create-child-page-workflow.yml
  title: Atlassian Confluence Create Child Page
  type: Arazzo
  url: arazzo/atlassian-create-child-page-workflow.yml
- group: design
  href: https://artifacts.apis.io/atlassian/arazzo/atlassian-create-issue-and-comment-workflow.yml
  title: Atlassian Jira Create Issue and Comment
  type: Arazzo
  url: arazzo/atlassian-create-issue-and-comment-workflow.yml
- group: design
  href: https://artifacts.apis.io/atlassian/arazzo/atlassian-create-issue-and-transition-workflow.yml
  title: Atlassian Jira Create Issue and Transition
  type: Arazzo
  url: arazzo/atlassian-create-issue-and-transition-workflow.yml
- group: design
  href: https://artifacts.apis.io/atlassian/arazzo/atlassian-create-page-with-label-workflow.yml
  title: Atlassian Confluence Create Page with Label
  type: Arazzo
  url: arazzo/atlassian-create-page-with-label-workflow.yml
- group: design
  href: https://artifacts.apis.io/atlassian/arazzo/atlassian-create-page-workflow.yml
  title: Atlassian Confluence Create Page
  type: Arazzo
  url: arazzo/atlassian-create-page-workflow.yml
- group: design
  href: https://artifacts.apis.io/atlassian/arazzo/atlassian-create-project-and-first-issue-workflow.yml
  title: Atlassian Jira Create Project and First Issue
  type: Arazzo
  url: arazzo/atlassian-create-project-and-first-issue-workflow.yml
- group: design
  href: https://artifacts.apis.io/atlassian/arazzo/atlassian-create-project-workflow.yml
  title: Atlassian Jira Create Project
  type: Arazzo
  url: arazzo/atlassian-create-project-workflow.yml
- group: design
  href: https://artifacts.apis.io/atlassian/arazzo/atlassian-create-space-and-page-workflow.yml
  title: Atlassian Confluence Create Space and Page
  type: Arazzo
  url: arazzo/atlassian-create-space-and-page-workflow.yml
- group: design
  href: https://artifacts.apis.io/atlassian/arazzo/atlassian-edit-issue-fields-workflow.yml
  title: Atlassian Jira Edit Issue Fields
  type: Arazzo
  url: arazzo/atlassian-edit-issue-fields-workflow.yml
- group: design
  href: https://artifacts.apis.io/atlassian/arazzo/atlassian-inventory-space-content-workflow.yml
  title: Atlassian Confluence Create Space and Inventory Content
  type: Arazzo
  url: arazzo/atlassian-inventory-space-content-workflow.yml
- group: design
  href: https://artifacts.apis.io/atlassian/arazzo/atlassian-page-comments-workflow.yml
  title: Atlassian Confluence Page and Comments
  type: Arazzo
  url: arazzo/atlassian-page-comments-workflow.yml
- group: design
  href: https://artifacts.apis.io/atlassian/arazzo/atlassian-search-content-cql-workflow.yml
  title: Atlassian Confluence Search Content with CQL
  type: Arazzo
  url: arazzo/atlassian-search-content-cql-workflow.yml
- group: design
  href: https://artifacts.apis.io/atlassian/arazzo/atlassian-search-issues-jql-workflow.yml
  title: Atlassian Jira Search Issues with JQL
  type: Arazzo
  url: arazzo/atlassian-search-issues-jql-workflow.yml
- group: design
  href: https://artifacts.apis.io/atlassian/arazzo/atlassian-transition-issue-with-comment-workflow.yml
  title: Atlassian Jira Transition Issue with Comment
  type: Arazzo
  url: arazzo/atlassian-transition-issue-with-comment-workflow.yml
- group: design
  href: https://artifacts.apis.io/atlassian/arazzo/atlassian-triage-issue-workflow.yml
  title: Atlassian Jira Triage Issue
  type: Arazzo
  url: arazzo/atlassian-triage-issue-workflow.yml
- group: start
  title: ''
  type: Portal
  url: https://developer.atlassian.com/cloud/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.atlassian.com/developer-guide/using-the-documentation/
- group: auth
  title: ''
  type: Authentication
  url: https://developer.atlassian.com/cloud/jira/platform/basic-auth-for-rest-apis/
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.atlassian.com/changelog/
- group: other
  title: ''
  type: Marketplace
  url: https://developer.atlassian.com/platform/marketplace/
- group: operate
  title: ''
  type: RateLimits
  url: https://developer.atlassian.com/cloud/jira/platform/rate-limiting/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.atlassian.com/legal/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.atlassian.com/legal/software-license-agreement
- group: operate
  title: ''
  type: Support
  url: https://support.atlassian.com/
- group: company
  title: ''
  type: Blog
  url: https://blog.developer.atlassian.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.atlassian.com/
- group: auth
  title: ''
  type: Security
  url: https://www.atlassian.com/trust/security
- group: build
  title: ''
  type: SDKs
  url: https://developer.atlassian.com/server/framework/atlassian-sdk/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/atlassian
- group: other
  title: ''
  type: X
  url: https://twitter.com/Atlassian
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/atlassian/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/atlassian
- group: design
  href: https://artifacts.apis.io/atlassian/json-ld/atlassian-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/atlassian-context.jsonld
- group: design
  href: https://artifacts.apis.io/atlassian/rules/atlassian-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/atlassian-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/atlassian/vocabulary/atlassian-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/atlassian-vocabulary.yaml
- group: agent
  href: https://artifacts.apis.io/atlassian/mcp/atlassian-rovo-mcp.yml
  title: Atlassian Rovo MCP Server
  type: MCPServer
  url: mcp/atlassian-rovo-mcp.yml
- group: agent
  title: MCP Server
  type: MCPServer
  url: https://github.com/atlassian/atlassian-mcp-server
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/atlassian/forge-skills
- group: commercial
  href: https://artifacts.apis.io/atlassian/terms/atlassian-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/atlassian-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/atlassian/privacy/atlassian-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/atlassian-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/atlassian/compliance/atlassian-compliance.yml
  title: ''
  type: Attestations
  url: compliance/atlassian-compliance.yml
- group: other
  href: https://artifacts.apis.io/atlassian/eligibility/atlassian-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/atlassian-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/atlassian/ai-preferences/atlassian-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/atlassian-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/atlassian/data-license/atlassian-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/atlassian-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/atlassian/twg-cli
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/atlassian/trello-mcp-server
created: '2024-04-14'
description: Atlassian is a software company that develops collaboration, productivity, and project management tools to help teams work more efficiently. Its products are designed to enhance teamwork, streamline workflows, and support project tracking across a wide range of industries.
examples:
- key_count: 3
  name: Atlassian Admin Domain Example
  slug: atlassian-admin-domain-example
- key_count: 1
  name: Atlassian Admin Domain Page Example
  slug: atlassian-admin-domain-page-example
- key_count: 3
  name: Atlassian Admin Error Response Example
  slug: atlassian-admin-error-response-example
- key_count: 3
  name: Atlassian Admin Event Example
  slug: atlassian-admin-event-example
- key_count: 1
  name: Atlassian Admin Event Page Example
  slug: atlassian-admin-event-page-example
- key_count: 3
  name: Atlassian Admin Group Example
  slug: atlassian-admin-group-example
- key_count: 1
  name: Atlassian Admin Group Page Example
  slug: atlassian-admin-group-page-example
- key_count: 4
  name: Atlassian Admin Invite Users Request Example
  slug: atlassian-admin-invite-users-request-example
- key_count: 1
  name: Atlassian Admin Invite Users Response Example
  slug: atlassian-admin-invite-users-response-example
- key_count: 1
  name: Atlassian Admin Org Role Assignment Request Example
  slug: atlassian-admin-org-role-assignment-request-example
- key_count: 3
  name: Atlassian Admin Organization Example
  slug: atlassian-admin-organization-example
- key_count: 1
  name: Atlassian Admin Organization Page Example
  slug: atlassian-admin-organization-page-example
- key_count: 3
  name: Atlassian Admin Pagination Links Example
  slug: atlassian-admin-pagination-links-example
- key_count: 8
  name: Atlassian Admin Policy Example
  slug: atlassian-admin-policy-example
- key_count: 1
  name: Atlassian Admin Policy Page Example
  slug: atlassian-admin-policy-page-example
- key_count: 3
  name: Atlassian Admin Policy Update Request Example
  slug: atlassian-admin-policy-update-request-example
- key_count: 2
  name: Atlassian Admin Role Assignment Example
  slug: atlassian-admin-role-assignment-example
- key_count: 1
  name: Atlassian Admin Role Assignment Request Example
  slug: atlassian-admin-role-assignment-request-example
- key_count: 10
  name: Atlassian Admin User Example
  slug: atlassian-admin-user-example
- key_count: 1
  name: Atlassian Admin User Page Example
  slug: atlassian-admin-user-page-example
- key_count: 6
  name: Atlassian Atlassianaddactorusers Example
  slug: atlassian-atlassianaddactorusers-example
- key_count: 6
  name: Atlassian Atlassianaddanewsshkey Example
  slug: atlassian-atlassianaddanewsshkey-example
- key_count: 6
  name: Atlassian Atlassianaddarepositorydeploykey Example
  slug: atlassian-atlassianaddarepositorydeploykey-example
- key_count: 6
  name: Atlassian Atlassianaddattachment Example
  slug: atlassian-atlassianaddattachment-example
- key_count: 6
  name: Atlassian Atlassianaddcomment Example
  slug: atlassian-atlassianaddcomment-example
- key_count: 6
  name: Atlassian Atlassianaddgadget Example
  slug: atlassian-atlassianaddgadget-example
- key_count: 6
  name: Atlassian Atlassianaddissuetypestocontext Example
  slug: atlassian-atlassianaddissuetypestocontext-example
- key_count: 6
  name: Atlassian Atlassianaddissuetypestoissuetypescheme Example
  slug: atlassian-atlassianaddissuetypestoissuetypescheme-example
- key_count: 6
  name: Atlassian Atlassianaddnotifications Example
  slug: atlassian-atlassianaddnotifications-example
- key_count: 6
  name: Atlassian Atlassianaddonpropertiesresourcedeleteaddonpropertydelete Example
  slug: atlassian-atlassianaddonpropertiesresourcedeleteaddonpropertydelete-example
- key_count: 6
  name: Atlassian Atlassianaddonpropertiesresourcedeleteapppropertydelete Example
  slug: atlassian-atlassianaddonpropertiesresourcedeleteapppropertydelete-example
- key_count: 6
  name: Atlassian Atlassianaddonpropertiesresourcegetaddonpropertiesget Example
  slug: atlassian-atlassianaddonpropertiesresourcegetaddonpropertiesget-example
- key_count: 6
  name: Atlassian Atlassianaddonpropertiesresourcegetaddonpropertyget Example
  slug: atlassian-atlassianaddonpropertiesresourcegetaddonpropertyget-example
- key_count: 6
  name: Atlassian Atlassianaddonpropertiesresourceputaddonpropertyput Example
  slug: atlassian-atlassianaddonpropertiesresourceputaddonpropertyput-example
- key_count: 6
  name: Atlassian Atlassianaddonpropertiesresourceputapppropertyput Example
  slug: atlassian-atlassianaddonpropertiesresourceputapppropertyput-example
- key_count: 6
  name: Atlassian Atlassianaddprojectroleactorstorole Example
  slug: atlassian-atlassianaddprojectroleactorstorole-example
- key_count: 6
  name: Atlassian Atlassianaddscreentab Example
  slug: atlassian-atlassianaddscreentab-example
- key_count: 6
  name: Atlassian Atlassianaddscreentabfield Example
  slug: atlassian-atlassianaddscreentabfield-example
- key_count: 6
  name: Atlassian Atlassianaddsecuritylevel Example
  slug: atlassian-atlassianaddsecuritylevel-example
- key_count: 6
  name: Atlassian Atlassianaddsecuritylevelmembers Example
  slug: atlassian-atlassianaddsecuritylevelmembers-example
- key_count: 6
  name: Atlassian Atlassianaddsharepermission Example
  slug: atlassian-atlassianaddsharepermission-example
- key_count: 6
  name: Atlassian Atlassianaddthespecificuserasadefaultreviewerfortheproject Example
  slug: atlassian-atlassianaddthespecificuserasadefaultreviewerfortheproject-example
- key_count: 6
  name: Atlassian Atlassianaddusertogroup Example
  slug: atlassian-atlassianaddusertogroup-example
- key_count: 6
  name: Atlassian Atlassianaddworklog Example
  slug: atlassian-atlassianaddworklog-example
- key_count: 6
  name: Atlassian Atlassiananalyseexpression Example
  slug: atlassian-atlassiananalyseexpression-example
- key_count: 6
  name: Atlassian Atlassianappendmappingsforissuetypescreenscheme Example
  slug: atlassian-atlassianappendmappingsforissuetypescreenscheme-example
- key_count: 6
  name: Atlassian Atlassianappissuefieldvalueupdateresourceupdateissuefieldspu Example
  slug: atlassian-atlassianappissuefieldvalueupdateresourceupdateissuefieldspu-example
- key_count: 6
  name: Atlassian Atlassianarchiveissues Example
  slug: atlassian-atlassianarchiveissues-example
- key_count: 6
  name: Atlassian Atlassianarchiveissuesasync Example
  slug: atlassian-atlassianarchiveissuesasync-example
- key_count: 6
  name: Atlassian Atlassianassignfieldconfigurationschemetoproject Example
  slug: atlassian-atlassianassignfieldconfigurationschemetoproject-example
- key_count: 6
  name: Atlassian Atlassianassignissue Example
  slug: atlassian-atlassianassignissue-example
- key_count: 6
  name: Atlassian Atlassianassignissuetypeschemetoproject Example
  slug: atlassian-atlassianassignissuetypeschemetoproject-example
- key_count: 6
  name: Atlassian Atlassianassignissuetypescreenschemetoproject Example
  slug: atlassian-atlassianassignissuetypescreenschemetoproject-example
- key_count: 6
  name: Atlassian Atlassianassignpermissionscheme Example
  slug: atlassian-atlassianassignpermissionscheme-example
- key_count: 6
  name: Atlassian Atlassianassignprojectstocustomfieldcontext Example
  slug: atlassian-atlassianassignprojectstocustomfieldcontext-example
- key_count: 6
  name: Atlassian Atlassianassignschemetoproject Example
  slug: atlassian-atlassianassignschemetoproject-example
- key_count: 6
  name: Atlassian Atlassianassociateschemestoprojects Example
  slug: atlassian-atlassianassociateschemestoprojects-example
- key_count: 6
  name: Atlassian Atlassianbulkdeleteissueproperty Example
  slug: atlassian-atlassianbulkdeleteissueproperty-example
- key_count: 6
  name: Atlassian Atlassianbulkeditdashboards Example
  slug: atlassian-atlassianbulkeditdashboards-example
- key_count: 6
  name: Atlassian Atlassianbulkgetgroups Example
  slug: atlassian-atlassianbulkgetgroups-example
- key_count: 6
  name: Atlassian Atlassianbulkgetusers Example
  slug: atlassian-atlassianbulkgetusers-example
- key_count: 6
  name: Atlassian Atlassianbulkgetusersmigration Example
  slug: atlassian-atlassianbulkgetusersmigration-example
- key_count: 6
  name: Atlassian Atlassianbulksetissuepropertiesbyissue Example
  slug: atlassian-atlassianbulksetissuepropertiesbyissue-example
- key_count: 6
  name: Atlassian Atlassianbulksetissueproperty Example
  slug: atlassian-atlassianbulksetissueproperty-example
- key_count: 6
  name: Atlassian Atlassianchangefilterowner Example
  slug: atlassian-atlassianchangefilterowner-example
- key_count: 6
  name: Atlassian Atlassiancheckissueexportstatus Example
  slug: atlassian-atlassiancheckissueexportstatus-example
- key_count: 6
  name: Atlassian Atlassiancheckissueimportstatus Example
  slug: atlassian-atlassiancheckissueimportstatus-example
- key_count: 6
  name: Atlassian Atlassiancomparetwocommitdiffstats Example
  slug: atlassian-atlassiancomparetwocommitdiffstats-example
- key_count: 6
  name: Atlassian Atlassiancopydashboard Example
  slug: atlassian-atlassiancopydashboard-example
- key_count: 6
  name: Atlassian Atlassiancreateaprojectdeploykey Example
  slug: atlassian-atlassiancreateaprojectdeploykey-example
- key_count: 6
  name: Atlassian Atlassiancreatecomponent Example
  slug: atlassian-atlassiancreatecomponent-example
- key_count: 6
  name: Atlassian Atlassiancreatecustomfield Example
  slug: atlassian-atlassiancreatecustomfield-example
- key_count: 6
  name: Atlassian Atlassiancreatecustomfieldcontext Example
  slug: atlassian-atlassiancreatecustomfieldcontext-example
- key_count: 6
  name: Atlassian Atlassiancreatecustomfieldoption Example
  slug: atlassian-atlassiancreatecustomfieldoption-example
- key_count: 6
  name: Atlassian Atlassiancreatedashboard Example
  slug: atlassian-atlassiancreatedashboard-example
- key_count: 6
  name: Atlassian Atlassiancreatefieldconfiguration Example
  slug: atlassian-atlassiancreatefieldconfiguration-example
- key_count: 6
  name: Atlassian Atlassiancreatefieldconfigurationscheme Example
  slug: atlassian-atlassiancreatefieldconfigurationscheme-example
- key_count: 6
  name: Atlassian Atlassiancreatefilter Example
  slug: atlassian-atlassiancreatefilter-example
- key_count: 6
  name: Atlassian Atlassiancreategroup Example
  slug: atlassian-atlassiancreategroup-example
- key_count: 6
  name: Atlassian Atlassiancreateissue Example
  slug: atlassian-atlassiancreateissue-example
- key_count: 6
  name: Atlassian Atlassiancreateissuefieldoption Example
  slug: atlassian-atlassiancreateissuefieldoption-example
- key_count: 6
  name: Atlassian Atlassiancreateissuelinktype Example
  slug: atlassian-atlassiancreateissuelinktype-example
- key_count: 6
  name: Atlassian Atlassiancreateissues Example
  slug: atlassian-atlassiancreateissues-example
- key_count: 6
  name: Atlassian Atlassiancreateissuesecurityscheme Example
  slug: atlassian-atlassiancreateissuesecurityscheme-example
- key_count: 6
  name: Atlassian Atlassiancreateissuetype Example
  slug: atlassian-atlassiancreateissuetype-example
- key_count: 6
  name: Atlassian Atlassiancreateissuetypeavatar Example
  slug: atlassian-atlassiancreateissuetypeavatar-example
- key_count: 6
  name: Atlassian Atlassiancreateissuetypescheme Example
  slug: atlassian-atlassiancreateissuetypescheme-example
- key_count: 6
  name: Atlassian Atlassiancreateissuetypescreenscheme Example
  slug: atlassian-atlassiancreateissuetypescreenscheme-example
- key_count: 6
  name: Atlassian Atlassiancreatenotificationscheme Example
  slug: atlassian-atlassiancreatenotificationscheme-example
- key_count: 6
  name: Atlassian Atlassiancreateorupdateremoteissuelink Example
  slug: atlassian-atlassiancreateorupdateremoteissuelink-example
- key_count: 6
  name: Atlassian Atlassiancreatepermissiongrant Example
  slug: atlassian-atlassiancreatepermissiongrant-example
- key_count: 6
  name: Atlassian Atlassiancreatepermissionscheme Example
  slug: atlassian-atlassiancreatepermissionscheme-example
- key_count: 6
  name: Atlassian Atlassiancreatepriority Example
  slug: atlassian-atlassiancreatepriority-example
- key_count: 6
  name: Atlassian Atlassiancreateproject Example
  slug: atlassian-atlassiancreateproject-example
- key_count: 6
  name: Atlassian Atlassiancreateprojectavatar Example
  slug: atlassian-atlassiancreateprojectavatar-example
- key_count: 6
  name: Atlassian Atlassiancreateprojectcategory Example
  slug: atlassian-atlassiancreateprojectcategory-example
- key_count: 6
  name: Atlassian Atlassiancreateprojectrole Example
  slug: atlassian-atlassiancreateprojectrole-example
- key_count: 6
  name: Atlassian Atlassiancreateresolution Example
  slug: atlassian-atlassiancreateresolution-example
- key_count: 6
  name: Atlassian Atlassiancreatescreen Example
  slug: atlassian-atlassiancreatescreen-example
- key_count: 6
  name: Atlassian Atlassiancreatescreenscheme Example
  slug: atlassian-atlassiancreatescreenscheme-example
- key_count: 6
  name: Atlassian Atlassiancreatestatuses Example
  slug: atlassian-atlassiancreatestatuses-example
- key_count: 6
  name: Atlassian Atlassiancreateuimodification Example
  slug: atlassian-atlassiancreateuimodification-example
- key_count: 6
  name: Atlassian Atlassiancreateuser Example
  slug: atlassian-atlassiancreateuser-example
- key_count: 6
  name: Atlassian Atlassiancreateversion Example
  slug: atlassian-atlassiancreateversion-example
- key_count: 6
  name: Atlassian Atlassiancreateworkflow Example
  slug: atlassian-atlassiancreateworkflow-example
- key_count: 6
  name: Atlassian Atlassiancreateworkflows Example
  slug: atlassian-atlassiancreateworkflows-example
- key_count: 6
  name: Atlassian Atlassiancreateworkflowscheme Example
  slug: atlassian-atlassiancreateworkflowscheme-example
- key_count: 6
  name: Atlassian Atlassiancreateworkflowschemedraftfromparent Example
  slug: atlassian-atlassiancreateworkflowschemedraftfromparent-example
- key_count: 6
  name: Atlassian Atlassiancreateworkflowtransitionproperty Example
  slug: atlassian-atlassiancreateworkflowtransitionproperty-example
- key_count: 6
  name: Atlassian Atlassiandeletecustomfieldcontext Example
  slug: atlassian-atlassiandeletecustomfieldcontext-example
- key_count: 6
  name: Atlassian Atlassiandeletecustomfieldoption Example
  slug: atlassian-atlassiandeletecustomfieldoption-example
- key_count: 6
  name: Atlassian Atlassiandeletedefaultworkflow Example
  slug: atlassian-atlassiandeletedefaultworkflow-example
- key_count: 6
  name: Atlassian Atlassiandeletedraftdefaultworkflow Example
  slug: atlassian-atlassiandeletedraftdefaultworkflow-example
- key_count: 6
  name: Atlassian Atlassiandeletefavouriteforfilter Example
  slug: atlassian-atlassiandeletefavouriteforfilter-example
- key_count: 6
  name: Atlassian Atlassiandeleteinactiveworkflow Example
  slug: atlassian-atlassiandeleteinactiveworkflow-example
- key_count: 6
  name: Atlassian Atlassiandeleteissuetypescheme Example
  slug: atlassian-atlassiandeleteissuetypescheme-example
- key_count: 6
  name: Atlassian Atlassiandeleteissuetypescreenscheme Example
  slug: atlassian-atlassiandeleteissuetypescreenscheme-example
- key_count: 6
  name: Atlassian Atlassiandeletenotificationscheme Example
  slug: atlassian-atlassiandeletenotificationscheme-example
- key_count: 6
  name: Atlassian Atlassiandeletepriority Example
  slug: atlassian-atlassiandeletepriority-example
- key_count: 6
  name: Atlassian Atlassiandeleteprojectroleactorsfromrole Example
  slug: atlassian-atlassiandeleteprojectroleactorsfromrole-example
- key_count: 6
  name: Atlassian Atlassiandeleteresolution Example
  slug: atlassian-atlassiandeleteresolution-example
- key_count: 6
  name: Atlassian Atlassiandeletescreen Example
  slug: atlassian-atlassiandeletescreen-example
- key_count: 6
  name: Atlassian Atlassiandeletescreenscheme Example
  slug: atlassian-atlassiandeletescreenscheme-example
- key_count: 6
  name: Atlassian Atlassiandeletesecurityscheme Example
  slug: atlassian-atlassiandeletesecurityscheme-example
- key_count: 6
  name: Atlassian Atlassiandeletestatusesbyid Example
  slug: atlassian-atlassiandeletestatusesbyid-example
- key_count: 6
  name: Atlassian Atlassiandeletewebhookbyid Example
  slug: atlassian-atlassiandeletewebhookbyid-example
- key_count: 6
  name: Atlassian Atlassiandeleteworkflowschemedraftissuetype Example
  slug: atlassian-atlassiandeleteworkflowschemedraftissuetype-example
- key_count: 6
  name: Atlassian Atlassiandeleteworkflowschemeissuetype Example
  slug: atlassian-atlassiandeleteworkflowschemeissuetype-example
- key_count: 6
  name: Atlassian Atlassiandeleteworkflowtransitionruleconfigurations Example
  slug: atlassian-atlassiandeleteworkflowtransitionruleconfigurations-example
- key_count: 6
  name: Atlassian Atlassiandotransition Example
  slug: atlassian-atlassiandotransition-example
- key_count: 6
  name: Atlassian Atlassiandynamicmodulesresourcegetmodulesget Example
  slug: atlassian-atlassiandynamicmodulesresourcegetmodulesget-example
- key_count: 6
  name: Atlassian Atlassiandynamicmodulesresourceregistermodulespost Example
  slug: atlassian-atlassiandynamicmodulesresourceregistermodulespost-example
- key_count: 6
  name: Atlassian Atlassiandynamicmodulesresourceremovemodulesdelete Example
  slug: atlassian-atlassiandynamicmodulesresourceremovemodulesdelete-example
- key_count: 6
  name: Atlassian Atlassianeditissue Example
  slug: atlassian-atlassianeditissue-example
- key_count: 6
  name: Atlassian Atlassianevaluatejiraexpression Example
  slug: atlassian-atlassianevaluatejiraexpression-example
- key_count: 6
  name: Atlassian Atlassianexpandattachmentforhumans Example
  slug: atlassian-atlassianexpandattachmentforhumans-example
- key_count: 6
  name: Atlassian Atlassianexpandattachmentformachines Example
  slug: atlassian-atlassianexpandattachmentformachines-example
- key_count: 6
  name: Atlassian Atlassianexportarchivedissues Example
  slug: atlassian-atlassianexportarchivedissues-example
- key_count: 6
  name: Atlassian Atlassianfindassignableusers Example
  slug: atlassian-atlassianfindassignableusers-example
- key_count: 6
  name: Atlassian Atlassianfindbulkassignableusers Example
  slug: atlassian-atlassianfindbulkassignableusers-example
- key_count: 6
  name: Atlassian Atlassianfindcomponentsforprojects Example
  slug: atlassian-atlassianfindcomponentsforprojects-example
- key_count: 6
  name: Atlassian Atlassianfindgroups Example
  slug: atlassian-atlassianfindgroups-example
- key_count: 6
  name: Atlassian Atlassianfindusers Example
  slug: atlassian-atlassianfindusers-example
- key_count: 6
  name: Atlassian Atlassianfindusersandgroups Example
  slug: atlassian-atlassianfindusersandgroups-example
- key_count: 6
  name: Atlassian Atlassianfindusersforpicker Example
  slug: atlassian-atlassianfindusersforpicker-example
- key_count: 6
  name: Atlassian Atlassianfinduserswithallpermissions Example
  slug: atlassian-atlassianfinduserswithallpermissions-example
- key_count: 6
  name: Atlassian Atlassianfinduserswithbrowsepermission Example
  slug: atlassian-atlassianfinduserswithbrowsepermission-example
- key_count: 6
  name: Atlassian Atlassianfullyupdateprojectrole Example
  slug: atlassian-atlassianfullyupdateprojectrole-example
- key_count: 6
  name: Atlassian Atlassiangetabranch Example
  slug: atlassian-atlassiangetabranch-example
- key_count: 6
  name: Atlassian Atlassiangetaccessibleprojecttypebykey Example
  slug: atlassian-atlassiangetaccessibleprojecttypebykey-example
- key_count: 6
  name: Atlassian Atlassiangetacommit Example
  slug: atlassian-atlassiangetacommit-example
- key_count: 6
  name: Atlassian Atlassiangetadefaultreviewer Example
  slug: atlassian-atlassiangetadefaultreviewer-example
- key_count: 6
  name: Atlassian Atlassiangetadvancedsettings Example
  slug: atlassian-atlassiangetadvancedsettings-example
- key_count: 6
  name: Atlassian Atlassiangetallaccessibleprojecttypes Example
  slug: atlassian-atlassiangetallaccessibleprojecttypes-example
- key_count: 6
  name: Atlassian Atlassiangetallapplicationroles Example
  slug: atlassian-atlassiangetallapplicationroles-example
- key_count: 6
  name: Atlassian Atlassiangetallavailabledashboardgadgets Example
  slug: atlassian-atlassiangetallavailabledashboardgadgets-example
- key_count: 6
  name: Atlassian Atlassiangetalldashboards Example
  slug: atlassian-atlassiangetalldashboards-example
- key_count: 6
  name: Atlassian Atlassiangetallfieldconfigurations Example
  slug: atlassian-atlassiangetallfieldconfigurations-example
- key_count: 6
  name: Atlassian Atlassiangetallfieldconfigurationschemes Example
  slug: atlassian-atlassiangetallfieldconfigurationschemes-example
- key_count: 6
  name: Atlassian Atlassiangetallgadgets Example
  slug: atlassian-atlassiangetallgadgets-example
- key_count: 6
  name: Atlassian Atlassiangetallissuefieldoptions Example
  slug: atlassian-atlassiangetallissuefieldoptions-example
- key_count: 6
  name: Atlassian Atlassiangetallissuetypeschemes Example
  slug: atlassian-atlassiangetallissuetypeschemes-example
- key_count: 6
  name: Atlassian Atlassiangetalllabels Example
  slug: atlassian-atlassiangetalllabels-example
- key_count: 6
  name: Atlassian Atlassiangetallpermissions Example
  slug: atlassian-atlassiangetallpermissions-example
- key_count: 6
  name: Atlassian Atlassiangetallpermissionschemes Example
  slug: atlassian-atlassiangetallpermissionschemes-example
- key_count: 6
  name: Atlassian Atlassiangetallprojectavatars Example
  slug: atlassian-atlassiangetallprojectavatars-example
- key_count: 6
  name: Atlassian Atlassiangetallprojectcategories Example
  slug: atlassian-atlassiangetallprojectcategories-example
- key_count: 6
  name: Atlassian Atlassiangetallprojectroles Example
  slug: atlassian-atlassiangetallprojectroles-example
- key_count: 6
  name: Atlassian Atlassiangetallprojects Example
  slug: atlassian-atlassiangetallprojects-example
- key_count: 6
  name: Atlassian Atlassiangetallprojecttypes Example
  slug: atlassian-atlassiangetallprojecttypes-example
- key_count: 6
  name: Atlassian Atlassiangetallstatuses Example
  slug: atlassian-atlassiangetallstatuses-example
- key_count: 6
  name: Atlassian Atlassiangetallsystemavatars Example
  slug: atlassian-atlassiangetallsystemavatars-example
- key_count: 6
  name: Atlassian Atlassiangetalluserdataclassificationlevels Example
  slug: atlassian-atlassiangetalluserdataclassificationlevels-example
- key_count: 6
  name: Atlassian Atlassiangetallusers Example
  slug: atlassian-atlassiangetallusers-example
- key_count: 6
  name: Atlassian Atlassiangetallusersdefault Example
  slug: atlassian-atlassiangetallusersdefault-example
- key_count: 6
  name: Atlassian Atlassiangetallworkflows Example
  slug: atlassian-atlassiangetallworkflows-example
- key_count: 6
  name: Atlassian Atlassiangetallworkflowschemes Example
  slug: atlassian-atlassiangetallworkflowschemes-example
- key_count: 6
  name: Atlassian Atlassiangetalternativeissuetypes Example
  slug: atlassian-atlassiangetalternativeissuetypes-example
- key_count: 6
  name: Atlassian Atlassiangetanexplicitgrouppermissionforaproject Example
  slug: atlassian-atlassiangetanexplicitgrouppermissionforaproject-example
- key_count: 6
  name: Atlassian Atlassiangetanexplicitgrouppermissionforarepository Example
  slug: atlassian-atlassiangetanexplicitgrouppermissionforarepository-example
- key_count: 6
  name: Atlassian Atlassiangetanexplicituserpermissionforaproject Example
  slug: atlassian-atlassiangetanexplicituserpermissionforaproject-example
- key_count: 6
  name: Atlassian Atlassiangetanexplicituserpermissionforarepository Example
  slug: atlassian-atlassiangetanexplicituserpermissionforarepository-example
- key_count: 6
  name: Atlassian Atlassiangetapplicationproperty Example
  slug: atlassian-atlassiangetapplicationproperty-example
- key_count: 6
  name: Atlassian Atlassiangetapplicationrole Example
  slug: atlassian-atlassiangetapplicationrole-example
- key_count: 6
  name: Atlassian Atlassiangetapproximateapplicationlicensecount Example
  slug: atlassian-atlassiangetapproximateapplicationlicensecount-example
- key_count: 6
  name: Atlassian Atlassiangetapproximatelicensecount Example
  slug: atlassian-atlassiangetapproximatelicensecount-example
- key_count: 6
  name: Atlassian Atlassiangetaprojectdeploykey Example
  slug: atlassian-atlassiangetaprojectdeploykey-example
- key_count: 6
  name: Atlassian Atlassiangetarepositorydeploykey Example
  slug: atlassian-atlassiangetarepositorydeploykey-example
- key_count: 6
  name: Atlassian Atlassiangetasshkey Example
  slug: atlassian-atlassiangetasshkey-example
- key_count: 6
  name: Atlassian Atlassiangetassignedpermissionscheme Example
  slug: atlassian-atlassiangetassignedpermissionscheme-example
- key_count: 6
  name: Atlassian Atlassiangetattachment Example
  slug: atlassian-atlassiangetattachment-example
- key_count: 6
  name: Atlassian Atlassiangetattachmentmeta Example
  slug: atlassian-atlassiangetattachmentmeta-example
- key_count: 6
  name: Atlassian Atlassiangetauditrecords Example
  slug: atlassian-atlassiangetauditrecords-example
- key_count: 6
  name: Atlassian Atlassiangetautocomplete Example
  slug: atlassian-atlassiangetautocomplete-example
- key_count: 6
  name: Atlassian Atlassiangetautocompletepost Example
  slug: atlassian-atlassiangetautocompletepost-example
- key_count: 6
  name: Atlassian Atlassiangetavailabletimetrackingimplementations Example
  slug: atlassian-atlassiangetavailabletimetrackingimplementations-example
- key_count: 6
  name: Atlassian Atlassiangetavatarimagebyid Example
  slug: atlassian-atlassiangetavatarimagebyid-example
- key_count: 6
  name: Atlassian Atlassiangetavatarimagebyowner Example
  slug: atlassian-atlassiangetavatarimagebyowner-example
- key_count: 6
  name: Atlassian Atlassiangetavatarimagebytype Example
  slug: atlassian-atlassiangetavatarimagebytype-example
- key_count: 6
  name: Atlassian Atlassiangetavatars Example
  slug: atlassian-atlassiangetavatars-example
- key_count: 6
  name: Atlassian Atlassiangetawebhookresource Example
  slug: atlassian-atlassiangetawebhookresource-example
- key_count: 6
  name: Atlassian Atlassiangetbanner Example
  slug: atlassian-atlassiangetbanner-example
- key_count: 6
  name: Atlassian Atlassiangetbulkpermissions Example
  slug: atlassian-atlassiangetbulkpermissions-example
- key_count: 6
  name: Atlassian Atlassiangetbulkscreentabs Example
  slug: atlassian-atlassiangetbulkscreentabs-example
- key_count: 6
  name: Atlassian Atlassiangetchangelogs Example
  slug: atlassian-atlassiangetchangelogs-example
- key_count: 6
  name: Atlassian Atlassiangetchangelogsbyids Example
  slug: atlassian-atlassiangetchangelogsbyids-example
- key_count: 6
  name: Atlassian Atlassiangetcolumns Example
  slug: atlassian-atlassiangetcolumns-example
- key_count: 6
  name: Atlassian Atlassiangetcomment Example
  slug: atlassian-atlassiangetcomment-example
- key_count: 6
  name: Atlassian Atlassiangetcommentproperty Example
  slug: atlassian-atlassiangetcommentproperty-example
- key_count: 6
  name: Atlassian Atlassiangetcommentpropertykeys Example
  slug: atlassian-atlassiangetcommentpropertykeys-example
- key_count: 6
  name: Atlassian Atlassiangetcomments Example
  slug: atlassian-atlassiangetcomments-example
- key_count: 6
  name: Atlassian Atlassiangetcommentsbyids Example
  slug: atlassian-atlassiangetcommentsbyids-example
- key_count: 6
  name: Atlassian Atlassiangetcomponent Example
  slug: atlassian-atlassiangetcomponent-example
- key_count: 6
  name: Atlassian Atlassiangetcomponentrelatedissues Example
  slug: atlassian-atlassiangetcomponentrelatedissues-example
- key_count: 6
  name: Atlassian Atlassiangetconfiguration Example
  slug: atlassian-atlassiangetconfiguration-example
- key_count: 6
  name: Atlassian Atlassiangetcontextsforfield Example
  slug: atlassian-atlassiangetcontextsforfield-example
- key_count: 6
  name: Atlassian Atlassiangetcontextsforfielddeprecated Example
  slug: atlassian-atlassiangetcontextsforfielddeprecated-example
- key_count: 6
  name: Atlassian Atlassiangetcreateissuemeta Example
  slug: atlassian-atlassiangetcreateissuemeta-example
- key_count: 6
  name: Atlassian Atlassiangetcreateissuemetaissuetypeid Example
  slug: atlassian-atlassiangetcreateissuemetaissuetypeid-example
- key_count: 6
  name: Atlassian Atlassiangetcreateissuemetaissuetypes Example
  slug: atlassian-atlassiangetcreateissuemetaissuetypes-example
- key_count: 6
  name: Atlassian Atlassiangetcurrentuser Example
  slug: atlassian-atlassiangetcurrentuser-example
- key_count: 6
  name: Atlassian Atlassiangetcustomfieldconfiguration Example
  slug: atlassian-atlassiangetcustomfieldconfiguration-example
- key_count: 6
  name: Atlassian Atlassiangetcustomfieldcontextsforprojectsandissuetypes Example
  slug: atlassian-atlassiangetcustomfieldcontextsforprojectsandissuetypes-example
- key_count: 6
  name: Atlassian Atlassiangetcustomfieldoption Example
  slug: atlassian-atlassiangetcustomfieldoption-example
- key_count: 6
  name: Atlassian Atlassiangetdashboard Example
  slug: atlassian-atlassiangetdashboard-example
- key_count: 6
  name: Atlassian Atlassiangetdashboarditemproperty Example
  slug: atlassian-atlassiangetdashboarditemproperty-example
- key_count: 6
  name: Atlassian Atlassiangetdashboarditempropertykeys Example
  slug: atlassian-atlassiangetdashboarditempropertykeys-example
- key_count: 6
  name: Atlassian Atlassiangetdashboardspaginated Example
  slug: atlassian-atlassiangetdashboardspaginated-example
- key_count: 6
  name: Atlassian Atlassiangetdefaultprojectclassification Example
  slug: atlassian-atlassiangetdefaultprojectclassification-example
- key_count: 6
  name: Atlassian Atlassiangetdefaultsharescope Example
  slug: atlassian-atlassiangetdefaultsharescope-example
- key_count: 6
  name: Atlassian Atlassiangetdefaultvalues Example
  slug: atlassian-atlassiangetdefaultvalues-example
- key_count: 6
  name: Atlassian Atlassiangetdefaultworkflow Example
  slug: atlassian-atlassiangetdefaultworkflow-example
- key_count: 6
  name: Atlassian Atlassiangetdraftdefaultworkflow Example
  slug: atlassian-atlassiangetdraftdefaultworkflow-example
- key_count: 6
  name: Atlassian Atlassiangetdraftworkflow Example
  slug: atlassian-atlassiangetdraftworkflow-example
- key_count: 6
  name: Atlassian Atlassiangetdynamicwebhooksforapp Example
  slug: atlassian-atlassiangetdynamicwebhooksforapp-example
- key_count: 6
  name: Atlassian Atlassiangeteditissuemeta Example
  slug: atlassian-atlassiangeteditissuemeta-example
- key_count: 6
  name: Atlassian Atlassiangetevents Example
  slug: atlassian-atlassiangetevents-example
- key_count: 6
  name: Atlassian Atlassiangetfailedwebhooks Example
  slug: atlassian-atlassiangetfailedwebhooks-example
- key_count: 6
  name: Atlassian Atlassiangetfavouritefilters Example
  slug: atlassian-atlassiangetfavouritefilters-example
- key_count: 6
  name: Atlassian Atlassiangetfeaturesforproject Example
  slug: atlassian-atlassiangetfeaturesforproject-example
- key_count: 6
  name: Atlassian Atlassiangetfieldautocompleteforquerystring Example
  slug: atlassian-atlassiangetfieldautocompleteforquerystring-example
- key_count: 6
  name: Atlassian Atlassiangetfieldconfigurationitems Example
  slug: atlassian-atlassiangetfieldconfigurationitems-example
- key_count: 6
  name: Atlassian Atlassiangetfieldconfigurationschememappings Example
  slug: atlassian-atlassiangetfieldconfigurationschememappings-example
- key_count: 6
  name: Atlassian Atlassiangetfieldconfigurationschemeprojectmapping Example
  slug: atlassian-atlassiangetfieldconfigurationschemeprojectmapping-example
- key_count: 6
  name: Atlassian Atlassiangetfields Example
  slug: atlassian-atlassiangetfields-example
- key_count: 6
  name: Atlassian Atlassiangetfieldspaginated Example
  slug: atlassian-atlassiangetfieldspaginated-example
- key_count: 6
  name: Atlassian Atlassiangetfilter Example
  slug: atlassian-atlassiangetfilter-example
- key_count: 6
  name: Atlassian Atlassiangetfilterspaginated Example
  slug: atlassian-atlassiangetfilterspaginated-example
- key_count: 6
  name: Atlassian Atlassiangethierarchy Example
  slug: atlassian-atlassiangethierarchy-example
- key_count: 6
  name: Atlassian Atlassiangetidsofworklogsdeletedsince Example
  slug: atlassian-atlassiangetidsofworklogsdeletedsince-example
- key_count: 6
  name: Atlassian Atlassiangetidsofworklogsmodifiedsince Example
  slug: atlassian-atlassiangetidsofworklogsmodifiedsince-example
- key_count: 6
  name: Atlassian Atlassiangetissue Example
  slug: atlassian-atlassiangetissue-example
- key_count: 6
  name: Atlassian Atlassiangetissuealltypes Example
  slug: atlassian-atlassiangetissuealltypes-example
- key_count: 6
  name: Atlassian Atlassiangetissuefieldoption Example
  slug: atlassian-atlassiangetissuefieldoption-example
- key_count: 6
  name: Atlassian Atlassiangetissuelink Example
  slug: atlassian-atlassiangetissuelink-example
- key_count: 6
  name: Atlassian Atlassiangetissuelinktype Example
  slug: atlassian-atlassiangetissuelinktype-example
- key_count: 6
  name: Atlassian Atlassiangetissuelinktypes Example
  slug: atlassian-atlassiangetissuelinktypes-example
- key_count: 6
  name: Atlassian Atlassiangetissuenavigatordefaultcolumns Example
  slug: atlassian-atlassiangetissuenavigatordefaultcolumns-example
- key_count: 6
  name: Atlassian Atlassiangetissueproperty Example
  slug: atlassian-atlassiangetissueproperty-example
- key_count: 6
  name: Atlassian Atlassiangetissuepropertykeys Example
  slug: atlassian-atlassiangetissuepropertykeys-example
- key_count: 6
  name: Atlassian Atlassiangetissuesecuritylevel Example
  slug: atlassian-atlassiangetissuesecuritylevel-example
- key_count: 6
  name: Atlassian Atlassiangetissuesecuritylevelmembers Example
  slug: atlassian-atlassiangetissuesecuritylevelmembers-example
- key_count: 6
  name: Atlassian Atlassiangetissuesecurityscheme Example
  slug: atlassian-atlassiangetissuesecurityscheme-example
- key_count: 6
  name: Atlassian Atlassiangetissuesecurityschemes Example
  slug: atlassian-atlassiangetissuesecurityschemes-example
- key_count: 6
  name: Atlassian Atlassiangetissuetype Example
  slug: atlassian-atlassiangetissuetype-example
- key_count: 6
  name: Atlassian Atlassiangetissuetypemappingsforcontexts Example
  slug: atlassian-atlassiangetissuetypemappingsforcontexts-example
- key_count: 6
  name: Atlassian Atlassiangetissuetypeproperty Example
  slug: atlassian-atlassiangetissuetypeproperty-example
- key_count: 6
  name: Atlassian Atlassiangetissuetypepropertykeys Example
  slug: atlassian-atlassiangetissuetypepropertykeys-example
- key_count: 6
  name: Atlassian Atlassiangetissuetypeschemeforprojects Example
  slug: atlassian-atlassiangetissuetypeschemeforprojects-example
- key_count: 6
  name: Atlassian Atlassiangetissuetypeschemesmapping Example
  slug: atlassian-atlassiangetissuetypeschemesmapping-example
- key_count: 6
  name: Atlassian Atlassiangetissuetypescreenschememappings Example
  slug: atlassian-atlassiangetissuetypescreenschememappings-example
- key_count: 6
  name: Atlassian Atlassiangetissuetypescreenschemeprojectassociations Example
  slug: atlassian-atlassiangetissuetypescreenschemeprojectassociations-example
- key_count: 6
  name: Atlassian Atlassiangetissuetypescreenschemes Example
  slug: atlassian-atlassiangetissuetypescreenschemes-example
- key_count: 6
  name: Atlassian Atlassiangetissuetypesforproject Example
  slug: atlassian-atlassiangetissuetypesforproject-example
- key_count: 6
  name: Atlassian Atlassiangetissuewatchers Example
  slug: atlassian-atlassiangetissuewatchers-example
- key_count: 6
  name: Atlassian Atlassiangetissueworklog Example
  slug: atlassian-atlassiangetissueworklog-example
- key_count: 6
  name: Atlassian Atlassiangetiswatchingissuebulk Example
  slug: atlassian-atlassiangetiswatchingissuebulk-example
- key_count: 6
  name: Atlassian Atlassiangetlicense Example
  slug: atlassian-atlassiangetlicense-example
- key_count: 6
  name: Atlassian Atlassiangetlocale Example
  slug: atlassian-atlassiangetlocale-example
- key_count: 6
  name: Atlassian Atlassiangetmodules Example
  slug: atlassian-atlassiangetmodules-example
- key_count: 6
  name: Atlassian Atlassiangetmyfilters Example
  slug: atlassian-atlassiangetmyfilters-example
- key_count: 6
  name: Atlassian Atlassiangetmypermissions Example
  slug: atlassian-atlassiangetmypermissions-example
- key_count: 6
  name: Atlassian Atlassiangetnotificationscheme Example
  slug: atlassian-atlassiangetnotificationscheme-example
- key_count: 6
  name: Atlassian Atlassiangetnotificationschemeforproject Example
  slug: atlassian-atlassiangetnotificationschemeforproject-example
- key_count: 6
  name: Atlassian Atlassiangetnotificationschemes Example
  slug: atlassian-atlassiangetnotificationschemes-example
- key_count: 6
  name: Atlassian Atlassiangetnotificationschemetoprojectmappings Example
  slug: atlassian-atlassiangetnotificationschemetoprojectmappings-example
- key_count: 6
  name: Atlassian Atlassiangetoptionsforcontext Example
  slug: atlassian-atlassiangetoptionsforcontext-example
- key_count: 6
  name: Atlassian Atlassiangetpermissionscheme Example
  slug: atlassian-atlassiangetpermissionscheme-example
- key_count: 6
  name: Atlassian Atlassiangetpermissionschemegrant Example
  slug: atlassian-atlassiangetpermissionschemegrant-example
- key_count: 6
  name: Atlassian Atlassiangetpermissionschemegrants Example
  slug: atlassian-atlassiangetpermissionschemegrants-example
- key_count: 6
  name: Atlassian Atlassiangetpolicies Example
  slug: atlassian-atlassiangetpolicies-example
- key_count: 6
  name: Atlassian Atlassiangetpolicy Example
  slug: atlassian-atlassiangetpolicy-example
- key_count: 6
  name: Atlassian Atlassiangetprecomputations Example
  slug: atlassian-atlassiangetprecomputations-example
- key_count: 6
  name: Atlassian Atlassiangetpriorities Example
  slug: atlassian-atlassiangetpriorities-example
- key_count: 6
  name: Atlassian Atlassiangetpriority Example
  slug: atlassian-atlassiangetpriority-example
- key_count: 6
  name: Atlassian Atlassiangetproject Example
  slug: atlassian-atlassiangetproject-example
- key_count: 6
  name: Atlassian Atlassiangetprojectcategorybyid Example
  slug: atlassian-atlassiangetprojectcategorybyid-example
- key_count: 6
  name: Atlassian Atlassiangetprojectcomponents Example
  slug: atlassian-atlassiangetprojectcomponents-example
- key_count: 6
  name: Atlassian Atlassiangetprojectcomponentspaginated Example
  slug: atlassian-atlassiangetprojectcomponentspaginated-example
- key_count: 6
  name: Atlassian Atlassiangetprojectcontextmapping Example
  slug: atlassian-atlassiangetprojectcontextmapping-example
- key_count: 6
  name: Atlassian Atlassiangetprojectemail Example
  slug: atlassian-atlassiangetprojectemail-example
- key_count: 6
  name: Atlassian Atlassiangetprojectissuesecurityscheme Example
  slug: atlassian-atlassiangetprojectissuesecurityscheme-example
- key_count: 6
  name: Atlassian Atlassiangetprojectproperty Example
  slug: atlassian-atlassiangetprojectproperty-example
- key_count: 6
  name: Atlassian Atlassiangetprojectpropertykeys Example
  slug: atlassian-atlassiangetprojectpropertykeys-example
- key_count: 6
  name: Atlassian Atlassiangetprojectrole Example
  slug: atlassian-atlassiangetprojectrole-example
- key_count: 6
  name: Atlassian Atlassiangetprojectroleactorsforrole Example
  slug: atlassian-atlassiangetprojectroleactorsforrole-example
- key_count: 6
  name: Atlassian Atlassiangetprojectrolebyid Example
  slug: atlassian-atlassiangetprojectrolebyid-example
- key_count: 6
  name: Atlassian Atlassiangetprojectroledetails Example
  slug: atlassian-atlassiangetprojectroledetails-example
- key_count: 6
  name: Atlassian Atlassiangetprojectroles Example
  slug: atlassian-atlassiangetprojectroles-example
- key_count: 6
  name: Atlassian Atlassiangetprojectsforissuetypescreenscheme Example
  slug: atlassian-atlassiangetprojectsforissuetypescreenscheme-example
- key_count: 6
  name: Atlassian Atlassiangetprojecttypebykey Example
  slug: atlassian-atlassiangetprojecttypebykey-example
- key_count: 6
  name: Atlassian Atlassiangetprojectversions Example
  slug: atlassian-atlassiangetprojectversions-example
- key_count: 6
  name: Atlassian Atlassiangetprojectversionspaginated Example
  slug: atlassian-atlassiangetprojectversionspaginated-example
- key_count: 6
  name: Atlassian Atlassiangetrecent Example
  slug: atlassian-atlassiangetrecent-example
- key_count: 6
  name: Atlassian Atlassiangetrelatedwork Example
  slug: atlassian-atlassiangetrelatedwork-example
- key_count: 6
  name: Atlassian Atlassiangetremoteissuelinkbyid Example
  slug: atlassian-atlassiangetremoteissuelinkbyid-example
- key_count: 6
  name: Atlassian Atlassiangetremoteissuelinks Example
  slug: atlassian-atlassiangetremoteissuelinks-example
- key_count: 6
  name: Atlassian Atlassiangetresolution Example
  slug: atlassian-atlassiangetresolution-example
- key_count: 6
  name: Atlassian Atlassiangetresolutions Example
  slug: atlassian-atlassiangetresolutions-example
- key_count: 6
  name: Atlassian Atlassiangetscreens Example
  slug: atlassian-atlassiangetscreens-example
- key_count: 6
  name: Atlassian Atlassiangetscreenschemes Example
  slug: atlassian-atlassiangetscreenschemes-example
- key_count: 6
  name: Atlassian Atlassiangetscreensforfield Example
  slug: atlassian-atlassiangetscreensforfield-example
- key_count: 6
  name: Atlassian Atlassiangetsecuritylevelmembers Example
  slug: atlassian-atlassiangetsecuritylevelmembers-example
- key_count: 6
  name: Atlassian Atlassiangetsecuritylevels Example
  slug: atlassian-atlassiangetsecuritylevels-example
- key_count: 6
  name: Atlassian Atlassiangetsecuritylevelsforproject Example
  slug: atlassian-atlassiangetsecuritylevelsforproject-example
- key_count: 6
  name: Atlassian Atlassiangetselectableissuefieldoptions Example
  slug: atlassian-atlassiangetselectableissuefieldoptions-example
- key_count: 6
  name: Atlassian Atlassiangetselectedtimetrackingimplementation Example
  slug: atlassian-atlassiangetselectedtimetrackingimplementation-example
- key_count: 6
  name: Atlassian Atlassiangetserverinfo Example
  slug: atlassian-atlassiangetserverinfo-example
- key_count: 6
  name: Atlassian Atlassiangetsharedtimetrackingconfiguration Example
  slug: atlassian-atlassiangetsharedtimetrackingconfiguration-example
- key_count: 6
  name: Atlassian Atlassiangetsharepermission Example
  slug: atlassian-atlassiangetsharepermission-example
- key_count: 6
  name: Atlassian Atlassiangetsharepermissions Example
  slug: atlassian-atlassiangetsharepermissions-example
- key_count: 6
  name: Atlassian Atlassiangetstatus Example
  slug: atlassian-atlassiangetstatus-example
- key_count: 6
  name: Atlassian Atlassiangetstatuscategories Example
  slug: atlassian-atlassiangetstatuscategories-example
- key_count: 6
  name: Atlassian Atlassiangetstatuscategory Example
  slug: atlassian-atlassiangetstatuscategory-example
- key_count: 6
  name: Atlassian Atlassiangetstatuses Example
  slug: atlassian-atlassiangetstatuses-example
- key_count: 6
  name: Atlassian Atlassiangetstatusesbyid Example
  slug: atlassian-atlassiangetstatusesbyid-example
- key_count: 6
  name: Atlassian Atlassiangettask Example
  slug: atlassian-atlassiangettask-example
- key_count: 6
  name: Atlassian Atlassiangetthebranchingmodelconfigforaproject Example
  slug: atlassian-atlassiangetthebranchingmodelconfigforaproject-example
- key_count: 6
  name: Atlassian Atlassiangetthebranchingmodelconfigforarepository Example
  slug: atlassian-atlassiangetthebranchingmodelconfigforarepository-example
- key_count: 6
  name: Atlassian Atlassiangetthebranchingmodelforaproject Example
  slug: atlassian-atlassiangetthebranchingmodelforaproject-example
- key_count: 6
  name: Atlassian Atlassiangetthebranchingmodelforarepository Example
  slug: atlassian-atlassiangetthebranchingmodelforarepository-example
- key_count: 6
  name: Atlassian Atlassiangettransitions Example
  slug: atlassian-atlassiangettransitions-example
- key_count: 6
  name: Atlassian Atlassiangettrashedfieldspaginated Example
  slug: atlassian-atlassiangettrashedfieldspaginated-example
- key_count: 6
  name: Atlassian Atlassiangetuimodifications Example
  slug: atlassian-atlassiangetuimodifications-example
- key_count: 6
  name: Atlassian Atlassiangetuser Example
  slug: atlassian-atlassiangetuser-example
- key_count: 6
  name: Atlassian Atlassiangetuseremail Example
  slug: atlassian-atlassiangetuseremail-example
- key_count: 6
  name: Atlassian Atlassiangetusergroups Example
  slug: atlassian-atlassiangetusergroups-example
- key_count: 6
  name: Atlassian Atlassiangetuserproperty Example
  slug: atlassian-atlassiangetuserproperty-example
- key_count: 6
  name: Atlassian Atlassiangetuserpropertykeys Example
  slug: atlassian-atlassiangetuserpropertykeys-example
- key_count: 6
  name: Atlassian Atlassiangetusersfromgroup Example
  slug: atlassian-atlassiangetusersfromgroup-example
- key_count: 6
  name: Atlassian Atlassiangetvalidprojectkey Example
  slug: atlassian-atlassiangetvalidprojectkey-example
- key_count: 6
  name: Atlassian Atlassiangetvalidprojectname Example
  slug: atlassian-atlassiangetvalidprojectname-example
- key_count: 6
  name: Atlassian Atlassiangetversion Example
  slug: atlassian-atlassiangetversion-example
- key_count: 6
  name: Atlassian Atlassiangetversionrelatedissues Example
  slug: atlassian-atlassiangetversionrelatedissues-example
- key_count: 6
  name: Atlassian Atlassiangetversionunresolvedissues Example
  slug: atlassian-atlassiangetversionunresolvedissues-example
- key_count: 6
  name: Atlassian Atlassiangetvisibleissuefieldoptions Example
  slug: atlassian-atlassiangetvisibleissuefieldoptions-example
- key_count: 6
  name: Atlassian Atlassiangetvotes Example
  slug: atlassian-atlassiangetvotes-example
- key_count: 6
  name: Atlassian Atlassiangetworkflow Example
  slug: atlassian-atlassiangetworkflow-example
- key_count: 6
  name: Atlassian Atlassiangetworkflowscheme Example
  slug: atlassian-atlassiangetworkflowscheme-example
- key_count: 6
  name: Atlassian Atlassiangetworkflowschemedraft Example
  slug: atlassian-atlassiangetworkflowschemedraft-example
- key_count: 6
  name: Atlassian Atlassiangetworkflowschemedraftissuetype Example
  slug: atlassian-atlassiangetworkflowschemedraftissuetype-example
- key_count: 6
  name: Atlassian Atlassiangetworkflowschemeissuetype Example
  slug: atlassian-atlassiangetworkflowschemeissuetype-example
- key_count: 6
  name: Atlassian Atlassiangetworkflowschemeprojectassociations Example
  slug: atlassian-atlassiangetworkflowschemeprojectassociations-example
- key_count: 6
  name: Atlassian Atlassiangetworkflowspaginated Example
  slug: atlassian-atlassiangetworkflowspaginated-example
- key_count: 6
  name: Atlassian Atlassiangetworkflowtransitionproperties Example
  slug: atlassian-atlassiangetworkflowtransitionproperties-example
- key_count: 6
  name: Atlassian Atlassiangetworkflowtransitionruleconfigurations Example
  slug: atlassian-atlassiangetworkflowtransitionruleconfigurations-example
- key_count: 6
  name: Atlassian Atlassiangetworklog Example
  slug: atlassian-atlassiangetworklog-example
- key_count: 6
  name: Atlassian Atlassiangetworklogproperty Example
  slug: atlassian-atlassiangetworklogproperty-example
- key_count: 6
  name: Atlassian Atlassiangetworklogpropertykeys Example
  slug: atlassian-atlassiangetworklogpropertykeys-example
- key_count: 6
  name: Atlassian Atlassiangetworklogsforids Example
  slug: atlassian-atlassiangetworklogsforids-example
- key_count: 6
  name: Atlassian Atlassianimportissues Example
  slug: atlassian-atlassianimportissues-example
- key_count: 6
  name: Atlassian Atlassianlinkissues Example
  slug: atlassian-atlassianlinkissues-example
- key_count: 6
  name: Atlassian Atlassianlistallrepositorypermissionsforaworkspace Example
  slug: atlassian-atlassianlistallrepositorypermissionsforaworkspace-example
- key_count: 6
  name: Atlassian Atlassianlistarepositorypermissionsforaworkspace Example
  slug: atlassian-atlassianlistarepositorypermissionsforaworkspace-example
- key_count: 6
  name: Atlassian Atlassianlistchangesonanissue Example
  slug: atlassian-atlassianlistchangesonanissue-example
- key_count: 6
  name: Atlassian Atlassianlistcommitsthatmodifiedafile Example
  slug: atlassian-atlassianlistcommitsthatmodifiedafile-example
- key_count: 6
  name: Atlassian Atlassianlisteffectivedefaultreviewers Example
  slug: atlassian-atlassianlisteffectivedefaultreviewers-example
- key_count: 6
  name: Atlassian Atlassianlistexplicitgrouppermissionsforaproject Example
  slug: atlassian-atlassianlistexplicitgrouppermissionsforaproject-example
- key_count: 6
  name: Atlassian Atlassianlistexplicitgrouppermissionsforarepository Example
  slug: atlassian-atlassianlistexplicitgrouppermissionsforarepository-example
- key_count: 6
  name: Atlassian Atlassianlistexplicituserpermissionsforaproject Example
  slug: atlassian-atlassianlistexplicituserpermissionsforaproject-example
- key_count: 6
  name: Atlassian Atlassianlistexplicituserpermissionsforarepository Example
  slug: atlassian-atlassianlistexplicituserpermissionsforarepository-example
- key_count: 6
  name: Atlassian Atlassianlistopenbranches Example
  slug: atlassian-atlassianlistopenbranches-example
- key_count: 6
  name: Atlassian Atlassianlistprojectdeploykeys Example
  slug: atlassian-atlassianlistprojectdeploykeys-example
- key_count: 6
  name: Atlassian Atlassianlistrepositorydeploykeys Example
  slug: atlassian-atlassianlistrepositorydeploykeys-example
- key_count: 6
  name: Atlassian Atlassianlistrepositorypermissionsforauser Example
  slug: atlassian-atlassianlistrepositorypermissionsforauser-example
- key_count: 6
  name: Atlassian Atlassianlistsshkeys Example
  slug: atlassian-atlassianlistsshkeys-example
- key_count: 6
  name: Atlassian Atlassianlistsubscribablewebhooktypes Example
  slug: atlassian-atlassianlistsubscribablewebhooktypes-example
- key_count: 6
  name: Atlassian Atlassianlistthedefaultreviewersinaproject Example
  slug: atlassian-atlassianlistthedefaultreviewersinaproject-example
- key_count: 6
  name: Atlassian Atlassianlistuserpermissionsinaworkspace Example
  slug: atlassian-atlassianlistuserpermissionsinaworkspace-example
- key_count: 6
  name: Atlassian Atlassianlistworkspacesforthecurrentuser Example
  slug: atlassian-atlassianlistworkspacesforthecurrentuser-example
- key_count: 6
  name: Atlassian Atlassianlistworkspacesforuser Example
  slug: atlassian-atlassianlistworkspacesforuser-example
- key_count: 6
  name: Atlassian Atlassianmatchissues Example
  slug: atlassian-atlassianmatchissues-example
- key_count: 6
  name: Atlassian Atlassianmigratequeries Example
  slug: atlassian-atlassianmigratequeries-example
- key_count: 6
  name: Atlassian Atlassianmigrationresourceworkflowrulesearchpost Example
  slug: atlassian-atlassianmigrationresourceworkflowrulesearchpost-example
- key_count: 6
  name: Atlassian Atlassianmovepriorities Example
  slug: atlassian-atlassianmovepriorities-example
- key_count: 6
  name: Atlassian Atlassianmoveresolutions Example
  slug: atlassian-atlassianmoveresolutions-example
- key_count: 6
  name: Atlassian Atlassianmoveversion Example
  slug: atlassian-atlassianmoveversion-example
- key_count: 6
  name: Atlassian Atlassiannotify Example
  slug: atlassian-atlassiannotify-example
- key_count: 6
  name: Atlassian Atlassianparsejqlqueries Example
  slug: atlassian-atlassianparsejqlqueries-example
- key_count: 6
  name: Atlassian Atlassianpartialupdateprojectrole Example
  slug: atlassian-atlassianpartialupdateprojectrole-example
- key_count: 6
  name: Atlassian Atlassianpublishdraftworkflowscheme Example
  slug: atlassian-atlassianpublishdraftworkflowscheme-example
- key_count: 6
  name: Atlassian Atlassianreadworkflows Example
  slug: atlassian-atlassianreadworkflows-example
- key_count: 6
  name: Atlassian Atlassianreadworkflowschemes Example
  slug: atlassian-atlassianreadworkflowschemes-example
- key_count: 6
  name: Atlassian Atlassianrefreshwebhooks Example
  slug: atlassian-atlassianrefreshwebhooks-example
- key_count: 6
  name: Atlassian Atlassianregisterdynamicwebhooks Example
  slug: atlassian-atlassianregisterdynamicwebhooks-example
- key_count: 6
  name: Atlassian Atlassianregistermodules Example
  slug: atlassian-atlassianregistermodules-example
- key_count: 6
  name: Atlassian Atlassianremovecustomfieldcontextfromprojects Example
  slug: atlassian-atlassianremovecustomfieldcontextfromprojects-example
- key_count: 6
  name: Atlassian Atlassianremovegadget Example
  slug: atlassian-atlassianremovegadget-example
- key_count: 6
  name: Atlassian Atlassianremoveissuetypefromissuetypescheme Example
  slug: atlassian-atlassianremoveissuetypefromissuetypescheme-example
- key_count: 6
  name: Atlassian Atlassianremoveissuetypesfromcontext Example
  slug: atlassian-atlassianremoveissuetypesfromcontext-example
- key_count: 6
  name: Atlassian Atlassianremoveissuetypesfromglobalfieldconfigurationscheme Example
  slug: atlassian-atlassianremoveissuetypesfromglobalfieldconfigurationscheme-example
- key_count: 6
  name: Atlassian Atlassianremovelevel Example
  slug: atlassian-atlassianremovelevel-example
- key_count: 6
  name: Atlassian Atlassianremovemappingsfromissuetypescreenscheme Example
  slug: atlassian-atlassianremovemappingsfromissuetypescreenscheme-example
- key_count: 6
  name: Atlassian Atlassianremovememberfromsecuritylevel Example
  slug: atlassian-atlassianremovememberfromsecuritylevel-example
- key_count: 6
  name: Atlassian Atlassianremovemodules Example
  slug: atlassian-atlassianremovemodules-example
- key_count: 6
  name: Atlassian Atlassianremovenotificationfromnotificationscheme Example
  slug: atlassian-atlassianremovenotificationfromnotificationscheme-example
- key_count: 6
  name: Atlassian Atlassianrenamescreentab Example
  slug: atlassian-atlassianrenamescreentab-example
- key_count: 6
  name: Atlassian Atlassianreordercustomfieldoptions Example
  slug: atlassian-atlassianreordercustomfieldoptions-example
- key_count: 6
  name: Atlassian Atlassianreorderissuetypesinissuetypescheme Example
  slug: atlassian-atlassianreorderissuetypesinissuetypescheme-example
- key_count: 6
  name: Atlassian Atlassianreplaceissuefieldoption Example
  slug: atlassian-atlassianreplaceissuefieldoption-example
- key_count: 6
  name: Atlassian Atlassianrestore Example
  slug: atlassian-atlassianrestore-example
- key_count: 6
  name: Atlassian Atlassiansanitisejqlqueries Example
  slug: atlassian-atlassiansanitisejqlqueries-example
- key_count: 6
  name: Atlassian Atlassiansearch Example
  slug: atlassian-atlassiansearch-example
- key_count: 6
  name: Atlassian Atlassiansearchaccount Example
  slug: atlassian-atlassiansearchaccount-example
- key_count: 6
  name: Atlassian Atlassiansearchforissuesids Example
  slug: atlassian-atlassiansearchforissuesids-example
- key_count: 6
  name: Atlassian Atlassiansearchforissuesusingjql Example
  slug: atlassian-atlassiansearchforissuesusingjql-example
- key_count: 6
  name: Atlassian Atlassiansearchforissuesusingjqlpost Example
  slug: atlassian-atlassiansearchforissuesusingjqlpost-example
- key_count: 6
  name: Atlassian Atlassiansearchpriorities Example
  slug: atlassian-atlassiansearchpriorities-example
- key_count: 6
  name: Atlassian Atlassiansearchprojects Example
  slug: atlassian-atlassiansearchprojects-example
- key_count: 6
  name: Atlassian Atlassiansearchprojectsusingsecurityschemes Example
  slug: atlassian-atlassiansearchprojectsusingsecurityschemes-example
- key_count: 6
  name: Atlassian Atlassiansearchresolutions Example
  slug: atlassian-atlassiansearchresolutions-example
- key_count: 6
  name: Atlassian Atlassiansearchsecurityschemes Example
  slug: atlassian-atlassiansearchsecurityschemes-example
- key_count: 6
  name: Atlassian Atlassiansearchteam Example
  slug: atlassian-atlassiansearchteam-example
- key_count: 6
  name: Atlassian Atlassiansearchworkspace Example
  slug: atlassian-atlassiansearchworkspace-example
- key_count: 6
  name: Atlassian Atlassianselecttimetrackingimplementation Example
  slug: atlassian-atlassianselecttimetrackingimplementation-example
- key_count: 6
  name: Atlassian Atlassiansetactors Example
  slug: atlassian-atlassiansetactors-example
- key_count: 6
  name: Atlassian Atlassiansetapplicationproperty Example
  slug: atlassian-atlassiansetapplicationproperty-example
- key_count: 6
  name: Atlassian Atlassiansetbanner Example
  slug: atlassian-atlassiansetbanner-example
- key_count: 6
  name: Atlassian Atlassiansetdashboarditemproperty Example
  slug: atlassian-atlassiansetdashboarditemproperty-example
- key_count: 6
  name: Atlassian Atlassiansetdefaultlevels Example
  slug: atlassian-atlassiansetdefaultlevels-example
- key_count: 6
  name: Atlassian Atlassiansetdefaultpriority Example
  slug: atlassian-atlassiansetdefaultpriority-example
- key_count: 6
  name: Atlassian Atlassiansetdefaultresolution Example
  slug: atlassian-atlassiansetdefaultresolution-example
- key_count: 6
  name: Atlassian Atlassiansetdefaultsharescope Example
  slug: atlassian-atlassiansetdefaultsharescope-example
- key_count: 6
  name: Atlassian Atlassiansetdefaultvalues Example
  slug: atlassian-atlassiansetdefaultvalues-example
- key_count: 6
  name: Atlassian Atlassiansetfavouriteforfilter Example
  slug: atlassian-atlassiansetfavouriteforfilter-example
- key_count: 6
  name: Atlassian Atlassiansetfieldconfigurationschememapping Example
  slug: atlassian-atlassiansetfieldconfigurationschememapping-example
- key_count: 6
  name: Atlassian Atlassiansetissuetypeproperty Example
  slug: atlassian-atlassiansetissuetypeproperty-example
- key_count: 6
  name: Atlassian Atlassiansetlocale Example
  slug: atlassian-atlassiansetlocale-example
- key_count: 6
  name: Atlassian Atlassiansetprojectproperty Example
  slug: atlassian-atlassiansetprojectproperty-example
- key_count: 6
  name: Atlassian Atlassiansetsharedtimetrackingconfiguration Example
  slug: atlassian-atlassiansetsharedtimetrackingconfiguration-example
- key_count: 6
  name: Atlassian Atlassiansetworkflowschemedraftissuetype Example
  slug: atlassian-atlassiansetworkflowschemedraftissuetype-example
- key_count: 6
  name: Atlassian Atlassiansetworkflowschemeissuetype Example
  slug: atlassian-atlassiansetworkflowschemeissuetype-example
- key_count: 6
  name: Atlassian Atlassianstoreavatar Example
  slug: atlassian-atlassianstoreavatar-example
- key_count: 6
  name: Atlassian Atlassiantogglefeatureforproject Example
  slug: atlassian-atlassiantogglefeatureforproject-example
- key_count: 6
  name: Atlassian Atlassianunarchiveissues Example
  slug: atlassian-atlassianunarchiveissues-example
- key_count: 6
  name: Atlassian Atlassianupdateanexplicitgrouppermissionforaproject Example
  slug: atlassian-atlassianupdateanexplicitgrouppermissionforaproject-example
- key_count: 6
  name: Atlassian Atlassianupdateanexplicitgrouppermissionforarepository Example
  slug: atlassian-atlassianupdateanexplicitgrouppermissionforarepository-example
- key_count: 6
  name: Atlassian Atlassianupdateanexplicituserpermissionforaproject Example
  slug: atlassian-atlassianupdateanexplicituserpermissionforaproject-example
- key_count: 6
  name: Atlassian Atlassianupdateanexplicituserpermissionforarepository Example
  slug: atlassian-atlassianupdateanexplicituserpermissionforarepository-example
- key_count: 6
  name: Atlassian Atlassianupdatearepositorydeploykey Example
  slug: atlassian-atlassianupdatearepositorydeploykey-example
- key_count: 6
  name: Atlassian Atlassianupdateasshkey Example
  slug: atlassian-atlassianupdateasshkey-example
- key_count: 6
  name: Atlassian Atlassianupdatecomment Example
  slug: atlassian-atlassianupdatecomment-example
- key_count: 6
  name: Atlassian Atlassianupdatecomponent Example
  slug: atlassian-atlassianupdatecomponent-example
- key_count: 6
  name: Atlassian Atlassianupdatecustomfield Example
  slug: atlassian-atlassianupdatecustomfield-example
- key_count: 6
  name: Atlassian Atlassianupdatecustomfieldconfiguration Example
  slug: atlassian-atlassianupdatecustomfieldconfiguration-example
- key_count: 6
  name: Atlassian Atlassianupdatecustomfieldcontext Example
  slug: atlassian-atlassianupdatecustomfieldcontext-example
- key_count: 6
  name: Atlassian Atlassianupdatecustomfieldoption Example
  slug: atlassian-atlassianupdatecustomfieldoption-example
- key_count: 6
  name: Atlassian Atlassianupdatecustomfieldvalue Example
  slug: atlassian-atlassianupdatecustomfieldvalue-example
- key_count: 6
  name: Atlassian Atlassianupdatedashboard Example
  slug: atlassian-atlassianupdatedashboard-example
- key_count: 6
  name: Atlassian Atlassianupdatedefaultprojectclassification Example
  slug: atlassian-atlassianupdatedefaultprojectclassification-example
- key_count: 6
  name: Atlassian Atlassianupdatedefaultscreenscheme Example
  slug: atlassian-atlassianupdatedefaultscreenscheme-example
- key_count: 6
  name: Atlassian Atlassianupdatedefaultworkflow Example
  slug: atlassian-atlassianupdatedefaultworkflow-example
- key_count: 6
  name: Atlassian Atlassianupdatedraftdefaultworkflow Example
  slug: atlassian-atlassianupdatedraftdefaultworkflow-example
- key_count: 6
  name: Atlassian Atlassianupdatedraftworkflowmapping Example
  slug: atlassian-atlassianupdatedraftworkflowmapping-example
- key_count: 6
  name: Atlassian Atlassianupdatefieldconfiguration Example
  slug: atlassian-atlassianupdatefieldconfiguration-example
- key_count: 6
  name: Atlassian Atlassianupdatefieldconfigurationitems Example
  slug: atlassian-atlassianupdatefieldconfigurationitems-example
- key_count: 6
  name: Atlassian Atlassianupdatefieldconfigurationscheme Example
  slug: atlassian-atlassianupdatefieldconfigurationscheme-example
- key_count: 6
  name: Atlassian Atlassianupdatefilter Example
  slug: atlassian-atlassianupdatefilter-example
- key_count: 6
  name: Atlassian Atlassianupdategadget Example
  slug: atlassian-atlassianupdategadget-example
- key_count: 6
  name: Atlassian Atlassianupdateissuefieldoption Example
  slug: atlassian-atlassianupdateissuefieldoption-example
- key_count: 6
  name: Atlassian Atlassianupdateissuelinktype Example
  slug: atlassian-atlassianupdateissuelinktype-example
- key_count: 6
  name: Atlassian Atlassianupdateissuesecurityscheme Example
  slug: atlassian-atlassianupdateissuesecurityscheme-example
- key_count: 6
  name: Atlassian Atlassianupdateissuetype Example
  slug: atlassian-atlassianupdateissuetype-example
- key_count: 6
  name: Atlassian Atlassianupdateissuetypescheme Example
  slug: atlassian-atlassianupdateissuetypescheme-example
- key_count: 6
  name: Atlassian Atlassianupdateissuetypescreenscheme Example
  slug: atlassian-atlassianupdateissuetypescreenscheme-example
- key_count: 6
  name: Atlassian Atlassianupdatemultiplecustomfieldvalues Example
  slug: atlassian-atlassianupdatemultiplecustomfieldvalues-example
- key_count: 6
  name: Atlassian Atlassianupdatenotificationscheme Example
  slug: atlassian-atlassianupdatenotificationscheme-example
- key_count: 6
  name: Atlassian Atlassianupdatepermissionscheme Example
  slug: atlassian-atlassianupdatepermissionscheme-example
- key_count: 6
  name: Atlassian Atlassianupdateprecomputations Example
  slug: atlassian-atlassianupdateprecomputations-example
- key_count: 6
  name: Atlassian Atlassianupdatepriority Example
  slug: atlassian-atlassianupdatepriority-example
- key_count: 6
  name: Atlassian Atlassianupdateproject Example
  slug: atlassian-atlassianupdateproject-example
- key_count: 6
  name: Atlassian Atlassianupdateprojectavatar Example
  slug: atlassian-atlassianupdateprojectavatar-example
- key_count: 6
  name: Atlassian Atlassianupdateprojectcategory Example
  slug: atlassian-atlassianupdateprojectcategory-example
- key_count: 6
  name: Atlassian Atlassianupdateprojectemail Example
  slug: atlassian-atlassianupdateprojectemail-example
- key_count: 6
  name: Atlassian Atlassianupdateremoteissuelink Example
  slug: atlassian-atlassianupdateremoteissuelink-example
- key_count: 6
  name: Atlassian Atlassianupdateresolution Example
  slug: atlassian-atlassianupdateresolution-example
- key_count: 6
  name: Atlassian Atlassianupdateschemes Example
  slug: atlassian-atlassianupdateschemes-example
- key_count: 6
  name: Atlassian Atlassianupdatescreen Example
  slug: atlassian-atlassianupdatescreen-example
- key_count: 6
  name: Atlassian Atlassianupdatescreenscheme Example
  slug: atlassian-atlassianupdatescreenscheme-example
- key_count: 6
  name: Atlassian Atlassianupdatesecuritylevel Example
  slug: atlassian-atlassianupdatesecuritylevel-example
- key_count: 6
  name: Atlassian Atlassianupdatestatuses Example
  slug: atlassian-atlassianupdatestatuses-example
- key_count: 6
  name: Atlassian Atlassianupdatethebranchingmodelconfigforaproject Example
  slug: atlassian-atlassianupdatethebranchingmodelconfigforaproject-example
- key_count: 6
  name: Atlassian Atlassianupdatethebranchingmodelconfigforarepository Example
  slug: atlassian-atlassianupdatethebranchingmodelconfigforarepository-example
- key_count: 6
  name: Atlassian Atlassianupdateuimodification Example
  slug: atlassian-atlassianupdateuimodification-example
- key_count: 6
  name: Atlassian Atlassianupdateversion Example
  slug: atlassian-atlassianupdateversion-example
- key_count: 6
  name: Atlassian Atlassianupdateworkflowmapping Example
  slug: atlassian-atlassianupdateworkflowmapping-example
- key_count: 6
  name: Atlassian Atlassianupdateworkflows Example
  slug: atlassian-atlassianupdateworkflows-example
- key_count: 6
  name: Atlassian Atlassianupdateworkflowscheme Example
  slug: atlassian-atlassianupdateworkflowscheme-example
- key_count: 6
  name: Atlassian Atlassianupdateworkflowschemedraft Example
  slug: atlassian-atlassianupdateworkflowschemedraft-example
- key_count: 6
  name: Atlassian Atlassianupdateworkflowschememappings Example
  slug: atlassian-atlassianupdateworkflowschememappings-example
- key_count: 6
  name: Atlassian Atlassianupdateworkflowtransitionproperty Example
  slug: atlassian-atlassianupdateworkflowtransitionproperty-example
- key_count: 6
  name: Atlassian Atlassianupdateworkflowtransitionruleconfigurations Example
  slug: atlassian-atlassianupdateworkflowtransitionruleconfigurations-example
- key_count: 6
  name: Atlassian Atlassianupdateworklog Example
  slug: atlassian-atlassianupdateworklog-example
- key_count: 6
  name: Atlassian Atlassianvalidatecreateworkflows Example
  slug: atlassian-atlassianvalidatecreateworkflows-example
- key_count: 6
  name: Atlassian Atlassianvalidateprojectkey Example
  slug: atlassian-atlassianvalidateprojectkey-example
- key_count: 6
  name: Atlassian Atlassianvalidateupdateworkflows Example
  slug: atlassian-atlassianvalidateupdateworkflows-example
- key_count: 6
  name: Atlassian Atlassianworkflowcapabilities Example
  slug: atlassian-atlassianworkflowcapabilities-example
- key_count: 6
  name: Atlassian Bitbucket Hook Events Paginated_Hook_Events Example
  slug: atlassian-bitbucket-hook-events-paginated_hook_events-example
- key_count: 0
  name: Atlassian Bitbucket Pull Requests A_Pullrequest_Comment_Task Example
  slug: atlassian-bitbucket-pull-requests-a_pullrequest_comment_task-example
- key_count: 2
  name: Atlassian Bitbucket Pull Requests A_Pullrequest_Task_Create Example
  slug: atlassian-bitbucket-pull-requests-a_pullrequest_task_create-example
- key_count: 2
  name: Atlassian Bitbucket Pull Requests A_Pullrequest_Task_Update Example
  slug: atlassian-bitbucket-pull-requests-a_pullrequest_task_update-example
- key_count: 0
  name: Atlassian Bitbucket Pull Requests Account Example
  slug: atlassian-bitbucket-pull-requests-account-example
- key_count: 1
  name: Atlassian Bitbucket Pull Requests Application_Property Example
  slug: atlassian-bitbucket-pull-requests-application_property-example
- key_count: 0
  name: Atlassian Bitbucket Pull Requests Comment Example
  slug: atlassian-bitbucket-pull-requests-comment-example
- key_count: 2
  name: Atlassian Bitbucket Pull Requests Comment_Resolution Example
  slug: atlassian-bitbucket-pull-requests-comment_resolution-example
- key_count: 0
  name: Atlassian Bitbucket Pull Requests Commitstatus Example
  slug: atlassian-bitbucket-pull-requests-commitstatus-example
- key_count: 6
  name: Atlassian Bitbucket Pull Requests Paginated_Commitstatuses Example
  slug: atlassian-bitbucket-pull-requests-paginated_commitstatuses-example
- key_count: 6
  name: Atlassian Bitbucket Pull Requests Paginated_Pullrequest_Comments Example
  slug: atlassian-bitbucket-pull-requests-paginated_pullrequest_comments-example
- key_count: 6
  name: Atlassian Bitbucket Pull Requests Paginated_Pullrequests Example
  slug: atlassian-bitbucket-pull-requests-paginated_pullrequests-example
- key_count: 6
  name: Atlassian Bitbucket Pull Requests Paginated_Tasks Example
  slug: atlassian-bitbucket-pull-requests-paginated_tasks-example
- key_count: 0
  name: Atlassian Bitbucket Pull Requests Participant Example
  slug: atlassian-bitbucket-pull-requests-participant-example
- key_count: 0
  name: Atlassian Bitbucket Pull Requests Pullrequest Example
  slug: atlassian-bitbucket-pull-requests-pullrequest-example
- key_count: 0
  name: Atlassian Bitbucket Pull Requests Pullrequest_Comment Example
  slug: atlassian-bitbucket-pull-requests-pullrequest_comment-example
- key_count: 4
  name: Atlassian Bitbucket Pull Requests Pullrequest_Merge_Parameters Example
  slug: atlassian-bitbucket-pull-requests-pullrequest_merge_parameters-example
- key_count: 0
  name: Atlassian Bitbucket Repositories A_Pull_Request_Task Example
  slug: atlassian-bitbucket-repositories-a_pull_request_task-example
- key_count: 0
  name: Atlassian Bitbucket Repositories A_Pullrequest_Comment_Task Example
  slug: atlassian-bitbucket-repositories-a_pullrequest_comment_task-example
- key_count: 2
  name: Atlassian Bitbucket Repositories A_Pullrequest_Task_Create Example
  slug: atlassian-bitbucket-repositories-a_pullrequest_task_create-example
- key_count: 2
  name: Atlassian Bitbucket Repositories A_Pullrequest_Task_Update Example
  slug: atlassian-bitbucket-repositories-a_pullrequest_task_update-example
- key_count: 0
  name: Atlassian Bitbucket Repositories Account Example
  slug: atlassian-bitbucket-repositories-account-example
- key_count: 0
  name: Atlassian Bitbucket Repositories Account_Links Example
  slug: atlassian-bitbucket-repositories-account_links-example
- key_count: 1
  name: Atlassian Bitbucket Repositories Application_Property Example
  slug: atlassian-bitbucket-repositories-application_property-example
- key_count: 0
  name: Atlassian Bitbucket Repositories Author Example
  slug: atlassian-bitbucket-repositories-author-example
- key_count: 0
  name: Atlassian Bitbucket Repositories Base_Commit Example
  slug: atlassian-bitbucket-repositories-base_commit-example
- key_count: 0
  name: Atlassian Bitbucket Repositories Branch Example
  slug: atlassian-bitbucket-repositories-branch-example
- key_count: 0
  name: Atlassian Bitbucket Repositories Branching_Model Example
  slug: atlassian-bitbucket-repositories-branching_model-example
- key_count: 0
  name: Atlassian Bitbucket Repositories Branching_Model_Settings Example
  slug: atlassian-bitbucket-repositories-branching_model_settings-example
- key_count: 0
  name: Atlassian Bitbucket Repositories Branchrestriction Example
  slug: atlassian-bitbucket-repositories-branchrestriction-example
- key_count: 0
  name: Atlassian Bitbucket Repositories Comment Example
  slug: atlassian-bitbucket-repositories-comment-example
- key_count: 2
  name: Atlassian Bitbucket Repositories Comment_Resolution Example
  slug: atlassian-bitbucket-repositories-comment_resolution-example
- key_count: 0
  name: Atlassian Bitbucket Repositories Commit Example
  slug: atlassian-bitbucket-repositories-commit-example
- key_count: 0
  name: Atlassian Bitbucket Repositories Commit_Comment Example
  slug: atlassian-bitbucket-repositories-commit_comment-example
- key_count: 4
  name: Atlassian Bitbucket Repositories Commit_File Example
  slug: atlassian-bitbucket-repositories-commit_file-example
- key_count: 0
  name: Atlassian Bitbucket Repositories Commitstatus Example
  slug: atlassian-bitbucket-repositories-commitstatus-example
- key_count: 0
  name: Atlassian Bitbucket Repositories Component Example
  slug: atlassian-bitbucket-repositories-component-example
- key_count: 2
  name: Atlassian Bitbucket Repositories Default_Reviewer_And_Type Example
  slug: atlassian-bitbucket-repositories-default_reviewer_and_type-example
- key_count: 0
  name: Atlassian Bitbucket Repositories Deploy_Key Example
  slug: atlassian-bitbucket-repositories-deploy_key-example
- key_count: 0
  name: Atlassian Bitbucket Repositories Deployment Example
  slug: atlassian-bitbucket-repositories-deployment-example
- key_count: 0
  name: Atlassian Bitbucket Repositories Deployment_Environment Example
  slug: atlassian-bitbucket-repositories-deployment_environment-example
- key_count: 0
  name: Atlassian Bitbucket Repositories Deployment_Release Example
  slug: atlassian-bitbucket-repositories-deployment_release-example
- key_count: 0
  name: Atlassian Bitbucket Repositories Deployment_State Example
  slug: atlassian-bitbucket-repositories-deployment_state-example
- key_count: 0
  name: Atlassian Bitbucket Repositories Deployment_Variable Example
  slug: atlassian-bitbucket-repositories-deployment_variable-example
- key_count: 4
  name: Atlassian Bitbucket Repositories Diffstat Example
  slug: atlassian-bitbucket-repositories-diffstat-example
- key_count: 0
  name: Atlassian Bitbucket Repositories Effective_Repo_Branching_Model Example
  slug: atlassian-bitbucket-repositories-effective_repo_branching_model-example
- key_count: 2
  name: Atlassian Bitbucket Repositories Error Example
  slug: atlassian-bitbucket-repositories-error-example
- key_count: 5
  name: Atlassian Bitbucket Repositories Export_Options Example
  slug: atlassian-bitbucket-repositories-export_options-example
- key_count: 0
  name: Atlassian Bitbucket Repositories Group Example
  slug: atlassian-bitbucket-repositories-group-example
- key_count: 0
  name: Atlassian Bitbucket Repositories Issue Example
  slug: atlassian-bitbucket-repositories-issue-example
- key_count: 0
  name: Atlassian Bitbucket Repositories Issue_Attachment Example
  slug: atlassian-bitbucket-repositories-issue_attachment-example
- key_count: 6
  name: Atlassian Bitbucket Repositories Issue_Change Example
  slug: atlassian-bitbucket-repositories-issue_change-example
- key_count: 0
  name: Atlassian Bitbucket Repositories Issue_Comment Example
  slug: atlassian-bitbucket-repositories-issue_comment-example
- key_count: 6
  name: Atlassian Bitbucket Repositories Issue_Job_Status Example
  slug: atlassian-bitbucket-repositories-issue_job_status-example
- key_count: 2
  name: Atlassian Bitbucket Repositories Link Example
  slug: atlassian-bitbucket-repositories-link-example
- key_count: 0
  name: Atlassian Bitbucket Repositories Milestone Example
  slug: atlassian-bitbucket-repositories-milestone-example
- key_count: 1
  name: Atlassian Bitbucket Repositories Object Example
  slug: atlassian-bitbucket-repositories-object-example
- key_count: 6
  name: Atlassian Bitbucket Repositories Paginated_Accounts Example
  slug: atlassian-bitbucket-repositories-paginated_accounts-example
- key_count: 6
  name: Atlassian Bitbucket Repositories Paginated_Annotations Example
  slug: atlassian-bitbucket-repositories-paginated_annotations-example
- key_count: 6
  name: Atlassian Bitbucket Repositories Paginated_Branches Example
  slug: atlassian-bitbucket-repositories-paginated_branches-example
- key_count: 6
  name: Atlassian Bitbucket Repositories Paginated_Branchrestrictions Example
  slug: atlassian-bitbucket-repositories-paginated_branchrestrictions-example
- key_count: 6
  name: Atlassian Bitbucket Repositories Paginated_Changeset Example
  slug: atlassian-bitbucket-repositories-paginated_changeset-example
- key_count: 6
  name: Atlassian Bitbucket Repositories Paginated_Commit_Comments Example
  slug: atlassian-bitbucket-repositories-paginated_commit_comments-example
- key_count: 6
  name: Atlassian Bitbucket Repositories Paginated_Commitstatuses Example
  slug: atlassian-bitbucket-repositories-paginated_commitstatuses-example
- key_count: 6
  name: Atlassian Bitbucket Repositories Paginated_Components Example
  slug: atlassian-bitbucket-repositories-paginated_components-example
- key_count: 6
  name: Atlassian Bitbucket Repositories Paginated_Default_Reviewer_And_Type Example
  slug: atlassian-bitbucket-repositories-paginated_default_reviewer_and_type-example
- key_count: 6
  name: Atlassian Bitbucket Repositories Paginated_Deploy_Keys Example
  slug: atlassian-bitbucket-repositories-paginated_deploy_keys-example
- key_count: 6
  name: Atlassian Bitbucket Repositories Paginated_Deployment_Variable Example
  slug: atlassian-bitbucket-repositories-paginated_deployment_variable-example
- key_count: 6
  name: Atlassian Bitbucket Repositories Paginated_Deployments Example
  slug: atlassian-bitbucket-repositories-paginated_deployments-example
- key_count: 6
  name: Atlassian Bitbucket Repositories Paginated_Diffstats Example
  slug: atlassian-bitbucket-repositories-paginated_diffstats-example
- key_count: 6
  name: Atlassian Bitbucket Repositories Paginated_Environments Example
  slug: atlassian-bitbucket-repositories-paginated_environments-example
- key_count: 6
  name: Atlassian Bitbucket Repositories Paginated_Files Example
  slug: atlassian-bitbucket-repositories-paginated_files-example
- key_count: 6
  name: Atlassian Bitbucket Repositories Paginated_Issue_Attachments Example
  slug: atlassian-bitbucket-repositories-paginated_issue_attachments-example
- key_count: 6
  name: Atlassian Bitbucket Repositories Paginated_Issue_Comments Example
  slug: atlassian-bitbucket-repositories-paginated_issue_comments-example
- key_count: 6
  name: Atlassian Bitbucket Repositories Paginated_Issues Example
  slug: atlassian-bitbucket-repositories-paginated_issues-example
- key_count: 6
  name: Atlassian Bitbucket Repositories Paginated_Log_Entries Example
  slug: atlassian-bitbucket-repositories-paginated_log_entries-example
- key_count: 6
  name: Atlassian Bitbucket Repositories Paginated_Milestones Example
  slug: atlassian-bitbucket-repositories-paginated_milestones-example
- key_count: 6
  name: Atlassian Bitbucket Repositories Paginated_Pipeline_Caches Example
  slug: atlassian-bitbucket-repositories-paginated_pipeline_caches-example
- key_count: 6
  name: Atlassian Bitbucket Repositories Paginated_Pipeline_Known_Hosts Example
  slug: atlassian-bitbucket-repositories-paginated_pipeline_known_hosts-example
- key_count: 6
  name: Atlassian Bitbucket Repositories Paginated_Pipeline_Schedule_Executions Example
  slug: atlassian-bitbucket-repositories-paginated_pipeline_schedule_executions-example
- key_count: 6
  name: Atlassian Bitbucket Repositories Paginated_Pipeline_Schedules Example
  slug: atlassian-bitbucket-repositories-paginated_pipeline_schedules-example
- key_count: 6
  name: Atlassian Bitbucket Repositories Paginated_Pipeline_Steps Example
  slug: atlassian-bitbucket-repositories-paginated_pipeline_steps-example
- key_count: 6
  name: Atlassian Bitbucket Repositories Paginated_Pipeline_Variables Example
  slug: atlassian-bitbucket-repositories-paginated_pipeline_variables-example
- key_count: 6
  name: Atlassian Bitbucket Repositories Paginated_Pipelines Example
  slug: atlassian-bitbucket-repositories-paginated_pipelines-example
- key_count: 6
  name: Atlassian Bitbucket Repositories Paginated_Pullrequest_Comments Example
  slug: atlassian-bitbucket-repositories-paginated_pullrequest_comments-example
- key_count: 6
  name: Atlassian Bitbucket Repositories Paginated_Pullrequests Example
  slug: atlassian-bitbucket-repositories-paginated_pullrequests-example
- key_count: 6
  name: Atlassian Bitbucket Repositories Paginated_Refs Example
  slug: atlassian-bitbucket-repositories-paginated_refs-example
- key_count: 6
  name: Atlassian Bitbucket Repositories Paginated_Reports Example
  slug: atlassian-bitbucket-repositories-paginated_reports-example
- key_count: 6
  name: Atlassian Bitbucket Repositories Paginated_Repositories Example
  slug: atlassian-bitbucket-repositories-paginated_repositories-example
- key_count: 6
  name: Atlassian Bitbucket Repositories Paginated_Repository_Group_Permissions Example
  slug: atlassian-bitbucket-repositories-paginated_repository_group_permissions-example
- key_count: 6
  name: Atlassian Bitbucket Repositories Paginated_Repository_Permissions Example
  slug: atlassian-bitbucket-repositories-paginated_repository_permissions-example
- key_count: 6
  name: Atlassian Bitbucket Repositories Paginated_Repository_User_Permissions Example
  slug: atlassian-bitbucket-repositories-paginated_repository_user_permissions-example
- key_count: 6
  name: Atlassian Bitbucket Repositories Paginated_Tags Example
  slug: atlassian-bitbucket-repositories-paginated_tags-example
- key_count: 6
  name: Atlassian Bitbucket Repositories Paginated_Tasks Example
  slug: atlassian-bitbucket-repositories-paginated_tasks-example
- key_count: 6
  name: Atlassian Bitbucket Repositories Paginated_Treeentries Example
  slug: atlassian-bitbucket-repositories-paginated_treeentries-example
- key_count: 6
  name: Atlassian Bitbucket Repositories Paginated_Versions Example
  slug: atlassian-bitbucket-repositories-paginated_versions-example
- key_count: 6
  name: Atlassian Bitbucket Repositories Paginated_Webhook_Subscriptions Example
  slug: atlassian-bitbucket-repositories-paginated_webhook_subscriptions-example
- key_count: 0
  name: Atlassian Bitbucket Repositories Participant Example
  slug: atlassian-bitbucket-repositories-participant-example
- key_count: 0
  name: Atlassian Bitbucket Repositories Pipeline Example
  slug: atlassian-bitbucket-repositories-pipeline-example
- key_count: 0
  name: Atlassian Bitbucket Repositories Pipeline_Build_Number Example
  slug: atlassian-bitbucket-repositories-pipeline_build_number-example
- key_count: 0
  name: Atlassian Bitbucket Repositories Pipeline_Cache Example
  slug: atlassian-bitbucket-repositories-pipeline_cache-example
- key_count: 1
  name: Atlassian Bitbucket Repositories Pipeline_Cache_Content_Uri Example
  slug: atlassian-bitbucket-repositories-pipeline_cache_content_uri-example
- key_count: 2
  name: Atlassian Bitbucket Repositories Pipeline_Command Example
  slug: atlassian-bitbucket-repositories-pipeline_command-example
- key_count: 4
  name: Atlassian Bitbucket Repositories Pipeline_Image Example
  slug: atlassian-bitbucket-repositories-pipeline_image-example
- key_count: 0
  name: Atlassian Bitbucket Repositories Pipeline_Known_Host Example
  slug: atlassian-bitbucket-repositories-pipeline_known_host-example
- key_count: 0
  name: Atlassian Bitbucket Repositories Pipeline_Ref_Target Example
  slug: atlassian-bitbucket-repositories-pipeline_ref_target-example
- key_count: 0
  name: Atlassian Bitbucket Repositories Pipeline_Schedule Example
  slug: atlassian-bitbucket-repositories-pipeline_schedule-example
- key_count: 0
  name: Atlassian Bitbucket Repositories Pipeline_Schedule_Execution Example
  slug: atlassian-bitbucket-repositories-pipeline_schedule_execution-example
- key_count: 0
  name: Atlassian Bitbucket Repositories Pipeline_Schedule_Post_Request_Body Example
  slug: atlassian-bitbucket-repositories-pipeline_schedule_post_request_body-example
- key_count: 0
  name: Atlassian Bitbucket Repositories Pipeline_Schedule_Put_Request_Body Example
  slug: atlassian-bitbucket-repositories-pipeline_schedule_put_request_body-example
- key_count: 0
  name: Atlassian Bitbucket Repositories Pipeline_Selector Example
  slug: atlassian-bitbucket-repositories-pipeline_selector-example
- key_count: 0
  name: Atlassian Bitbucket Repositories Pipeline_Ssh_Key_Pair Example
  slug: atlassian-bitbucket-repositories-pipeline_ssh_key_pair-example
- key_count: 0
  name: Atlassian Bitbucket Repositories Pipeline_Ssh_Public_Key Example
  slug: atlassian-bitbucket-repositories-pipeline_ssh_public_key-example
- key_count: 0
  name: Atlassian Bitbucket Repositories Pipeline_State Example
  slug: atlassian-bitbucket-repositories-pipeline_state-example
- key_count: 0
  name: Atlassian Bitbucket Repositories Pipeline_Step Example
  slug: atlassian-bitbucket-repositories-pipeline_step-example
- key_count: 0
  name: Atlassian Bitbucket Repositories Pipeline_Step_State Example
  slug: atlassian-bitbucket-repositories-pipeline_step_state-example
- key_count: 0
  name: Atlassian Bitbucket Repositories Pipeline_Target Example
  slug: atlassian-bitbucket-repositories-pipeline_target-example
- key_count: 0
  name: Atlassian Bitbucket Repositories Pipeline_Trigger Example
  slug: atlassian-bitbucket-repositories-pipeline_trigger-example
- key_count: 0
  name: Atlassian Bitbucket Repositories Pipeline_Variable Example
  slug: atlassian-bitbucket-repositories-pipeline_variable-example
- key_count: 0
  name: Atlassian Bitbucket Repositories Pipelines_Config Example
  slug: atlassian-bitbucket-repositories-pipelines_config-example
- key_count: 0
  name: Atlassian Bitbucket Repositories Project Example
  slug: atlassian-bitbucket-repositories-project-example
- key_count: 0
  name: Atlassian Bitbucket Repositories Pullrequest Example
  slug: atlassian-bitbucket-repositories-pullrequest-example
- key_count: 0
  name: Atlassian Bitbucket Repositories Pullrequest_Comment Example
  slug: atlassian-bitbucket-repositories-pullrequest_comment-example
- key_count: 2
  name: Atlassian Bitbucket Repositories Pullrequest_Endpoint Example
  slug: atlassian-bitbucket-repositories-pullrequest_endpoint-example
- key_count: 4
  name: Atlassian Bitbucket Repositories Pullrequest_Merge_Parameters Example
  slug: atlassian-bitbucket-repositories-pullrequest_merge_parameters-example
- key_count: 3
  name: Atlassian Bitbucket Repositories Ref Example
  slug: atlassian-bitbucket-repositories-ref-example
- key_count: 0
  name: Atlassian Bitbucket Repositories Report Example
  slug: atlassian-bitbucket-repositories-report-example
- key_count: 0
  name: Atlassian Bitbucket Repositories Report_Annotation Example
  slug: atlassian-bitbucket-repositories-report_annotation-example
- key_count: 3
  name: Atlassian Bitbucket Repositories Report_Data Example
  slug: atlassian-bitbucket-repositories-report_data-example
- key_count: 0
  name: Atlassian Bitbucket Repositories Repository Example
  slug: atlassian-bitbucket-repositories-repository-example
- key_count: 3
  name: Atlassian Bitbucket Repositories Repository_Group_Permission Example
  slug: atlassian-bitbucket-repositories-repository_group_permission-example
- key_count: 2
  name: Atlassian Bitbucket Repositories Repository_Inheritance_State Example
  slug: atlassian-bitbucket-repositories-repository_inheritance_state-example
- key_count: 2
  name: Atlassian Bitbucket Repositories Repository_Permission Example
  slug: atlassian-bitbucket-repositories-repository_permission-example
- key_count: 3
  name: Atlassian Bitbucket Repositories Repository_User_Permission Example
  slug: atlassian-bitbucket-repositories-repository_user_permission-example
- key_count: 0
  name: Atlassian Bitbucket Repositories Tag Example
  slug: atlassian-bitbucket-repositories-tag-example
- key_count: 7
  name: Atlassian Bitbucket Repositories Task Example
  slug: atlassian-bitbucket-repositories-task-example
- key_count: 0
  name: Atlassian Bitbucket Repositories Team Example
  slug: atlassian-bitbucket-repositories-team-example
- key_count: 0
  name: Atlassian Bitbucket Repositories Team_Links Example
  slug: atlassian-bitbucket-repositories-team_links-example
- key_count: 2
  name: Atlassian Bitbucket Repositories Treeentry Example
  slug: atlassian-bitbucket-repositories-treeentry-example
- key_count: 0
  name: Atlassian Bitbucket Repositories User Example
  slug: atlassian-bitbucket-repositories-user-example
- key_count: 0
  name: Atlassian Bitbucket Repositories User_Links Example
  slug: atlassian-bitbucket-repositories-user_links-example
- key_count: 0
  name: Atlassian Bitbucket Repositories Version Example
  slug: atlassian-bitbucket-repositories-version-example
- key_count: 0
  name: Atlassian Bitbucket Repositories Webhook_Subscription Example
  slug: atlassian-bitbucket-repositories-webhook_subscription-example
- key_count: 0
  name: Atlassian Bitbucket Repositories Workspace Example
  slug: atlassian-bitbucket-repositories-workspace-example
- key_count: 0
  name: Atlassian Bitbucket Snippets Account Example
  slug: atlassian-bitbucket-snippets-account-example
- key_count: 0
  name: Atlassian Bitbucket Snippets Account_Links Example
  slug: atlassian-bitbucket-snippets-account_links-example
- key_count: 0
  name: Atlassian Bitbucket Snippets Base_Commit Example
  slug: atlassian-bitbucket-snippets-base_commit-example
- key_count: 2
  name: Atlassian Bitbucket Snippets Error Example
  slug: atlassian-bitbucket-snippets-error-example
- key_count: 1
  name: Atlassian Bitbucket Snippets Object Example
  slug: atlassian-bitbucket-snippets-object-example
- key_count: 6
  name: Atlassian Bitbucket Snippets Paginated_Accounts Example
  slug: atlassian-bitbucket-snippets-paginated_accounts-example
- key_count: 6
  name: Atlassian Bitbucket Snippets Paginated_Snippet_Comments Example
  slug: atlassian-bitbucket-snippets-paginated_snippet_comments-example
- key_count: 6
  name: Atlassian Bitbucket Snippets Paginated_Snippet_Commit Example
  slug: atlassian-bitbucket-snippets-paginated_snippet_commit-example
- key_count: 6
  name: Atlassian Bitbucket Snippets Paginated_Snippets Example
  slug: atlassian-bitbucket-snippets-paginated_snippets-example
- key_count: 0
  name: Atlassian Bitbucket Snippets Snippet Example
  slug: atlassian-bitbucket-snippets-snippet-example
- key_count: 0
  name: Atlassian Bitbucket Snippets Snippet_Comment Example
  slug: atlassian-bitbucket-snippets-snippet_comment-example
- key_count: 0
  name: Atlassian Bitbucket Snippets Snippet_Commit Example
  slug: atlassian-bitbucket-snippets-snippet_commit-example
- key_count: 0
  name: Atlassian Bitbucket Teams Account Example
  slug: atlassian-bitbucket-teams-account-example
- key_count: 0
  name: Atlassian Bitbucket Teams Account_Links Example
  slug: atlassian-bitbucket-teams-account_links-example
- key_count: 0
  name: Atlassian Bitbucket Teams Author Example
  slug: atlassian-bitbucket-teams-author-example
- key_count: 0
  name: Atlassian Bitbucket Teams Base_Commit Example
  slug: atlassian-bitbucket-teams-base_commit-example
- key_count: 0
  name: Atlassian Bitbucket Teams Branch Example
  slug: atlassian-bitbucket-teams-branch-example
- key_count: 0
  name: Atlassian Bitbucket Teams Commit Example
  slug: atlassian-bitbucket-teams-commit-example
- key_count: 4
  name: Atlassian Bitbucket Teams Commit_File Example
  slug: atlassian-bitbucket-teams-commit_file-example
- key_count: 2
  name: Atlassian Bitbucket Teams Error Example
  slug: atlassian-bitbucket-teams-error-example
- key_count: 2
  name: Atlassian Bitbucket Teams Link Example
  slug: atlassian-bitbucket-teams-link-example
- key_count: 1
  name: Atlassian Bitbucket Teams Object Example
  slug: atlassian-bitbucket-teams-object-example
- key_count: 6
  name: Atlassian Bitbucket Teams Paginated_Pipeline_Variables Example
  slug: atlassian-bitbucket-teams-paginated_pipeline_variables-example
- key_count: 0
  name: Atlassian Bitbucket Teams Participant Example
  slug: atlassian-bitbucket-teams-participant-example
- key_count: 0
  name: Atlassian Bitbucket Teams Pipeline_Variable Example
  slug: atlassian-bitbucket-teams-pipeline_variable-example
- key_count: 0
  name: Atlassian Bitbucket Teams Project Example
  slug: atlassian-bitbucket-teams-project-example
- key_count: 3
  name: Atlassian Bitbucket Teams Ref Example
  slug: atlassian-bitbucket-teams-ref-example
- key_count: 0
  name: Atlassian Bitbucket Teams Repository Example
  slug: atlassian-bitbucket-teams-repository-example
- key_count: 4
  name: Atlassian Bitbucket Teams Search_Code_Search_Result Example
  slug: atlassian-bitbucket-teams-search_code_search_result-example
- key_count: 1
  name: Atlassian Bitbucket Teams Search_Content_Match Example
  slug: atlassian-bitbucket-teams-search_content_match-example
- key_count: 2
  name: Atlassian Bitbucket Teams Search_Line Example
  slug: atlassian-bitbucket-teams-search_line-example
- key_count: 7
  name: Atlassian Bitbucket Teams Search_Result_Page Example
  slug: atlassian-bitbucket-teams-search_result_page-example
- key_count: 2
  name: Atlassian Bitbucket Teams Search_Segment Example
  slug: atlassian-bitbucket-teams-search_segment-example
- key_count: 0
  name: Atlassian Bitbucket Teams Team Example
  slug: atlassian-bitbucket-teams-team-example
- key_count: 0
  name: Atlassian Bitbucket Teams Team_Links Example
  slug: atlassian-bitbucket-teams-team_links-example
- key_count: 0
  name: Atlassian Bitbucket User Account Example
  slug: atlassian-bitbucket-user-account-example
- key_count: 0
  name: Atlassian Bitbucket User Account_Links Example
  slug: atlassian-bitbucket-user-account_links-example
- key_count: 1
  name: Atlassian Bitbucket User Application_Property Example
  slug: atlassian-bitbucket-user-application_property-example
- key_count: 0
  name: Atlassian Bitbucket User Author Example
  slug: atlassian-bitbucket-user-author-example
- key_count: 0
  name: Atlassian Bitbucket User Base_Commit Example
  slug: atlassian-bitbucket-user-base_commit-example
- key_count: 0
  name: Atlassian Bitbucket User Branch Example
  slug: atlassian-bitbucket-user-branch-example
- key_count: 0
  name: Atlassian Bitbucket User Commit Example
  slug: atlassian-bitbucket-user-commit-example
- key_count: 4
  name: Atlassian Bitbucket User Commit_File Example
  slug: atlassian-bitbucket-user-commit_file-example
- key_count: 2
  name: Atlassian Bitbucket User Error Example
  slug: atlassian-bitbucket-user-error-example
- key_count: 2
  name: Atlassian Bitbucket User Link Example
  slug: atlassian-bitbucket-user-link-example
- key_count: 1
  name: Atlassian Bitbucket User Object Example
  slug: atlassian-bitbucket-user-object-example
- key_count: 6
  name: Atlassian Bitbucket User Paginated_Pipeline_Variables Example
  slug: atlassian-bitbucket-user-paginated_pipeline_variables-example
- key_count: 6
  name: Atlassian Bitbucket User Paginated_Project_User_Permissions Example
  slug: atlassian-bitbucket-user-paginated_project_user_permissions-example
- key_count: 6
  name: Atlassian Bitbucket User Paginated_Repository_Permissions Example
  slug: atlassian-bitbucket-user-paginated_repository_permissions-example
- key_count: 6
  name: Atlassian Bitbucket User Paginated_Repository_User_Permissions Example
  slug: atlassian-bitbucket-user-paginated_repository_user_permissions-example
- key_count: 6
  name: Atlassian Bitbucket User Paginated_Ssh_User_Keys Example
  slug: atlassian-bitbucket-user-paginated_ssh_user_keys-example
- key_count: 6
  name: Atlassian Bitbucket User Paginated_Workspace_Memberships Example
  slug: atlassian-bitbucket-user-paginated_workspace_memberships-example
- key_count: 0
  name: Atlassian Bitbucket User Participant Example
  slug: atlassian-bitbucket-user-participant-example
- key_count: 0
  name: Atlassian Bitbucket User Pipeline_Variable Example
  slug: atlassian-bitbucket-user-pipeline_variable-example
- key_count: 0
  name: Atlassian Bitbucket User Project Example
  slug: atlassian-bitbucket-user-project-example
- key_count: 3
  name: Atlassian Bitbucket User Project_User_Permission Example
  slug: atlassian-bitbucket-user-project_user_permission-example
- key_count: 3
  name: Atlassian Bitbucket User Ref Example
  slug: atlassian-bitbucket-user-ref-example
- key_count: 0
  name: Atlassian Bitbucket User Repository Example
  slug: atlassian-bitbucket-user-repository-example
- key_count: 2
  name: Atlassian Bitbucket User Repository_Permission Example
  slug: atlassian-bitbucket-user-repository_permission-example
- key_count: 3
  name: Atlassian Bitbucket User Repository_User_Permission Example
  slug: atlassian-bitbucket-user-repository_user_permission-example
- key_count: 4
  name: Atlassian Bitbucket User Search_Code_Search_Result Example
  slug: atlassian-bitbucket-user-search_code_search_result-example
- key_count: 1
  name: Atlassian Bitbucket User Search_Content_Match Example
  slug: atlassian-bitbucket-user-search_content_match-example
- key_count: 2
  name: Atlassian Bitbucket User Search_Line Example
  slug: atlassian-bitbucket-user-search_line-example
- key_count: 7
  name: Atlassian Bitbucket User Search_Result_Page Example
  slug: atlassian-bitbucket-user-search_result_page-example
- key_count: 2
  name: Atlassian Bitbucket User Search_Segment Example
  slug: atlassian-bitbucket-user-search_segment-example
- key_count: 0
  name: Atlassian Bitbucket User Ssh_Account_Key Example
  slug: atlassian-bitbucket-user-ssh_account_key-example
- key_count: 0
  name: Atlassian Bitbucket User Ssh_Key Example
  slug: atlassian-bitbucket-user-ssh_key-example
- key_count: 0
  name: Atlassian Bitbucket User Team Example
  slug: atlassian-bitbucket-user-team-example
- key_count: 0
  name: Atlassian Bitbucket User Team_Links Example
  slug: atlassian-bitbucket-user-team_links-example
- key_count: 0
  name: Atlassian Bitbucket User User Example
  slug: atlassian-bitbucket-user-user-example
- key_count: 0
  name: Atlassian Bitbucket User User_Links Example
  slug: atlassian-bitbucket-user-user_links-example
- key_count: 0
  name: Atlassian Bitbucket User Workspace Example
  slug: atlassian-bitbucket-user-workspace-example
- key_count: 0
  name: Atlassian Bitbucket User Workspace_Membership Example
  slug: atlassian-bitbucket-user-workspace_membership-example
- key_count: 0
  name: Atlassian Bitbucket Workspaces Account Example
  slug: atlassian-bitbucket-workspaces-account-example
- key_count: 0
  name: Atlassian Bitbucket Workspaces Account_Links Example
  slug: atlassian-bitbucket-workspaces-account_links-example
- key_count: 0
  name: Atlassian Bitbucket Workspaces Base_Commit Example
  slug: atlassian-bitbucket-workspaces-base_commit-example
- key_count: 0
  name: Atlassian Bitbucket Workspaces Branch Example
  slug: atlassian-bitbucket-workspaces-branch-example
- key_count: 0
  name: Atlassian Bitbucket Workspaces Branching_Model_Settings Example
  slug: atlassian-bitbucket-workspaces-branching_model_settings-example
- key_count: 0
  name: Atlassian Bitbucket Workspaces Commit Example
  slug: atlassian-bitbucket-workspaces-commit-example
- key_count: 4
  name: Atlassian Bitbucket Workspaces Commit_File Example
  slug: atlassian-bitbucket-workspaces-commit_file-example
- key_count: 2
  name: Atlassian Bitbucket Workspaces Default_Reviewer_And_Type Example
  slug: atlassian-bitbucket-workspaces-default_reviewer_and_type-example
- key_count: 2
  name: Atlassian Bitbucket Workspaces Error Example
  slug: atlassian-bitbucket-workspaces-error-example
- key_count: 0
  name: Atlassian Bitbucket Workspaces Group Example
  slug: atlassian-bitbucket-workspaces-group-example
- key_count: 2
  name: Atlassian Bitbucket Workspaces Link Example
  slug: atlassian-bitbucket-workspaces-link-example
- key_count: 1
  name: Atlassian Bitbucket Workspaces Object Example
  slug: atlassian-bitbucket-workspaces-object-example
- key_count: 6
  name: Atlassian Bitbucket Workspaces Paginated_Default_Reviewer_And_Type Example
  slug: atlassian-bitbucket-workspaces-paginated_default_reviewer_and_type-example
- key_count: 6
  name: Atlassian Bitbucket Workspaces Paginated_Pipeline_Variables Example
  slug: atlassian-bitbucket-workspaces-paginated_pipeline_variables-example
- key_count: 6
  name: Atlassian Bitbucket Workspaces Paginated_Project_Deploy_Keys Example
  slug: atlassian-bitbucket-workspaces-paginated_project_deploy_keys-example
- key_count: 6
  name: Atlassian Bitbucket Workspaces Paginated_Project_Group_Permissions Example
  slug: atlassian-bitbucket-workspaces-paginated_project_group_permissions-example
- key_count: 6
  name: Atlassian Bitbucket Workspaces Paginated_Project_User_Permissions Example
  slug: atlassian-bitbucket-workspaces-paginated_project_user_permissions-example
- key_count: 6
  name: Atlassian Bitbucket Workspaces Paginated_Projects Example
  slug: atlassian-bitbucket-workspaces-paginated_projects-example
- key_count: 6
  name: Atlassian Bitbucket Workspaces Paginated_Repository_Permissions Example
  slug: atlassian-bitbucket-workspaces-paginated_repository_permissions-example
- key_count: 6
  name: Atlassian Bitbucket Workspaces Paginated_Webhook_Subscriptions Example
  slug: atlassian-bitbucket-workspaces-paginated_webhook_subscriptions-example
- key_count: 6
  name: Atlassian Bitbucket Workspaces Paginated_Workspace_Memberships Example
  slug: atlassian-bitbucket-workspaces-paginated_workspace_memberships-example
- key_count: 0
  name: Atlassian Bitbucket Workspaces Participant Example
  slug: atlassian-bitbucket-workspaces-participant-example
- key_count: 0
  name: Atlassian Bitbucket Workspaces Pipeline_Variable Example
  slug: atlassian-bitbucket-workspaces-pipeline_variable-example
- key_count: 0
  name: Atlassian Bitbucket Workspaces Project Example
  slug: atlassian-bitbucket-workspaces-project-example
- key_count: 0
  name: Atlassian Bitbucket Workspaces Project_Branching_Model Example
  slug: atlassian-bitbucket-workspaces-project_branching_model-example
- key_count: 0
  name: Atlassian Bitbucket Workspaces Project_Deploy_Key Example
  slug: atlassian-bitbucket-workspaces-project_deploy_key-example
- key_count: 3
  name: Atlassian Bitbucket Workspaces Project_Group_Permission Example
  slug: atlassian-bitbucket-workspaces-project_group_permission-example
- key_count: 3
  name: Atlassian Bitbucket Workspaces Project_User_Permission Example
  slug: atlassian-bitbucket-workspaces-project_user_permission-example
- key_count: 0
  name: Atlassian Bitbucket Workspaces Repository Example
  slug: atlassian-bitbucket-workspaces-repository-example
- key_count: 2
  name: Atlassian Bitbucket Workspaces Repository_Permission Example
  slug: atlassian-bitbucket-workspaces-repository_permission-example
- key_count: 4
  name: Atlassian Bitbucket Workspaces Search_Code_Search_Result Example
  slug: atlassian-bitbucket-workspaces-search_code_search_result-example
- key_count: 1
  name: Atlassian Bitbucket Workspaces Search_Content_Match Example
  slug: atlassian-bitbucket-workspaces-search_content_match-example
- key_count: 2
  name: Atlassian Bitbucket Workspaces Search_Line Example
  slug: atlassian-bitbucket-workspaces-search_line-example
- key_count: 7
  name: Atlassian Bitbucket Workspaces Search_Result_Page Example
  slug: atlassian-bitbucket-workspaces-search_result_page-example
- key_count: 2
  name: Atlassian Bitbucket Workspaces Search_Segment Example
  slug: atlassian-bitbucket-workspaces-search_segment-example
- key_count: 0
  name: Atlassian Bitbucket Workspaces Team Example
  slug: atlassian-bitbucket-workspaces-team-example
- key_count: 0
  name: Atlassian Bitbucket Workspaces Team_Links Example
  slug: atlassian-bitbucket-workspaces-team_links-example
- key_count: 0
  name: Atlassian Bitbucket Workspaces User Example
  slug: atlassian-bitbucket-workspaces-user-example
- key_count: 0
  name: Atlassian Bitbucket Workspaces User_Links Example
  slug: atlassian-bitbucket-workspaces-user_links-example
- key_count: 0
  name: Atlassian Bitbucket Workspaces Webhook_Subscription Example
  slug: atlassian-bitbucket-workspaces-webhook_subscription-example
- key_count: 0
  name: Atlassian Bitbucket Workspaces Workspace Example
  slug: atlassian-bitbucket-workspaces-workspace-example
- key_count: 0
  name: Atlassian Bitbucket Workspaces Workspace_Membership Example
  slug: atlassian-bitbucket-workspaces-workspace_membership-example
- key_count: 6
  name: Atlassian Checkissueexportstatus Example
  slug: atlassian-checkissueexportstatus-example
- key_count: 6
  name: Atlassian Checkissueimportstatus Example
  slug: atlassian-checkissueimportstatus-example
- key_count: 4
  name: Atlassian Confluence Audit Audit Record Array Example
  slug: atlassian-confluence-audit-audit-record-array-example
- key_count: 2
  name: Atlassian Confluence Audit Retention Period Example
  slug: atlassian-confluence-audit-retention-period-example
- key_count: 1
  name: Atlassian Confluence Content Async Id Example
  slug: atlassian-confluence-content-async-id-example
- key_count: 6
  name: Atlassian Confluence Content Attachment Properties Update Body Example
  slug: atlassian-confluence-content-attachment-properties-update-body-example
- key_count: 2
  name: Atlassian Confluence Content Available Content States Example
  slug: atlassian-confluence-content-available-content-states-example
- key_count: 8
  name: Atlassian Confluence Content Body Async Content Body Example
  slug: atlassian-confluence-content-body-async-content-body-example
- key_count: 1
  name: Atlassian Confluence Content Body Async Id Example
  slug: atlassian-confluence-content-body-async-id-example
- key_count: 5
  name: Atlassian Confluence Content Body Content Body Example
  slug: atlassian-confluence-content-body-content-body-example
- key_count: 2
  name: Atlassian Confluence Content Button Look And Feel Example
  slug: atlassian-confluence-content-button-look-and-feel-example
- key_count: 0
  name: Atlassian Confluence Content Container Example
  slug: atlassian-confluence-content-container-example
- key_count: 12
  name: Atlassian Confluence Content Container Look And Feel Example
  slug: atlassian-confluence-content-container-look-and-feel-example
- key_count: 4
  name: Atlassian Confluence Content Content Array Example
  slug: atlassian-confluence-content-content-array-example
- key_count: 6
  name: Atlassian Confluence Content Content Blueprint Draft Example
  slug: atlassian-confluence-content-content-blueprint-draft-example
- key_count: 2
  name: Atlassian Confluence Content Content Body Create Example
  slug: atlassian-confluence-content-content-body-create-example
- key_count: 2
  name: Atlassian Confluence Content Content Body Create Storage Example
  slug: atlassian-confluence-content-content-body-create-storage-example
- key_count: 5
  name: Atlassian Confluence Content Content Body Example
  slug: atlassian-confluence-content-content-body-example
- key_count: 4
  name: Atlassian Confluence Content Content Child Type Example
  slug: atlassian-confluence-content-content-child-type-example
- key_count: 1
  name: Atlassian Confluence Content Content Children Example
  slug: atlassian-confluence-content-content-children-example
- key_count: 11
  name: Atlassian Confluence Content Content Example
  slug: atlassian-confluence-content-content-example
- key_count: 4
  name: Atlassian Confluence Content Content History Example
  slug: atlassian-confluence-content-content-history-example
- key_count: 0
  name: Atlassian Confluence Content Content Id Example
  slug: atlassian-confluence-content-content-id-example
- key_count: 0
  name: Atlassian Confluence Content Content Look And Feel Example
  slug: atlassian-confluence-content-content-look-and-feel-example
- key_count: 3
  name: Atlassian Confluence Content Content Metadata Example
  slug: atlassian-confluence-content-content-metadata-example
- key_count: 1
  name: Atlassian Confluence Content Content Permission Request Example
  slug: atlassian-confluence-content-content-permission-request-example
- key_count: 4
  name: Atlassian Confluence Content Content Property Array Example
  slug: atlassian-confluence-content-content-property-array-example
- key_count: 2
  name: Atlassian Confluence Content Content Property Create Example
  slug: atlassian-confluence-content-content-property-create-example
- key_count: 1
  name: Atlassian Confluence Content Content Property Create No Key Example
  slug: atlassian-confluence-content-content-property-create-no-key-example
- key_count: 5
  name: Atlassian Confluence Content Content Property Example
  slug: atlassian-confluence-content-content-property-example
- key_count: 2
  name: Atlassian Confluence Content Content Property Update Example
  slug: atlassian-confluence-content-content-property-update-example
- key_count: 0
  name: Atlassian Confluence Content Content Restriction Add Or Update Array Example
  slug: atlassian-confluence-content-content-restriction-add-or-update-array-example
- key_count: 5
  name: Atlassian Confluence Content Content Restriction Array Example
  slug: atlassian-confluence-content-content-restriction-array-example
- key_count: 3
  name: Atlassian Confluence Content Content Restriction Example
  slug: atlassian-confluence-content-content-restriction-example
- key_count: 2
  name: Atlassian Confluence Content Content Restriction Update Example
  slug: atlassian-confluence-content-content-restriction-update-example
- key_count: 3
  name: Atlassian Confluence Content Content State Example
  slug: atlassian-confluence-content-content-state-example
- key_count: 1
  name: Atlassian Confluence Content Content State Response Example
  slug: atlassian-confluence-content-content-state-response-example
- key_count: 3
  name: Atlassian Confluence Content Content State Rest Input Example
  slug: atlassian-confluence-content-content-state-rest-input-example
- key_count: 6
  name: Atlassian Confluence Content Content Update Example
  slug: atlassian-confluence-content-content-update-example
- key_count: 6
  name: Atlassian Confluence Content Copy Page Hierarchy Request Example
  slug: atlassian-confluence-content-copy-page-hierarchy-request-example
- key_count: 3
  name: Atlassian Confluence Content Copy Page Hierarchy Title Options Example
  slug: atlassian-confluence-content-copy-page-hierarchy-title-options-example
- key_count: 2
  name: Atlassian Confluence Content Copy Page Request Destination Example
  slug: atlassian-confluence-content-copy-page-request-destination-example
- key_count: 7
  name: Atlassian Confluence Content Copy Page Request Example
  slug: atlassian-confluence-content-copy-page-request-example
- key_count: 0
  name: Atlassian Confluence Content Embeddable Example
  slug: atlassian-confluence-content-embeddable-example
- key_count: 2
  name: Atlassian Confluence Content Embedded Content Example
  slug: atlassian-confluence-content-embedded-content-example
- key_count: 0
  name: Atlassian Confluence Content Generic Account Id Example
  slug: atlassian-confluence-content-generic-account-id-example
- key_count: 0
  name: Atlassian Confluence Content Generic Links Example
  slug: atlassian-confluence-content-generic-links-example
- key_count: 0
  name: Atlassian Confluence Content Generic User Key Example
  slug: atlassian-confluence-content-generic-user-key-example
- key_count: 0
  name: Atlassian Confluence Content Generic User Name Example
  slug: atlassian-confluence-content-generic-user-name-example
- key_count: 4
  name: Atlassian Confluence Content Group Array Example
  slug: atlassian-confluence-content-group-array-example
- key_count: 3
  name: Atlassian Confluence Content Group Example
  slug: atlassian-confluence-content-group-example
- key_count: 1
  name: Atlassian Confluence Content Header Look And Feel Example
  slug: atlassian-confluence-content-header-look-and-feel-example
- key_count: 1
  name: Atlassian Confluence Content Horizontal Header Look And Feel Example
  slug: atlassian-confluence-content-horizontal-header-look-and-feel-example
- key_count: 4
  name: Atlassian Confluence Content Icon Example
  slug: atlassian-confluence-content-icon-example
- key_count: 4
  name: Atlassian Confluence Content Label Array Example
  slug: atlassian-confluence-content-label-array-example
- key_count: 0
  name: Atlassian Confluence Content Label Create Array Example
  slug: atlassian-confluence-content-label-create-array-example
- key_count: 2
  name: Atlassian Confluence Content Label Create Example
  slug: atlassian-confluence-content-label-create-example
- key_count: 4
  name: Atlassian Confluence Content Label Example
  slug: atlassian-confluence-content-label-example
- key_count: 3
  name: Atlassian Confluence Content Long Task Example
  slug: atlassian-confluence-content-long-task-example
- key_count: 4
  name: Atlassian Confluence Content Look And Feel Example
  slug: atlassian-confluence-content-look-and-feel-example
- key_count: 3
  name: Atlassian Confluence Content Macro Instance Example
  slug: atlassian-confluence-content-macro-instance-example
- key_count: 2
  name: Atlassian Confluence Content Menus Look And Feel Example
  slug: atlassian-confluence-content-menus-look-and-feel-example
- key_count: 2
  name: Atlassian Confluence Content Message Example
  slug: atlassian-confluence-content-message-example
- key_count: 3
  name: Atlassian Confluence Content Navigation Look And Feel Example
  slug: atlassian-confluence-content-navigation-look-and-feel-example
- key_count: 2
  name: Atlassian Confluence Content Operation Check Result Example
  slug: atlassian-confluence-content-operation-check-result-example
- key_count: 2
  name: Atlassian Confluence Content Permission Check Response Example
  slug: atlassian-confluence-content-permission-check-response-example
- key_count: 2
  name: Atlassian Confluence Content Permission Subject With Group Id Example
  slug: atlassian-confluence-content-permission-subject-with-group-id-example
- key_count: 15
  name: Atlassian Confluence Content Screen Look And Feel Example
  slug: atlassian-confluence-content-screen-look-and-feel-example
- key_count: 2
  name: Atlassian Confluence Content Search Field Look And Feel Example
  slug: atlassian-confluence-content-search-field-look-and-feel-example
- key_count: 3
  name: Atlassian Confluence Content Space Description Example
  slug: atlassian-confluence-content-space-description-example
- key_count: 11
  name: Atlassian Confluence Content Space Example
  slug: atlassian-confluence-content-space-example
- key_count: 4
  name: Atlassian Confluence Content Space Permission Example
  slug: atlassian-confluence-content-space-permission-example
- key_count: 3
  name: Atlassian Confluence Content Space Settings Example
  slug: atlassian-confluence-content-space-settings-example
- key_count: 4
  name: Atlassian Confluence Content Space Watch Array Example
  slug: atlassian-confluence-content-space-watch-array-example
- key_count: 4
  name: Atlassian Confluence Content Space Watch Example
  slug: atlassian-confluence-content-space-watch-example
- key_count: 1
  name: Atlassian Confluence Content States Async Id Example
  slug: atlassian-confluence-content-states-async-id-example
- key_count: 5
  name: Atlassian Confluence Content States Content State Bulk Set Task Update Example
  slug: atlassian-confluence-content-states-content-state-bulk-set-task-update-example
- key_count: 4
  name: Atlassian Confluence Content Super Batch Web Resources Example
  slug: atlassian-confluence-content-super-batch-web-resources-example
- key_count: 3
  name: Atlassian Confluence Content Theme Example
  slug: atlassian-confluence-content-theme-example
- key_count: 3
  name: Atlassian Confluence Content Top Navigation Look And Feel Example
  slug: atlassian-confluence-content-top-navigation-look-and-feel-example
- key_count: 5
  name: Atlassian Confluence Content User Array Example
  slug: atlassian-confluence-content-user-array-example
- key_count: 2
  name: Atlassian Confluence Content User Details Example
  slug: atlassian-confluence-content-user-details-example
- key_count: 10
  name: Atlassian Confluence Content User Example
  slug: atlassian-confluence-content-user-example
- key_count: 2
  name: Atlassian Confluence Content Users User Keys Example
  slug: atlassian-confluence-content-users-user-keys-example
- key_count: 4
  name: Atlassian Confluence Content Version Array Example
  slug: atlassian-confluence-content-version-array-example
- key_count: 10
  name: Atlassian Confluence Content Version Example
  slug: atlassian-confluence-content-version-example
- key_count: 2
  name: Atlassian Confluence Content Version Restore Example
  slug: atlassian-confluence-content-version-restore-example
- key_count: 4
  name: Atlassian Confluence Content Watch Array Example
  slug: atlassian-confluence-content-watch-array-example
- key_count: 2
  name: Atlassian Confluence Content Watch Example
  slug: atlassian-confluence-content-watch-example
- key_count: 10
  name: Atlassian Confluence Content Watch User Example
  slug: atlassian-confluence-content-watch-user-example
- key_count: 5
  name: Atlassian Confluence Content Web Resource Dependencies Example
  slug: atlassian-confluence-content-web-resource-dependencies-example
- key_count: 5
  name: Atlassian Confluence Group Group Array With Links Example
  slug: atlassian-confluence-group-group-array-with-links-example
- key_count: 3
  name: Atlassian Confluence Group Group Example
  slug: atlassian-confluence-group-group-example
- key_count: 5
  name: Atlassian Confluence Group User Array Example
  slug: atlassian-confluence-group-user-array-example
- key_count: 14
  name: Atlassian Confluence Inline Tasks Task Example
  slug: atlassian-confluence-inline-tasks-task-example
- key_count: 4
  name: Atlassian Confluence Inline Tasks Task Page Response Example
  slug: atlassian-confluence-inline-tasks-task-page-response-example
- key_count: 11
  name: Atlassian Confluence Longtask Long Task Status With Links Example
  slug: atlassian-confluence-longtask-long-task-status-with-links-example
- key_count: 4
  name: Atlassian Confluence Relation Relation Array Example
  slug: atlassian-confluence-relation-relation-array-example
- key_count: 4
  name: Atlassian Confluence Relation Relation Example
  slug: atlassian-confluence-relation-relation-example
- key_count: 8
  name: Atlassian Confluence Search Search Page Response Search Result Example
  slug: atlassian-confluence-search-search-page-response-search-result-example
- key_count: 2
  name: Atlassian Confluence Settings Look And Feel Selection Example
  slug: atlassian-confluence-settings-look-and-feel-selection-example
- key_count: 1
  name: Atlassian Confluence Settings Look And Feel Settings Example
  slug: atlassian-confluence-settings-look-and-feel-settings-example
- key_count: 0
  name: Atlassian Confluence Settings Look And Feel With Links Example
  slug: atlassian-confluence-settings-look-and-feel-with-links-example
- key_count: 8
  name: Atlassian Confluence Settings System Info Entity Example
  slug: atlassian-confluence-settings-system-info-entity-example
- key_count: 4
  name: Atlassian Confluence Settings Theme Array Example
  slug: atlassian-confluence-settings-theme-array-example
- key_count: 3
  name: Atlassian Confluence Settings Theme Example
  slug: atlassian-confluence-settings-theme-example
- key_count: 4
  name: Atlassian Confluence Space Content Array Example
  slug: atlassian-confluence-space-content-array-example
- key_count: 4
  name: Atlassian Confluence Space Content State Settings Example
  slug: atlassian-confluence-space-content-state-settings-example
- key_count: 4
  name: Atlassian Confluence Space Label Array Example
  slug: atlassian-confluence-space-label-array-example
- key_count: 11
  name: Atlassian Confluence Space Space Example
  slug: atlassian-confluence-space-space-example
- key_count: 2
  name: Atlassian Confluence Space Space Permission V2 Example
  slug: atlassian-confluence-space-space-permission-v2-example
- key_count: 4
  name: Atlassian Confluence Space Space Property Array Example
  slug: atlassian-confluence-space-space-property-array-example
- key_count: 4
  name: Atlassian Confluence Space Space Property Example
  slug: atlassian-confluence-space-space-property-example
- key_count: 3
  name: Atlassian Confluence Space Space Settings Example
  slug: atlassian-confluence-space-space-settings-example
- key_count: 4
  name: Atlassian Confluence Space Space Watch Array Example
  slug: atlassian-confluence-space-space-watch-array-example
- key_count: 3
  name: Atlassian Confluence Space Theme Example
  slug: atlassian-confluence-space-theme-example
- key_count: 4
  name: Atlassian Confluence Template Blueprint Template Array Example
  slug: atlassian-confluence-template-blueprint-template-array-example
- key_count: 4
  name: Atlassian Confluence Template Content Template Array Example
  slug: atlassian-confluence-template-content-template-array-example
- key_count: 10
  name: Atlassian Confluence Template Content Template Example
  slug: atlassian-confluence-template-content-template-example
- key_count: 0
  name: Atlassian Confluence User Account Id Email Record Array Example
  slug: atlassian-confluence-user-account-id-email-record-array-example
- key_count: 2
  name: Atlassian Confluence User Account Id Email Record Example
  slug: atlassian-confluence-user-account-id-email-record-example
- key_count: 4
  name: Atlassian Confluence User Bulk User Lookup Array Example
  slug: atlassian-confluence-user-bulk-user-lookup-array-example
- key_count: 5
  name: Atlassian Confluence User Group Array With Links Example
  slug: atlassian-confluence-user-group-array-with-links-example
- key_count: 5
  name: Atlassian Confluence User User Anonymous Example
  slug: atlassian-confluence-user-user-anonymous-example
- key_count: 10
  name: Atlassian Confluence User User Example
  slug: atlassian-confluence-user-user-example
- key_count: 5
  name: Atlassian Confluence User User Property Example
  slug: atlassian-confluence-user-user-property-example
- key_count: 4
  name: Atlassian Confluence User User Property Key Array Example
  slug: atlassian-confluence-user-user-property-key-array-example
- key_count: 1
  name: Atlassian Confluence User User Watch Example
  slug: atlassian-confluence-user-user-watch-example
- key_count: 6
  name: Atlassian Get Workspacesworkspacepermissions Example
  slug: atlassian-get-workspacesworkspacepermissions-example
- key_count: 6
  name: Atlassian Get Workspacesworkspacepermissionsrepositories Example
  slug: atlassian-get-workspacesworkspacepermissionsrepositories-example
- key_count: 6
  name: Atlassian Get Workspacesworkspacepermissionsrepositoriesrepo Slug Example
  slug: atlassian-get-workspacesworkspacepermissionsrepositoriesrepo-slug-example
- key_count: 6
  name: Atlassian Get Workspacesworkspaceprojectsproject Keybranching Model Example
  slug: atlassian-get-workspacesworkspaceprojectsproject-keybranching-model-example
- key_count: 6
  name: Atlassian Get Workspacesworkspaceprojectsproject Keybranching Modelset Example
  slug: atlassian-get-workspacesworkspaceprojectsproject-keybranching-modelset-example
- key_count: 6
  name: Atlassian Get Workspacesworkspaceprojectsproject Keydefault Reviewers Example
  slug: atlassian-get-workspacesworkspaceprojectsproject-keydefault-reviewers-example
- key_count: 6
  name: Atlassian Get Workspacesworkspaceprojectsproject Keydefault Reviewerss Example
  slug: atlassian-get-workspacesworkspaceprojectsproject-keydefault-reviewerss-example
- key_count: 6
  name: Atlassian Get Workspacesworkspaceprojectsproject Keydeploy Keys Example
  slug: atlassian-get-workspacesworkspaceprojectsproject-keydeploy-keys-example
- key_count: 6
  name: Atlassian Get Workspacesworkspaceprojectsproject Keydeploy Keyskey Id Example
  slug: atlassian-get-workspacesworkspaceprojectsproject-keydeploy-keyskey-id-example
- key_count: 6
  name: Atlassian Get Workspacesworkspaceprojectsproject Keypermissions Config Example
  slug: atlassian-get-workspacesworkspaceprojectsproject-keypermissions-config-example
- key_count: 6
  name: Atlassian Getbranch Example
  slug: atlassian-getbranch-example
- key_count: 6
  name: Atlassian Gethookevents Example
  slug: atlassian-gethookevents-example
- key_count: 6
  name: Atlassian Getmodules Example
  slug: atlassian-getmodules-example
- key_count: 6
  name: Atlassian Importissues Example
  slug: atlassian-importissues-example
- key_count: 6
  name: Atlassian Listsshkeys Example
  slug: atlassian-listsshkeys-example
- key_count: 6
  name: Atlassian Post Workspacesworkspaceprojectsproject Keydeploy Keys Example
  slug: atlassian-post-workspacesworkspaceprojectsproject-keydeploy-keys-example
- key_count: 6
  name: Atlassian Put Workspacesworkspaceprojectsproject Keybranching Modelset Example
  slug: atlassian-put-workspacesworkspaceprojectsproject-keybranching-modelset-example
- key_count: 6
  name: Atlassian Put Workspacesworkspaceprojectsproject Keydefault Reviewerss Example
  slug: atlassian-put-workspacesworkspaceprojectsproject-keydefault-reviewerss-example
- key_count: 6
  name: Atlassian Put Workspacesworkspaceprojectsproject Keypermissions Config Example
  slug: atlassian-put-workspacesworkspaceprojectsproject-keypermissions-config-example
- key_count: 6
  name: Atlassian Registermodules Example
  slug: atlassian-registermodules-example
- key_count: 6
  name: Atlassian Removemodules Example
  slug: atlassian-removemodules-example
- key_count: 6
  name: Atlassian Searchworkspace Example
  slug: atlassian-searchworkspace-example
features:
- Jira (Software, Work Mgmt, Service Mgmt) per-user pricing
- Confluence per-user pricing
- Bitbucket Cloud per-user pricing
- Trello free + paid tiers
- Jira Product Discovery, Jira Align (separate)
- 'Most products: Free up to 10 users (5 for Bitbucket)'
- 'Standard tiers: Jira ~$9, Confluence ~$6, Bitbucket $3.65, JSM ~$23 per user/mo'
- Premium adds Atlassian Intelligence, advanced features, 99.9% SLA
- 'Enterprise: 99.95% uptime, data residency, centralized security'
- REST API at api.atlassian.com (per-product paths)
- GraphQL API (for some products)
- Per-app per-user rate limit ~10 req/sec
- OAuth 2.0 (3LO), API tokens, OAuth client credentials
- Atlassian Connect framework for marketplace apps
- Forge for serverless app dev
- Atlassian Marketplace ecosystem
finops:
- has_sources: true
  method: derived
  name: Atlassian Finops
  primary_unit: user / month
  service_category: ''
  slug: atlassian-finops
  template: false
image: /assets/icons/atlassian.png
integrations:
- description: Real-time notifications and two-way integration between Atlassian products and Slack channels for team communication.
  name: Slack
- description: Integration with Microsoft Teams for Jira and Confluence notifications, issue creation, and collaboration.
  name: Microsoft Teams
- description: Connect GitHub repositories to Jira for linking commits, branches, and pull requests to Jira issues.
  name: GitHub
- description: Integration with GitLab for development information visibility within Jira issues.
  name: GitLab
- description: Official Atlassian VS Code extension for Jira issue management and Bitbucket code reviews from the IDE.
  name: VS Code
- description: Connect Jenkins CI/CD pipelines to Jira for build and deployment visibility on issues.
  name: Jenkins
- description: Terraform provider for managing Atlassian Operations resources as infrastructure-as-code.
  name: Terraform
- description: Incident management and on-call alerting integration now part of Jira Service Management Operations.
  name: Opsgenie
- description: Data Center Helm charts for deploying Atlassian products on Kubernetes clusters.
  name: Kubernetes
- description: Integration with Backstage developer portal for service catalog and component tracking.
  name: Backstage
json_schemas:
- name: A_pull_request_task
  property_count: 1
  slug: atlassian-a-pull-request-task
- name: A_pullrequest_comment_task
  property_count: 1
  slug: atlassian-a-pullrequest-comment-task
- name: Pull Request Task Create
  property_count: 3
  slug: atlassian-a-pullrequest-task-create
- name: Pull Request Task Update
  property_count: 2
  slug: atlassian-a-pullrequest-task-update
- name: Account Links
  property_count: 1
  slug: atlassian-account-links
- name: account
  property_count: 5
  slug: atlassian-account
- name: AccountId
  property_count: 1
  slug: atlassian-accountid
- name: AccountIdEmailRecord
  property_count: 2
  slug: atlassian-accountidemailrecord
- name: AccountIdEmailRecordArray
  property_count: 0
  slug: atlassian-accountidemailrecordarray
- name: ActorInputBean
  property_count: 3
  slug: atlassian-actorinputbean
- name: ActorsMap
  property_count: 3
  slug: atlassian-actorsmap
- name: AddContentRestriction
  property_count: 2
  slug: atlassian-addcontentrestriction
- name: AddContentRestrictionUpdateArray
  property_count: 0
  slug: atlassian-addcontentrestrictionupdatearray
- name: AddFieldBean
  property_count: 1
  slug: atlassian-addfieldbean
- name: AddGroupBean
  property_count: 1
  slug: atlassian-addgroupbean
- name: AddNotificationsDetails
  property_count: 1
  slug: atlassian-addnotificationsdetails
- name: AddSecuritySchemeLevelsRequestBean
  property_count: 1
  slug: atlassian-addsecurityschemelevelsrequestbean
- name: DomainPage
  property_count: 1
  slug: atlassian-admin-domain-page
- name: Domain
  property_count: 3
  slug: atlassian-admin-domain
- name: ErrorResponse
  property_count: 3
  slug: atlassian-admin-error-response
- name: EventPage
  property_count: 1
  slug: atlassian-admin-event-page
- name: Event
  property_count: 3
  slug: atlassian-admin-event
- name: GroupPage
  property_count: 1
  slug: atlassian-admin-group-page
- name: Group
  property_count: 3
  slug: atlassian-admin-group
- name: InviteUsersRequest
  property_count: 4
  slug: atlassian-admin-invite-users-request
- name: InviteUsersResponse
  property_count: 1
  slug: atlassian-admin-invite-users-response
- name: OrgRoleAssignmentRequest
  property_count: 1
  slug: atlassian-admin-org-role-assignment-request
- name: OrganizationPage
  property_count: 1
  slug: atlassian-admin-organization-page
- name: Organization
  property_count: 3
  slug: atlassian-admin-organization
- name: PaginationLinks
  property_count: 3
  slug: atlassian-admin-pagination-links
- name: PolicyPage
  property_count: 1
  slug: atlassian-admin-policy-page
- name: Policy
  property_count: 8
  slug: atlassian-admin-policy
- name: PolicyUpdateRequest
  property_count: 3
  slug: atlassian-admin-policy-update-request
- name: RoleAssignmentRequest
  property_count: 1
  slug: atlassian-admin-role-assignment-request
- name: RoleAssignment
  property_count: 2
  slug: atlassian-admin-role-assignment
- name: UserPage
  property_count: 1
  slug: atlassian-admin-user-page
- name: User
  property_count: 10
  slug: atlassian-admin-user
- name: AffectedObject
  property_count: 2
  slug: atlassian-affectedobject
- name: AnnouncementBannerConfiguration
  property_count: 5
  slug: atlassian-announcement-banner-configuration
- name: AnnouncementBannerConfigurationUpdate
  property_count: 4
  slug: atlassian-announcement-banner-configuration-update
- name: AnnouncementBannerConfiguration
  property_count: 5
  slug: atlassian-announcementbannerconfiguration
- name: AnnouncementBannerConfigurationUpdate
  property_count: 4
  slug: atlassian-announcementbannerconfigurationupdate
- name: app_user
  property_count: 3
  slug: atlassian-app-user
- name: Application Property
  property_count: 1
  slug: atlassian-application-property
- name: ApplicationRole
  property_count: 14
  slug: atlassian-application-role
- name: Application
  property_count: 2
  slug: atlassian-application
- name: ApplicationProperty
  property_count: 9
  slug: atlassian-applicationproperty
- name: ApplicationRole
  property_count: 14
  slug: atlassian-applicationrole
- name: AppWorkflowTransitionRule
  property_count: 4
  slug: atlassian-appworkflowtransitionrule
- name: ArchivedIssuesFilterRequest
  property_count: 5
  slug: atlassian-archivedissuesfilterrequest
- name: ArchiveIssueAsyncRequest
  property_count: 1
  slug: atlassian-archiveissueasyncrequest
- name: AssociatedItemBean
  property_count: 5
  slug: atlassian-associateditembean
- name: AssociateFieldConfigurationsWithIssueTypesRequest
  property_count: 1
  slug: atlassian-associatefieldconfigurationswithissuetypesrequest
- name: AssociateSecuritySchemeWithProjectDetails
  property_count: 3
  slug: atlassian-associatesecurityschemewithprojectdetails
- name: AsyncContentBody
  property_count: 10
  slug: atlassian-asynccontentbody
- name: AsyncId
  property_count: 1
  slug: atlassian-asyncid
- name: AttachmentPropertiesUpdateBody
  property_count: 8
  slug: atlassian-attachment-properties-update-body
- name: Attachment
  property_count: 9
  slug: atlassian-attachment
- name: AttachmentArchive
  property_count: 4
  slug: atlassian-attachmentarchive
- name: AttachmentArchiveEntry
  property_count: 5
  slug: atlassian-attachmentarchiveentry
- name: AttachmentArchiveImpl
  property_count: 2
  slug: atlassian-attachmentarchiveimpl
- name: AttachmentArchiveItemReadable
  property_count: 5
  slug: atlassian-attachmentarchiveitemreadable
- name: AttachmentArchiveMetadataReadable
  property_count: 5
  slug: atlassian-attachmentarchivemetadatareadable
- name: AttachmentMetadata
  property_count: 10
  slug: atlassian-attachmentmetadata
- name: AttachmentPropertiesUpdateBody
  property_count: 8
  slug: atlassian-attachmentpropertiesupdatebody
- name: AttachmentSettings
  property_count: 2
  slug: atlassian-attachmentsettings
- name: AttachmentUpdate
  property_count: 6
  slug: atlassian-attachmentupdate
- name: AuditRecordArray
  property_count: 5
  slug: atlassian-audit-record-array
- name: AuditRecordCreate
  property_count: 10
  slug: atlassian-audit-record-create
- name: AuditRecord
  property_count: 11
  slug: atlassian-audit-record
- name: AuditRecords
  property_count: 4
  slug: atlassian-audit-records
- name: AuditRecord
  property_count: 11
  slug: atlassian-auditrecord
- name: AuditRecordArray
  property_count: 5
  slug: atlassian-auditrecordarray
- name: AuditRecordBean
  property_count: 11
  slug: atlassian-auditrecordbean
- name: AuditRecordCreate
  property_count: 10
  slug: atlassian-auditrecordcreate
- name: AuditRecords
  property_count: 4
  slug: atlassian-auditrecords
- name: author
  property_count: 2
  slug: atlassian-author
- name: AutoCompleteSuggestion
  property_count: 2
  slug: atlassian-autocompletesuggestion
- name: AutoCompleteSuggestions
  property_count: 1
  slug: atlassian-autocompletesuggestions
- name: AvailableContentStates
  property_count: 2
  slug: atlassian-availablecontentstates
- name: AvailableDashboardGadget
  property_count: 3
  slug: atlassian-availabledashboardgadget
- name: AvailableDashboardGadgetsResponse
  property_count: 1
  slug: atlassian-availabledashboardgadgetsresponse
- name: AvailableWorkflowConnectRule
  property_count: 9
  slug: atlassian-availableworkflowconnectrule
- name: AvailableWorkflowForgeRule
  property_count: 5
  slug: atlassian-availableworkflowforgerule
- name: AvailableWorkflowSystemRule
  property_count: 7
  slug: atlassian-availableworkflowsystemrule
- name: AvailableWorkflowTriggers
  property_count: 2
  slug: atlassian-availableworkflowtriggers
- name: AvailableWorkflowTriggerTypes
  property_count: 3
  slug: atlassian-availableworkflowtriggertypes
- name: Avatar
  property_count: 7
  slug: atlassian-avatar
- name: Avatars
  property_count: 2
  slug: atlassian-avatars
- name: AvatarUrlsBean
  property_count: 4
  slug: atlassian-avatarurlsbean
- name: base_commit
  property_count: 6
  slug: atlassian-base-commit
- name: paginated_hook_events
  property_count: 6
  slug: atlassian-bitbucket-hook-events-paginated_hook_events
- name: A_pullrequest_comment_task
  property_count: 0
  slug: atlassian-bitbucket-pull-requests-a_pullrequest_comment_task
- name: A_pullrequest_task_create
  property_count: 2
  slug: atlassian-bitbucket-pull-requests-a_pullrequest_task_create
- name: A_pullrequest_task_update
  property_count: 2
  slug: atlassian-bitbucket-pull-requests-a_pullrequest_task_update
- name: account
  property_count: 0
  slug: atlassian-bitbucket-pull-requests-account
- name: application_property
  property_count: 1
  slug: atlassian-bitbucket-pull-requests-application_property
- name: comment
  property_count: 0
  slug: atlassian-bitbucket-pull-requests-comment
- name: comment_resolution
  property_count: 2
  slug: atlassian-bitbucket-pull-requests-comment_resolution
- name: commitstatus
  property_count: 0
  slug: atlassian-bitbucket-pull-requests-commitstatus
- name: paginated_commitstatuses
  property_count: 6
  slug: atlassian-bitbucket-pull-requests-paginated_commitstatuses
- name: paginated_pullrequest_comments
  property_count: 6
  slug: atlassian-bitbucket-pull-requests-paginated_pullrequest_comments
- name: paginated_pullrequests
  property_count: 6
  slug: atlassian-bitbucket-pull-requests-paginated_pullrequests
- name: paginated_tasks
  property_count: 6
  slug: atlassian-bitbucket-pull-requests-paginated_tasks
- name: participant
  property_count: 0
  slug: atlassian-bitbucket-pull-requests-participant
- name: pullrequest
  property_count: 0
  slug: atlassian-bitbucket-pull-requests-pullrequest
- name: pullrequest_comment
  property_count: 0
  slug: atlassian-bitbucket-pull-requests-pullrequest_comment
- name: pullrequest_merge_parameters
  property_count: 4
  slug: atlassian-bitbucket-pull-requests-pullrequest_merge_parameters
- name: A_pull_request_task
  property_count: 0
  slug: atlassian-bitbucket-repositories-a_pull_request_task
- name: A_pullrequest_comment_task
  property_count: 0
  slug: atlassian-bitbucket-repositories-a_pullrequest_comment_task
- name: A_pullrequest_task_create
  property_count: 2
  slug: atlassian-bitbucket-repositories-a_pullrequest_task_create
- name: A_pullrequest_task_update
  property_count: 2
  slug: atlassian-bitbucket-repositories-a_pullrequest_task_update
- name: account
  property_count: 0
  slug: atlassian-bitbucket-repositories-account
- name: account_links
  property_count: 0
  slug: atlassian-bitbucket-repositories-account_links
- name: application_property
  property_count: 1
  slug: atlassian-bitbucket-repositories-application_property
- name: author
  property_count: 0
  slug: atlassian-bitbucket-repositories-author
- name: base_commit
  property_count: 0
  slug: atlassian-bitbucket-repositories-base_commit
- name: branch
  property_count: 0
  slug: atlassian-bitbucket-repositories-branch
- name: branching_model
  property_count: 0
  slug: atlassian-bitbucket-repositories-branching_model
- name: branching_model_settings
  property_count: 0
  slug: atlassian-bitbucket-repositories-branching_model_settings
- name: branchrestriction
  property_count: 0
  slug: atlassian-bitbucket-repositories-branchrestriction
- name: comment
  property_count: 0
  slug: atlassian-bitbucket-repositories-comment
- name: comment_resolution
  property_count: 2
  slug: atlassian-bitbucket-repositories-comment_resolution
- name: commit
  property_count: 0
  slug: atlassian-bitbucket-repositories-commit
- name: commit_comment
  property_count: 0
  slug: atlassian-bitbucket-repositories-commit_comment
- name: commit_file
  property_count: 4
  slug: atlassian-bitbucket-repositories-commit_file
- name: commitstatus
  property_count: 0
  slug: atlassian-bitbucket-repositories-commitstatus
- name: component
  property_count: 0
  slug: atlassian-bitbucket-repositories-component
- name: default_reviewer_and_type
  property_count: 2
  slug: atlassian-bitbucket-repositories-default_reviewer_and_type
- name: deploy_key
  property_count: 0
  slug: atlassian-bitbucket-repositories-deploy_key
- name: deployment
  property_count: 0
  slug: atlassian-bitbucket-repositories-deployment
- name: deployment_environment
  property_count: 0
  slug: atlassian-bitbucket-repositories-deployment_environment
- name: deployment_release
  property_count: 0
  slug: atlassian-bitbucket-repositories-deployment_release
- name: deployment_state
  property_count: 0
  slug: atlassian-bitbucket-repositories-deployment_state
- name: deployment_variable
  property_count: 0
  slug: atlassian-bitbucket-repositories-deployment_variable
- name: diffstat
  property_count: 4
  slug: atlassian-bitbucket-repositories-diffstat
- name: effective_repo_branching_model
  property_count: 0
  slug: atlassian-bitbucket-repositories-effective_repo_branching_model
- name: error
  property_count: 2
  slug: atlassian-bitbucket-repositories-error
- name: export_options
  property_count: 5
  slug: atlassian-bitbucket-repositories-export_options
- name: group
  property_count: 0
  slug: atlassian-bitbucket-repositories-group
- name: issue
  property_count: 0
  slug: atlassian-bitbucket-repositories-issue
- name: issue_attachment
  property_count: 0
  slug: atlassian-bitbucket-repositories-issue_attachment
- name: issue_change
  property_count: 6
  slug: atlassian-bitbucket-repositories-issue_change
- name: issue_comment
  property_count: 0
  slug: atlassian-bitbucket-repositories-issue_comment
- name: issue_job_status
  property_count: 6
  slug: atlassian-bitbucket-repositories-issue_job_status
- name: link
  property_count: 2
  slug: atlassian-bitbucket-repositories-link
- name: milestone
  property_count: 0
  slug: atlassian-bitbucket-repositories-milestone
- name: object
  property_count: 1
  slug: atlassian-bitbucket-repositories-object
- name: paginated_accounts
  property_count: 6
  slug: atlassian-bitbucket-repositories-paginated_accounts
- name: paginated_annotations
  property_count: 6
  slug: atlassian-bitbucket-repositories-paginated_annotations
- name: paginated_branches
  property_count: 6
  slug: atlassian-bitbucket-repositories-paginated_branches
- name: paginated_branchrestrictions
  property_count: 6
  slug: atlassian-bitbucket-repositories-paginated_branchrestrictions
- name: paginated_changeset
  property_count: 6
  slug: atlassian-bitbucket-repositories-paginated_changeset
- name: paginated_commit_comments
  property_count: 6
  slug: atlassian-bitbucket-repositories-paginated_commit_comments
- name: paginated_commitstatuses
  property_count: 6
  slug: atlassian-bitbucket-repositories-paginated_commitstatuses
- name: paginated_components
  property_count: 6
  slug: atlassian-bitbucket-repositories-paginated_components
- name: paginated_default_reviewer_and_type
  property_count: 6
  slug: atlassian-bitbucket-repositories-paginated_default_reviewer_and_type
- name: paginated_deploy_keys
  property_count: 6
  slug: atlassian-bitbucket-repositories-paginated_deploy_keys
- name: paginated_deployment_variable
  property_count: 6
  slug: atlassian-bitbucket-repositories-paginated_deployment_variable
- name: paginated_deployments
  property_count: 6
  slug: atlassian-bitbucket-repositories-paginated_deployments
- name: paginated_diffstats
  property_count: 6
  slug: atlassian-bitbucket-repositories-paginated_diffstats
- name: paginated_environments
  property_count: 6
  slug: atlassian-bitbucket-repositories-paginated_environments
- name: paginated_files
  property_count: 6
  slug: atlassian-bitbucket-repositories-paginated_files
- name: paginated_issue_attachments
  property_count: 6
  slug: atlassian-bitbucket-repositories-paginated_issue_attachments
- name: paginated_issue_comments
  property_count: 6
  slug: atlassian-bitbucket-repositories-paginated_issue_comments
- name: paginated_issues
  property_count: 6
  slug: atlassian-bitbucket-repositories-paginated_issues
- name: paginated_log_entries
  property_count: 6
  slug: atlassian-bitbucket-repositories-paginated_log_entries
- name: paginated_milestones
  property_count: 6
  slug: atlassian-bitbucket-repositories-paginated_milestones
- name: paginated_pipeline_caches
  property_count: 6
  slug: atlassian-bitbucket-repositories-paginated_pipeline_caches
- name: paginated_pipeline_known_hosts
  property_count: 6
  slug: atlassian-bitbucket-repositories-paginated_pipeline_known_hosts
- name: paginated_pipeline_schedule_executions
  property_count: 6
  slug: atlassian-bitbucket-repositories-paginated_pipeline_schedule_executions
- name: paginated_pipeline_schedules
  property_count: 6
  slug: atlassian-bitbucket-repositories-paginated_pipeline_schedules
- name: paginated_pipeline_steps
  property_count: 6
  slug: atlassian-bitbucket-repositories-paginated_pipeline_steps
- name: paginated_pipeline_variables
  property_count: 6
  slug: atlassian-bitbucket-repositories-paginated_pipeline_variables
- name: paginated_pipelines
  property_count: 6
  slug: atlassian-bitbucket-repositories-paginated_pipelines
- name: paginated_pullrequest_comments
  property_count: 6
  slug: atlassian-bitbucket-repositories-paginated_pullrequest_comments
- name: paginated_pullrequests
  property_count: 6
  slug: atlassian-bitbucket-repositories-paginated_pullrequests
- name: paginated_refs
  property_count: 6
  slug: atlassian-bitbucket-repositories-paginated_refs
- name: paginated_reports
  property_count: 6
  slug: atlassian-bitbucket-repositories-paginated_reports
- name: paginated_repositories
  property_count: 6
  slug: atlassian-bitbucket-repositories-paginated_repositories
- name: paginated_repository_group_permissions
  property_count: 6
  slug: atlassian-bitbucket-repositories-paginated_repository_group_permissions
- name: paginated_repository_permissions
  property_count: 6
  slug: atlassian-bitbucket-repositories-paginated_repository_permissions
- name: paginated_repository_user_permissions
  property_count: 6
  slug: atlassian-bitbucket-repositories-paginated_repository_user_permissions
- name: paginated_tags
  property_count: 6
  slug: atlassian-bitbucket-repositories-paginated_tags
- name: paginated_tasks
  property_count: 6
  slug: atlassian-bitbucket-repositories-paginated_tasks
- name: paginated_treeentries
  property_count: 6
  slug: atlassian-bitbucket-repositories-paginated_treeentries
- name: paginated_versions
  property_count: 6
  slug: atlassian-bitbucket-repositories-paginated_versions
- name: paginated_webhook_subscriptions
  property_count: 6
  slug: atlassian-bitbucket-repositories-paginated_webhook_subscriptions
- name: participant
  property_count: 0
  slug: atlassian-bitbucket-repositories-participant
- name: pipeline
  property_count: 0
  slug: atlassian-bitbucket-repositories-pipeline
- name: pipeline_build_number
  property_count: 0
  slug: atlassian-bitbucket-repositories-pipeline_build_number
- name: pipeline_cache
  property_count: 0
  slug: atlassian-bitbucket-repositories-pipeline_cache
- name: pipeline_cache_content_uri
  property_count: 1
  slug: atlassian-bitbucket-repositories-pipeline_cache_content_uri
- name: pipeline_command
  property_count: 2
  slug: atlassian-bitbucket-repositories-pipeline_command
- name: pipeline_image
  property_count: 4
  slug: atlassian-bitbucket-repositories-pipeline_image
- name: pipeline_known_host
  property_count: 0
  slug: atlassian-bitbucket-repositories-pipeline_known_host
- name: pipeline_ref_target
  property_count: 0
  slug: atlassian-bitbucket-repositories-pipeline_ref_target
- name: pipeline_schedule
  property_count: 0
  slug: atlassian-bitbucket-repositories-pipeline_schedule
- name: pipeline_schedule_execution
  property_count: 0
  slug: atlassian-bitbucket-repositories-pipeline_schedule_execution
- name: pipeline_schedule_post_request_body
  property_count: 0
  slug: atlassian-bitbucket-repositories-pipeline_schedule_post_request_body
- name: pipeline_schedule_put_request_body
  property_count: 0
  slug: atlassian-bitbucket-repositories-pipeline_schedule_put_request_body
- name: pipeline_selector
  property_count: 0
  slug: atlassian-bitbucket-repositories-pipeline_selector
- name: pipeline_ssh_key_pair
  property_count: 0
  slug: atlassian-bitbucket-repositories-pipeline_ssh_key_pair
- name: pipeline_ssh_public_key
  property_count: 0
  slug: atlassian-bitbucket-repositories-pipeline_ssh_public_key
- name: pipeline_state
  property_count: 0
  slug: atlassian-bitbucket-repositories-pipeline_state
- name: pipeline_step
  property_count: 0
  slug: atlassian-bitbucket-repositories-pipeline_step
- name: pipeline_step_state
  property_count: 0
  slug: atlassian-bitbucket-repositories-pipeline_step_state
- name: pipeline_target
  property_count: 0
  slug: atlassian-bitbucket-repositories-pipeline_target
- name: pipeline_trigger
  property_count: 0
  slug: atlassian-bitbucket-repositories-pipeline_trigger
- name: pipeline_variable
  property_count: 0
  slug: atlassian-bitbucket-repositories-pipeline_variable
- name: pipelines_config
  property_count: 0
  slug: atlassian-bitbucket-repositories-pipelines_config
- name: project
  property_count: 0
  slug: atlassian-bitbucket-repositories-project
- name: pullrequest
  property_count: 0
  slug: atlassian-bitbucket-repositories-pullrequest
- name: pullrequest_comment
  property_count: 0
  slug: atlassian-bitbucket-repositories-pullrequest_comment
- name: pullrequest_endpoint
  property_count: 2
  slug: atlassian-bitbucket-repositories-pullrequest_endpoint
- name: pullrequest_merge_parameters
  property_count: 4
  slug: atlassian-bitbucket-repositories-pullrequest_merge_parameters
- name: ref
  property_count: 3
  slug: atlassian-bitbucket-repositories-ref
- name: report
  property_count: 0
  slug: atlassian-bitbucket-repositories-report
- name: report_annotation
  property_count: 0
  slug: atlassian-bitbucket-repositories-report_annotation
- name: report_data
  property_count: 3
  slug: atlassian-bitbucket-repositories-report_data
- name: repository
  property_count: 0
  slug: atlassian-bitbucket-repositories-repository
- name: repository_group_permission
  property_count: 3
  slug: atlassian-bitbucket-repositories-repository_group_permission
- name: repository_inheritance_state
  property_count: 2
  slug: atlassian-bitbucket-repositories-repository_inheritance_state
- name: repository_permission
  property_count: 2
  slug: atlassian-bitbucket-repositories-repository_permission
- name: repository_user_permission
  property_count: 3
  slug: atlassian-bitbucket-repositories-repository_user_permission
- name: tag
  property_count: 0
  slug: atlassian-bitbucket-repositories-tag
- name: task
  property_count: 7
  slug: atlassian-bitbucket-repositories-task
- name: team
  property_count: 0
  slug: atlassian-bitbucket-repositories-team
- name: team_links
  property_count: 0
  slug: atlassian-bitbucket-repositories-team_links
- name: treeentry
  property_count: 2
  slug: atlassian-bitbucket-repositories-treeentry
- name: user
  property_count: 0
  slug: atlassian-bitbucket-repositories-user
- name: user_links
  property_count: 0
  slug: atlassian-bitbucket-repositories-user_links
- name: version
  property_count: 0
  slug: atlassian-bitbucket-repositories-version
- name: webhook_subscription
  property_count: 0
  slug: atlassian-bitbucket-repositories-webhook_subscription
- name: workspace
  property_count: 0
  slug: atlassian-bitbucket-repositories-workspace
- name: account
  property_count: 0
  slug: atlassian-bitbucket-snippets-account
- name: account_links
  property_count: 0
  slug: atlassian-bitbucket-snippets-account_links
- name: base_commit
  property_count: 0
  slug: atlassian-bitbucket-snippets-base_commit
- name: error
  property_count: 2
  slug: atlassian-bitbucket-snippets-error
- name: object
  property_count: 1
  slug: atlassian-bitbucket-snippets-object
- name: paginated_accounts
  property_count: 6
  slug: atlassian-bitbucket-snippets-paginated_accounts
- name: paginated_snippet_comments
  property_count: 6
  slug: atlassian-bitbucket-snippets-paginated_snippet_comments
- name: paginated_snippet_commit
  property_count: 6
  slug: atlassian-bitbucket-snippets-paginated_snippet_commit
- name: paginated_snippets
  property_count: 6
  slug: atlassian-bitbucket-snippets-paginated_snippets
- name: snippet
  property_count: 0
  slug: atlassian-bitbucket-snippets-snippet
- name: snippet_comment
  property_count: 0
  slug: atlassian-bitbucket-snippets-snippet_comment
- name: snippet_commit
  property_count: 0
  slug: atlassian-bitbucket-snippets-snippet_commit
- name: account
  property_count: 0
  slug: atlassian-bitbucket-teams-account
- name: account_links
  property_count: 0
  slug: atlassian-bitbucket-teams-account_links
- name: author
  property_count: 0
  slug: atlassian-bitbucket-teams-author
- name: base_commit
  property_count: 0
  slug: atlassian-bitbucket-teams-base_commit
- name: branch
  property_count: 0
  slug: atlassian-bitbucket-teams-branch
- name: commit
  property_count: 0
  slug: atlassian-bitbucket-teams-commit
- name: commit_file
  property_count: 4
  slug: atlassian-bitbucket-teams-commit_file
- name: error
  property_count: 2
  slug: atlassian-bitbucket-teams-error
- name: link
  property_count: 2
  slug: atlassian-bitbucket-teams-link
- name: object
  property_count: 1
  slug: atlassian-bitbucket-teams-object
- name: paginated_pipeline_variables
  property_count: 6
  slug: atlassian-bitbucket-teams-paginated_pipeline_variables
- name: participant
  property_count: 0
  slug: atlassian-bitbucket-teams-participant
- name: pipeline_variable
  property_count: 0
  slug: atlassian-bitbucket-teams-pipeline_variable
- name: project
  property_count: 0
  slug: atlassian-bitbucket-teams-project
- name: ref
  property_count: 3
  slug: atlassian-bitbucket-teams-ref
- name: repository
  property_count: 0
  slug: atlassian-bitbucket-teams-repository
- name: search_code_search_result
  property_count: 4
  slug: atlassian-bitbucket-teams-search_code_search_result
- name: search_content_match
  property_count: 1
  slug: atlassian-bitbucket-teams-search_content_match
- name: search_line
  property_count: 2
  slug: atlassian-bitbucket-teams-search_line
- name: search_result_page
  property_count: 7
  slug: atlassian-bitbucket-teams-search_result_page
- name: search_segment
  property_count: 2
  slug: atlassian-bitbucket-teams-search_segment
- name: team
  property_count: 0
  slug: atlassian-bitbucket-teams-team
- name: team_links
  property_count: 0
  slug: atlassian-bitbucket-teams-team_links
- name: account
  property_count: 0
  slug: atlassian-bitbucket-user-account
- name: account_links
  property_count: 0
  slug: atlassian-bitbucket-user-account_links
- name: application_property
  property_count: 1
  slug: atlassian-bitbucket-user-application_property
- name: author
  property_count: 0
  slug: atlassian-bitbucket-user-author
- name: base_commit
  property_count: 0
  slug: atlassian-bitbucket-user-base_commit
- name: branch
  property_count: 0
  slug: atlassian-bitbucket-user-branch
- name: commit
  property_count: 0
  slug: atlassian-bitbucket-user-commit
- name: commit_file
  property_count: 4
  slug: atlassian-bitbucket-user-commit_file
- name: error
  property_count: 2
  slug: atlassian-bitbucket-user-error
- name: link
  property_count: 2
  slug: atlassian-bitbucket-user-link
- name: object
  property_count: 1
  slug: atlassian-bitbucket-user-object
- name: paginated_pipeline_variables
  property_count: 6
  slug: atlassian-bitbucket-user-paginated_pipeline_variables
- name: paginated_project_user_permissions
  property_count: 6
  slug: atlassian-bitbucket-user-paginated_project_user_permissions
- name: paginated_repository_permissions
  property_count: 6
  slug: atlassian-bitbucket-user-paginated_repository_permissions
- name: paginated_repository_user_permissions
  property_count: 6
  slug: atlassian-bitbucket-user-paginated_repository_user_permissions
- name: paginated_ssh_user_keys
  property_count: 6
  slug: atlassian-bitbucket-user-paginated_ssh_user_keys
- name: paginated_workspace_memberships
  property_count: 6
  slug: atlassian-bitbucket-user-paginated_workspace_memberships
- name: participant
  property_count: 0
  slug: atlassian-bitbucket-user-participant
- name: pipeline_variable
  property_count: 0
  slug: atlassian-bitbucket-user-pipeline_variable
- name: project
  property_count: 0
  slug: atlassian-bitbucket-user-project
- name: project_user_permission
  property_count: 3
  slug: atlassian-bitbucket-user-project_user_permission
- name: ref
  property_count: 3
  slug: atlassian-bitbucket-user-ref
- name: repository
  property_count: 0
  slug: atlassian-bitbucket-user-repository
- name: repository_permission
  property_count: 2
  slug: atlassian-bitbucket-user-repository_permission
- name: repository_user_permission
  property_count: 3
  slug: atlassian-bitbucket-user-repository_user_permission
- name: search_code_search_result
  property_count: 4
  slug: atlassian-bitbucket-user-search_code_search_result
- name: search_content_match
  property_count: 1
  slug: atlassian-bitbucket-user-search_content_match
- name: search_line
  property_count: 2
  slug: atlassian-bitbucket-user-search_line
- name: search_result_page
  property_count: 7
  slug: atlassian-bitbucket-user-search_result_page
- name: search_segment
  property_count: 2
  slug: atlassian-bitbucket-user-search_segment
- name: ssh_account_key
  property_count: 0
  slug: atlassian-bitbucket-user-ssh_account_key
- name: ssh_key
  property_count: 0
  slug: atlassian-bitbucket-user-ssh_key
- name: team
  property_count: 0
  slug: atlassian-bitbucket-user-team
- name: team_links
  property_count: 0
  slug: atlassian-bitbucket-user-team_links
- name: user
  property_count: 0
  slug: atlassian-bitbucket-user-user
- name: user_links
  property_count: 0
  slug: atlassian-bitbucket-user-user_links
- name: workspace
  property_count: 0
  slug: atlassian-bitbucket-user-workspace
- name: workspace_membership
  property_count: 0
  slug: atlassian-bitbucket-user-workspace_membership
- name: account
  property_count: 0
  slug: atlassian-bitbucket-workspaces-account
- name: account_links
  property_count: 0
  slug: atlassian-bitbucket-workspaces-account_links
- name: base_commit
  property_count: 0
  slug: atlassian-bitbucket-workspaces-base_commit
- name: branch
  property_count: 0
  slug: atlassian-bitbucket-workspaces-branch
- name: branching_model_settings
  property_count: 0
  slug: atlassian-bitbucket-workspaces-branching_model_settings
- name: commit
  property_count: 0
  slug: atlassian-bitbucket-workspaces-commit
- name: commit_file
  property_count: 4
  slug: atlassian-bitbucket-workspaces-commit_file
- name: default_reviewer_and_type
  property_count: 2
  slug: atlassian-bitbucket-workspaces-default_reviewer_and_type
- name: error
  property_count: 2
  slug: atlassian-bitbucket-workspaces-error
- name: group
  property_count: 0
  slug: atlassian-bitbucket-workspaces-group
- name: link
  property_count: 2
  slug: atlassian-bitbucket-workspaces-link
- name: object
  property_count: 1
  slug: atlassian-bitbucket-workspaces-object
- name: paginated_default_reviewer_and_type
  property_count: 6
  slug: atlassian-bitbucket-workspaces-paginated_default_reviewer_and_type
- name: paginated_pipeline_variables
  property_count: 6
  slug: atlassian-bitbucket-workspaces-paginated_pipeline_variables
- name: paginated_project_deploy_keys
  property_count: 6
  slug: atlassian-bitbucket-workspaces-paginated_project_deploy_keys
- name: paginated_project_group_permissions
  property_count: 6
  slug: atlassian-bitbucket-workspaces-paginated_project_group_permissions
- name: paginated_project_user_permissions
  property_count: 6
  slug: atlassian-bitbucket-workspaces-paginated_project_user_permissions
- name: paginated_projects
  property_count: 6
  slug: atlassian-bitbucket-workspaces-paginated_projects
- name: paginated_repository_permissions
  property_count: 6
  slug: atlassian-bitbucket-workspaces-paginated_repository_permissions
- name: paginated_webhook_subscriptions
  property_count: 6
  slug: atlassian-bitbucket-workspaces-paginated_webhook_subscriptions
- name: paginated_workspace_memberships
  property_count: 6
  slug: atlassian-bitbucket-workspaces-paginated_workspace_memberships
- name: participant
  property_count: 0
  slug: atlassian-bitbucket-workspaces-participant
- name: pipeline_variable
  property_count: 0
  slug: atlassian-bitbucket-workspaces-pipeline_variable
- name: project
  property_count: 0
  slug: atlassian-bitbucket-workspaces-project
- name: project_branching_model
  property_count: 0
  slug: atlassian-bitbucket-workspaces-project_branching_model
- name: project_deploy_key
  property_count: 0
  slug: atlassian-bitbucket-workspaces-project_deploy_key
- name: project_group_permission
  property_count: 3
  slug: atlassian-bitbucket-workspaces-project_group_permission
- name: project_user_permission
  property_count: 3
  slug: atlassian-bitbucket-workspaces-project_user_permission
- name: repository
  property_count: 0
  slug: atlassian-bitbucket-workspaces-repository
- name: repository_permission
  property_count: 2
  slug: atlassian-bitbucket-workspaces-repository_permission
- name: search_code_search_result
  property_count: 4
  slug: atlassian-bitbucket-workspaces-search_code_search_result
- name: search_content_match
  property_count: 1
  slug: atlassian-bitbucket-workspaces-search_content_match
- name: search_line
  property_count: 2
  slug: atlassian-bitbucket-workspaces-search_line
- name: search_result_page
  property_count: 7
  slug: atlassian-bitbucket-workspaces-search_result_page
- name: search_segment
  property_count: 2
  slug: atlassian-bitbucket-workspaces-search_segment
- name: team
  property_count: 0
  slug: atlassian-bitbucket-workspaces-team
- name: team_links
  property_count: 0
  slug: atlassian-bitbucket-workspaces-team_links
- name: user
  property_count: 0
  slug: atlassian-bitbucket-workspaces-user
- name: user_links
  property_count: 0
  slug: atlassian-bitbucket-workspaces-user_links
- name: webhook_subscription
  property_count: 0
  slug: atlassian-bitbucket-workspaces-webhook_subscription
- name: workspace
  property_count: 0
  slug: atlassian-bitbucket-workspaces-workspace
- name: workspace_membership
  property_count: 0
  slug: atlassian-bitbucket-workspaces-workspace_membership
- name: bitbucket.apps.permissions.serializers.ProjectPermissionUpdateSchema
  property_count: 1
  slug: atlassian-bitbucketappspermissionsserializersprojectpermissionupdatesc
- name: bitbucket.apps.permissions.serializers.RepoPermissionUpdateSchema
  property_count: 1
  slug: atlassian-bitbucketappspermissionsserializersrepopermissionupdateschem
- name: BlueprintTemplate
  property_count: 12
  slug: atlassian-blueprinttemplate
- name: BlueprintTemplateArray
  property_count: 5
  slug: atlassian-blueprinttemplatearray
- name: branch
  property_count: 2
  slug: atlassian-branch
- name: branching_model
  property_count: 3
  slug: atlassian-branching-model
- name: branching_model_settings
  property_count: 4
  slug: atlassian-branching-model-settings
- name: branchrestriction
  property_count: 2
  slug: atlassian-branchrestriction
- name: Breadcrumb
  property_count: 3
  slug: atlassian-breadcrumb
- name: BulkEditShareableEntityRequest
  property_count: 5
  slug: atlassian-bulk-edit-shareable-entity-request
- name: BulkChangeOwnerDetails
  property_count: 2
  slug: atlassian-bulkchangeownerdetails
- name: BulkContentStateSetInput
  property_count: 2
  slug: atlassian-bulkcontentstatesetinput
- name: BulkCustomFieldOptionCreateRequest
  property_count: 1
  slug: atlassian-bulkcustomfieldoptioncreaterequest
- name: BulkCustomFieldOptionUpdateRequest
  property_count: 1
  slug: atlassian-bulkcustomfieldoptionupdaterequest
- name: BulkEditActionError
  property_count: 2
  slug: atlassian-bulkeditactionerror
- name: BulkEditShareableEntityRequest
  property_count: 5
  slug: atlassian-bulkeditshareableentityrequest
- name: BulkEditShareableEntityResponse
  property_count: 2
  slug: atlassian-bulkeditshareableentityresponse
- name: BulkIssueIsWatching
  property_count: 1
  slug: atlassian-bulkissueiswatching
- name: BulkIssuePropertyUpdateRequest
  property_count: 3
  slug: atlassian-bulkissuepropertyupdaterequest
- name: BulkOperationErrorResult
  property_count: 3
  slug: atlassian-bulkoperationerrorresult
- name: BulkPermissionGrants
  property_count: 2
  slug: atlassian-bulkpermissiongrants
- name: BulkPermissionsRequestBean
  property_count: 3
  slug: atlassian-bulkpermissionsrequestbean
- name: BulkProjectPermissionGrants
  property_count: 3
  slug: atlassian-bulkprojectpermissiongrants
- name: BulkProjectPermissions
  property_count: 3
  slug: atlassian-bulkprojectpermissions
- name: BulkUserLookup
  property_count: 16
  slug: atlassian-bulkuserlookup
- name: BulkUserLookupArray
  property_count: 5
  slug: atlassian-bulkuserlookuparray
- name: ButtonLookAndFeel
  property_count: 2
  slug: atlassian-buttonlookandfeel
- name: ChangeDetails
  property_count: 7
  slug: atlassian-changedetails
- name: ChangedValue
  property_count: 5
  slug: atlassian-changedvalue
- name: ChangedValueBean
  property_count: 3
  slug: atlassian-changedvaluebean
- name: ChangedWorklog
  property_count: 3
  slug: atlassian-changedworklog
- name: ChangedWorklogs
  property_count: 6
  slug: atlassian-changedworklogs
- name: ChangeFilterOwner
  property_count: 1
  slug: atlassian-changefilterowner
- name: Changelog
  property_count: 5
  slug: atlassian-changelog
- name: ColumnItem
  property_count: 2
  slug: atlassian-columnitem
- name: ColumnRequestBody
  property_count: 1
  slug: atlassian-columnrequestbody
- name: Comment Resolution
  property_count: 3
  slug: atlassian-comment-resolution
- name: comment
  property_count: 9
  slug: atlassian-comment
- name: commit_comment
  property_count: 1
  slug: atlassian-commit-comment
- name: Commit File
  property_count: 5
  slug: atlassian-commit-file
- name: commit
  property_count: 2
  slug: atlassian-commit
- name: commitstatus
  property_count: 10
  slug: atlassian-commitstatus
- name: component
  property_count: 3
  slug: atlassian-component
- name: ComponentIssuesCount
  property_count: 2
  slug: atlassian-componentissuescount
- name: ComponentJsonBean
  property_count: 6
  slug: atlassian-componentjsonbean
- name: ComponentWithIssueCount
  property_count: 13
  slug: atlassian-componentwithissuecount
- name: CompoundClause
  property_count: 2
  slug: atlassian-compoundclause
- name: ConditionGroupConfiguration
  property_count: 3
  slug: atlassian-conditiongroupconfiguration
- name: ConditionGroupUpdate
  property_count: 3
  slug: atlassian-conditiongroupupdate
- name: Configuration
  property_count: 8
  slug: atlassian-configuration
- name: AuditRecordArray
  property_count: 4
  slug: atlassian-confluence-audit-audit-record-array
- name: RetentionPeriod
  property_count: 2
  slug: atlassian-confluence-audit-retention-period
- name: AsyncId
  property_count: 1
  slug: atlassian-confluence-content-async-id
- name: AttachmentPropertiesUpdateBody
  property_count: 6
  slug: atlassian-confluence-content-attachment-properties-update-body
- name: AvailableContentStates
  property_count: 2
  slug: atlassian-confluence-content-available-content-states
- name: AsyncContentBody
  property_count: 8
  slug: atlassian-confluence-content-body-async-content-body
- name: AsyncId
  property_count: 1
  slug: atlassian-confluence-content-body-async-id
- name: ContentBody
  property_count: 5
  slug: atlassian-confluence-content-body-content-body
- name: ButtonLookAndFeel
  property_count: 2
  slug: atlassian-confluence-content-button-look-and-feel
- name: ContainerLookAndFeel
  property_count: 12
  slug: atlassian-confluence-content-container-look-and-feel
- name: Container
  property_count: 0
  slug: atlassian-confluence-content-container
- name: ContentArray
  property_count: 4
  slug: atlassian-confluence-content-content-array
- name: ContentBlueprintDraft
  property_count: 6
  slug: atlassian-confluence-content-content-blueprint-draft
- name: ContentBodyCreate
  property_count: 2
  slug: atlassian-confluence-content-content-body-create
- name: ContentBodyCreateStorage
  property_count: 2
  slug: atlassian-confluence-content-content-body-create-storage
- name: ContentBody
  property_count: 5
  slug: atlassian-confluence-content-content-body
- name: ContentChildType
  property_count: 4
  slug: atlassian-confluence-content-content-child-type
- name: ContentChildren
  property_count: 1
  slug: atlassian-confluence-content-content-children
- name: ContentHistory
  property_count: 4
  slug: atlassian-confluence-content-content-history
- name: ContentId
  property_count: 0
  slug: atlassian-confluence-content-content-id
- name: ContentLookAndFeel
  property_count: 0
  slug: atlassian-confluence-content-content-look-and-feel
- name: ContentMetadata
  property_count: 3
  slug: atlassian-confluence-content-content-metadata
- name: ContentPermissionRequest
  property_count: 1
  slug: atlassian-confluence-content-content-permission-request
- name: ContentPropertyArray
  property_count: 4
  slug: atlassian-confluence-content-content-property-array
- name: ContentPropertyCreateNoKey
  property_count: 1
  slug: atlassian-confluence-content-content-property-create-no-key
- name: ContentPropertyCreate
  property_count: 2
  slug: atlassian-confluence-content-content-property-create
- name: ContentProperty
  property_count: 5
  slug: atlassian-confluence-content-content-property
- name: ContentPropertyUpdate
  property_count: 2
  slug: atlassian-confluence-content-content-property-update
- name: ContentRestrictionAddOrUpdateArray
  property_count: 0
  slug: atlassian-confluence-content-content-restriction-add-or-update-array
- name: ContentRestrictionArray
  property_count: 5
  slug: atlassian-confluence-content-content-restriction-array
- name: ContentRestriction
  property_count: 3
  slug: atlassian-confluence-content-content-restriction
- name: ContentRestrictionUpdate
  property_count: 2
  slug: atlassian-confluence-content-content-restriction-update
- name: Content
  property_count: 11
  slug: atlassian-confluence-content-content
- name: ContentStateResponse
  property_count: 1
  slug: atlassian-confluence-content-content-state-response
- name: ContentStateRestInput
  property_count: 3
  slug: atlassian-confluence-content-content-state-rest-input
- name: ContentState
  property_count: 3
  slug: atlassian-confluence-content-content-state
- name: ContentUpdate
  property_count: 6
  slug: atlassian-confluence-content-content-update
- name: CopyPageHierarchyRequest
  property_count: 6
  slug: atlassian-confluence-content-copy-page-hierarchy-request
- name: CopyPageHierarchyTitleOptions
  property_count: 3
  slug: atlassian-confluence-content-copy-page-hierarchy-title-options
- name: CopyPageRequestDestination
  property_count: 2
  slug: atlassian-confluence-content-copy-page-request-destination
- name: CopyPageRequest
  property_count: 7
  slug: atlassian-confluence-content-copy-page-request
- name: Embeddable
  property_count: 0
  slug: atlassian-confluence-content-embeddable
- name: EmbeddedContent
  property_count: 2
  slug: atlassian-confluence-content-embedded-content
- name: GenericAccountId
  property_count: 0
  slug: atlassian-confluence-content-generic-account-id
- name: GenericLinks
  property_count: 0
  slug: atlassian-confluence-content-generic-links
- name: GenericUserKey
  property_count: 0
  slug: atlassian-confluence-content-generic-user-key
- name: GenericUserName
  property_count: 0
  slug: atlassian-confluence-content-generic-user-name
- name: GroupArray
  property_count: 4
  slug: atlassian-confluence-content-group-array
- name: Group
  property_count: 3
  slug: atlassian-confluence-content-group
- name: HeaderLookAndFeel
  property_count: 1
  slug: atlassian-confluence-content-header-look-and-feel
- name: HorizontalHeaderLookAndFeel
  property_count: 1
  slug: atlassian-confluence-content-horizontal-header-look-and-feel
- name: Icon
  property_count: 4
  slug: atlassian-confluence-content-icon
- name: LabelArray
  property_count: 4
  slug: atlassian-confluence-content-label-array
- name: LabelCreateArray
  property_count: 0
  slug: atlassian-confluence-content-label-create-array
- name: LabelCreate
  property_count: 2
  slug: atlassian-confluence-content-label-create
- name: Label
  property_count: 4
  slug: atlassian-confluence-content-label
- name: LongTask
  property_count: 3
  slug: atlassian-confluence-content-long-task
- name: LookAndFeel
  property_count: 4
  slug: atlassian-confluence-content-look-and-feel
- name: MacroInstance
  property_count: 3
  slug: atlassian-confluence-content-macro-instance
- name: MenusLookAndFeel
  property_count: 2
  slug: atlassian-confluence-content-menus-look-and-feel
- name: Message
  property_count: 2
  slug: atlassian-confluence-content-message
- name: NavigationLookAndFeel
  property_count: 3
  slug: atlassian-confluence-content-navigation-look-and-feel
- name: OperationCheckResult
  property_count: 2
  slug: atlassian-confluence-content-operation-check-result
- name: PermissionCheckResponse
  property_count: 2
  slug: atlassian-confluence-content-permission-check-response
- name: PermissionSubjectWithGroupId
  property_count: 2
  slug: atlassian-confluence-content-permission-subject-with-group-id
- name: ScreenLookAndFeel
  property_count: 15
  slug: atlassian-confluence-content-screen-look-and-feel
- name: SearchFieldLookAndFeel
  property_count: 2
  slug: atlassian-confluence-content-search-field-look-and-feel
- name: SpaceDescription
  property_count: 3
  slug: atlassian-confluence-content-space-description
- name: SpacePermission
  property_count: 4
  slug: atlassian-confluence-content-space-permission
- name: Space
  property_count: 11
  slug: atlassian-confluence-content-space
- name: SpaceSettings
  property_count: 3
  slug: atlassian-confluence-content-space-settings
- name: SpaceWatchArray
  property_count: 4
  slug: atlassian-confluence-content-space-watch-array
- name: SpaceWatch
  property_count: 4
  slug: atlassian-confluence-content-space-watch
- name: AsyncId
  property_count: 1
  slug: atlassian-confluence-content-states-async-id
- name: ContentStateBulkSetTaskUpdate
  property_count: 5
  slug: atlassian-confluence-content-states-content-state-bulk-set-task-update
- name: SuperBatchWebResources
  property_count: 4
  slug: atlassian-confluence-content-super-batch-web-resources
- name: Theme
  property_count: 3
  slug: atlassian-confluence-content-theme
- name: TopNavigationLookAndFeel
  property_count: 3
  slug: atlassian-confluence-content-top-navigation-look-and-feel
- name: UserArray
  property_count: 5
  slug: atlassian-confluence-content-user-array
- name: UserDetails
  property_count: 2
  slug: atlassian-confluence-content-user-details
- name: User
  property_count: 10
  slug: atlassian-confluence-content-user
- name: UsersUserKeys
  property_count: 2
  slug: atlassian-confluence-content-users-user-keys
- name: VersionArray
  property_count: 4
  slug: atlassian-confluence-content-version-array
- name: VersionRestore
  property_count: 2
  slug: atlassian-confluence-content-version-restore
- name: Version
  property_count: 10
  slug: atlassian-confluence-content-version
- name: WatchArray
  property_count: 4
  slug: atlassian-confluence-content-watch-array
- name: Watch
  property_count: 2
  slug: atlassian-confluence-content-watch
- name: WatchUser
  property_count: 10
  slug: atlassian-confluence-content-watch-user
- name: WebResourceDependencies
  property_count: 5
  slug: atlassian-confluence-content-web-resource-dependencies
- name: GroupArrayWithLinks
  property_count: 5
  slug: atlassian-confluence-group-group-array-with-links
- name: Group
  property_count: 3
  slug: atlassian-confluence-group-group
- name: UserArray
  property_count: 5
  slug: atlassian-confluence-group-user-array
- name: TaskPageResponse
  property_count: 4
  slug: atlassian-confluence-inline-tasks-task-page-response
- name: Task
  property_count: 14
  slug: atlassian-confluence-inline-tasks-task
- name: LongTaskStatusWithLinks
  property_count: 11
  slug: atlassian-confluence-longtask-long-task-status-with-links
- name: RelationArray
  property_count: 4
  slug: atlassian-confluence-relation-relation-array
- name: Relation
  property_count: 4
  slug: atlassian-confluence-relation-relation
- name: SearchPageResponseSearchResult
  property_count: 8
  slug: atlassian-confluence-search-search-page-response-search-result
- name: LookAndFeelSelection
  property_count: 2
  slug: atlassian-confluence-settings-look-and-feel-selection
- name: LookAndFeelSettings
  property_count: 1
  slug: atlassian-confluence-settings-look-and-feel-settings
- name: LookAndFeelWithLinks
  property_count: 0
  slug: atlassian-confluence-settings-look-and-feel-with-links
- name: SystemInfoEntity
  property_count: 8
  slug: atlassian-confluence-settings-system-info-entity
- name: ThemeArray
  property_count: 4
  slug: atlassian-confluence-settings-theme-array
- name: Theme
  property_count: 3
  slug: atlassian-confluence-settings-theme
- name: ContentArray
  property_count: 4
  slug: atlassian-confluence-space-content-array
- name: ContentStateSettings
  property_count: 4
  slug: atlassian-confluence-space-content-state-settings
- name: LabelArray
  property_count: 4
  slug: atlassian-confluence-space-label-array
- name: SpacePermissionV2
  property_count: 2
  slug: atlassian-confluence-space-space-permission-v2
- name: SpacePropertyArray
  property_count: 4
  slug: atlassian-confluence-space-space-property-array
- name: SpaceProperty
  property_count: 4
  slug: atlassian-confluence-space-space-property
- name: Space
  property_count: 11
  slug: atlassian-confluence-space-space
- name: SpaceSettings
  property_count: 3
  slug: atlassian-confluence-space-space-settings
- name: SpaceWatchArray
  property_count: 4
  slug: atlassian-confluence-space-space-watch-array
- name: Theme
  property_count: 3
  slug: atlassian-confluence-space-theme
- name: BlueprintTemplateArray
  property_count: 4
  slug: atlassian-confluence-template-blueprint-template-array
- name: ContentTemplateArray
  property_count: 4
  slug: atlassian-confluence-template-content-template-array
- name: ContentTemplate
  property_count: 10
  slug: atlassian-confluence-template-content-template
- name: AccountIdEmailRecordArray
  property_count: 0
  slug: atlassian-confluence-user-account-id-email-record-array
- name: AccountIdEmailRecord
  property_count: 2
  slug: atlassian-confluence-user-account-id-email-record
- name: BulkUserLookupArray
  property_count: 4
  slug: atlassian-confluence-user-bulk-user-lookup-array
- name: GroupArrayWithLinks
  property_count: 5
  slug: atlassian-confluence-user-group-array-with-links
- name: UserAnonymous
  property_count: 5
  slug: atlassian-confluence-user-user-anonymous
- name: UserPropertyKeyArray
  property_count: 4
  slug: atlassian-confluence-user-user-property-key-array
- name: UserProperty
  property_count: 5
  slug: atlassian-confluence-user-user-property
- name: User
  property_count: 10
  slug: atlassian-confluence-user-user
- name: UserWatch
  property_count: 1
  slug: atlassian-confluence-user-user-watch
- name: ConnectCustomFieldValues
  property_count: 1
  slug: atlassian-connect-custom-field-values
- name: ConnectCustomFieldValue
  property_count: 8
  slug: atlassian-connectcustomfieldvalue
- name: ConnectCustomFieldValues
  property_count: 1
  slug: atlassian-connectcustomfieldvalues
- name: ConnectModule
  property_count: 0
  slug: atlassian-connectmodule
- name: ConnectModules
  property_count: 1
  slug: atlassian-connectmodules
- name: ConnectWorkflowTransitionRule
  property_count: 4
  slug: atlassian-connectworkflowtransitionrule
- name: Container
  property_count: 0
  slug: atlassian-container
- name: ContainerForProjectFeatures
  property_count: 1
  slug: atlassian-containerforprojectfeatures
- name: ContainerForRegisteredWebhooks
  property_count: 1
  slug: atlassian-containerforregisteredwebhooks
- name: ContainerForWebhookIDs
  property_count: 1
  slug: atlassian-containerforwebhookids
- name: ContainerLookAndFeel
  property_count: 12
  slug: atlassian-containerlookandfeel
- name: ContainerOfWorkflowSchemeAssociations
  property_count: 1
  slug: atlassian-containerofworkflowschemeassociations
- name: ContainerSummary
  property_count: 2
  slug: atlassian-containersummary
- name: ContentArray
  property_count: 5
  slug: atlassian-content-array
- name: ContentBlueprintDraft
  property_count: 6
  slug: atlassian-content-blueprint-draft
- name: ContentChildren
  property_count: 5
  slug: atlassian-content-children
- name: ContentCreate
  property_count: 8
  slug: atlassian-content-create
- name: ContentHistory
  property_count: 11
  slug: atlassian-content-history
- name: ContentPermissionRequest
  property_count: 2
  slug: atlassian-content-permission-request
- name: ContentPropertyArray
  property_count: 5
  slug: atlassian-content-property-array
- name: ContentPropertyCreateNoKey
  property_count: 1
  slug: atlassian-content-property-create-no-key
- name: ContentPropertyCreate
  property_count: 2
  slug: atlassian-content-property-create
- name: ContentProperty
  property_count: 6
  slug: atlassian-content-property
- name: ContentPropertyUpdate
  property_count: 2
  slug: atlassian-content-property-update
- name: ContentRestrictionAddOrUpdateArray
  property_count: 0
  slug: atlassian-content-restriction-add-or-update-array
- name: ContentRestrictionArray
  property_count: 6
  slug: atlassian-content-restriction-array
- name: ContentRestriction
  property_count: 5
  slug: atlassian-content-restriction
- name: Content
  property_count: 20
  slug: atlassian-content
- name: ContentUpdate
  property_count: 6
  slug: atlassian-content-update
- name: ContentArray
  property_count: 5
  slug: atlassian-contentarray
- name: ContentBlogpost
  property_count: 2
  slug: atlassian-contentblogpost
- name: ContentBlueprintDraft
  property_count: 6
  slug: atlassian-contentblueprintdraft
- name: ContentBody
  property_count: 7
  slug: atlassian-contentbody
- name: ContentBodyCreate
  property_count: 2
  slug: atlassian-contentbodycreate
- name: ContentBodyCreateStorage
  property_count: 2
  slug: atlassian-contentbodycreatestorage
- name: ContentChildren
  property_count: 5
  slug: atlassian-contentchildren
- name: ContentChildType
  property_count: 4
  slug: atlassian-contentchildtype
- name: ContentCreate
  property_count: 8
  slug: atlassian-contentcreate
- name: ContentHistory
  property_count: 11
  slug: atlassian-contenthistory
- name: ContentId
  property_count: 0
  slug: atlassian-contentid
- name: ContentLookAndFeel
  property_count: 4
  slug: atlassian-contentlookandfeel
- name: ContentMetadata
  property_count: 4
  slug: atlassian-contentmetadata
- name: ContentPageResponse
  property_count: 4
  slug: atlassian-contentpageresponse
- name: ContentPermissionRequest
  property_count: 2
  slug: atlassian-contentpermissionrequest
- name: ContentProperty
  property_count: 6
  slug: atlassian-contentproperty
- name: ContentPropertyArray
  property_count: 5
  slug: atlassian-contentpropertyarray
- name: ContentPropertyCreate
  property_count: 2
  slug: atlassian-contentpropertycreate
- name: ContentPropertyCreateNoKey
  property_count: 1
  slug: atlassian-contentpropertycreatenokey
- name: ContentPropertyUpdate
  property_count: 2
  slug: atlassian-contentpropertyupdate
- name: ContentRestriction
  property_count: 5
  slug: atlassian-contentrestriction
- name: ContentRestrictionAddOrUpdateArray
  property_count: 0
  slug: atlassian-contentrestrictionaddorupdatearray
- name: ContentRestrictionArray
  property_count: 6
  slug: atlassian-contentrestrictionarray
- name: ContentRestrictionUpdate
  property_count: 3
  slug: atlassian-contentrestrictionupdate
- name: ContentState
  property_count: 3
  slug: atlassian-contentstate
- name: ContentStateBulkSetTaskUpdate
  property_count: 6
  slug: atlassian-contentstatebulksettaskupdate
- name: ContentStateFailure
  property_count: 2
  slug: atlassian-contentstatefailure
- name: ContentStateInput
  property_count: 4
  slug: atlassian-contentstateinput
- name: ContentStateResponse
  property_count: 2
  slug: atlassian-contentstateresponse
- name: ContentStateRestInput
  property_count: 3
  slug: atlassian-contentstaterestinput
- name: ContentStateSettings
  property_count: 4
  slug: atlassian-contentstatesettings
- name: ContentTemplate
  property_count: 12
  slug: atlassian-contenttemplate
- name: ContentTemplateArray
  property_count: 5
  slug: atlassian-contenttemplatearray
- name: ContentTemplateBody
  property_count: 9
  slug: atlassian-contenttemplatebody
- name: ContentTemplateBodyCreate
  property_count: 9
  slug: atlassian-contenttemplatebodycreate
- name: ContentTemplateCreate
  property_count: 6
  slug: atlassian-contenttemplatecreate
- name: ContentTemplateUpdate
  property_count: 7
  slug: atlassian-contenttemplateupdate
- name: ContentUpdate
  property_count: 6
  slug: atlassian-contentupdate
- name: Context
  property_count: 3
  slug: atlassian-context
- name: ContextForProjectAndIssueType
  property_count: 3
  slug: atlassian-contextforprojectandissuetype
- name: ContextualConfiguration
  property_count: 4
  slug: atlassian-contextualconfiguration
- name: ConvertedJQLQueries
  property_count: 2
  slug: atlassian-convertedjqlqueries
- name: CopyPageHierarchyRequest
  property_count: 8
  slug: atlassian-copy-page-hierarchy-request
- name: CopyPageRequest
  property_count: 8
  slug: atlassian-copy-page-request
- name: CopyPageHierarchyRequest
  property_count: 8
  slug: atlassian-copypagehierarchyrequest
- name: CopyPageHierarchyTitleOptions
  property_count: 3
  slug: atlassian-copypagehierarchytitleoptions
- name: CopyPageRequest
  property_count: 8
  slug: atlassian-copypagerequest
- name: CopyPageRequestDestination
  property_count: 2
  slug: atlassian-copypagerequestdestination
- name: CQLPersonalDataConvertedQueries
  property_count: 1
  slug: atlassian-cqlpersonaldataconvertedqueries
- name: CQLPersonalDataMigrationRequest
  property_count: 1
  slug: atlassian-cqlpersonaldatamigrationrequest
- name: CreateCustomFieldContext
  property_count: 5
  slug: atlassian-createcustomfieldcontext
- name: CreatedIssue
  property_count: 5
  slug: atlassian-createdissue
- name: CreatedIssues
  property_count: 2
  slug: atlassian-createdissues
- name: CreateIssueSecuritySchemeDetails
  property_count: 3
  slug: atlassian-createissuesecurityschemedetails
- name: CreateNotificationSchemeDetails
  property_count: 3
  slug: atlassian-createnotificationschemedetails
- name: CreatePriorityDetails
  property_count: 4
  slug: atlassian-createprioritydetails
- name: CreateProjectDetails
  property_count: 18
  slug: atlassian-createprojectdetails
- name: CreateResolutionDetails
  property_count: 2
  slug: atlassian-createresolutiondetails
- name: CreateUiModificationDetails
  property_count: 4
  slug: atlassian-createuimodificationdetails
- name: CreateUpdateRoleRequestBean
  property_count: 2
  slug: atlassian-createupdaterolerequestbean
- name: CreateWorkflowCondition
  property_count: 4
  slug: atlassian-createworkflowcondition
- name: CreateWorkflowDetails
  property_count: 4
  slug: atlassian-createworkflowdetails
- name: CreateWorkflowStatusDetails
  property_count: 2
  slug: atlassian-createworkflowstatusdetails
- name: CreateWorkflowTransitionDetails
  property_count: 8
  slug: atlassian-createworkflowtransitiondetails
- name: CreateWorkflowTransitionRule
  property_count: 2
  slug: atlassian-createworkflowtransitionrule
- name: CreateWorkflowTransitionRulesDetails
  property_count: 3
  slug: atlassian-createworkflowtransitionrulesdetails
- name: CreateWorkflowTransitionScreenDetails
  property_count: 1
  slug: atlassian-createworkflowtransitionscreendetails
- name: CustomContextVariable
  property_count: 1
  slug: atlassian-customcontextvariable
- name: CustomFieldConfigurations
  property_count: 1
  slug: atlassian-customfieldconfigurations
- name: CustomFieldContext
  property_count: 5
  slug: atlassian-customfieldcontext
- name: CustomFieldContextDefaultValue
  property_count: 0
  slug: atlassian-customfieldcontextdefaultvalue
- name: CustomFieldContextDefaultValueCascadingOption
  property_count: 4
  slug: atlassian-customfieldcontextdefaultvaluecascadingoption
- name: CustomFieldContextDefaultValueDate
  property_count: 3
  slug: atlassian-customfieldcontextdefaultvaluedate
- name: CustomFieldContextDefaultValueDateTime
  property_count: 3
  slug: atlassian-customfieldcontextdefaultvaluedatetime
- name: CustomFieldContextDefaultValueFloat
  property_count: 2
  slug: atlassian-customfieldcontextdefaultvaluefloat
- name: CustomFieldContextDefaultValueForgeDateTimeField
  property_count: 4
  slug: atlassian-customfieldcontextdefaultvalueforgedatetimefield
- name: CustomFieldContextDefaultValueForgeGroupField
  property_count: 3
  slug: atlassian-customfieldcontextdefaultvalueforgegroupfield
- name: CustomFieldContextDefaultValueForgeMultiGroupField
  property_count: 3
  slug: atlassian-customfieldcontextdefaultvalueforgemultigroupfield
- name: CustomFieldContextDefaultValueForgeMultiStringField
  property_count: 2
  slug: atlassian-customfieldcontextdefaultvalueforgemultistringfield
- name: CustomFieldContextDefaultValueForgeMultiUserField
  property_count: 3
  slug: atlassian-customfieldcontextdefaultvalueforgemultiuserfield
- name: CustomFieldContextDefaultValueForgeNumberField
  property_count: 3
  slug: atlassian-customfieldcontextdefaultvalueforgenumberfield
- name: CustomFieldContextDefaultValueForgeObjectField
  property_count: 2
  slug: atlassian-customfieldcontextdefaultvalueforgeobjectfield
- name: CustomFieldContextDefaultValueForgeStringField
  property_count: 3
  slug: atlassian-customfieldcontextdefaultvalueforgestringfield
- name: CustomFieldContextDefaultValueForgeUserField
  property_count: 4
  slug: atlassian-customfieldcontextdefaultvalueforgeuserfield
- name: CustomFieldContextDefaultValueLabels
  property_count: 2
  slug: atlassian-customfieldcontextdefaultvaluelabels
- name: CustomFieldContextDefaultValueMultipleGroupPicker
  property_count: 3
  slug: atlassian-customfieldcontextdefaultvaluemultiplegrouppicker
- name: CustomFieldContextDefaultValueMultipleOption
  property_count: 3
  slug: atlassian-customfieldcontextdefaultvaluemultipleoption
- name: CustomFieldContextDefaultValueMultipleVersionPicker
  property_count: 3
  slug: atlassian-customfieldcontextdefaultvaluemultipleversionpicker
- name: CustomFieldContextDefaultValueMultiUserPicker
  property_count: 3
  slug: atlassian-customfieldcontextdefaultvaluemultiuserpicker
- name: CustomFieldContextDefaultValueProject
  property_count: 3
  slug: atlassian-customfieldcontextdefaultvalueproject
- name: CustomFieldContextDefaultValueReadOnly
  property_count: 2
  slug: atlassian-customfieldcontextdefaultvaluereadonly
- name: CustomFieldContextDefaultValueSingleGroupPicker
  property_count: 3
  slug: atlassian-customfieldcontextdefaultvaluesinglegrouppicker
- name: CustomFieldContextDefaultValueSingleOption
  property_count: 3
  slug: atlassian-customfieldcontextdefaultvaluesingleoption
- name: CustomFieldContextDefaultValueSingleVersionPicker
  property_count: 3
  slug: atlassian-customfieldcontextdefaultvaluesingleversionpicker
- name: CustomFieldContextDefaultValueTextArea
  property_count: 2
  slug: atlassian-customfieldcontextdefaultvaluetextarea
- name: CustomFieldContextDefaultValueTextField
  property_count: 2
  slug: atlassian-customfieldcontextdefaultvaluetextfield
- name: CustomFieldContextDefaultValueUpdate
  property_count: 1
  slug: atlassian-customfieldcontextdefaultvalueupdate
- name: CustomFieldContextDefaultValueURL
  property_count: 3
  slug: atlassian-customfieldcontextdefaultvalueurl
- name: CustomFieldContextOption
  property_count: 4
  slug: atlassian-customfieldcontextoption
- name: CustomFieldContextProjectMapping
  property_count: 3
  slug: atlassian-customfieldcontextprojectmapping
- name: CustomFieldContextSingleUserPickerDefaults
  property_count: 4
  slug: atlassian-customfieldcontextsingleuserpickerdefaults
- name: CustomFieldContextUpdateDetails
  property_count: 2
  slug: atlassian-customfieldcontextupdatedetails
- name: CustomFieldCreatedContextOptionsList
  property_count: 1
  slug: atlassian-customfieldcreatedcontextoptionslist
- name: CustomFieldDefinitionJsonBean
  property_count: 4
  slug: atlassian-customfielddefinitionjsonbean
- name: CustomFieldOption
  property_count: 2
  slug: atlassian-customfieldoption
- name: CustomFieldOptionCreate
  property_count: 3
  slug: atlassian-customfieldoptioncreate
- name: CustomFieldOptionUpdate
  property_count: 3
  slug: atlassian-customfieldoptionupdate
- name: CustomFieldReplacement
  property_count: 2
  slug: atlassian-customfieldreplacement
- name: CustomFieldUpdatedContextOptionsList
  property_count: 1
  slug: atlassian-customfieldupdatedcontextoptionslist
- name: CustomFieldValueUpdate
  property_count: 2
  slug: atlassian-customfieldvalueupdate
- name: CustomFieldValueUpdateDetails
  property_count: 1
  slug: atlassian-customfieldvalueupdatedetails
- name: DashboardGadget
  property_count: 6
  slug: atlassian-dashboard-gadget
- name: DashboardGadgetSettings
  property_count: 6
  slug: atlassian-dashboard-gadget-settings
- name: Dashboard
  property_count: 14
  slug: atlassian-dashboard
- name: DashboardDetails
  property_count: 4
  slug: atlassian-dashboarddetails
- name: DashboardGadget
  property_count: 6
  slug: atlassian-dashboardgadget
- name: DashboardGadgetPosition
  property_count: 2
  slug: atlassian-dashboardgadgetposition
- name: DashboardGadgetResponse
  property_count: 1
  slug: atlassian-dashboardgadgetresponse
- name: DashboardGadgetSettings
  property_count: 6
  slug: atlassian-dashboardgadgetsettings
- name: DashboardGadgetUpdateRequest
  property_count: 3
  slug: atlassian-dashboardgadgetupdaterequest
- name: DataClassificationLevelsBean
  property_count: 1
  slug: atlassian-data-classification-levels-bean
- name: DataClassificationLevelsBean
  property_count: 1
  slug: atlassian-dataclassificationlevelsbean
- name: DataClassificationTagBean
  property_count: 7
  slug: atlassian-dataclassificationtagbean
- name: DateRangeFilterRequest
  property_count: 2
  slug: atlassian-daterangefilterrequest
- name: ddev_report
  property_count: 0
  slug: atlassian-ddev-report
- name: Default Reviewer and Type
  property_count: 3
  slug: atlassian-default-reviewer-and-type
- name: DefaultLevelValue
  property_count: 2
  slug: atlassian-defaultlevelvalue
- name: DefaultShareScope
  property_count: 1
  slug: atlassian-defaultsharescope
- name: DefaultWorkflow
  property_count: 2
  slug: atlassian-defaultworkflow
- name: DeleteAndReplaceVersionBean
  property_count: 3
  slug: atlassian-deleteandreplaceversionbean
- name: deploy_key
  property_count: 8
  slug: atlassian-deploy-key
- name: deployment_environment_lock
  property_count: 1
  slug: atlassian-deployment-environment-lock
- name: deployment_environment
  property_count: 2
  slug: atlassian-deployment-environment
- name: deployment_release
  property_count: 5
  slug: atlassian-deployment-release
- name: deployment
  property_count: 4
  slug: atlassian-deployment
- name: deployment_state_completed
  property_count: 6
  slug: atlassian-deployment-state-completed
- name: deployment_state_completed_status_failed
  property_count: 1
  slug: atlassian-deployment-state-completed-status-failed
- name: deployment_state_completed_status
  property_count: 0
  slug: atlassian-deployment-state-completed-status
- name: deployment_state_completed_status_stopped
  property_count: 1
  slug: atlassian-deployment-state-completed-status-stopped
- name: deployment_state_completed_status_successful
  property_count: 1
  slug: atlassian-deployment-state-completed-status-successful
- name: deployment_state_in_progress
  property_count: 4
  slug: atlassian-deployment-state-in-progress
- name: deployment_state
  property_count: 0
  slug: atlassian-deployment-state
- name: deployment_state_undeployed
  property_count: 2
  slug: atlassian-deployment-state-undeployed
- name: deployment_variable
  property_count: 4
  slug: atlassian-deployment-variable
- name: deployments_ddev_deployment_environment_lock
  property_count: 1
  slug: atlassian-deployments-ddev-deployment-environment-lock
- name: deployments_ddev_deployment_environment
  property_count: 2
  slug: atlassian-deployments-ddev-deployment-environment
- name: Paginated Deployment Environments
  property_count: 6
  slug: atlassian-deployments-ddev-paginated-environments
- name: deployments_stg_west_deployment_environment_lock
  property_count: 1
  slug: atlassian-deployments-stg-west-deployment-environment-lock
- name: deployments_stg_west_deployment_environment
  property_count: 2
  slug: atlassian-deployments-stg-west-deployment-environment
- name: Paginated Deployment Environments
  property_count: 6
  slug: atlassian-deployments-stg-west-paginated-environments
- name: DeprecatedWorkflow
  property_count: 8
  slug: atlassian-deprecatedworkflow
- name: DetailedErrorCollection
  property_count: 3
  slug: atlassian-detailederrorcollection
- name: Diff Stat
  property_count: 6
  slug: atlassian-diffstat
- name: DocumentVersion
  property_count: 2
  slug: atlassian-documentversion
- name: Domain
  property_count: 3
  slug: atlassian-domain
- name: DomainPage
  property_count: 2
  slug: atlassian-domainpage
- name: DynamicModulesErrorMessage
  property_count: 1
  slug: atlassian-dynamicmoduleserrormessage
- name: effective_repo_branching_model
  property_count: 3
  slug: atlassian-effective-repo-branching-model
- name: Embeddable
  property_count: 0
  slug: atlassian-embeddable
- name: EmbeddedContent
  property_count: 3
  slug: atlassian-embeddedcontent
- name: EntityPropertyDetails
  property_count: 3
  slug: atlassian-entity-property-details
- name: EntityProperty
  property_count: 2
  slug: atlassian-entity-property
- name: EntityProperty
  property_count: 2
  slug: atlassian-entityproperty
- name: EntityPropertyDetails
  property_count: 3
  slug: atlassian-entitypropertydetails
- name: Error
  property_count: 2
  slug: atlassian-error
- name: ErrorCollection
  property_count: 3
  slug: atlassian-errorcollection
- name: ErrorCollections
  property_count: 0
  slug: atlassian-errorcollections
- name: ErrorMessage
  property_count: 1
  slug: atlassian-errormessage
- name: ErrorResponse
  property_count: 3
  slug: atlassian-errorresponse
- name: Errors
  property_count: 4
  slug: atlassian-errors
- name: Event
  property_count: 3
  slug: atlassian-event
- name: EventNotification
  property_count: 10
  slug: atlassian-eventnotification
- name: EventPage
  property_count: 2
  slug: atlassian-eventpage
- name: Export Options
  property_count: 5
  slug: atlassian-export-options
- name: ExportArchivedIssuesTaskProgressResponse
  property_count: 6
  slug: atlassian-exportarchivedissuestaskprogressresponse
- name: FailedWebhook
  property_count: 4
  slug: atlassian-failedwebhook
- name: FailedWebhooks
  property_count: 3
  slug: atlassian-failedwebhooks
- name: Field
  property_count: 12
  slug: atlassian-field
- name: FieldChangedClause
  property_count: 3
  slug: atlassian-fieldchangedclause
- name: FieldConfiguration
  property_count: 4
  slug: atlassian-fieldconfiguration
- name: FieldConfigurationDetails
  property_count: 2
  slug: atlassian-fieldconfigurationdetails
- name: FieldConfigurationIssueTypeItem
  property_count: 3
  slug: atlassian-fieldconfigurationissuetypeitem
- name: FieldConfigurationItem
  property_count: 5
  slug: atlassian-fieldconfigurationitem
- name: FieldConfigurationItemsDetails
  property_count: 1
  slug: atlassian-fieldconfigurationitemsdetails
- name: FieldConfigurationScheme
  property_count: 3
  slug: atlassian-fieldconfigurationscheme
- name: FieldConfigurationSchemeProjectAssociation
  property_count: 2
  slug: atlassian-fieldconfigurationschemeprojectassociation
- name: FieldConfigurationSchemeProjects
  property_count: 2
  slug: atlassian-fieldconfigurationschemeprojects
- name: FieldConfigurationToIssueTypeMapping
  property_count: 2
  slug: atlassian-fieldconfigurationtoissuetypemapping
- name: FieldCreateMetadata
  property_count: 11
  slug: atlassian-fieldcreatemetadata
- name: FieldDetails
  property_count: 10
  slug: atlassian-fielddetails
- name: FieldLastUsed
  property_count: 2
  slug: atlassian-fieldlastused
- name: FieldMetadata
  property_count: 10
  slug: atlassian-fieldmetadata
- name: FieldReferenceData
  property_count: 10
  slug: atlassian-fieldreferencedata
- name: Fields
  property_count: 7
  slug: atlassian-fields
- name: FieldUpdateOperation
  property_count: 5
  slug: atlassian-fieldupdateoperation
- name: FieldValueClause
  property_count: 3
  slug: atlassian-fieldvalueclause
- name: FieldWasClause
  property_count: 4
  slug: atlassian-fieldwasclause
- name: Filter
  property_count: 15
  slug: atlassian-filter
- name: FilterDetails
  property_count: 15
  slug: atlassian-filterdetails
- name: FilterSubscription
  property_count: 3
  slug: atlassian-filtersubscription
- name: FilterSubscriptionsList
  property_count: 5
  slug: atlassian-filtersubscriptionslist
- name: FoundGroup
  property_count: 4
  slug: atlassian-foundgroup
- name: FoundGroups
  property_count: 3
  slug: atlassian-foundgroups
- name: FoundUsers
  property_count: 3
  slug: atlassian-foundusers
- name: FoundUsersAndGroups
  property_count: 2
  slug: atlassian-foundusersandgroups
- name: FunctionOperand
  property_count: 3
  slug: atlassian-functionoperand
- name: FunctionReferenceData
  property_count: 5
  slug: atlassian-functionreferencedata
- name: GenericLinks
  property_count: 0
  slug: atlassian-generic-links
- name: GenericAccountId
  property_count: 0
  slug: atlassian-genericaccountid
- name: GenericLinks
  property_count: 0
  slug: atlassian-genericlinks
- name: GenericUserKey
  property_count: 0
  slug: atlassian-genericuserkey
- name: GenericUserName
  property_count: 0
  slug: atlassian-genericusername
- name: GlobalScopeBean
  property_count: 1
  slug: atlassian-globalscopebean
- name: GlobalSpaceIdentifier
  property_count: 1
  slug: atlassian-globalspaceidentifier
- name: Group
  property_count: 3
  slug: atlassian-group
- name: GroupArray
  property_count: 4
  slug: atlassian-grouparray
- name: GroupArrayWithLinks
  property_count: 6
  slug: atlassian-grouparraywithlinks
- name: GroupCreate
  property_count: 3
  slug: atlassian-groupcreate
- name: GroupDetails
  property_count: 2
  slug: atlassian-groupdetails
- name: GroupLabel
  property_count: 3
  slug: atlassian-grouplabel
- name: GroupName
  property_count: 1
  slug: atlassian-groupname
- name: GroupPage
  property_count: 2
  slug: atlassian-grouppage
- name: HeaderLookAndFeel
  property_count: 5
  slug: atlassian-headerlookandfeel
- name: HealthCheckResult
  property_count: 3
  slug: atlassian-healthcheckresult
- name: Hierarchy
  property_count: 2
  slug: atlassian-hierarchy
- name: HistoryMetadata
  property_count: 11
  slug: atlassian-historymetadata
- name: HistoryMetadataParticipant
  property_count: 6
  slug: atlassian-historymetadataparticipant
- name: Hook Event
  property_count: 4
  slug: atlassian-hook-event
- name: HorizontalHeaderLookAndFeel
  property_count: 5
  slug: atlassian-horizontalheaderlookandfeel
- name: Icon
  property_count: 4
  slug: atlassian-icon
- name: IconBean
  property_count: 3
  slug: atlassian-iconbean
- name: IdBean
  property_count: 1
  slug: atlassian-idbean
- name: IdOrKeyBean
  property_count: 2
  slug: atlassian-idorkeybean
- name: IdSearchRequestBean
  property_count: 3
  slug: atlassian-idsearchrequestbean
- name: IdSearchResults
  property_count: 2
  slug: atlassian-idsearchresults
- name: IncludedFields
  property_count: 3
  slug: atlassian-includedfields
- name: InputStreamSource
  property_count: 1
  slug: atlassian-inputstreamsource
- name: InviteUsersRequest
  property_count: 4
  slug: atlassian-inviteusersrequest
- name: InviteUsersResponse
  property_count: 1
  slug: atlassian-inviteusersresponse
- name: issue_attachment
  property_count: 2
  slug: atlassian-issue-attachment
- name: Issue Change
  property_count: 8
  slug: atlassian-issue-change
- name: issue_comment
  property_count: 1
  slug: atlassian-issue-comment
- name: Issue Job Status
  property_count: 6
  slug: atlassian-issue-job-status
- name: issue
  property_count: 17
  slug: atlassian-issue
- name: IssueArchivalSyncRequest
  property_count: 1
  slug: atlassian-issuearchivalsyncrequest
- name: IssueArchivalSyncResponse
  property_count: 2
  slug: atlassian-issuearchivalsyncresponse
- name: IssueBean
  property_count: 15
  slug: atlassian-issuebean
- name: IssueChangelogIds
  property_count: 1
  slug: atlassian-issuechangelogids
- name: IssueCommentListRequestBean
  property_count: 1
  slug: atlassian-issuecommentlistrequestbean
- name: IssueContextVariable
  property_count: 3
  slug: atlassian-issuecontextvariable
- name: IssueCreateMetadata
  property_count: 2
  slug: atlassian-issuecreatemetadata
- name: IssueEntityProperties
  property_count: 2
  slug: atlassian-issueentityproperties
- name: IssueEntityPropertiesForMultiUpdate
  property_count: 2
  slug: atlassian-issueentitypropertiesformultiupdate
- name: IssueEvent
  property_count: 2
  slug: atlassian-issueevent
- name: IssueFieldOption
  property_count: 4
  slug: atlassian-issuefieldoption
- name: IssueFieldOptionConfiguration
  property_count: 2
  slug: atlassian-issuefieldoptionconfiguration
- name: IssueFieldOptionCreateBean
  property_count: 3
  slug: atlassian-issuefieldoptioncreatebean
- name: IssueFieldOptionScopeBean
  property_count: 3
  slug: atlassian-issuefieldoptionscopebean
- name: IssueFilterForBulkPropertyDelete
  property_count: 2
  slug: atlassian-issuefilterforbulkpropertydelete
- name: IssueFilterForBulkPropertySet
  property_count: 3
  slug: atlassian-issuefilterforbulkpropertyset
- name: IssueLink
  property_count: 5
  slug: atlassian-issuelink
- name: IssueLinkType
  property_count: 5
  slug: atlassian-issuelinktype
- name: IssueLinkTypes
  property_count: 1
  slug: atlassian-issuelinktypes
- name: IssueList
  property_count: 1
  slug: atlassian-issuelist
- name: IssueMatches
  property_count: 1
  slug: atlassian-issuematches
- name: IssueMatchesForJQL
  property_count: 2
  slug: atlassian-issuematchesforjql
- name: IssuePickerSuggestions
  property_count: 1
  slug: atlassian-issuepickersuggestions
- name: IssuePickerSuggestionsIssueType
  property_count: 5
  slug: atlassian-issuepickersuggestionsissuetype
- name: IssuesAndJQLQueries
  property_count: 2
  slug: atlassian-issuesandjqlqueries
- name: IssueSecurityLevelMember
  property_count: 4
  slug: atlassian-issuesecuritylevelmember
- name: IssueSecuritySchemeToProjectMapping
  property_count: 2
  slug: atlassian-issuesecurityschemetoprojectmapping
- name: IssuesJqlMetaDataBean
  property_count: 5
  slug: atlassian-issuesjqlmetadatabean
- name: IssuesMetaBean
  property_count: 1
  slug: atlassian-issuesmetabean
- name: IssuesUpdateBean
  property_count: 1
  slug: atlassian-issuesupdatebean
- name: IssueTransition
  property_count: 11
  slug: atlassian-issuetransition
- name: IssueTypeCreateBean
  property_count: 4
  slug: atlassian-issuetypecreatebean
- name: IssueTypeDetails
  property_count: 10
  slug: atlassian-issuetypedetails
- name: IssueTypeIds
  property_count: 1
  slug: atlassian-issuetypeids
- name: IssueTypeIdsToRemove
  property_count: 1
  slug: atlassian-issuetypeidstoremove
- name: IssueTypeInfo
  property_count: 3
  slug: atlassian-issuetypeinfo
- name: IssueTypeIssueCreateMetadata
  property_count: 12
  slug: atlassian-issuetypeissuecreatemetadata
- name: IssueTypeScheme
  property_count: 5
  slug: atlassian-issuetypescheme
- name: IssueTypeSchemeDetails
  property_count: 4
  slug: atlassian-issuetypeschemedetails
- name: IssueTypeSchemeID
  property_count: 1
  slug: atlassian-issuetypeschemeid
- name: IssueTypeSchemeMapping
  property_count: 2
  slug: atlassian-issuetypeschememapping
- name: IssueTypeSchemeProjectAssociation
  property_count: 2
  slug: atlassian-issuetypeschemeprojectassociation
- name: IssueTypeSchemeProjects
  property_count: 2
  slug: atlassian-issuetypeschemeprojects
- name: IssueTypeSchemeUpdateDetails
  property_count: 3
  slug: atlassian-issuetypeschemeupdatedetails
- name: IssueTypeScreenScheme
  property_count: 3
  slug: atlassian-issuetypescreenscheme
- name: IssueTypeScreenSchemeDetails
  property_count: 3
  slug: atlassian-issuetypescreenschemedetails
- name: IssueTypeScreenSchemeId
  property_count: 1
  slug: atlassian-issuetypescreenschemeid
- name: IssueTypeScreenSchemeItem
  property_count: 3
  slug: atlassian-issuetypescreenschemeitem
- name: IssueTypeScreenSchemeMapping
  property_count: 2
  slug: atlassian-issuetypescreenschememapping
- name: IssueTypeScreenSchemeMappingDetails
  property_count: 1
  slug: atlassian-issuetypescreenschememappingdetails
- name: IssueTypeScreenSchemeProjectAssociation
  property_count: 2
  slug: atlassian-issuetypescreenschemeprojectassociation
- name: IssueTypeScreenSchemesProjects
  property_count: 2
  slug: atlassian-issuetypescreenschemesprojects
- name: IssueTypeScreenSchemeUpdateDetails
  property_count: 2
  slug: atlassian-issuetypescreenschemeupdatedetails
- name: IssueTypesWorkflowMapping
  property_count: 4
  slug: atlassian-issuetypesworkflowmapping
- name: IssueTypeToContextMapping
  property_count: 3
  slug: atlassian-issuetypetocontextmapping
- name: IssueTypeUpdateBean
  property_count: 3
  slug: atlassian-issuetypeupdatebean
- name: IssueTypeWithStatus
  property_count: 5
  slug: atlassian-issuetypewithstatus
- name: IssueTypeWorkflowMapping
  property_count: 3
  slug: atlassian-issuetypeworkflowmapping
- name: IssueUpdateDetails
  property_count: 5
  slug: atlassian-issueupdatedetails
- name: IssueUpdateMetadata
  property_count: 1
  slug: atlassian-issueupdatemetadata
- name: JexpIssues
  property_count: 1
  slug: atlassian-jexpissues
- name: JexpJqlIssues
  property_count: 4
  slug: atlassian-jexpjqlissues
- name: jira_project
  property_count: 0
  slug: atlassian-jira-project
- name: jira_site
  property_count: 0
  slug: atlassian-jira-site
- name: JiraExpressionAnalysis
  property_count: 5
  slug: atlassian-jiraexpressionanalysis
- name: JiraExpressionComplexity
  property_count: 2
  slug: atlassian-jiraexpressioncomplexity
- name: JiraExpressionEvalContextBean
  property_count: 8
  slug: atlassian-jiraexpressionevalcontextbean
- name: JiraExpressionEvalRequestBean
  property_count: 2
  slug: atlassian-jiraexpressionevalrequestbean
- name: JiraExpressionEvaluationMetaDataBean
  property_count: 2
  slug: atlassian-jiraexpressionevaluationmetadatabean
- name: JiraExpressionForAnalysis
  property_count: 2
  slug: atlassian-jiraexpressionforanalysis
- name: JiraExpressionResult
  property_count: 2
  slug: atlassian-jiraexpressionresult
- name: JiraExpressionsAnalysis
  property_count: 1
  slug: atlassian-jiraexpressionsanalysis
- name: JiraExpressionsComplexityBean
  property_count: 4
  slug: atlassian-jiraexpressionscomplexitybean
- name: JiraExpressionsComplexityValueBean
  property_count: 2
  slug: atlassian-jiraexpressionscomplexityvaluebean
- name: JiraExpressionValidationError
  property_count: 5
  slug: atlassian-jiraexpressionvalidationerror
- name: JiraStatus
  property_count: 7
  slug: atlassian-jirastatus
- name: JiraWorkflow
  property_count: 11
  slug: atlassian-jiraworkflow
- name: JiraWorkflowStatus
  property_count: 7
  slug: atlassian-jiraworkflowstatus
- name: JqlFunctionPrecomputationBean
  property_count: 11
  slug: atlassian-jqlfunctionprecomputationbean
- name: JqlFunctionPrecomputationUpdateBean
  property_count: 3
  slug: atlassian-jqlfunctionprecomputationupdatebean
- name: JqlFunctionPrecomputationUpdateRequestBean
  property_count: 1
  slug: atlassian-jqlfunctionprecomputationupdaterequestbean
- name: JQLPersonalDataMigrationRequest
  property_count: 1
  slug: atlassian-jqlpersonaldatamigrationrequest
- name: JqlQueriesToParse
  property_count: 1
  slug: atlassian-jqlqueriestoparse
- name: JqlQueriesToSanitize
  property_count: 1
  slug: atlassian-jqlqueriestosanitize
- name: JqlQuery
  property_count: 2
  slug: atlassian-jqlquery
- name: JqlQueryClause
  property_count: 0
  slug: atlassian-jqlqueryclause
- name: JqlQueryClauseOperand
  property_count: 0
  slug: atlassian-jqlqueryclauseoperand
- name: JqlQueryClauseTimePredicate
  property_count: 2
  slug: atlassian-jqlqueryclausetimepredicate
- name: JqlQueryField
  property_count: 3
  slug: atlassian-jqlqueryfield
- name: JqlQueryFieldEntityProperty
  property_count: 4
  slug: atlassian-jqlqueryfieldentityproperty
- name: JqlQueryOrderByClause
  property_count: 1
  slug: atlassian-jqlqueryorderbyclause
- name: JqlQueryOrderByClauseElement
  property_count: 2
  slug: atlassian-jqlqueryorderbyclauseelement
- name: JqlQueryToSanitize
  property_count: 2
  slug: atlassian-jqlquerytosanitize
- name: JqlQueryUnitaryOperand
  property_count: 0
  slug: atlassian-jqlqueryunitaryoperand
- name: JQLQueryWithUnknownUsers
  property_count: 2
  slug: atlassian-jqlquerywithunknownusers
- name: JQLReferenceData
  property_count: 3
  slug: atlassian-jqlreferencedata
- name: JsonContextVariable
  property_count: 2
  slug: atlassian-jsoncontextvariable
- name: JsonNode
  property_count: 36
  slug: atlassian-jsonnode
- name: JsonTypeBean
  property_count: 6
  slug: atlassian-jsontypebean
- name: KeywordOperand
  property_count: 1
  slug: atlassian-keywordoperand
- name: LabelArray
  property_count: 5
  slug: atlassian-label-array
- name: LabelCreateArray
  property_count: 0
  slug: atlassian-label-create-array
- name: LabelCreate
  property_count: 2
  slug: atlassian-label-create
- name: Label
  property_count: 4
  slug: atlassian-label
- name: LabelArray
  property_count: 5
  slug: atlassian-labelarray
- name: LabelCreate
  property_count: 2
  slug: atlassian-labelcreate
- name: LabelCreateArray
  property_count: 0
  slug: atlassian-labelcreatearray
- name: LabelDetails
  property_count: 2
  slug: atlassian-labeldetails
- name: LabeledContent
  property_count: 3
  slug: atlassian-labeledcontent
- name: LabeledContentPageResponse
  property_count: 4
  slug: atlassian-labeledcontentpageresponse
- name: LabeledContentType
  property_count: 0
  slug: atlassian-labeledcontenttype
- name: LegacyJackson1ListAttachment
  property_count: 0
  slug: atlassian-legacyjackson1listattachment
- name: LegacyJackson1ListColumnItem
  property_count: 0
  slug: atlassian-legacyjackson1listcolumnitem
- name: LegacyJackson1ListIssueEvent
  property_count: 0
  slug: atlassian-legacyjackson1listissueevent
- name: LegacyJackson1ListIssueTypeWithStatus
  property_count: 0
  slug: atlassian-legacyjackson1listissuetypewithstatus
- name: LegacyJackson1ListProject
  property_count: 0
  slug: atlassian-legacyjackson1listproject
- name: LegacyJackson1ListProjectComponent
  property_count: 0
  slug: atlassian-legacyjackson1listprojectcomponent
- name: LegacyJackson1ListProjectRoleDetails
  property_count: 0
  slug: atlassian-legacyjackson1listprojectroledetails
- name: LegacyJackson1ListProjectType
  property_count: 0
  slug: atlassian-legacyjackson1listprojecttype
- name: LegacyJackson1ListUserMigrationBean
  property_count: 0
  slug: atlassian-legacyjackson1listusermigrationbean
- name: LegacyJackson1ListVersion
  property_count: 0
  slug: atlassian-legacyjackson1listversion
- name: LegacyJackson1ListWorklog
  property_count: 0
  slug: atlassian-legacyjackson1listworklog
- name: License
  property_count: 1
  slug: atlassian-license
- name: LicensedApplication
  property_count: 2
  slug: atlassian-licensedapplication
- name: LicenseMetric
  property_count: 2
  slug: atlassian-licensemetric
- name: Link
  property_count: 2
  slug: atlassian-link
- name: LinkedIssue
  property_count: 4
  slug: atlassian-linkedissue
- name: LinkGroup
  property_count: 6
  slug: atlassian-linkgroup
- name: LinkIssueRequestJsonBean
  property_count: 4
  slug: atlassian-linkissuerequestjsonbean
- name: ListOperand
  property_count: 2
  slug: atlassian-listoperand
- name: ListWrapperCallbackApplicationRole
  property_count: 0
  slug: atlassian-listwrappercallbackapplicationrole
- name: ListWrapperCallbackGroupName
  property_count: 0
  slug: atlassian-listwrappercallbackgroupname
- name: Locale
  property_count: 1
  slug: atlassian-locale
- name: LongTask
  property_count: 3
  slug: atlassian-long-task
- name: LongTask
  property_count: 3
  slug: atlassian-longtask
- name: LongTaskStatus
  property_count: 11
  slug: atlassian-longtaskstatus
- name: LongTaskStatusArray
  property_count: 5
  slug: atlassian-longtaskstatusarray
- name: LongTaskStatusWithLinks
  property_count: 12
  slug: atlassian-longtaskstatuswithlinks
- name: LookAndFeel
  property_count: 8
  slug: atlassian-lookandfeel
- name: LookAndFeelSelection
  property_count: 2
  slug: atlassian-lookandfeelselection
- name: LookAndFeelSettings
  property_count: 4
  slug: atlassian-lookandfeelsettings
- name: LookAndFeelWithLinks
  property_count: 1
  slug: atlassian-lookandfeelwithlinks
- name: MacroInstance
  property_count: 4
  slug: atlassian-macroinstance
- name: MappingsByIssueTypeOverride
  property_count: 2
  slug: atlassian-mappingsbyissuetypeoverride
- name: MappingsByWorkflow
  property_count: 3
  slug: atlassian-mappingsbyworkflow
- name: MenusLookAndFeel
  property_count: 2
  slug: atlassian-menuslookandfeel
- name: Message
  property_count: 2
  slug: atlassian-message
- name: milestone
  property_count: 3
  slug: atlassian-milestone
- name: MoveFieldBean
  property_count: 2
  slug: atlassian-movefieldbean
- name: MultiIssueEntityProperties
  property_count: 1
  slug: atlassian-multiissueentityproperties
- name: MultipartFile
  property_count: 8
  slug: atlassian-multipartfile
- name: MultipleCustomFieldValuesUpdate
  property_count: 3
  slug: atlassian-multiplecustomfieldvaluesupdate
- name: MultipleCustomFieldValuesUpdateDetails
  property_count: 1
  slug: atlassian-multiplecustomfieldvaluesupdatedetails
- name: NavigationLookAndFeel
  property_count: 3
  slug: atlassian-navigationlookandfeel
- name: NestedResponse
  property_count: 3
  slug: atlassian-nestedresponse
- name: NewUserDetails
  property_count: 8
  slug: atlassian-newuserdetails
- name: Notification
  property_count: 5
  slug: atlassian-notification
- name: NotificationEvent
  property_count: 4
  slug: atlassian-notificationevent
- name: NotificationRecipients
  property_count: 7
  slug: atlassian-notificationrecipients
- name: NotificationRecipientsRestrictions
  property_count: 3
  slug: atlassian-notificationrecipientsrestrictions
- name: NotificationScheme
  property_count: 8
  slug: atlassian-notificationscheme
- name: NotificationSchemeAndProjectMappingJsonBean
  property_count: 2
  slug: atlassian-notificationschemeandprojectmappingjsonbean
- name: NotificationSchemeEvent
  property_count: 2
  slug: atlassian-notificationschemeevent
- name: NotificationSchemeEventDetails
  property_count: 2
  slug: atlassian-notificationschemeeventdetails
- name: NotificationSchemeEventTypeId
  property_count: 1
  slug: atlassian-notificationschemeeventtypeid
- name: NotificationSchemeId
  property_count: 1
  slug: atlassian-notificationschemeid
- name: NotificationSchemeNotificationDetails
  property_count: 2
  slug: atlassian-notificationschemenotificationdetails
- name: object
  property_count: 1
  slug: atlassian-object
- name: OldToNewSecurityLevelMappingsBean
  property_count: 2
  slug: atlassian-oldtonewsecuritylevelmappingsbean
- name: OperationMessage
  property_count: 2
  slug: atlassian-operation-message
- name: OperationCheckResult
  property_count: 2
  slug: atlassian-operationcheckresult
- name: OperationMessage
  property_count: 2
  slug: atlassian-operationmessage
- name: Operations
  property_count: 1
  slug: atlassian-operations
- name: OrderOfCustomFieldOptions
  property_count: 3
  slug: atlassian-orderofcustomfieldoptions
- name: OrderOfIssueTypes
  property_count: 3
  slug: atlassian-orderofissuetypes
- name: Atlassian Organization
  property_count: 3
  slug: atlassian-organization
- name: OrganizationPage
  property_count: 2
  slug: atlassian-organizationpage
- name: OrgRoleAssignmentRequest
  property_count: 1
  slug: atlassian-orgroleassignmentrequest
- name: PageBeanDashboard
  property_count: 7
  slug: atlassian-page-bean-dashboard
- name: Page
  property_count: 5
  slug: atlassian-page
- name: PageBean2ComponentJsonBean
  property_count: 7
  slug: atlassian-pagebean2componentjsonbean
- name: PageBeanChangelog
  property_count: 7
  slug: atlassian-pagebeanchangelog
- name: PageBeanComment
  property_count: 7
  slug: atlassian-pagebeancomment
- name: PageBeanComponentWithIssueCount
  property_count: 7
  slug: atlassian-pagebeancomponentwithissuecount
- name: PageBeanContext
  property_count: 7
  slug: atlassian-pagebeancontext
- name: PageBeanContextForProjectAndIssueType
  property_count: 7
  slug: atlassian-pagebeancontextforprojectandissuetype
- name: PageBeanContextualConfiguration
  property_count: 7
  slug: atlassian-pagebeancontextualconfiguration
- name: PageBeanCustomFieldContext
  property_count: 7
  slug: atlassian-pagebeancustomfieldcontext
- name: PageBeanCustomFieldContextDefaultValue
  property_count: 7
  slug: atlassian-pagebeancustomfieldcontextdefaultvalue
- name: PageBeanCustomFieldContextOption
  property_count: 7
  slug: atlassian-pagebeancustomfieldcontextoption
- name: PageBeanCustomFieldContextProjectMapping
  property_count: 7
  slug: atlassian-pagebeancustomfieldcontextprojectmapping
- name: PageBeanDashboard
  property_count: 7
  slug: atlassian-pagebeandashboard
- name: PageBeanField
  property_count: 7
  slug: atlassian-pagebeanfield
- name: PageBeanFieldConfigurationDetails
  property_count: 7
  slug: atlassian-pagebeanfieldconfigurationdetails
- name: PageBeanFieldConfigurationIssueTypeItem
  property_count: 7
  slug: atlassian-pagebeanfieldconfigurationissuetypeitem
- name: PageBeanFieldConfigurationItem
  property_count: 7
  slug: atlassian-pagebeanfieldconfigurationitem
- name: PageBeanFieldConfigurationScheme
  property_count: 7
  slug: atlassian-pagebeanfieldconfigurationscheme
- name: PageBeanFieldConfigurationSchemeProjects
  property_count: 7
  slug: atlassian-pagebeanfieldconfigurationschemeprojects
- name: PageBeanFilterDetails
  property_count: 7
  slug: atlassian-pagebeanfilterdetails
- name: PageBeanGroupDetails
  property_count: 7
  slug: atlassian-pagebeangroupdetails
- name: PageBeanIssueFieldOption
  property_count: 7
  slug: atlassian-pagebeanissuefieldoption
- name: PageBeanIssueSecurityLevelMember
  property_count: 7
  slug: atlassian-pagebeanissuesecuritylevelmember
- name: PageBeanIssueSecuritySchemeToProjectMapping
  property_count: 7
  slug: atlassian-pagebeanissuesecurityschemetoprojectmapping
- name: PageBeanIssueTypeScheme
  property_count: 7
  slug: atlassian-pagebeanissuetypescheme
- name: PageBeanIssueTypeSchemeMapping
  property_count: 7
  slug: atlassian-pagebeanissuetypeschememapping
- name: PageBeanIssueTypeSchemeProjects
  property_count: 7
  slug: atlassian-pagebeanissuetypeschemeprojects
- name: PageBeanIssueTypeScreenScheme
  property_count: 7
  slug: atlassian-pagebeanissuetypescreenscheme
- name: PageBeanIssueTypeScreenSchemeItem
  property_count: 7
  slug: atlassian-pagebeanissuetypescreenschemeitem
- name: PageBeanIssueTypeScreenSchemesProjects
  property_count: 7
  slug: atlassian-pagebeanissuetypescreenschemesprojects
- name: PageBeanIssueTypeToContextMapping
  property_count: 7
  slug: atlassian-pagebeanissuetypetocontextmapping
- name: PageBeanJqlFunctionPrecomputationBean
  property_count: 7
  slug: atlassian-pagebeanjqlfunctionprecomputationbean
- name: PageBeanNotificationScheme
  property_count: 7
  slug: atlassian-pagebeannotificationscheme
- name: PageBeanNotificationSchemeAndProjectMappingJsonBean
  property_count: 7
  slug: atlassian-pagebeannotificationschemeandprojectmappingjsonbean
- name: PageBeanPriority
  property_count: 7
  slug: atlassian-pagebeanpriority
- name: PageBeanProject
  property_count: 7
  slug: atlassian-pagebeanproject
- name: PageBeanProjectDetails
  property_count: 7
  slug: atlassian-pagebeanprojectdetails
- name: PageBeanResolutionJsonBean
  property_count: 7
  slug: atlassian-pagebeanresolutionjsonbean
- name: PageBeanScreen
  property_count: 7
  slug: atlassian-pagebeanscreen
- name: PageBeanScreenScheme
  property_count: 7
  slug: atlassian-pagebeanscreenscheme
- name: PageBeanScreenWithTab
  property_count: 7
  slug: atlassian-pagebeanscreenwithtab
- name: PageBeanSecurityLevel
  property_count: 7
  slug: atlassian-pagebeansecuritylevel
- name: PageBeanSecurityLevelMember
  property_count: 7
  slug: atlassian-pagebeansecuritylevelmember
- name: PageBeanSecuritySchemeWithProjects
  property_count: 7
  slug: atlassian-pagebeansecurityschemewithprojects
- name: PageBeanString
  property_count: 7
  slug: atlassian-pagebeanstring
- name: PageBeanUiModificationDetails
  property_count: 7
  slug: atlassian-pagebeanuimodificationdetails
- name: PageBeanUser
  property_count: 7
  slug: atlassian-pagebeanuser
- name: PageBeanUserDetails
  property_count: 7
  slug: atlassian-pagebeanuserdetails
- name: PageBeanUserKey
  property_count: 7
  slug: atlassian-pagebeanuserkey
- name: PageBeanVersion
  property_count: 7
  slug: atlassian-pagebeanversion
- name: PageBeanWebhook
  property_count: 7
  slug: atlassian-pagebeanwebhook
- name: PageBeanWorkflow
  property_count: 7
  slug: atlassian-pagebeanworkflow
- name: PageBeanWorkflowScheme
  property_count: 7
  slug: atlassian-pagebeanworkflowscheme
- name: PageBeanWorkflowTransitionRules
  property_count: 7
  slug: atlassian-pagebeanworkflowtransitionrules
- name: PagedListUserDetailsApplicationUser
  property_count: 5
  slug: atlassian-pagedlistuserdetailsapplicationuser
- name: PageOfChangelogs
  property_count: 4
  slug: atlassian-pageofchangelogs
- name: PageOfComments
  property_count: 4
  slug: atlassian-pageofcomments
- name: PageOfCreateMetaIssueTypes
  property_count: 5
  slug: atlassian-pageofcreatemetaissuetypes
- name: PageOfCreateMetaIssueTypeWithField
  property_count: 5
  slug: atlassian-pageofcreatemetaissuetypewithfield
- name: PageOfDashboards
  property_count: 6
  slug: atlassian-pageofdashboards
- name: PageOfStatuses
  property_count: 7
  slug: atlassian-pageofstatuses
- name: PageOfWorklogs
  property_count: 4
  slug: atlassian-pageofworklogs
- name: Paginated Accounts
  property_count: 6
  slug: atlassian-paginated-accounts
- name: Paginated Annotations
  property_count: 6
  slug: atlassian-paginated-annotations
- name: Paginated Branches
  property_count: 6
  slug: atlassian-paginated-branches
- name: Paginated Branch Restrictions
  property_count: 6
  slug: atlassian-paginated-branchrestrictions
- name: Page
  property_count: 6
  slug: atlassian-paginated-changeset
- name: Paginated Commit Comments
  property_count: 6
  slug: atlassian-paginated-commit-comments
- name: Paginated Commit Statuses
  property_count: 6
  slug: atlassian-paginated-commitstatuses
- name: Paginated Components
  property_count: 6
  slug: atlassian-paginated-components
- name: Paginated Default Reviewer and Type
  property_count: 6
  slug: atlassian-paginated-default-reviewer-and-type
- name: Paginated Deploy Keys
  property_count: 6
  slug: atlassian-paginated-deploy-keys
- name: Paginated Deployment Variables
  property_count: 6
  slug: atlassian-paginated-deployment-variable
- name: Paginated Deployments
  property_count: 6
  slug: atlassian-paginated-deployments
- name: Paginated Diff Stat
  property_count: 6
  slug: atlassian-paginated-diffstats
- name: Paginated Deployment Environments
  property_count: 6
  slug: atlassian-paginated-environments
- name: Paginated Files
  property_count: 6
  slug: atlassian-paginated-files
- name: Paginated Hook Events
  property_count: 6
  slug: atlassian-paginated-hook-events
- name: Paginated Issue Attachment
  property_count: 6
  slug: atlassian-paginated-issue-attachments
- name: Paginated Issue Comments
  property_count: 6
  slug: atlassian-paginated-issue-comments
- name: Paginated Issues
  property_count: 6
  slug: atlassian-paginated-issues
- name: Paginated Log Entries
  property_count: 6
  slug: atlassian-paginated-log-entries
- name: Paginated Milestones
  property_count: 6
  slug: atlassian-paginated-milestones
- name: Paginated Pipeline Cache
  property_count: 6
  slug: atlassian-paginated-pipeline-caches
- name: Paginated Pipeline Known Hosts
  property_count: 6
  slug: atlassian-paginated-pipeline-known-hosts
- name: Paginated Pipeline Schedule Executions
  property_count: 6
  slug: atlassian-paginated-pipeline-schedule-executions
- name: Paginated Pipeline Schedule
  property_count: 6
  slug: atlassian-paginated-pipeline-schedules
- name: Paginated Pipeline Steps
  property_count: 6
  slug: atlassian-paginated-pipeline-steps
- name: Paginated Pipeline Variables
  property_count: 6
  slug: atlassian-paginated-pipeline-variables
- name: Paginated Pipelines
  property_count: 6
  slug: atlassian-paginated-pipelines
- name: Paginated Project Deploy Keys
  property_count: 6
  slug: atlassian-paginated-project-deploy-keys
- name: Paginated Project Group Permissions
  property_count: 6
  slug: atlassian-paginated-project-group-permissions
- name: Paginated Project User Permissions
  property_count: 6
  slug: atlassian-paginated-project-user-permissions
- name: Paginated Projects
  property_count: 6
  slug: atlassian-paginated-projects
- name: Paginated Pull Request Comments
  property_count: 6
  slug: atlassian-paginated-pullrequest-comments
- name: Paginated Pull Requests
  property_count: 6
  slug: atlassian-paginated-pullrequests
- name: Paginated Refs
  property_count: 6
  slug: atlassian-paginated-refs
- name: Paginated Reports
  property_count: 6
  slug: atlassian-paginated-reports
- name: Paginated Repositories
  property_count: 6
  slug: atlassian-paginated-repositories
- name: Paginated Repository Group Permissions
  property_count: 6
  slug: atlassian-paginated-repository-group-permissions
- name: Paginated Repository Permissions
  property_count: 6
  slug: atlassian-paginated-repository-permissions
- name: Paginated Repository User Permissions
  property_count: 6
  slug: atlassian-paginated-repository-user-permissions
- name: Paginated Snippet Comments
  property_count: 6
  slug: atlassian-paginated-snippet-comments
- name: Paginated Snippet Commits
  property_count: 6
  slug: atlassian-paginated-snippet-commit
- name: Paginated Snippets
  property_count: 6
  slug: atlassian-paginated-snippets
- name: Paginated SSH User Keys
  property_count: 6
  slug: atlassian-paginated-ssh-user-keys
- name: Paginated Tags
  property_count: 6
  slug: atlassian-paginated-tags
- name: Paginated Tasks
  property_count: 6
  slug: atlassian-paginated-tasks
- name: Paginated Tree Entry
  property_count: 6
  slug: atlassian-paginated-treeentries
- name: Paginated Versions
  property_count: 6
  slug: atlassian-paginated-versions
- name: Paginated Webhook Subscriptions
  property_count: 6
  slug: atlassian-paginated-webhook-subscriptions
- name: Paginated Workspace Memberships
  property_count: 6
  slug: atlassian-paginated-workspace-memberships
- name: Paginated Workspaces
  property_count: 6
  slug: atlassian-paginated-workspaces
- name: PaginatedResponseComment
  property_count: 4
  slug: atlassian-paginatedresponsecomment
- name: PaginatedResponseFieldCreateMetadata
  property_count: 4
  slug: atlassian-paginatedresponsefieldcreatemetadata
- name: PaginatedResponseIssueTypeIssueCreateMetadata
  property_count: 4
  slug: atlassian-paginatedresponseissuetypeissuecreatemetadata
- name: PaginationLinks
  property_count: 3
  slug: atlassian-paginationlinks
- name: ParsedJqlQueries
  property_count: 1
  slug: atlassian-parsedjqlqueries
- name: ParsedJqlQuery
  property_count: 3
  slug: atlassian-parsedjqlquery
- name: participant
  property_count: 5
  slug: atlassian-participant
- name: PermissionCheckResponse
  property_count: 3
  slug: atlassian-permission-check-response
- name: PermissionCheckResponse
  property_count: 3
  slug: atlassian-permissioncheckresponse
- name: PermissionDetails
  property_count: 2
  slug: atlassian-permissiondetails
- name: PermissionGrant
  property_count: 4
  slug: atlassian-permissiongrant
- name: PermissionGrants
  property_count: 2
  slug: atlassian-permissiongrants
- name: PermissionHolder
  property_count: 4
  slug: atlassian-permissionholder
- name: Permissions
  property_count: 1
  slug: atlassian-permissions
- name: PermissionScheme
  property_count: 7
  slug: atlassian-permissionscheme
- name: PermissionSchemes
  property_count: 1
  slug: atlassian-permissionschemes
- name: PermissionsKeysBean
  property_count: 1
  slug: atlassian-permissionskeysbean
- name: PermissionSubject
  property_count: 2
  slug: atlassian-permissionsubject
- name: PermissionSubjectWithGroupId
  property_count: 2
  slug: atlassian-permissionsubjectwithgroupid
- name: PermittedProjects
  property_count: 1
  slug: atlassian-permittedprojects
- name: pipeline_build_number
  property_count: 1
  slug: atlassian-pipeline-build-number
- name: Pipeline Cache Content URI
  property_count: 1
  slug: atlassian-pipeline-cache-content-uri
- name: pipeline_cache
  property_count: 8
  slug: atlassian-pipeline-cache
- name: Pipeline Command
  property_count: 2
  slug: atlassian-pipeline-command
- name: pipeline_commit_target
  property_count: 2
  slug: atlassian-pipeline-commit-target
- name: pipeline_error
  property_count: 2
  slug: atlassian-pipeline-error
- name: Pipeline Image
  property_count: 4
  slug: atlassian-pipeline-image
- name: pipeline_known_host
  property_count: 3
  slug: atlassian-pipeline-known-host
- name: pipeline_ref_target
  property_count: 4
  slug: atlassian-pipeline-ref-target
- name: pipeline_schedule_execution_errored
  property_count: 1
  slug: atlassian-pipeline-schedule-execution-errored
- name: pipeline_schedule_execution_executed
  property_count: 1
  slug: atlassian-pipeline-schedule-execution-executed
- name: pipeline_schedule_execution
  property_count: 0
  slug: atlassian-pipeline-schedule-execution
- name: pipeline_schedule_post_request_body
  property_count: 3
  slug: atlassian-pipeline-schedule-post-request-body
- name: pipeline_schedule_put_request_body
  property_count: 1
  slug: atlassian-pipeline-schedule-put-request-body
- name: pipeline_schedule
  property_count: 6
  slug: atlassian-pipeline-schedule
- name: pipeline
  property_count: 11
  slug: atlassian-pipeline
- name: pipeline_selector
  property_count: 2
  slug: atlassian-pipeline-selector
- name: pipeline_ssh_key_pair
  property_count: 2
  slug: atlassian-pipeline-ssh-key-pair
- name: pipeline_ssh_public_key
  property_count: 4
  slug: atlassian-pipeline-ssh-public-key
- name: pipeline_state_completed_error
  property_count: 2
  slug: atlassian-pipeline-state-completed-error
- name: pipeline_state_completed_expired
  property_count: 1
  slug: atlassian-pipeline-state-completed-expired
- name: pipeline_state_completed_failed
  property_count: 1
  slug: atlassian-pipeline-state-completed-failed
- name: pipeline_state_completed_result
  property_count: 0
  slug: atlassian-pipeline-state-completed-result
- name: pipeline_state_completed
  property_count: 2
  slug: atlassian-pipeline-state-completed
- name: pipeline_state_completed_stopped
  property_count: 1
  slug: atlassian-pipeline-state-completed-stopped
- name: pipeline_state_completed_successful
  property_count: 1
  slug: atlassian-pipeline-state-completed-successful
- name: pipeline_state_in_progress_paused
  property_count: 1
  slug: atlassian-pipeline-state-in-progress-paused
- name: pipeline_state_in_progress_running
  property_count: 1
  slug: atlassian-pipeline-state-in-progress-running
- name: pipeline_state_in_progress
  property_count: 2
  slug: atlassian-pipeline-state-in-progress
- name: pipeline_state_in_progress_stage
  property_count: 0
  slug: atlassian-pipeline-state-in-progress-stage
- name: pipeline_state_pending
  property_count: 1
  slug: atlassian-pipeline-state-pending
- name: pipeline_state
  property_count: 0
  slug: atlassian-pipeline-state
- name: pipeline_step_error
  property_count: 2
  slug: atlassian-pipeline-step-error
- name: pipeline_step
  property_count: 7
  slug: atlassian-pipeline-step
- name: pipeline_step_state_completed_error
  property_count: 2
  slug: atlassian-pipeline-step-state-completed-error
- name: pipeline_step_state_completed_expired
  property_count: 1
  slug: atlassian-pipeline-step-state-completed-expired
- name: pipeline_step_state_completed_failed
  property_count: 1
  slug: atlassian-pipeline-step-state-completed-failed
- name: pipeline_step_state_completed_not_run
  property_count: 1
  slug: atlassian-pipeline-step-state-completed-not-run
- name: pipeline_step_state_completed_result
  property_count: 0
  slug: atlassian-pipeline-step-state-completed-result
- name: pipeline_step_state_completed
  property_count: 2
  slug: atlassian-pipeline-step-state-completed
- name: pipeline_step_state_completed_stopped
  property_count: 1
  slug: atlassian-pipeline-step-state-completed-stopped
- name: pipeline_step_state_completed_successful
  property_count: 1
  slug: atlassian-pipeline-step-state-completed-successful
- name: pipeline_step_state_in_progress
  property_count: 1
  slug: atlassian-pipeline-step-state-in-progress
- name: pipeline_step_state_pending
  property_count: 1
  slug: atlassian-pipeline-step-state-pending
- name: pipeline_step_state_ready
  property_count: 1
  slug: atlassian-pipeline-step-state-ready
- name: pipeline_step_state
  property_count: 0
  slug: atlassian-pipeline-step-state
- name: pipeline_target
  property_count: 0
  slug: atlassian-pipeline-target
- name: pipeline_trigger_manual
  property_count: 0
  slug: atlassian-pipeline-trigger-manual
- name: pipeline_trigger_push
  property_count: 0
  slug: atlassian-pipeline-trigger-push
- name: pipeline_trigger
  property_count: 0
  slug: atlassian-pipeline-trigger
- name: pipeline_variable
  property_count: 4
  slug: atlassian-pipeline-variable
- name: pipelines_config
  property_count: 2
  slug: atlassian-pipelines-config
- name: pipelines_ddev_links_section_href
  property_count: 1
  slug: atlassian-pipelines-ddev-links-section-href
- name: pipelines_ddev_pipeline_error
  property_count: 2
  slug: atlassian-pipelines-ddev-pipeline-error
- name: pipelines_ddev_pipeline_links
  property_count: 2
  slug: atlassian-pipelines-ddev-pipeline-links
- name: pipelines_ddev_pipeline
  property_count: 12
  slug: atlassian-pipelines-ddev-pipeline
- name: pipelines_ddev_pipeline_step
  property_count: 0
  slug: atlassian-pipelines-ddev-pipeline-step
- name: pipelines_stg_west_pipeline_step
  property_count: 0
  slug: atlassian-pipelines-stg-west-pipeline-step
- name: Policy
  property_count: 8
  slug: atlassian-policy
- name: PolicyPage
  property_count: 2
  slug: atlassian-policypage
- name: PolicyUpdateRequest
  property_count: 3
  slug: atlassian-policyupdaterequest
- name: Priority
  property_count: 7
  slug: atlassian-priority
- name: PriorityId
  property_count: 1
  slug: atlassian-priorityid
- name: project_branching_model
  property_count: 3
  slug: atlassian-project-branching-model
- name: ProjectDataPolicies
  property_count: 1
  slug: atlassian-project-data-policies
- name: project_deploy_key
  property_count: 8
  slug: atlassian-project-deploy-key
- name: Project Group Permission
  property_count: 5
  slug: atlassian-project-group-permission
- name: project
  property_count: 10
  slug: atlassian-project
- name: Project User Permission
  property_count: 5
  slug: atlassian-project-user-permission
- name: ProjectAndIssueTypePair
  property_count: 2
  slug: atlassian-projectandissuetypepair
- name: ProjectAvatars
  property_count: 2
  slug: atlassian-projectavatars
- name: ProjectCategory
  property_count: 4
  slug: atlassian-projectcategory
- name: ProjectComponent
  property_count: 16
  slug: atlassian-projectcomponent
- name: ProjectDataPolicies
  property_count: 1
  slug: atlassian-projectdatapolicies
- name: ProjectDataPolicy
  property_count: 1
  slug: atlassian-projectdatapolicy
- name: ProjectDetails
  property_count: 8
  slug: atlassian-projectdetails
- name: ProjectEmailAddress
  property_count: 2
  slug: atlassian-projectemailaddress
- name: ProjectFeature
  property_count: 8
  slug: atlassian-projectfeature
- name: ProjectFeatureState
  property_count: 1
  slug: atlassian-projectfeaturestate
- name: ProjectId
  property_count: 1
  slug: atlassian-projectid
- name: ProjectIdentifierBean
  property_count: 2
  slug: atlassian-projectidentifierbean
- name: ProjectIdentifiers
  property_count: 3
  slug: atlassian-projectidentifiers
- name: ProjectIds
  property_count: 1
  slug: atlassian-projectids
- name: ProjectInsight
  property_count: 2
  slug: atlassian-projectinsight
- name: ProjectIssueCreateMetadata
  property_count: 7
  slug: atlassian-projectissuecreatemetadata
- name: ProjectIssueSecurityLevels
  property_count: 1
  slug: atlassian-projectissuesecuritylevels
- name: ProjectIssueTypeHierarchy
  property_count: 2
  slug: atlassian-projectissuetypehierarchy
- name: ProjectIssueTypeMapping
  property_count: 2
  slug: atlassian-projectissuetypemapping
- name: ProjectIssueTypeMappings
  property_count: 1
  slug: atlassian-projectissuetypemappings
- name: ProjectIssueTypes
  property_count: 2
  slug: atlassian-projectissuetypes
- name: ProjectIssueTypesHierarchyLevel
  property_count: 4
  slug: atlassian-projectissuetypeshierarchylevel
- name: ProjectLandingPageInfo
  property_count: 11
  slug: atlassian-projectlandingpageinfo
- name: ProjectPermissions
  property_count: 1
  slug: atlassian-projectpermissions
- name: ProjectRole
  property_count: 11
  slug: atlassian-projectrole
- name: ProjectRoleActorsUpdateBean
  property_count: 2
  slug: atlassian-projectroleactorsupdatebean
- name: ProjectRoleDetails
  property_count: 9
  slug: atlassian-projectroledetails
- name: ProjectRoleGroup
  property_count: 3
  slug: atlassian-projectrolegroup
- name: ProjectRoleUser
  property_count: 1
  slug: atlassian-projectroleuser
- name: ProjectScopeBean
  property_count: 2
  slug: atlassian-projectscopebean
- name: ProjectType
  property_count: 5
  slug: atlassian-projecttype
- name: ProjectWithDataPolicy
  property_count: 2
  slug: atlassian-projectwithdatapolicy
- name: PropertyKeys
  property_count: 1
  slug: atlassian-property-keys
- name: PropertyKey
  property_count: 2
  slug: atlassian-propertykey
- name: PropertyKeys
  property_count: 1
  slug: atlassian-propertykeys
- name: PropertyValue
  property_count: 0
  slug: atlassian-propertyvalue
- name: PublishDraftWorkflowScheme
  property_count: 1
  slug: atlassian-publishdraftworkflowscheme
- name: PublishedWorkflowId
  property_count: 2
  slug: atlassian-publishedworkflowid
- name: pullrequest_comment
  property_count: 3
  slug: atlassian-pullrequest-comment
- name: Pull Request Endpoint
  property_count: 3
  slug: atlassian-pullrequest-endpoint
- name: Pull Request Merge Parameters
  property_count: 4
  slug: atlassian-pullrequest-merge-parameters
- name: pullrequest
  property_count: 19
  slug: atlassian-pullrequest
- name: Ref
  property_count: 4
  slug: atlassian-ref
- name: RegisteredWebhook
  property_count: 2
  slug: atlassian-registeredwebhook
- name: Relation
  property_count: 6
  slug: atlassian-relation
- name: RelationArray
  property_count: 5
  slug: atlassian-relationarray
- name: RelationData
  property_count: 3
  slug: atlassian-relationdata
- name: RemoteIssueLink
  property_count: 6
  slug: atlassian-remoteissuelink
- name: RemoteIssueLinkIdentifies
  property_count: 2
  slug: atlassian-remoteissuelinkidentifies
- name: RemoteIssueLinkRequest
  property_count: 4
  slug: atlassian-remoteissuelinkrequest
- name: RemoteObject
  property_count: 5
  slug: atlassian-remoteobject
- name: RemoveOptionFromIssuesResult
  property_count: 3
  slug: atlassian-removeoptionfromissuesresult
- name: ReorderIssuePriorities
  property_count: 3
  slug: atlassian-reorderissuepriorities
- name: ReorderIssueResolutionsRequest
  property_count: 3
  slug: atlassian-reorderissueresolutionsrequest
- name: report_annotation
  property_count: 12
  slug: atlassian-report-annotation
- name: Report Data
  property_count: 3
  slug: atlassian-report-data
- name: report
  property_count: 13
  slug: atlassian-report
- name: Repository Group Permission
  property_count: 5
  slug: atlassian-repository-group-permission
- name: Repository Inheritance State
  property_count: 2
  slug: atlassian-repository-inheritance-state
- name: Repository Permission
  property_count: 4
  slug: atlassian-repository-permission
- name: repository
  property_count: 18
  slug: atlassian-repository
- name: Repository User Permission
  property_count: 5
  slug: atlassian-repository-user-permission
- name: RequiredMappingByIssueType
  property_count: 2
  slug: atlassian-requiredmappingbyissuetype
- name: RequiredMappingByWorkflows
  property_count: 3
  slug: atlassian-requiredmappingbyworkflows
- name: Resolution
  property_count: 4
  slug: atlassian-resolution
- name: ResolutionId
  property_count: 1
  slug: atlassian-resolutionid
- name: ResolutionJsonBean
  property_count: 6
  slug: atlassian-resolutionjsonbean
- name: Resource
  property_count: 8
  slug: atlassian-resource
- name: RestrictedPermission
  property_count: 2
  slug: atlassian-restrictedpermission
- name: RetentionPeriod
  property_count: 2
  slug: atlassian-retention-period
- name: RetentionPeriod
  property_count: 2
  slug: atlassian-retentionperiod
- name: RichText
  property_count: 4
  slug: atlassian-richtext
- name: RoleActor
  property_count: 7
  slug: atlassian-roleactor
- name: RoleAssignment
  property_count: 2
  slug: atlassian-roleassignment
- name: RoleAssignmentRequest
  property_count: 1
  slug: atlassian-roleassignmentrequest
- name: RuleConfiguration
  property_count: 3
  slug: atlassian-ruleconfiguration
- name: SanitizedJqlQueries
  property_count: 1
  slug: atlassian-sanitizedjqlqueries
- name: SanitizedJqlQuery
  property_count: 4
  slug: atlassian-sanitizedjqlquery
- name: Scope
  property_count: 2
  slug: atlassian-scope
- name: Screen
  property_count: 4
  slug: atlassian-screen
- name: ScreenableField
  property_count: 2
  slug: atlassian-screenablefield
- name: ScreenableTab
  property_count: 2
  slug: atlassian-screenabletab
- name: ScreenDetails
  property_count: 2
  slug: atlassian-screendetails
- name: ScreenLookAndFeel
  property_count: 15
  slug: atlassian-screenlookandfeel
- name: ScreenScheme
  property_count: 5
  slug: atlassian-screenscheme
- name: ScreenSchemeDetails
  property_count: 3
  slug: atlassian-screenschemedetails
- name: ScreenSchemeId
  property_count: 1
  slug: atlassian-screenschemeid
- name: ScreenTypes
  property_count: 4
  slug: atlassian-screentypes
- name: ScreenWithTab
  property_count: 5
  slug: atlassian-screenwithtab
- name: search_code_search_result
  property_count: 5
  slug: atlassian-search-code-search-result
- name: search_content_match
  property_count: 1
  slug: atlassian-search-content-match
- name: search_line
  property_count: 2
  slug: atlassian-search-line
- name: search_result_page
  property_count: 7
  slug: atlassian-search-result-page
- name: search_segment
  property_count: 2
  slug: atlassian-search-segment
- name: SearchAutoCompleteFilter
  property_count: 2
  slug: atlassian-searchautocompletefilter
- name: SearchFieldLookAndFeel
  property_count: 2
  slug: atlassian-searchfieldlookandfeel
- name: SearchPageResponseSearchResult
  property_count: 9
  slug: atlassian-searchpageresponsesearchresult
- name: SearchRequestBean
  property_count: 8
  slug: atlassian-searchrequestbean
- name: SearchResult
  property_count: 14
  slug: atlassian-searchresult
- name: SearchResults
  property_count: 8
  slug: atlassian-searchresults
- name: SecurityLevel
  property_count: 6
  slug: atlassian-securitylevel
- name: SecurityLevelMember
  property_count: 5
  slug: atlassian-securitylevelmember
- name: SecurityScheme
  property_count: 6
  slug: atlassian-securityscheme
- name: SecuritySchemeId
  property_count: 1
  slug: atlassian-securityschemeid
- name: SecuritySchemeLevelBean
  property_count: 4
  slug: atlassian-securityschemelevelbean
- name: SecuritySchemeLevelMemberBean
  property_count: 2
  slug: atlassian-securityschemelevelmemberbean
- name: SecuritySchemeMembersRequest
  property_count: 1
  slug: atlassian-securityschememembersrequest
- name: SecuritySchemes
  property_count: 1
  slug: atlassian-securityschemes
- name: SecuritySchemeWithProjects
  property_count: 6
  slug: atlassian-securityschemewithprojects
- name: ServerInformation
  property_count: 13
  slug: atlassian-serverinformation
- name: ServiceManagementNavigationInfo
  property_count: 3
  slug: atlassian-servicemanagementnavigationinfo
- name: ServiceRegistry
  property_count: 6
  slug: atlassian-serviceregistry
- name: ServiceRegistryTier
  property_count: 5
  slug: atlassian-serviceregistrytier
- name: SetDefaultLevelsRequest
  property_count: 1
  slug: atlassian-setdefaultlevelsrequest
- name: SetDefaultPriorityRequest
  property_count: 1
  slug: atlassian-setdefaultpriorityrequest
- name: SetDefaultResolutionRequest
  property_count: 1
  slug: atlassian-setdefaultresolutionrequest
- name: SharePermission
  property_count: 6
  slug: atlassian-sharepermission
- name: SharePermissionInputBean
  property_count: 7
  slug: atlassian-sharepermissioninputbean
- name: SimpleApplicationPropertyBean
  property_count: 2
  slug: atlassian-simpleapplicationpropertybean
- name: SimpleErrorCollection
  property_count: 3
  slug: atlassian-simpleerrorcollection
- name: SimpleLink
  property_count: 7
  slug: atlassian-simplelink
- name: SimpleListWrapperApplicationRole
  property_count: 5
  slug: atlassian-simplelistwrapperapplicationrole
- name: SimpleListWrapperGroupName
  property_count: 5
  slug: atlassian-simplelistwrappergroupname
- name: SimpleUsage
  property_count: 2
  slug: atlassian-simpleusage
- name: SimplifiedHierarchyLevel
  property_count: 9
  slug: atlassian-simplifiedhierarchylevel
- name: snippet_comment
  property_count: 2
  slug: atlassian-snippet-comment
- name: snippet_commit
  property_count: 2
  slug: atlassian-snippet-commit
- name: snippet
  property_count: 8
  slug: atlassian-snippet
- name: SoftwareNavigationInfo
  property_count: 4
  slug: atlassian-softwarenavigationinfo
- name: Space
  property_count: 17
  slug: atlassian-space
- name: SpaceWatchArray
  property_count: 5
  slug: atlassian-space-watch-array
- name: SpaceArray
  property_count: 5
  slug: atlassian-spacearray
- name: SpaceCreate
  property_count: 4
  slug: atlassian-spacecreate
- name: SpaceDescription
  property_count: 3
  slug: atlassian-spacedescription
- name: SpaceDescriptionCreate
  property_count: 1
  slug: atlassian-spacedescriptioncreate
- name: SpacePermission
  property_count: 5
  slug: atlassian-spacepermission
- name: SpacePermissionCreate
  property_count: 4
  slug: atlassian-spacepermissioncreate
- name: SpacePermissionCustomContent
  property_count: 2
  slug: atlassian-spacepermissioncustomcontent
- name: SpacePermissionRequest
  property_count: 3
  slug: atlassian-spacepermissionrequest
- name: SpacePermissionV2
  property_count: 4
  slug: atlassian-spacepermissionv2
- name: SpaceProperty
  property_count: 7
  slug: atlassian-spaceproperty
- name: SpacePropertyArray
  property_count: 5
  slug: atlassian-spacepropertyarray
- name: SpacePropertyCreate
  property_count: 3
  slug: atlassian-spacepropertycreate
- name: SpacePropertyCreateNoKey
  property_count: 1
  slug: atlassian-spacepropertycreatenokey
- name: SpacePropertyUpdate
  property_count: 4
  slug: atlassian-spacepropertyupdate
- name: SpaceSettings
  property_count: 4
  slug: atlassian-spacesettings
- name: SpaceSettingsUpdate
  property_count: 1
  slug: atlassian-spacesettingsupdate
- name: SpaceUpdate
  property_count: 5
  slug: atlassian-spaceupdate
- name: SpaceWatch
  property_count: 5
  slug: atlassian-spacewatch
- name: SpaceWatchArray
  property_count: 5
  slug: atlassian-spacewatcharray
- name: ssh_account_key
  property_count: 1
  slug: atlassian-ssh-account-key
- name: ssh_key
  property_count: 7
  slug: atlassian-ssh-key
- name: Status
  property_count: 2
  slug: atlassian-status
- name: StatusCategory
  property_count: 5
  slug: atlassian-statuscategory
- name: StatusCreate
  property_count: 3
  slug: atlassian-statuscreate
- name: StatusCreateRequest
  property_count: 2
  slug: atlassian-statuscreaterequest
- name: StatusDetails
  property_count: 7
  slug: atlassian-statusdetails
- name: StatusesPerWorkflow
  property_count: 3
  slug: atlassian-statusesperworkflow
- name: StatusLayoutUpdate
  property_count: 3
  slug: atlassian-statuslayoutupdate
- name: StatusMapping
  property_count: 3
  slug: atlassian-statusmapping
- name: StatusMappingDTO
  property_count: 3
  slug: atlassian-statusmappingdto
- name: StatusMetadata
  property_count: 3
  slug: atlassian-statusmetadata
- name: StatusMigration
  property_count: 2
  slug: atlassian-statusmigration
- name: StatusReferenceAndPort
  property_count: 2
  slug: atlassian-statusreferenceandport
- name: StatusScope
  property_count: 2
  slug: atlassian-statusscope
- name: StatusUpdate
  property_count: 4
  slug: atlassian-statusupdate
- name: StatusUpdateRequest
  property_count: 1
  slug: atlassian-statusupdaterequest
- name: stg_west_report
  property_count: 0
  slug: atlassian-stg-west-report
- name: StreamingResponseBody
  property_count: 0
  slug: atlassian-streaming-response-body
- name: StreamingResponseBody
  property_count: 0
  slug: atlassian-streamingresponsebody
- name: StringList
  property_count: 0
  slug: atlassian-stringlist
- name: Subject Types
  property_count: 2
  slug: atlassian-subject-types
- name: SuggestedIssue
  property_count: 6
  slug: atlassian-suggestedissue
- name: SuperBatchWebResources
  property_count: 4
  slug: atlassian-superbatchwebresources
- name: SystemAvatars
  property_count: 1
  slug: atlassian-system-avatars
- name: SystemAvatars
  property_count: 1
  slug: atlassian-systemavatars
- name: SystemInfoEntity
  property_count: 8
  slug: atlassian-systeminfoentity
- name: tag
  property_count: 3
  slug: atlassian-tag
- name: Task
  property_count: 9
  slug: atlassian-task
- name: TaskPageResponse
  property_count: 4
  slug: atlassian-taskpageresponse
- name: TaskProgressBeanObject
  property_count: 13
  slug: atlassian-taskprogressbeanobject
- name: TaskProgressBeanRemoveOptionFromIssuesResult
  property_count: 13
  slug: atlassian-taskprogressbeanremoveoptionfromissuesresult
- name: TaskStatusUpdate
  property_count: 1
  slug: atlassian-taskstatusupdate
- name: team_links
  property_count: 5
  slug: atlassian-team-links
- name: team
  property_count: 1
  slug: atlassian-team
- name: Theme
  property_count: 5
  slug: atlassian-theme
- name: ThemeArray
  property_count: 5
  slug: atlassian-themearray
- name: ThemeNoLinks
  property_count: 4
  slug: atlassian-themenolinks
- name: ThemeUpdate
  property_count: 1
  slug: atlassian-themeupdate
- name: TimeTrackingConfiguration
  property_count: 4
  slug: atlassian-timetrackingconfiguration
- name: TimeTrackingDetails
  property_count: 6
  slug: atlassian-timetrackingdetails
- name: TimeTrackingProvider
  property_count: 3
  slug: atlassian-timetrackingprovider
- name: TopNavigationLookAndFeel
  property_count: 3
  slug: atlassian-topnavigationlookandfeel
- name: Transition
  property_count: 9
  slug: atlassian-transition
- name: Transitions
  property_count: 2
  slug: atlassian-transitions
- name: TransitionScreenDetails
  property_count: 2
  slug: atlassian-transitionscreendetails
- name: TransitionUpdateDTO
  property_count: 13
  slug: atlassian-transitionupdatedto
- name: Tree Entry
  property_count: 3
  slug: atlassian-treeentry
- name: UiModificationContextDetails
  property_count: 5
  slug: atlassian-uimodificationcontextdetails
- name: UiModificationDetails
  property_count: 6
  slug: atlassian-uimodificationdetails
- name: UiModificationIdentifiers
  property_count: 2
  slug: atlassian-uimodificationidentifiers
- name: UnrestrictedUserEmail
  property_count: 2
  slug: atlassian-unrestricteduseremail
- name: UpdateCustomFieldDetails
  property_count: 3
  slug: atlassian-updatecustomfielddetails
- name: UpdateDefaultProjectClassificationBean
  property_count: 1
  slug: atlassian-updatedefaultprojectclassificationbean
- name: UpdateDefaultScreenScheme
  property_count: 1
  slug: atlassian-updatedefaultscreenscheme
- name: UpdatedProjectCategory
  property_count: 4
  slug: atlassian-updatedprojectcategory
- name: UpdateFieldConfigurationSchemeDetails
  property_count: 2
  slug: atlassian-updatefieldconfigurationschemedetails
- name: UpdateIssueSecurityLevelDetails
  property_count: 2
  slug: atlassian-updateissuesecurityleveldetails
- name: UpdateIssueSecuritySchemeRequestBean
  property_count: 2
  slug: atlassian-updateissuesecurityschemerequestbean
- name: UpdateNotificationSchemeDetails
  property_count: 2
  slug: atlassian-updatenotificationschemedetails
- name: UpdatePriorityDetails
  property_count: 4
  slug: atlassian-updateprioritydetails
- name: UpdateProjectDetails
  property_count: 12
  slug: atlassian-updateprojectdetails
- name: UpdateResolutionDetails
  property_count: 2
  slug: atlassian-updateresolutiondetails
- name: UpdateScreenDetails
  property_count: 2
  slug: atlassian-updatescreendetails
- name: UpdateScreenSchemeDetails
  property_count: 3
  slug: atlassian-updatescreenschemedetails
- name: UpdateScreenTypes
  property_count: 4
  slug: atlassian-updatescreentypes
- name: UpdateUiModificationDetails
  property_count: 4
  slug: atlassian-updateuimodificationdetails
- name: UpdateUserToGroupBean
  property_count: 2
  slug: atlassian-updateusertogroupbean
- name: user_links
  property_count: 3
  slug: atlassian-user-links
- name: User
  property_count: 10
  slug: atlassian-user
- name: UserWatch
  property_count: 1
  slug: atlassian-user-watch
- name: UserAnonymous
  property_count: 7
  slug: atlassian-useranonymous
- name: UserArray
  property_count: 6
  slug: atlassian-userarray
- name: UserBean
  property_count: 7
  slug: atlassian-userbean
- name: UserBeanAvatarUrls
  property_count: 4
  slug: atlassian-userbeanavatarurls
- name: UserColumnRequestBody
  property_count: 1
  slug: atlassian-usercolumnrequestbody
- name: UserContextVariable
  property_count: 2
  slug: atlassian-usercontextvariable
- name: UserDetails
  property_count: 2
  slug: atlassian-userdetails
- name: UserFilter
  property_count: 3
  slug: atlassian-userfilter
- name: UserKey
  property_count: 2
  slug: atlassian-userkey
- name: UserList
  property_count: 5
  slug: atlassian-userlist
- name: UserMigrationBean
  property_count: 3
  slug: atlassian-usermigrationbean
- name: UserPage
  property_count: 2
  slug: atlassian-userpage
- name: UserPermission
  property_count: 7
  slug: atlassian-userpermission
- name: UserPickerUser
  property_count: 6
  slug: atlassian-userpickeruser
- name: UserProperty
  property_count: 6
  slug: atlassian-userproperty
- name: UserPropertyCreate
  property_count: 1
  slug: atlassian-userpropertycreate
- name: UserPropertyKeyArray
  property_count: 5
  slug: atlassian-userpropertykeyarray
- name: UserPropertyUpdate
  property_count: 1
  slug: atlassian-userpropertyupdate
- name: UsersUserKeys
  property_count: 3
  slug: atlassian-usersuserkeys
- name: UserWatch
  property_count: 1
  slug: atlassian-userwatch
- name: ValidationOptionsForCreate
  property_count: 1
  slug: atlassian-validationoptionsforcreate
- name: ValidationOptionsForUpdate
  property_count: 1
  slug: atlassian-validationoptionsforupdate
- name: ValueOperand
  property_count: 2
  slug: atlassian-valueoperand
- name: VersionArray
  property_count: 5
  slug: atlassian-version-array
- name: VersionRestore
  property_count: 2
  slug: atlassian-version-restore
- name: version
  property_count: 3
  slug: atlassian-version
- name: VersionApprover
  property_count: 4
  slug: atlassian-versionapprover
- name: VersionArray
  property_count: 5
  slug: atlassian-versionarray
- name: VersionIssueCounts
  property_count: 5
  slug: atlassian-versionissuecounts
- name: VersionIssuesStatus
  property_count: 4
  slug: atlassian-versionissuesstatus
- name: VersionMoveBean
  property_count: 2
  slug: atlassian-versionmovebean
- name: VersionRelatedWork
  property_count: 5
  slug: atlassian-versionrelatedwork
- name: VersionRestore
  property_count: 2
  slug: atlassian-versionrestore
- name: VersionUnresolvedIssuesCount
  property_count: 3
  slug: atlassian-versionunresolvedissuescount
- name: VersionUsageInCustomField
  property_count: 3
  slug: atlassian-versionusageincustomfield
- name: Visibility
  property_count: 3
  slug: atlassian-visibility
- name: Votes
  property_count: 4
  slug: atlassian-votes
- name: WarningCollection
  property_count: 1
  slug: atlassian-warningcollection
- name: WatchArray
  property_count: 5
  slug: atlassian-watch-array
- name: Watch
  property_count: 3
  slug: atlassian-watch
- name: WatchArray
  property_count: 5
  slug: atlassian-watcharray
- name: Watchers
  property_count: 4
  slug: atlassian-watchers
- name: WatchUser
  property_count: 15
  slug: atlassian-watchuser
- name: Webhook
  property_count: 6
  slug: atlassian-webhook
- name: webhook_subscription
  property_count: 10
  slug: atlassian-webhook-subscription
- name: WebhookDetails
  property_count: 4
  slug: atlassian-webhookdetails
- name: WebhookRegistrationDetails
  property_count: 2
  slug: atlassian-webhookregistrationdetails
- name: WebhooksExpirationDate
  property_count: 1
  slug: atlassian-webhooksexpirationdate
- name: WebResourceDependencies
  property_count: 6
  slug: atlassian-webresourcedependencies
- name: WorkflowRulesSearchDetails
  property_count: 3
  slug: atlassian-workflow-rules-search-details
- name: WorkflowRulesSearch
  property_count: 3
  slug: atlassian-workflow-rules-search
- name: Workflow
  property_count: 11
  slug: atlassian-workflow
- name: WorkflowAssociationStatusMapping
  property_count: 2
  slug: atlassian-workflowassociationstatusmapping
- name: WorkflowCapabilities
  property_count: 6
  slug: atlassian-workflowcapabilities
- name: WorkflowCompoundCondition
  property_count: 3
  slug: atlassian-workflowcompoundcondition
- name: WorkflowCondition
  property_count: 0
  slug: atlassian-workflowcondition
- name: WorkflowCreate
  property_count: 5
  slug: atlassian-workflowcreate
- name: WorkflowCreateRequest
  property_count: 3
  slug: atlassian-workflowcreaterequest
- name: WorkflowCreateResponse
  property_count: 2
  slug: atlassian-workflowcreateresponse
- name: WorkflowCreateValidateRequest
  property_count: 2
  slug: atlassian-workflowcreatevalidaterequest
- name: WorkflowElementReference
  property_count: 5
  slug: atlassian-workflowelementreference
- name: WorkflowId
  property_count: 2
  slug: atlassian-workflowid
- name: WorkflowIDs
  property_count: 2
  slug: atlassian-workflowids
- name: WorkflowLayout
  property_count: 2
  slug: atlassian-workflowlayout
- name: WorkflowMetadataAndIssueTypeRestModel
  property_count: 2
  slug: atlassian-workflowmetadataandissuetyperestmodel
- name: WorkflowMetadataRestModel
  property_count: 5
  slug: atlassian-workflowmetadatarestmodel
- name: WorkflowOperations
  property_count: 2
  slug: atlassian-workflowoperations
- name: WorkflowReadRequest
  property_count: 3
  slug: atlassian-workflowreadrequest
- name: WorkflowReadResponse
  property_count: 2
  slug: atlassian-workflowreadresponse
- name: WorkflowReferenceStatus
  property_count: 4
  slug: atlassian-workflowreferencestatus
- name: WorkflowRuleConfiguration
  property_count: 3
  slug: atlassian-workflowruleconfiguration
- name: WorkflowRules
  property_count: 3
  slug: atlassian-workflowrules
- name: WorkflowRulesSearch
  property_count: 3
  slug: atlassian-workflowrulessearch
- name: WorkflowRulesSearchDetails
  property_count: 3
  slug: atlassian-workflowrulessearchdetails
- name: WorkflowScheme
  property_count: 13
  slug: atlassian-workflowscheme
- name: WorkflowSchemeAssociation
  property_count: 2
  slug: atlassian-workflowschemeassociation
- name: WorkflowSchemeAssociations
  property_count: 2
  slug: atlassian-workflowschemeassociations
- name: WorkflowSchemeIdName
  property_count: 2
  slug: atlassian-workflowschemeidname
- name: WorkflowSchemeProjectAssociation
  property_count: 2
  slug: atlassian-workflowschemeprojectassociation
- name: WorkflowSchemeReadRequest
  property_count: 2
  slug: atlassian-workflowschemereadrequest
- name: WorkflowSchemeReadResponse
  property_count: 9
  slug: atlassian-workflowschemereadresponse
- name: WorkflowSchemeUpdateRequest
  property_count: 8
  slug: atlassian-workflowschemeupdaterequest
- name: WorkflowSchemeUpdateRequiredMappingsRequest
  property_count: 3
  slug: atlassian-workflowschemeupdaterequiredmappingsrequest
- name: WorkflowSchemeUpdateRequiredMappingsResponse
  property_count: 4
  slug: atlassian-workflowschemeupdaterequiredmappingsresponse
- name: WorkflowScope
  property_count: 2
  slug: atlassian-workflowscope
- name: WorkflowSimpleCondition
  property_count: 3
  slug: atlassian-workflowsimplecondition
- name: WorkflowStatus
  property_count: 3
  slug: atlassian-workflowstatus
- name: WorkflowStatusAndPort
  property_count: 2
  slug: atlassian-workflowstatusandport
- name: WorkflowStatusLayout
  property_count: 2
  slug: atlassian-workflowstatuslayout
- name: WorkflowStatusUpdate
  property_count: 5
  slug: atlassian-workflowstatusupdate
- name: WorkflowsWithTransitionRulesDetails
  property_count: 1
  slug: atlassian-workflowswithtransitionrulesdetails
- name: WorkflowTransition
  property_count: 2
  slug: atlassian-workflowtransition
- name: WorkflowTransitionProperty
  property_count: 3
  slug: atlassian-workflowtransitionproperty
- name: WorkflowTransitionRule
  property_count: 2
  slug: atlassian-workflowtransitionrule
- name: WorkflowTransitionRules
  property_count: 4
  slug: atlassian-workflowtransitionrules
- name: WorkflowTransitionRulesDetails
  property_count: 2
  slug: atlassian-workflowtransitionrulesdetails
- name: WorkflowTransitionRulesUpdate
  property_count: 1
  slug: atlassian-workflowtransitionrulesupdate
- name: WorkflowTransitionRulesUpdateErrorDetails
  property_count: 3
  slug: atlassian-workflowtransitionrulesupdateerrordetails
- name: WorkflowTransitionRulesUpdateErrors
  property_count: 1
  slug: atlassian-workflowtransitionrulesupdateerrors
- name: WorkflowTransitions
  property_count: 13
  slug: atlassian-workflowtransitions
- name: WorkflowTrigger
  property_count: 3
  slug: atlassian-workflowtrigger
- name: WorkflowUpdate
  property_count: 8
  slug: atlassian-workflowupdate
- name: WorkflowUpdateRequest
  property_count: 2
  slug: atlassian-workflowupdaterequest
- name: WorkflowUpdateResponse
  property_count: 3
  slug: atlassian-workflowupdateresponse
- name: WorkflowUpdateValidateRequestBean
  property_count: 2
  slug: atlassian-workflowupdatevalidaterequestbean
- name: WorkflowUsages
  property_count: 2
  slug: atlassian-workflowusages
- name: WorkflowValidationError
  property_count: 5
  slug: atlassian-workflowvalidationerror
- name: WorkflowValidationErrorList
  property_count: 1
  slug: atlassian-workflowvalidationerrorlist
- name: Worklog
  property_count: 13
  slug: atlassian-worklog
- name: WorklogIdsRequestBean
  property_count: 1
  slug: atlassian-worklogidsrequestbean
- name: WorkManagementNavigationInfo
  property_count: 1
  slug: atlassian-workmanagementnavigationinfo
- name: WorkspaceDataPolicy
  property_count: 1
  slug: atlassian-workspace-data-policy
- name: workspace_membership
  property_count: 3
  slug: atlassian-workspace-membership
- name: workspace
  property_count: 7
  slug: atlassian-workspace
- name: WorkspaceDataPolicy
  property_count: 1
  slug: atlassian-workspacedatapolicy
json_structures:
- name: Atlassian Admin Domain Page Structure
  property_count: 1
  slug: atlassian-admin-domain-page-structure
- name: Atlassian Admin Domain Structure
  property_count: 3
  slug: atlassian-admin-domain-structure
- name: Atlassian Admin Error Response Structure
  property_count: 3
  slug: atlassian-admin-error-response-structure
- name: Atlassian Admin Event Page Structure
  property_count: 1
  slug: atlassian-admin-event-page-structure
- name: Atlassian Admin Event Structure
  property_count: 3
  slug: atlassian-admin-event-structure
- name: Atlassian Admin Group Page Structure
  property_count: 1
  slug: atlassian-admin-group-page-structure
- name: Atlassian Admin Group Structure
  property_count: 3
  slug: atlassian-admin-group-structure
- name: Atlassian Admin Invite Users Request Structure
  property_count: 4
  slug: atlassian-admin-invite-users-request-structure
- name: Atlassian Admin Invite Users Response Structure
  property_count: 1
  slug: atlassian-admin-invite-users-response-structure
- name: Atlassian Admin Org Role Assignment Request Structure
  property_count: 1
  slug: atlassian-admin-org-role-assignment-request-structure
- name: Atlassian Admin Organization Page Structure
  property_count: 1
  slug: atlassian-admin-organization-page-structure
- name: Atlassian Admin Organization Structure
  property_count: 3
  slug: atlassian-admin-organization-structure
- name: Atlassian Admin Pagination Links Structure
  property_count: 3
  slug: atlassian-admin-pagination-links-structure
- name: Atlassian Admin Policy Page Structure
  property_count: 1
  slug: atlassian-admin-policy-page-structure
- name: Atlassian Admin Policy Structure
  property_count: 8
  slug: atlassian-admin-policy-structure
- name: Atlassian Admin Policy Update Request Structure
  property_count: 3
  slug: atlassian-admin-policy-update-request-structure
- name: Atlassian Admin Role Assignment Request Structure
  property_count: 1
  slug: atlassian-admin-role-assignment-request-structure
- name: Atlassian Admin Role Assignment Structure
  property_count: 2
  slug: atlassian-admin-role-assignment-structure
- name: Atlassian Admin User Page Structure
  property_count: 1
  slug: atlassian-admin-user-page-structure
- name: Atlassian Admin User Structure
  property_count: 10
  slug: atlassian-admin-user-structure
- name: Atlassian Bitbucket Hook Events Paginated_Hook_Events Structure
  property_count: 6
  slug: atlassian-bitbucket-hook-events-paginated_hook_events-structure
- name: Atlassian Bitbucket Pull Requests A_Pullrequest_Comment_Task Structure
  property_count: 0
  slug: atlassian-bitbucket-pull-requests-a_pullrequest_comment_task-structure
- name: Atlassian Bitbucket Pull Requests A_Pullrequest_Task_Create Structure
  property_count: 2
  slug: atlassian-bitbucket-pull-requests-a_pullrequest_task_create-structure
- name: Atlassian Bitbucket Pull Requests A_Pullrequest_Task_Update Structure
  property_count: 2
  slug: atlassian-bitbucket-pull-requests-a_pullrequest_task_update-structure
- name: Atlassian Bitbucket Pull Requests Account Structure
  property_count: 0
  slug: atlassian-bitbucket-pull-requests-account-structure
- name: Atlassian Bitbucket Pull Requests Application_Property Structure
  property_count: 1
  slug: atlassian-bitbucket-pull-requests-application_property-structure
- name: Atlassian Bitbucket Pull Requests Comment Structure
  property_count: 0
  slug: atlassian-bitbucket-pull-requests-comment-structure
- name: Atlassian Bitbucket Pull Requests Comment_Resolution Structure
  property_count: 2
  slug: atlassian-bitbucket-pull-requests-comment_resolution-structure
- name: Atlassian Bitbucket Pull Requests Commitstatus Structure
  property_count: 0
  slug: atlassian-bitbucket-pull-requests-commitstatus-structure
- name: Atlassian Bitbucket Pull Requests Paginated_Commitstatuses Structure
  property_count: 6
  slug: atlassian-bitbucket-pull-requests-paginated_commitstatuses-structure
- name: Atlassian Bitbucket Pull Requests Paginated_Pullrequest_Comments Structure
  property_count: 6
  slug: atlassian-bitbucket-pull-requests-paginated_pullrequest_comments-structure
- name: Atlassian Bitbucket Pull Requests Paginated_Pullrequests Structure
  property_count: 6
  slug: atlassian-bitbucket-pull-requests-paginated_pullrequests-structure
- name: Atlassian Bitbucket Pull Requests Paginated_Tasks Structure
  property_count: 6
  slug: atlassian-bitbucket-pull-requests-paginated_tasks-structure
- name: Atlassian Bitbucket Pull Requests Participant Structure
  property_count: 0
  slug: atlassian-bitbucket-pull-requests-participant-structure
- name: Atlassian Bitbucket Pull Requests Pullrequest Structure
  property_count: 0
  slug: atlassian-bitbucket-pull-requests-pullrequest-structure
- name: Atlassian Bitbucket Pull Requests Pullrequest_Comment Structure
  property_count: 0
  slug: atlassian-bitbucket-pull-requests-pullrequest_comment-structure
- name: Atlassian Bitbucket Pull Requests Pullrequest_Merge_Parameters Structure
  property_count: 4
  slug: atlassian-bitbucket-pull-requests-pullrequest_merge_parameters-structure
- name: Atlassian Bitbucket Repositories A_Pull_Request_Task Structure
  property_count: 0
  slug: atlassian-bitbucket-repositories-a_pull_request_task-structure
- name: Atlassian Bitbucket Repositories A_Pullrequest_Comment_Task Structure
  property_count: 0
  slug: atlassian-bitbucket-repositories-a_pullrequest_comment_task-structure
- name: Atlassian Bitbucket Repositories A_Pullrequest_Task_Create Structure
  property_count: 2
  slug: atlassian-bitbucket-repositories-a_pullrequest_task_create-structure
- name: Atlassian Bitbucket Repositories A_Pullrequest_Task_Update Structure
  property_count: 2
  slug: atlassian-bitbucket-repositories-a_pullrequest_task_update-structure
- name: Atlassian Bitbucket Repositories Account Structure
  property_count: 0
  slug: atlassian-bitbucket-repositories-account-structure
- name: Atlassian Bitbucket Repositories Account_Links Structure
  property_count: 0
  slug: atlassian-bitbucket-repositories-account_links-structure
- name: Atlassian Bitbucket Repositories Application_Property Structure
  property_count: 1
  slug: atlassian-bitbucket-repositories-application_property-structure
- name: Atlassian Bitbucket Repositories Author Structure
  property_count: 0
  slug: atlassian-bitbucket-repositories-author-structure
- name: Atlassian Bitbucket Repositories Base_Commit Structure
  property_count: 0
  slug: atlassian-bitbucket-repositories-base_commit-structure
- name: Atlassian Bitbucket Repositories Branch Structure
  property_count: 0
  slug: atlassian-bitbucket-repositories-branch-structure
- name: Atlassian Bitbucket Repositories Branching_Model Structure
  property_count: 0
  slug: atlassian-bitbucket-repositories-branching_model-structure
- name: Atlassian Bitbucket Repositories Branching_Model_Settings Structure
  property_count: 0
  slug: atlassian-bitbucket-repositories-branching_model_settings-structure
- name: Atlassian Bitbucket Repositories Branchrestriction Structure
  property_count: 0
  slug: atlassian-bitbucket-repositories-branchrestriction-structure
- name: Atlassian Bitbucket Repositories Comment Structure
  property_count: 0
  slug: atlassian-bitbucket-repositories-comment-structure
- name: Atlassian Bitbucket Repositories Comment_Resolution Structure
  property_count: 2
  slug: atlassian-bitbucket-repositories-comment_resolution-structure
- name: Atlassian Bitbucket Repositories Commit Structure
  property_count: 0
  slug: atlassian-bitbucket-repositories-commit-structure
- name: Atlassian Bitbucket Repositories Commit_Comment Structure
  property_count: 0
  slug: atlassian-bitbucket-repositories-commit_comment-structure
- name: Atlassian Bitbucket Repositories Commit_File Structure
  property_count: 4
  slug: atlassian-bitbucket-repositories-commit_file-structure
- name: Atlassian Bitbucket Repositories Commitstatus Structure
  property_count: 0
  slug: atlassian-bitbucket-repositories-commitstatus-structure
- name: Atlassian Bitbucket Repositories Component Structure
  property_count: 0
  slug: atlassian-bitbucket-repositories-component-structure
- name: Atlassian Bitbucket Repositories Default_Reviewer_And_Type Structure
  property_count: 2
  slug: atlassian-bitbucket-repositories-default_reviewer_and_type-structure
- name: Atlassian Bitbucket Repositories Deploy_Key Structure
  property_count: 0
  slug: atlassian-bitbucket-repositories-deploy_key-structure
- name: Atlassian Bitbucket Repositories Deployment Structure
  property_count: 0
  slug: atlassian-bitbucket-repositories-deployment-structure
- name: Atlassian Bitbucket Repositories Deployment_Environment Structure
  property_count: 0
  slug: atlassian-bitbucket-repositories-deployment_environment-structure
- name: Atlassian Bitbucket Repositories Deployment_Release Structure
  property_count: 0
  slug: atlassian-bitbucket-repositories-deployment_release-structure
- name: Atlassian Bitbucket Repositories Deployment_State Structure
  property_count: 0
  slug: atlassian-bitbucket-repositories-deployment_state-structure
- name: Atlassian Bitbucket Repositories Deployment_Variable Structure
  property_count: 0
  slug: atlassian-bitbucket-repositories-deployment_variable-structure
- name: Atlassian Bitbucket Repositories Diffstat Structure
  property_count: 4
  slug: atlassian-bitbucket-repositories-diffstat-structure
- name: Atlassian Bitbucket Repositories Effective_Repo_Branching_Model Structure
  property_count: 0
  slug: atlassian-bitbucket-repositories-effective_repo_branching_model-structure
- name: Atlassian Bitbucket Repositories Error Structure
  property_count: 2
  slug: atlassian-bitbucket-repositories-error-structure
- name: Atlassian Bitbucket Repositories Export_Options Structure
  property_count: 5
  slug: atlassian-bitbucket-repositories-export_options-structure
- name: Atlassian Bitbucket Repositories Group Structure
  property_count: 0
  slug: atlassian-bitbucket-repositories-group-structure
- name: Atlassian Bitbucket Repositories Issue Structure
  property_count: 0
  slug: atlassian-bitbucket-repositories-issue-structure
- name: Atlassian Bitbucket Repositories Issue_Attachment Structure
  property_count: 0
  slug: atlassian-bitbucket-repositories-issue_attachment-structure
- name: Atlassian Bitbucket Repositories Issue_Change Structure
  property_count: 6
  slug: atlassian-bitbucket-repositories-issue_change-structure
- name: Atlassian Bitbucket Repositories Issue_Comment Structure
  property_count: 0
  slug: atlassian-bitbucket-repositories-issue_comment-structure
- name: Atlassian Bitbucket Repositories Issue_Job_Status Structure
  property_count: 6
  slug: atlassian-bitbucket-repositories-issue_job_status-structure
- name: Atlassian Bitbucket Repositories Link Structure
  property_count: 2
  slug: atlassian-bitbucket-repositories-link-structure
- name: Atlassian Bitbucket Repositories Milestone Structure
  property_count: 0
  slug: atlassian-bitbucket-repositories-milestone-structure
- name: Atlassian Bitbucket Repositories Object Structure
  property_count: 1
  slug: atlassian-bitbucket-repositories-object-structure
- name: Atlassian Bitbucket Repositories Paginated_Accounts Structure
  property_count: 6
  slug: atlassian-bitbucket-repositories-paginated_accounts-structure
- name: Atlassian Bitbucket Repositories Paginated_Annotations Structure
  property_count: 6
  slug: atlassian-bitbucket-repositories-paginated_annotations-structure
- name: Atlassian Bitbucket Repositories Paginated_Branches Structure
  property_count: 6
  slug: atlassian-bitbucket-repositories-paginated_branches-structure
- name: Atlassian Bitbucket Repositories Paginated_Branchrestrictions Structure
  property_count: 6
  slug: atlassian-bitbucket-repositories-paginated_branchrestrictions-structure
- name: Atlassian Bitbucket Repositories Paginated_Changeset Structure
  property_count: 6
  slug: atlassian-bitbucket-repositories-paginated_changeset-structure
- name: Atlassian Bitbucket Repositories Paginated_Commit_Comments Structure
  property_count: 6
  slug: atlassian-bitbucket-repositories-paginated_commit_comments-structure
- name: Atlassian Bitbucket Repositories Paginated_Commitstatuses Structure
  property_count: 6
  slug: atlassian-bitbucket-repositories-paginated_commitstatuses-structure
- name: Atlassian Bitbucket Repositories Paginated_Components Structure
  property_count: 6
  slug: atlassian-bitbucket-repositories-paginated_components-structure
- name: Atlassian Bitbucket Repositories Paginated_Default_Reviewer_And_Type Structure
  property_count: 6
  slug: atlassian-bitbucket-repositories-paginated_default_reviewer_and_type-structure
- name: Atlassian Bitbucket Repositories Paginated_Deploy_Keys Structure
  property_count: 6
  slug: atlassian-bitbucket-repositories-paginated_deploy_keys-structure
- name: Atlassian Bitbucket Repositories Paginated_Deployment_Variable Structure
  property_count: 6
  slug: atlassian-bitbucket-repositories-paginated_deployment_variable-structure
- name: Atlassian Bitbucket Repositories Paginated_Deployments Structure
  property_count: 6
  slug: atlassian-bitbucket-repositories-paginated_deployments-structure
- name: Atlassian Bitbucket Repositories Paginated_Diffstats Structure
  property_count: 6
  slug: atlassian-bitbucket-repositories-paginated_diffstats-structure
- name: Atlassian Bitbucket Repositories Paginated_Environments Structure
  property_count: 6
  slug: atlassian-bitbucket-repositories-paginated_environments-structure
- name: Atlassian Bitbucket Repositories Paginated_Files Structure
  property_count: 6
  slug: atlassian-bitbucket-repositories-paginated_files-structure
- name: Atlassian Bitbucket Repositories Paginated_Issue_Attachments Structure
  property_count: 6
  slug: atlassian-bitbucket-repositories-paginated_issue_attachments-structure
- name: Atlassian Bitbucket Repositories Paginated_Issue_Comments Structure
  property_count: 6
  slug: atlassian-bitbucket-repositories-paginated_issue_comments-structure
- name: Atlassian Bitbucket Repositories Paginated_Issues Structure
  property_count: 6
  slug: atlassian-bitbucket-repositories-paginated_issues-structure
- name: Atlassian Bitbucket Repositories Paginated_Log_Entries Structure
  property_count: 6
  slug: atlassian-bitbucket-repositories-paginated_log_entries-structure
- name: Atlassian Bitbucket Repositories Paginated_Milestones Structure
  property_count: 6
  slug: atlassian-bitbucket-repositories-paginated_milestones-structure
- name: Atlassian Bitbucket Repositories Paginated_Pipeline_Caches Structure
  property_count: 6
  slug: atlassian-bitbucket-repositories-paginated_pipeline_caches-structure
- name: Atlassian Bitbucket Repositories Paginated_Pipeline_Known_Hosts Structure
  property_count: 6
  slug: atlassian-bitbucket-repositories-paginated_pipeline_known_hosts-structure
- name: Atlassian Bitbucket Repositories Paginated_Pipeline_Schedule_Executions Structure
  property_count: 6
  slug: atlassian-bitbucket-repositories-paginated_pipeline_schedule_executions-structure
- name: Atlassian Bitbucket Repositories Paginated_Pipeline_Schedules Structure
  property_count: 6
  slug: atlassian-bitbucket-repositories-paginated_pipeline_schedules-structure
- name: Atlassian Bitbucket Repositories Paginated_Pipeline_Steps Structure
  property_count: 6
  slug: atlassian-bitbucket-repositories-paginated_pipeline_steps-structure
- name: Atlassian Bitbucket Repositories Paginated_Pipeline_Variables Structure
  property_count: 6
  slug: atlassian-bitbucket-repositories-paginated_pipeline_variables-structure
- name: Atlassian Bitbucket Repositories Paginated_Pipelines Structure
  property_count: 6
  slug: atlassian-bitbucket-repositories-paginated_pipelines-structure
- name: Atlassian Bitbucket Repositories Paginated_Pullrequest_Comments Structure
  property_count: 6
  slug: atlassian-bitbucket-repositories-paginated_pullrequest_comments-structure
- name: Atlassian Bitbucket Repositories Paginated_Pullrequests Structure
  property_count: 6
  slug: atlassian-bitbucket-repositories-paginated_pullrequests-structure
- name: Atlassian Bitbucket Repositories Paginated_Refs Structure
  property_count: 6
  slug: atlassian-bitbucket-repositories-paginated_refs-structure
- name: Atlassian Bitbucket Repositories Paginated_Reports Structure
  property_count: 6
  slug: atlassian-bitbucket-repositories-paginated_reports-structure
- name: Atlassian Bitbucket Repositories Paginated_Repositories Structure
  property_count: 6
  slug: atlassian-bitbucket-repositories-paginated_repositories-structure
- name: Atlassian Bitbucket Repositories Paginated_Repository_Group_Permissions Structure
  property_count: 6
  slug: atlassian-bitbucket-repositories-paginated_repository_group_permissions-structure
- name: Atlassian Bitbucket Repositories Paginated_Repository_Permissions Structure
  property_count: 6
  slug: atlassian-bitbucket-repositories-paginated_repository_permissions-structure
- name: Atlassian Bitbucket Repositories Paginated_Repository_User_Permissions Structure
  property_count: 6
  slug: atlassian-bitbucket-repositories-paginated_repository_user_permissions-structure
- name: Atlassian Bitbucket Repositories Paginated_Tags Structure
  property_count: 6
  slug: atlassian-bitbucket-repositories-paginated_tags-structure
- name: Atlassian Bitbucket Repositories Paginated_Tasks Structure
  property_count: 6
  slug: atlassian-bitbucket-repositories-paginated_tasks-structure
- name: Atlassian Bitbucket Repositories Paginated_Treeentries Structure
  property_count: 6
  slug: atlassian-bitbucket-repositories-paginated_treeentries-structure
- name: Atlassian Bitbucket Repositories Paginated_Versions Structure
  property_count: 6
  slug: atlassian-bitbucket-repositories-paginated_versions-structure
- name: Atlassian Bitbucket Repositories Paginated_Webhook_Subscriptions Structure
  property_count: 6
  slug: atlassian-bitbucket-repositories-paginated_webhook_subscriptions-structure
- name: Atlassian Bitbucket Repositories Participant Structure
  property_count: 0
  slug: atlassian-bitbucket-repositories-participant-structure
- name: Atlassian Bitbucket Repositories Pipeline Structure
  property_count: 0
  slug: atlassian-bitbucket-repositories-pipeline-structure
- name: Atlassian Bitbucket Repositories Pipeline_Build_Number Structure
  property_count: 0
  slug: atlassian-bitbucket-repositories-pipeline_build_number-structure
- name: Atlassian Bitbucket Repositories Pipeline_Cache Structure
  property_count: 0
  slug: atlassian-bitbucket-repositories-pipeline_cache-structure
- name: Atlassian Bitbucket Repositories Pipeline_Cache_Content_Uri Structure
  property_count: 1
  slug: atlassian-bitbucket-repositories-pipeline_cache_content_uri-structure
- name: Atlassian Bitbucket Repositories Pipeline_Command Structure
  property_count: 2
  slug: atlassian-bitbucket-repositories-pipeline_command-structure
- name: Atlassian Bitbucket Repositories Pipeline_Image Structure
  property_count: 4
  slug: atlassian-bitbucket-repositories-pipeline_image-structure
- name: Atlassian Bitbucket Repositories Pipeline_Known_Host Structure
  property_count: 0
  slug: atlassian-bitbucket-repositories-pipeline_known_host-structure
- name: Atlassian Bitbucket Repositories Pipeline_Ref_Target Structure
  property_count: 0
  slug: atlassian-bitbucket-repositories-pipeline_ref_target-structure
- name: Atlassian Bitbucket Repositories Pipeline_Schedule Structure
  property_count: 0
  slug: atlassian-bitbucket-repositories-pipeline_schedule-structure
- name: Atlassian Bitbucket Repositories Pipeline_Schedule_Execution Structure
  property_count: 0
  slug: atlassian-bitbucket-repositories-pipeline_schedule_execution-structure
- name: Atlassian Bitbucket Repositories Pipeline_Schedule_Post_Request_Body Structure
  property_count: 0
  slug: atlassian-bitbucket-repositories-pipeline_schedule_post_request_body-structure
- name: Atlassian Bitbucket Repositories Pipeline_Schedule_Put_Request_Body Structure
  property_count: 0
  slug: atlassian-bitbucket-repositories-pipeline_schedule_put_request_body-structure
- name: Atlassian Bitbucket Repositories Pipeline_Selector Structure
  property_count: 0
  slug: atlassian-bitbucket-repositories-pipeline_selector-structure
- name: Atlassian Bitbucket Repositories Pipeline_Ssh_Key_Pair Structure
  property_count: 0
  slug: atlassian-bitbucket-repositories-pipeline_ssh_key_pair-structure
- name: Atlassian Bitbucket Repositories Pipeline_Ssh_Public_Key Structure
  property_count: 0
  slug: atlassian-bitbucket-repositories-pipeline_ssh_public_key-structure
- name: Atlassian Bitbucket Repositories Pipeline_State Structure
  property_count: 0
  slug: atlassian-bitbucket-repositories-pipeline_state-structure
- name: Atlassian Bitbucket Repositories Pipeline_Step Structure
  property_count: 0
  slug: atlassian-bitbucket-repositories-pipeline_step-structure
- name: Atlassian Bitbucket Repositories Pipeline_Step_State Structure
  property_count: 0
  slug: atlassian-bitbucket-repositories-pipeline_step_state-structure
- name: Atlassian Bitbucket Repositories Pipeline_Target Structure
  property_count: 0
  slug: atlassian-bitbucket-repositories-pipeline_target-structure
- name: Atlassian Bitbucket Repositories Pipeline_Trigger Structure
  property_count: 0
  slug: atlassian-bitbucket-repositories-pipeline_trigger-structure
- name: Atlassian Bitbucket Repositories Pipeline_Variable Structure
  property_count: 0
  slug: atlassian-bitbucket-repositories-pipeline_variable-structure
- name: Atlassian Bitbucket Repositories Pipelines_Config Structure
  property_count: 0
  slug: atlassian-bitbucket-repositories-pipelines_config-structure
- name: Atlassian Bitbucket Repositories Project Structure
  property_count: 0
  slug: atlassian-bitbucket-repositories-project-structure
- name: Atlassian Bitbucket Repositories Pullrequest Structure
  property_count: 0
  slug: atlassian-bitbucket-repositories-pullrequest-structure
- name: Atlassian Bitbucket Repositories Pullrequest_Comment Structure
  property_count: 0
  slug: atlassian-bitbucket-repositories-pullrequest_comment-structure
- name: Atlassian Bitbucket Repositories Pullrequest_Endpoint Structure
  property_count: 2
  slug: atlassian-bitbucket-repositories-pullrequest_endpoint-structure
- name: Atlassian Bitbucket Repositories Pullrequest_Merge_Parameters Structure
  property_count: 4
  slug: atlassian-bitbucket-repositories-pullrequest_merge_parameters-structure
- name: Atlassian Bitbucket Repositories Ref Structure
  property_count: 3
  slug: atlassian-bitbucket-repositories-ref-structure
- name: Atlassian Bitbucket Repositories Report Structure
  property_count: 0
  slug: atlassian-bitbucket-repositories-report-structure
- name: Atlassian Bitbucket Repositories Report_Annotation Structure
  property_count: 0
  slug: atlassian-bitbucket-repositories-report_annotation-structure
- name: Atlassian Bitbucket Repositories Report_Data Structure
  property_count: 3
  slug: atlassian-bitbucket-repositories-report_data-structure
- name: Atlassian Bitbucket Repositories Repository Structure
  property_count: 0
  slug: atlassian-bitbucket-repositories-repository-structure
- name: Atlassian Bitbucket Repositories Repository_Group_Permission Structure
  property_count: 3
  slug: atlassian-bitbucket-repositories-repository_group_permission-structure
- name: Atlassian Bitbucket Repositories Repository_Inheritance_State Structure
  property_count: 2
  slug: atlassian-bitbucket-repositories-repository_inheritance_state-structure
- name: Atlassian Bitbucket Repositories Repository_Permission Structure
  property_count: 2
  slug: atlassian-bitbucket-repositories-repository_permission-structure
- name: Atlassian Bitbucket Repositories Repository_User_Permission Structure
  property_count: 3
  slug: atlassian-bitbucket-repositories-repository_user_permission-structure
- name: Atlassian Bitbucket Repositories Tag Structure
  property_count: 0
  slug: atlassian-bitbucket-repositories-tag-structure
- name: Atlassian Bitbucket Repositories Task Structure
  property_count: 7
  slug: atlassian-bitbucket-repositories-task-structure
- name: Atlassian Bitbucket Repositories Team Structure
  property_count: 0
  slug: atlassian-bitbucket-repositories-team-structure
- name: Atlassian Bitbucket Repositories Team_Links Structure
  property_count: 0
  slug: atlassian-bitbucket-repositories-team_links-structure
- name: Atlassian Bitbucket Repositories Treeentry Structure
  property_count: 2
  slug: atlassian-bitbucket-repositories-treeentry-structure
- name: Atlassian Bitbucket Repositories User Structure
  property_count: 0
  slug: atlassian-bitbucket-repositories-user-structure
- name: Atlassian Bitbucket Repositories User_Links Structure
  property_count: 0
  slug: atlassian-bitbucket-repositories-user_links-structure
- name: Atlassian Bitbucket Repositories Version Structure
  property_count: 0
  slug: atlassian-bitbucket-repositories-version-structure
- name: Atlassian Bitbucket Repositories Webhook_Subscription Structure
  property_count: 0
  slug: atlassian-bitbucket-repositories-webhook_subscription-structure
- name: Atlassian Bitbucket Repositories Workspace Structure
  property_count: 0
  slug: atlassian-bitbucket-repositories-workspace-structure
- name: Atlassian Bitbucket Snippets Account Structure
  property_count: 0
  slug: atlassian-bitbucket-snippets-account-structure
- name: Atlassian Bitbucket Snippets Account_Links Structure
  property_count: 0
  slug: atlassian-bitbucket-snippets-account_links-structure
- name: Atlassian Bitbucket Snippets Base_Commit Structure
  property_count: 0
  slug: atlassian-bitbucket-snippets-base_commit-structure
- name: Atlassian Bitbucket Snippets Error Structure
  property_count: 2
  slug: atlassian-bitbucket-snippets-error-structure
- name: Atlassian Bitbucket Snippets Object Structure
  property_count: 1
  slug: atlassian-bitbucket-snippets-object-structure
- name: Atlassian Bitbucket Snippets Paginated_Accounts Structure
  property_count: 6
  slug: atlassian-bitbucket-snippets-paginated_accounts-structure
- name: Atlassian Bitbucket Snippets Paginated_Snippet_Comments Structure
  property_count: 6
  slug: atlassian-bitbucket-snippets-paginated_snippet_comments-structure
- name: Atlassian Bitbucket Snippets Paginated_Snippet_Commit Structure
  property_count: 6
  slug: atlassian-bitbucket-snippets-paginated_snippet_commit-structure
- name: Atlassian Bitbucket Snippets Paginated_Snippets Structure
  property_count: 6
  slug: atlassian-bitbucket-snippets-paginated_snippets-structure
- name: Atlassian Bitbucket Snippets Snippet Structure
  property_count: 0
  slug: atlassian-bitbucket-snippets-snippet-structure
- name: Atlassian Bitbucket Snippets Snippet_Comment Structure
  property_count: 0
  slug: atlassian-bitbucket-snippets-snippet_comment-structure
- name: Atlassian Bitbucket Snippets Snippet_Commit Structure
  property_count: 0
  slug: atlassian-bitbucket-snippets-snippet_commit-structure
- name: Atlassian Bitbucket Teams Account Structure
  property_count: 0
  slug: atlassian-bitbucket-teams-account-structure
- name: Atlassian Bitbucket Teams Account_Links Structure
  property_count: 0
  slug: atlassian-bitbucket-teams-account_links-structure
- name: Atlassian Bitbucket Teams Author Structure
  property_count: 0
  slug: atlassian-bitbucket-teams-author-structure
- name: Atlassian Bitbucket Teams Base_Commit Structure
  property_count: 0
  slug: atlassian-bitbucket-teams-base_commit-structure
- name: Atlassian Bitbucket Teams Branch Structure
  property_count: 0
  slug: atlassian-bitbucket-teams-branch-structure
- name: Atlassian Bitbucket Teams Commit Structure
  property_count: 0
  slug: atlassian-bitbucket-teams-commit-structure
- name: Atlassian Bitbucket Teams Commit_File Structure
  property_count: 4
  slug: atlassian-bitbucket-teams-commit_file-structure
- name: Atlassian Bitbucket Teams Error Structure
  property_count: 2
  slug: atlassian-bitbucket-teams-error-structure
- name: Atlassian Bitbucket Teams Link Structure
  property_count: 2
  slug: atlassian-bitbucket-teams-link-structure
- name: Atlassian Bitbucket Teams Object Structure
  property_count: 1
  slug: atlassian-bitbucket-teams-object-structure
- name: Atlassian Bitbucket Teams Paginated_Pipeline_Variables Structure
  property_count: 6
  slug: atlassian-bitbucket-teams-paginated_pipeline_variables-structure
- name: Atlassian Bitbucket Teams Participant Structure
  property_count: 0
  slug: atlassian-bitbucket-teams-participant-structure
- name: Atlassian Bitbucket Teams Pipeline_Variable Structure
  property_count: 0
  slug: atlassian-bitbucket-teams-pipeline_variable-structure
- name: Atlassian Bitbucket Teams Project Structure
  property_count: 0
  slug: atlassian-bitbucket-teams-project-structure
- name: Atlassian Bitbucket Teams Ref Structure
  property_count: 3
  slug: atlassian-bitbucket-teams-ref-structure
- name: Atlassian Bitbucket Teams Repository Structure
  property_count: 0
  slug: atlassian-bitbucket-teams-repository-structure
- name: Atlassian Bitbucket Teams Search_Code_Search_Result Structure
  property_count: 4
  slug: atlassian-bitbucket-teams-search_code_search_result-structure
- name: Atlassian Bitbucket Teams Search_Content_Match Structure
  property_count: 1
  slug: atlassian-bitbucket-teams-search_content_match-structure
- name: Atlassian Bitbucket Teams Search_Line Structure
  property_count: 2
  slug: atlassian-bitbucket-teams-search_line-structure
- name: Atlassian Bitbucket Teams Search_Result_Page Structure
  property_count: 7
  slug: atlassian-bitbucket-teams-search_result_page-structure
- name: Atlassian Bitbucket Teams Search_Segment Structure
  property_count: 2
  slug: atlassian-bitbucket-teams-search_segment-structure
- name: Atlassian Bitbucket Teams Team Structure
  property_count: 0
  slug: atlassian-bitbucket-teams-team-structure
- name: Atlassian Bitbucket Teams Team_Links Structure
  property_count: 0
  slug: atlassian-bitbucket-teams-team_links-structure
- name: Atlassian Bitbucket User Account Structure
  property_count: 0
  slug: atlassian-bitbucket-user-account-structure
- name: Atlassian Bitbucket User Account_Links Structure
  property_count: 0
  slug: atlassian-bitbucket-user-account_links-structure
- name: Atlassian Bitbucket User Application_Property Structure
  property_count: 1
  slug: atlassian-bitbucket-user-application_property-structure
- name: Atlassian Bitbucket User Author Structure
  property_count: 0
  slug: atlassian-bitbucket-user-author-structure
- name: Atlassian Bitbucket User Base_Commit Structure
  property_count: 0
  slug: atlassian-bitbucket-user-base_commit-structure
- name: Atlassian Bitbucket User Branch Structure
  property_count: 0
  slug: atlassian-bitbucket-user-branch-structure
- name: Atlassian Bitbucket User Commit Structure
  property_count: 0
  slug: atlassian-bitbucket-user-commit-structure
- name: Atlassian Bitbucket User Commit_File Structure
  property_count: 4
  slug: atlassian-bitbucket-user-commit_file-structure
- name: Atlassian Bitbucket User Error Structure
  property_count: 2
  slug: atlassian-bitbucket-user-error-structure
- name: Atlassian Bitbucket User Link Structure
  property_count: 2
  slug: atlassian-bitbucket-user-link-structure
- name: Atlassian Bitbucket User Object Structure
  property_count: 1
  slug: atlassian-bitbucket-user-object-structure
- name: Atlassian Bitbucket User Paginated_Pipeline_Variables Structure
  property_count: 6
  slug: atlassian-bitbucket-user-paginated_pipeline_variables-structure
- name: Atlassian Bitbucket User Paginated_Project_User_Permissions Structure
  property_count: 6
  slug: atlassian-bitbucket-user-paginated_project_user_permissions-structure
- name: Atlassian Bitbucket User Paginated_Repository_Permissions Structure
  property_count: 6
  slug: atlassian-bitbucket-user-paginated_repository_permissions-structure
- name: Atlassian Bitbucket User Paginated_Repository_User_Permissions Structure
  property_count: 6
  slug: atlassian-bitbucket-user-paginated_repository_user_permissions-structure
- name: Atlassian Bitbucket User Paginated_Ssh_User_Keys Structure
  property_count: 6
  slug: atlassian-bitbucket-user-paginated_ssh_user_keys-structure
- name: Atlassian Bitbucket User Paginated_Workspace_Memberships Structure
  property_count: 6
  slug: atlassian-bitbucket-user-paginated_workspace_memberships-structure
- name: Atlassian Bitbucket User Participant Structure
  property_count: 0
  slug: atlassian-bitbucket-user-participant-structure
- name: Atlassian Bitbucket User Pipeline_Variable Structure
  property_count: 0
  slug: atlassian-bitbucket-user-pipeline_variable-structure
- name: Atlassian Bitbucket User Project Structure
  property_count: 0
  slug: atlassian-bitbucket-user-project-structure
- name: Atlassian Bitbucket User Project_User_Permission Structure
  property_count: 3
  slug: atlassian-bitbucket-user-project_user_permission-structure
- name: Atlassian Bitbucket User Ref Structure
  property_count: 3
  slug: atlassian-bitbucket-user-ref-structure
- name: Atlassian Bitbucket User Repository Structure
  property_count: 0
  slug: atlassian-bitbucket-user-repository-structure
- name: Atlassian Bitbucket User Repository_Permission Structure
  property_count: 2
  slug: atlassian-bitbucket-user-repository_permission-structure
- name: Atlassian Bitbucket User Repository_User_Permission Structure
  property_count: 3
  slug: atlassian-bitbucket-user-repository_user_permission-structure
- name: Atlassian Bitbucket User Search_Code_Search_Result Structure
  property_count: 4
  slug: atlassian-bitbucket-user-search_code_search_result-structure
- name: Atlassian Bitbucket User Search_Content_Match Structure
  property_count: 1
  slug: atlassian-bitbucket-user-search_content_match-structure
- name: Atlassian Bitbucket User Search_Line Structure
  property_count: 2
  slug: atlassian-bitbucket-user-search_line-structure
- name: Atlassian Bitbucket User Search_Result_Page Structure
  property_count: 7
  slug: atlassian-bitbucket-user-search_result_page-structure
- name: Atlassian Bitbucket User Search_Segment Structure
  property_count: 2
  slug: atlassian-bitbucket-user-search_segment-structure
- name: Atlassian Bitbucket User Ssh_Account_Key Structure
  property_count: 0
  slug: atlassian-bitbucket-user-ssh_account_key-structure
- name: Atlassian Bitbucket User Ssh_Key Structure
  property_count: 0
  slug: atlassian-bitbucket-user-ssh_key-structure
- name: Atlassian Bitbucket User Team Structure
  property_count: 0
  slug: atlassian-bitbucket-user-team-structure
- name: Atlassian Bitbucket User Team_Links Structure
  property_count: 0
  slug: atlassian-bitbucket-user-team_links-structure
- name: Atlassian Bitbucket User User Structure
  property_count: 0
  slug: atlassian-bitbucket-user-user-structure
- name: Atlassian Bitbucket User User_Links Structure
  property_count: 0
  slug: atlassian-bitbucket-user-user_links-structure
- name: Atlassian Bitbucket User Workspace Structure
  property_count: 0
  slug: atlassian-bitbucket-user-workspace-structure
- name: Atlassian Bitbucket User Workspace_Membership Structure
  property_count: 0
  slug: atlassian-bitbucket-user-workspace_membership-structure
- name: Atlassian Bitbucket Workspaces Account Structure
  property_count: 0
  slug: atlassian-bitbucket-workspaces-account-structure
- name: Atlassian Bitbucket Workspaces Account_Links Structure
  property_count: 0
  slug: atlassian-bitbucket-workspaces-account_links-structure
- name: Atlassian Bitbucket Workspaces Base_Commit Structure
  property_count: 0
  slug: atlassian-bitbucket-workspaces-base_commit-structure
- name: Atlassian Bitbucket Workspaces Branch Structure
  property_count: 0
  slug: atlassian-bitbucket-workspaces-branch-structure
- name: Atlassian Bitbucket Workspaces Branching_Model_Settings Structure
  property_count: 0
  slug: atlassian-bitbucket-workspaces-branching_model_settings-structure
- name: Atlassian Bitbucket Workspaces Commit Structure
  property_count: 0
  slug: atlassian-bitbucket-workspaces-commit-structure
- name: Atlassian Bitbucket Workspaces Commit_File Structure
  property_count: 4
  slug: atlassian-bitbucket-workspaces-commit_file-structure
- name: Atlassian Bitbucket Workspaces Default_Reviewer_And_Type Structure
  property_count: 2
  slug: atlassian-bitbucket-workspaces-default_reviewer_and_type-structure
- name: Atlassian Bitbucket Workspaces Error Structure
  property_count: 2
  slug: atlassian-bitbucket-workspaces-error-structure
- name: Atlassian Bitbucket Workspaces Group Structure
  property_count: 0
  slug: atlassian-bitbucket-workspaces-group-structure
- name: Atlassian Bitbucket Workspaces Link Structure
  property_count: 2
  slug: atlassian-bitbucket-workspaces-link-structure
- name: Atlassian Bitbucket Workspaces Object Structure
  property_count: 1
  slug: atlassian-bitbucket-workspaces-object-structure
- name: Atlassian Bitbucket Workspaces Paginated_Default_Reviewer_And_Type Structure
  property_count: 6
  slug: atlassian-bitbucket-workspaces-paginated_default_reviewer_and_type-structure
- name: Atlassian Bitbucket Workspaces Paginated_Pipeline_Variables Structure
  property_count: 6
  slug: atlassian-bitbucket-workspaces-paginated_pipeline_variables-structure
- name: Atlassian Bitbucket Workspaces Paginated_Project_Deploy_Keys Structure
  property_count: 6
  slug: atlassian-bitbucket-workspaces-paginated_project_deploy_keys-structure
- name: Atlassian Bitbucket Workspaces Paginated_Project_Group_Permissions Structure
  property_count: 6
  slug: atlassian-bitbucket-workspaces-paginated_project_group_permissions-structure
- name: Atlassian Bitbucket Workspaces Paginated_Project_User_Permissions Structure
  property_count: 6
  slug: atlassian-bitbucket-workspaces-paginated_project_user_permissions-structure
- name: Atlassian Bitbucket Workspaces Paginated_Projects Structure
  property_count: 6
  slug: atlassian-bitbucket-workspaces-paginated_projects-structure
- name: Atlassian Bitbucket Workspaces Paginated_Repository_Permissions Structure
  property_count: 6
  slug: atlassian-bitbucket-workspaces-paginated_repository_permissions-structure
- name: Atlassian Bitbucket Workspaces Paginated_Webhook_Subscriptions Structure
  property_count: 6
  slug: atlassian-bitbucket-workspaces-paginated_webhook_subscriptions-structure
- name: Atlassian Bitbucket Workspaces Paginated_Workspace_Memberships Structure
  property_count: 6
  slug: atlassian-bitbucket-workspaces-paginated_workspace_memberships-structure
- name: Atlassian Bitbucket Workspaces Participant Structure
  property_count: 0
  slug: atlassian-bitbucket-workspaces-participant-structure
- name: Atlassian Bitbucket Workspaces Pipeline_Variable Structure
  property_count: 0
  slug: atlassian-bitbucket-workspaces-pipeline_variable-structure
- name: Atlassian Bitbucket Workspaces Project Structure
  property_count: 0
  slug: atlassian-bitbucket-workspaces-project-structure
- name: Atlassian Bitbucket Workspaces Project_Branching_Model Structure
  property_count: 0
  slug: atlassian-bitbucket-workspaces-project_branching_model-structure
- name: Atlassian Bitbucket Workspaces Project_Deploy_Key Structure
  property_count: 0
  slug: atlassian-bitbucket-workspaces-project_deploy_key-structure
- name: Atlassian Bitbucket Workspaces Project_Group_Permission Structure
  property_count: 3
  slug: atlassian-bitbucket-workspaces-project_group_permission-structure
- name: Atlassian Bitbucket Workspaces Project_User_Permission Structure
  property_count: 3
  slug: atlassian-bitbucket-workspaces-project_user_permission-structure
- name: Atlassian Bitbucket Workspaces Repository Structure
  property_count: 0
  slug: atlassian-bitbucket-workspaces-repository-structure
- name: Atlassian Bitbucket Workspaces Repository_Permission Structure
  property_count: 2
  slug: atlassian-bitbucket-workspaces-repository_permission-structure
- name: Atlassian Bitbucket Workspaces Search_Code_Search_Result Structure
  property_count: 4
  slug: atlassian-bitbucket-workspaces-search_code_search_result-structure
- name: Atlassian Bitbucket Workspaces Search_Content_Match Structure
  property_count: 1
  slug: atlassian-bitbucket-workspaces-search_content_match-structure
- name: Atlassian Bitbucket Workspaces Search_Line Structure
  property_count: 2
  slug: atlassian-bitbucket-workspaces-search_line-structure
- name: Atlassian Bitbucket Workspaces Search_Result_Page Structure
  property_count: 7
  slug: atlassian-bitbucket-workspaces-search_result_page-structure
- name: Atlassian Bitbucket Workspaces Search_Segment Structure
  property_count: 2
  slug: atlassian-bitbucket-workspaces-search_segment-structure
- name: Atlassian Bitbucket Workspaces Team Structure
  property_count: 0
  slug: atlassian-bitbucket-workspaces-team-structure
- name: Atlassian Bitbucket Workspaces Team_Links Structure
  property_count: 0
  slug: atlassian-bitbucket-workspaces-team_links-structure
- name: Atlassian Bitbucket Workspaces User Structure
  property_count: 0
  slug: atlassian-bitbucket-workspaces-user-structure
- name: Atlassian Bitbucket Workspaces User_Links Structure
  property_count: 0
  slug: atlassian-bitbucket-workspaces-user_links-structure
- name: Atlassian Bitbucket Workspaces Webhook_Subscription Structure
  property_count: 0
  slug: atlassian-bitbucket-workspaces-webhook_subscription-structure
- name: Atlassian Bitbucket Workspaces Workspace Structure
  property_count: 0
  slug: atlassian-bitbucket-workspaces-workspace-structure
- name: Atlassian Bitbucket Workspaces Workspace_Membership Structure
  property_count: 0
  slug: atlassian-bitbucket-workspaces-workspace_membership-structure
- name: Atlassian Confluence Audit Audit Record Array Structure
  property_count: 4
  slug: atlassian-confluence-audit-audit-record-array-structure
- name: Atlassian Confluence Audit Retention Period Structure
  property_count: 2
  slug: atlassian-confluence-audit-retention-period-structure
- name: Atlassian Confluence Content Async Id Structure
  property_count: 1
  slug: atlassian-confluence-content-async-id-structure
- name: Atlassian Confluence Content Attachment Properties Update Body Structure
  property_count: 6
  slug: atlassian-confluence-content-attachment-properties-update-body-structure
- name: Atlassian Confluence Content Available Content States Structure
  property_count: 2
  slug: atlassian-confluence-content-available-content-states-structure
- name: Atlassian Confluence Content Body Async Content Body Structure
  property_count: 8
  slug: atlassian-confluence-content-body-async-content-body-structure
- name: Atlassian Confluence Content Body Async Id Structure
  property_count: 1
  slug: atlassian-confluence-content-body-async-id-structure
- name: Atlassian Confluence Content Body Content Body Structure
  property_count: 5
  slug: atlassian-confluence-content-body-content-body-structure
- name: Atlassian Confluence Content Button Look And Feel Structure
  property_count: 2
  slug: atlassian-confluence-content-button-look-and-feel-structure
- name: Atlassian Confluence Content Container Look And Feel Structure
  property_count: 12
  slug: atlassian-confluence-content-container-look-and-feel-structure
- name: Atlassian Confluence Content Container Structure
  property_count: 0
  slug: atlassian-confluence-content-container-structure
- name: Atlassian Confluence Content Content Array Structure
  property_count: 4
  slug: atlassian-confluence-content-content-array-structure
- name: Atlassian Confluence Content Content Blueprint Draft Structure
  property_count: 6
  slug: atlassian-confluence-content-content-blueprint-draft-structure
- name: Atlassian Confluence Content Content Body Create Storage Structure
  property_count: 2
  slug: atlassian-confluence-content-content-body-create-storage-structure
- name: Atlassian Confluence Content Content Body Create Structure
  property_count: 2
  slug: atlassian-confluence-content-content-body-create-structure
- name: Atlassian Confluence Content Content Body Structure
  property_count: 5
  slug: atlassian-confluence-content-content-body-structure
- name: Atlassian Confluence Content Content Child Type Structure
  property_count: 4
  slug: atlassian-confluence-content-content-child-type-structure
- name: Atlassian Confluence Content Content Children Structure
  property_count: 1
  slug: atlassian-confluence-content-content-children-structure
- name: Atlassian Confluence Content Content History Structure
  property_count: 4
  slug: atlassian-confluence-content-content-history-structure
- name: Atlassian Confluence Content Content Id Structure
  property_count: 0
  slug: atlassian-confluence-content-content-id-structure
- name: Atlassian Confluence Content Content Look And Feel Structure
  property_count: 0
  slug: atlassian-confluence-content-content-look-and-feel-structure
- name: Atlassian Confluence Content Content Metadata Structure
  property_count: 3
  slug: atlassian-confluence-content-content-metadata-structure
- name: Atlassian Confluence Content Content Permission Request Structure
  property_count: 1
  slug: atlassian-confluence-content-content-permission-request-structure
- name: Atlassian Confluence Content Content Property Array Structure
  property_count: 4
  slug: atlassian-confluence-content-content-property-array-structure
- name: Atlassian Confluence Content Content Property Create No Key Structure
  property_count: 1
  slug: atlassian-confluence-content-content-property-create-no-key-structure
- name: Atlassian Confluence Content Content Property Create Structure
  property_count: 2
  slug: atlassian-confluence-content-content-property-create-structure
- name: Atlassian Confluence Content Content Property Structure
  property_count: 5
  slug: atlassian-confluence-content-content-property-structure
- name: Atlassian Confluence Content Content Property Update Structure
  property_count: 2
  slug: atlassian-confluence-content-content-property-update-structure
- name: Atlassian Confluence Content Content Restriction Add Or Update Array Structure
  property_count: 0
  slug: atlassian-confluence-content-content-restriction-add-or-update-array-structure
- name: Atlassian Confluence Content Content Restriction Array Structure
  property_count: 5
  slug: atlassian-confluence-content-content-restriction-array-structure
- name: Atlassian Confluence Content Content Restriction Structure
  property_count: 3
  slug: atlassian-confluence-content-content-restriction-structure
- name: Atlassian Confluence Content Content Restriction Update Structure
  property_count: 2
  slug: atlassian-confluence-content-content-restriction-update-structure
- name: Atlassian Confluence Content Content State Response Structure
  property_count: 1
  slug: atlassian-confluence-content-content-state-response-structure
- name: Atlassian Confluence Content Content State Rest Input Structure
  property_count: 3
  slug: atlassian-confluence-content-content-state-rest-input-structure
- name: Atlassian Confluence Content Content State Structure
  property_count: 3
  slug: atlassian-confluence-content-content-state-structure
- name: Atlassian Confluence Content Content Structure
  property_count: 11
  slug: atlassian-confluence-content-content-structure
- name: Atlassian Confluence Content Content Update Structure
  property_count: 6
  slug: atlassian-confluence-content-content-update-structure
- name: Atlassian Confluence Content Copy Page Hierarchy Request Structure
  property_count: 6
  slug: atlassian-confluence-content-copy-page-hierarchy-request-structure
- name: Atlassian Confluence Content Copy Page Hierarchy Title Options Structure
  property_count: 3
  slug: atlassian-confluence-content-copy-page-hierarchy-title-options-structure
- name: Atlassian Confluence Content Copy Page Request Destination Structure
  property_count: 2
  slug: atlassian-confluence-content-copy-page-request-destination-structure
- name: Atlassian Confluence Content Copy Page Request Structure
  property_count: 7
  slug: atlassian-confluence-content-copy-page-request-structure
- name: Atlassian Confluence Content Embeddable Structure
  property_count: 0
  slug: atlassian-confluence-content-embeddable-structure
- name: Atlassian Confluence Content Embedded Content Structure
  property_count: 2
  slug: atlassian-confluence-content-embedded-content-structure
- name: Atlassian Confluence Content Generic Account Id Structure
  property_count: 0
  slug: atlassian-confluence-content-generic-account-id-structure
- name: Atlassian Confluence Content Generic Links Structure
  property_count: 0
  slug: atlassian-confluence-content-generic-links-structure
- name: Atlassian Confluence Content Generic User Key Structure
  property_count: 0
  slug: atlassian-confluence-content-generic-user-key-structure
- name: Atlassian Confluence Content Generic User Name Structure
  property_count: 0
  slug: atlassian-confluence-content-generic-user-name-structure
- name: Atlassian Confluence Content Group Array Structure
  property_count: 4
  slug: atlassian-confluence-content-group-array-structure
- name: Atlassian Confluence Content Group Structure
  property_count: 3
  slug: atlassian-confluence-content-group-structure
- name: Atlassian Confluence Content Header Look And Feel Structure
  property_count: 1
  slug: atlassian-confluence-content-header-look-and-feel-structure
- name: Atlassian Confluence Content Horizontal Header Look And Feel Structure
  property_count: 1
  slug: atlassian-confluence-content-horizontal-header-look-and-feel-structure
- name: Atlassian Confluence Content Icon Structure
  property_count: 4
  slug: atlassian-confluence-content-icon-structure
- name: Atlassian Confluence Content Label Array Structure
  property_count: 4
  slug: atlassian-confluence-content-label-array-structure
- name: Atlassian Confluence Content Label Create Array Structure
  property_count: 0
  slug: atlassian-confluence-content-label-create-array-structure
- name: Atlassian Confluence Content Label Create Structure
  property_count: 2
  slug: atlassian-confluence-content-label-create-structure
- name: Atlassian Confluence Content Label Structure
  property_count: 4
  slug: atlassian-confluence-content-label-structure
- name: Atlassian Confluence Content Long Task Structure
  property_count: 3
  slug: atlassian-confluence-content-long-task-structure
- name: Atlassian Confluence Content Look And Feel Structure
  property_count: 4
  slug: atlassian-confluence-content-look-and-feel-structure
- name: Atlassian Confluence Content Macro Instance Structure
  property_count: 3
  slug: atlassian-confluence-content-macro-instance-structure
- name: Atlassian Confluence Content Menus Look And Feel Structure
  property_count: 2
  slug: atlassian-confluence-content-menus-look-and-feel-structure
- name: Atlassian Confluence Content Message Structure
  property_count: 2
  slug: atlassian-confluence-content-message-structure
- name: Atlassian Confluence Content Navigation Look And Feel Structure
  property_count: 3
  slug: atlassian-confluence-content-navigation-look-and-feel-structure
- name: Atlassian Confluence Content Operation Check Result Structure
  property_count: 2
  slug: atlassian-confluence-content-operation-check-result-structure
- name: Atlassian Confluence Content Permission Check Response Structure
  property_count: 2
  slug: atlassian-confluence-content-permission-check-response-structure
- name: Atlassian Confluence Content Permission Subject With Group Id Structure
  property_count: 2
  slug: atlassian-confluence-content-permission-subject-with-group-id-structure
- name: Atlassian Confluence Content Screen Look And Feel Structure
  property_count: 15
  slug: atlassian-confluence-content-screen-look-and-feel-structure
- name: Atlassian Confluence Content Search Field Look And Feel Structure
  property_count: 2
  slug: atlassian-confluence-content-search-field-look-and-feel-structure
- name: Atlassian Confluence Content Space Description Structure
  property_count: 3
  slug: atlassian-confluence-content-space-description-structure
- name: Atlassian Confluence Content Space Permission Structure
  property_count: 4
  slug: atlassian-confluence-content-space-permission-structure
- name: Atlassian Confluence Content Space Settings Structure
  property_count: 3
  slug: atlassian-confluence-content-space-settings-structure
- name: Atlassian Confluence Content Space Structure
  property_count: 11
  slug: atlassian-confluence-content-space-structure
- name: Atlassian Confluence Content Space Watch Array Structure
  property_count: 4
  slug: atlassian-confluence-content-space-watch-array-structure
- name: Atlassian Confluence Content Space Watch Structure
  property_count: 4
  slug: atlassian-confluence-content-space-watch-structure
- name: Atlassian Confluence Content States Async Id Structure
  property_count: 1
  slug: atlassian-confluence-content-states-async-id-structure
- name: Atlassian Confluence Content States Content State Bulk Set Task Update Structure
  property_count: 5
  slug: atlassian-confluence-content-states-content-state-bulk-set-task-update-structure
- name: Atlassian Confluence Content Super Batch Web Resources Structure
  property_count: 4
  slug: atlassian-confluence-content-super-batch-web-resources-structure
- name: Atlassian Confluence Content Theme Structure
  property_count: 3
  slug: atlassian-confluence-content-theme-structure
- name: Atlassian Confluence Content Top Navigation Look And Feel Structure
  property_count: 3
  slug: atlassian-confluence-content-top-navigation-look-and-feel-structure
- name: Atlassian Confluence Content User Array Structure
  property_count: 5
  slug: atlassian-confluence-content-user-array-structure
- name: Atlassian Confluence Content User Details Structure
  property_count: 2
  slug: atlassian-confluence-content-user-details-structure
- name: Atlassian Confluence Content User Structure
  property_count: 10
  slug: atlassian-confluence-content-user-structure
- name: Atlassian Confluence Content Users User Keys Structure
  property_count: 2
  slug: atlassian-confluence-content-users-user-keys-structure
- name: Atlassian Confluence Content Version Array Structure
  property_count: 4
  slug: atlassian-confluence-content-version-array-structure
- name: Atlassian Confluence Content Version Restore Structure
  property_count: 2
  slug: atlassian-confluence-content-version-restore-structure
- name: Atlassian Confluence Content Version Structure
  property_count: 10
  slug: atlassian-confluence-content-version-structure
- name: Atlassian Confluence Content Watch Array Structure
  property_count: 4
  slug: atlassian-confluence-content-watch-array-structure
- name: Atlassian Confluence Content Watch Structure
  property_count: 2
  slug: atlassian-confluence-content-watch-structure
- name: Atlassian Confluence Content Watch User Structure
  property_count: 10
  slug: atlassian-confluence-content-watch-user-structure
- name: Atlassian Confluence Content Web Resource Dependencies Structure
  property_count: 5
  slug: atlassian-confluence-content-web-resource-dependencies-structure
- name: Atlassian Confluence Group Group Array With Links Structure
  property_count: 5
  slug: atlassian-confluence-group-group-array-with-links-structure
- name: Atlassian Confluence Group Group Structure
  property_count: 3
  slug: atlassian-confluence-group-group-structure
- name: Atlassian Confluence Group User Array Structure
  property_count: 5
  slug: atlassian-confluence-group-user-array-structure
- name: Atlassian Confluence Inline Tasks Task Page Response Structure
  property_count: 4
  slug: atlassian-confluence-inline-tasks-task-page-response-structure
- name: Atlassian Confluence Inline Tasks Task Structure
  property_count: 14
  slug: atlassian-confluence-inline-tasks-task-structure
- name: Atlassian Confluence Longtask Long Task Status With Links Structure
  property_count: 11
  slug: atlassian-confluence-longtask-long-task-status-with-links-structure
- name: Atlassian Confluence Relation Relation Array Structure
  property_count: 4
  slug: atlassian-confluence-relation-relation-array-structure
- name: Atlassian Confluence Relation Relation Structure
  property_count: 4
  slug: atlassian-confluence-relation-relation-structure
- name: Atlassian Confluence Search Search Page Response Search Result Structure
  property_count: 8
  slug: atlassian-confluence-search-search-page-response-search-result-structure
- name: Atlassian Confluence Settings Look And Feel Selection Structure
  property_count: 2
  slug: atlassian-confluence-settings-look-and-feel-selection-structure
- name: Atlassian Confluence Settings Look And Feel Settings Structure
  property_count: 1
  slug: atlassian-confluence-settings-look-and-feel-settings-structure
- name: Atlassian Confluence Settings Look And Feel With Links Structure
  property_count: 0
  slug: atlassian-confluence-settings-look-and-feel-with-links-structure
- name: Atlassian Confluence Settings System Info Entity Structure
  property_count: 8
  slug: atlassian-confluence-settings-system-info-entity-structure
- name: Atlassian Confluence Settings Theme Array Structure
  property_count: 4
  slug: atlassian-confluence-settings-theme-array-structure
- name: Atlassian Confluence Settings Theme Structure
  property_count: 3
  slug: atlassian-confluence-settings-theme-structure
- name: Atlassian Confluence Space Content Array Structure
  property_count: 4
  slug: atlassian-confluence-space-content-array-structure
- name: Atlassian Confluence Space Content State Settings Structure
  property_count: 4
  slug: atlassian-confluence-space-content-state-settings-structure
- name: Atlassian Confluence Space Label Array Structure
  property_count: 4
  slug: atlassian-confluence-space-label-array-structure
- name: Atlassian Confluence Space Space Permission V2 Structure
  property_count: 2
  slug: atlassian-confluence-space-space-permission-v2-structure
- name: Atlassian Confluence Space Space Property Array Structure
  property_count: 4
  slug: atlassian-confluence-space-space-property-array-structure
- name: Atlassian Confluence Space Space Property Structure
  property_count: 4
  slug: atlassian-confluence-space-space-property-structure
- name: Atlassian Confluence Space Space Settings Structure
  property_count: 3
  slug: atlassian-confluence-space-space-settings-structure
- name: Atlassian Confluence Space Space Structure
  property_count: 11
  slug: atlassian-confluence-space-space-structure
- name: Atlassian Confluence Space Space Watch Array Structure
  property_count: 4
  slug: atlassian-confluence-space-space-watch-array-structure
- name: Atlassian Confluence Space Theme Structure
  property_count: 3
  slug: atlassian-confluence-space-theme-structure
- name: Atlassian Confluence Template Blueprint Template Array Structure
  property_count: 4
  slug: atlassian-confluence-template-blueprint-template-array-structure
- name: Atlassian Confluence Template Content Template Array Structure
  property_count: 4
  slug: atlassian-confluence-template-content-template-array-structure
- name: Atlassian Confluence Template Content Template Structure
  property_count: 10
  slug: atlassian-confluence-template-content-template-structure
- name: Atlassian Confluence User Account Id Email Record Array Structure
  property_count: 0
  slug: atlassian-confluence-user-account-id-email-record-array-structure
- name: Atlassian Confluence User Account Id Email Record Structure
  property_count: 2
  slug: atlassian-confluence-user-account-id-email-record-structure
- name: Atlassian Confluence User Bulk User Lookup Array Structure
  property_count: 4
  slug: atlassian-confluence-user-bulk-user-lookup-array-structure
- name: Atlassian Confluence User Group Array With Links Structure
  property_count: 5
  slug: atlassian-confluence-user-group-array-with-links-structure
- name: Atlassian Confluence User User Anonymous Structure
  property_count: 5
  slug: atlassian-confluence-user-user-anonymous-structure
- name: Atlassian Confluence User User Property Key Array Structure
  property_count: 4
  slug: atlassian-confluence-user-user-property-key-array-structure
- name: Atlassian Confluence User User Property Structure
  property_count: 5
  slug: atlassian-confluence-user-user-property-structure
- name: Atlassian Confluence User User Structure
  property_count: 10
  slug: atlassian-confluence-user-user-structure
- name: Atlassian Confluence User User Watch Structure
  property_count: 1
  slug: atlassian-confluence-user-user-watch-structure
- name: Atlassian Structure
  property_count: 0
  slug: atlassian-structure
jsonld:
- class_count: 0
  name: Atlassian Admin Context
  property_count: 0
  slug: atlassian-admin-context
- class_count: 0
  name: Atlassian Bitbucket Hook Events Context
  property_count: 0
  slug: atlassian-bitbucket-hook-events-context
- class_count: 0
  name: Atlassian Bitbucket Pull Requests Context
  property_count: 0
  slug: atlassian-bitbucket-pull-requests-context
- class_count: 0
  name: Atlassian Bitbucket Repositories Context
  property_count: 0
  slug: atlassian-bitbucket-repositories-context
- class_count: 0
  name: Atlassian Bitbucket Snippets Context
  property_count: 0
  slug: atlassian-bitbucket-snippets-context
- class_count: 0
  name: Atlassian Bitbucket Teams Context
  property_count: 0
  slug: atlassian-bitbucket-teams-context
- class_count: 0
  name: Atlassian Bitbucket User Context
  property_count: 0
  slug: atlassian-bitbucket-user-context
- class_count: 0
  name: Atlassian Bitbucket Workspaces Context
  property_count: 0
  slug: atlassian-bitbucket-workspaces-context
- class_count: 0
  name: Atlassian Confluence Audit Context
  property_count: 0
  slug: atlassian-confluence-audit-context
- class_count: 0
  name: Atlassian Confluence Content Body Context
  property_count: 0
  slug: atlassian-confluence-content-body-context
- class_count: 0
  name: Atlassian Confluence Content Context
  property_count: 0
  slug: atlassian-confluence-content-context
- class_count: 0
  name: Atlassian Confluence Content States Context
  property_count: 0
  slug: atlassian-confluence-content-states-context
- class_count: 0
  name: Atlassian Confluence Group Context
  property_count: 0
  slug: atlassian-confluence-group-context
- class_count: 0
  name: Atlassian Confluence Inline Tasks Context
  property_count: 0
  slug: atlassian-confluence-inline-tasks-context
- class_count: 0
  name: Atlassian Confluence Longtask Context
  property_count: 0
  slug: atlassian-confluence-longtask-context
- class_count: 0
  name: Atlassian Confluence Relation Context
  property_count: 0
  slug: atlassian-confluence-relation-context
- class_count: 0
  name: Atlassian Confluence Search Context
  property_count: 0
  slug: atlassian-confluence-search-context
- class_count: 0
  name: Atlassian Confluence Settings Context
  property_count: 0
  slug: atlassian-confluence-settings-context
- class_count: 0
  name: Atlassian Confluence Space Context
  property_count: 0
  slug: atlassian-confluence-space-context
- class_count: 0
  name: Atlassian Confluence Template Context
  property_count: 0
  slug: atlassian-confluence-template-context
- class_count: 0
  name: Atlassian Confluence User Context
  property_count: 0
  slug: atlassian-confluence-user-context
- class_count: 0
  name: Atlassian Context
  property_count: 10
  slug: atlassian-context
layout: provider
mcp_servers:
- description: The official Atlassian Model Context Protocol server. It is a cloud-hosted bridge between an Atlassian Cloud site and an MCP client, and Atlassian's own README lists Compass among the supported produc
  name: Atlassian Rovo MCP Server
  slug: atlassian-rovo-mcp-server
- description: ''
  name: MCP Server
  slug: mcp-server
modified: '2026-05-19'
name: Atlassian
nav: Providers
network: true
overview: 'Atlassian publishes 124 API contracts, indexed on the [APIs.io](https://apis.io/) network as 186 APIs, including Addon API, Analytics API, Announcement Banner API, and 183 more. Tagged areas include Code, Collaboration, Platform, Productivity, and Software Development.


  The Atlassian catalog on APIs.io includes 1 event-driven AsyncAPI specification, 22 JSON-LD contexts, and 3 Spectral governance rulesets.


  Atlassian''s developer surface includes pricing, documentation, authentication, developer portal, getting-started guide, changelog, support, and 76 more developer resources.'
plans:
- name: Atlassian Plans Pricing
  plan_count: 4
  slug: atlassian-plans-pricing
- name: Atlassian Price Estimates
  plan_count: 0
  slug: atlassian-price-estimates
random_paper: 0
rate_limits:
- limit_count: 3
  name: Atlassian Rate Limits
  slug: atlassian-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Atlassian — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: atlassian-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 55
  extends:
  - spectral:oas
  name: Atlassian API Rules
  rule_count: 14
  severity_counts:
    error: 6
    hint: 0
    info: 2
    warn: 6
  slug: atlassian-rules
- authorship: generated
  effective_rule_count: 57
  extends:
  - spectral:oas
  name: Atlassian API Rules
  rule_count: 16
  severity_counts:
    error: 7
    hint: 0
    info: 2
    warn: 7
  slug: atlassian-spectral-rules
scopes:
- name: Atlassian Scopes
  scope_count: 288
  slug: atlassian-scopes
  summary_line: 288 scopes · authorizationCode
score:
  band: exemplar
  composite: 80.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.62
      facet: regulatory
      mean: 15.1
      score: 45.9
      weight: 0.15
    - against: peer mean
      contribution: 9.29
      facet: upsert
      mean: 7.06
      score: 100.0
      weight: 0.1
    base: 66.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 80.89
  coverage:
    artifact_dirs: 49
    catalog_earned: 70.0
    catalog_earned_first_party: 12.0
    catalog_gap: 45.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 89.4
    contract_governance: 31.8
    contract_quality: 67.4
    developer_ergonomics: 63.4
    discoverability: 83.3
    operational_transparency: 57.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 80.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 23.1
      derived: 0
      marker_coverage: 0.0
      total: 147
    mcp: derived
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
    score: 100.0
screenshot: https://apis.io/screenshots/atlassian/atlassian-2026-06-20T172524.png
security:
- kind: authentication
  name: Atlassian Authentication
  slug: atlassian-authentication
  summary_line: apiKey/http/oauth2 · 5 schemes
- kind: domain-security
  name: Atlassian Domain Security
  slug: atlassian-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Atlassian Vulnerability Disclosure
  slug: atlassian-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Atlassian Trust Center
  slug: atlassian-trust-center
  summary_line: FedRAMP
skill_count: 4
skills:
- name: forge-app-builder
  slug: forge-app-builder
- name: forge-app-review
  slug: forge-app-review
- name: forge-connector
  slug: forge-connector
- name: forge-debugger
  slug: forge-debugger
slug: atlassian
tags:
- Code
- Collaboration
- Platform
- Productivity
- Software Development
- Atlassian
- Australia
- A2A
use_cases:
- description: Plan, track, and release software using Scrum and Kanban workflows with Jira Software boards and sprints.
  name: Agile Software Development
- description: Automate build, test, and deployment pipelines using Bitbucket Pipelines integrated with Jira for end-to-end traceability.
  name: DevOps and CI/CD
- description: Manage IT service requests, incidents, problems, and changes using Jira Service Management with SLA tracking.
  name: IT Service Management
- description: Create and organize team documentation, runbooks, and knowledge bases using Confluence spaces and templates.
  name: Knowledge Management
- description: Manage organization-wide user provisioning, access policies, and product licenses across Atlassian Cloud products.
  name: Enterprise Administration
- description: Detect, respond to, and resolve major incidents with JSM operations alerts, on-call schedules, and postmortem tracking.
  name: Incident Management
website: https://www.atlassian.com/
---
