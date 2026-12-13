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
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: full
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_server: verified
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    pagination_ratio: partial
    protected_resource_metadata: verified
    rate_limit_signal: verified
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: served
    well_known_catalog: false
  schema_version: '0.2'
  score: 64.3
  scored_at: '2026-12-12'
agentic_access:
- acting_count: 830
  human_in_the_loop: 28
  name: GitHub Agentic Access
  operation_count: 1655
  slug: github-agentic-access
  summary_line: 1655 operations · 830 acting · 28 human-in-the-loop
api_count: 8
apis:
- baseURL: https://api.github.com/
  baseurl_source: declared
  conformant_ops: 7
  description: The GitHub Gists API lets you programmatically manage gistslightweight code snippets and notesover HTTP. You can create gists (public or secret/unlisted), read individual gists, list public gists, you
  name: GitHub Gists API
  phrasing_intents:
  - id: gists/list
    intent: List my gists
    question: Which gists have I created?
  - id: gists/create
    intent: Create a gist
    question: How do I share a code snippet as a new gist?
  - id: gists/list-public
    intent: List recent public gists from everyone
    question: What public gists have people shared most recently?
  - id: gists/list-starred
    intent: List gists I've starred
    question: Which gists have I starred?
  - id: gists/get
    intent: Get a gist and its files
    question: What files and content are inside a particular gist?
  - id: gists/update
    intent: Update a gist's description or files
    question: Can I edit the files in a gist I already posted?
  - id: gists/delete
    intent: Delete a gist
    question: How do I delete a gist I no longer need?
  - id: gists/list-comments
    intent: List comments on a gist
    question: What have people commented on a gist?
  phrasing_ops: 20
  slug: github-gists-api
- baseURL: https://api.github.com/
  baseurl_source: declared
  conformant_ops: 3
  description: The GitHub Issues API lets you programmatically manage issue tracking on GitHub, enabling you to list and filter issues across repositories, create and edit issues, change their state (open/closed), a
  name: GitHub Issues API
  phrasing_intents:
  - id: issues/list
    intent: List my issues across every repository I can see
    question: What issues are assigned to me across all my repos, including organization repositories?
  - id: issues/list-for-org
    intent: List my issues in one organization
    question: Which issues in a single organization are assigned to me?
  - id: issues/list-assignees
    intent: List who can be assigned issues in a repository
    question: Who are the available assignees for issues in a repository?
  - id: issues/check-user-can-be-assigned
    intent: Check if a user can be assigned issues in a repo
    question: Does a given user have permission to be assigned issues in this repository at all?
  - id: issues/list-for-repo
    intent: List issues in a repository
    question: How do I list the open issues in one specific repository?
  - id: issues/create
    intent: Open a new issue in a repository
    question: How do I file a new issue in a repository through the API?
  - id: issues/list-comments-for-repo
    intent: List issue comments across a whole repository
    question: What comments have been left on issues and pull requests across an entire repository?
  - id: issues/get-comment
    intent: Get one issue comment by its id
    question: How can I look up a single issue comment when I only have its comment id?
  phrasing_ops: 40
  slug: github-issues-api
- baseURL: https://api.github.com/
  baseurl_source: declared
  conformant_ops: 1
  description: The GitHub Licenses API lets you programmatically discover and retrieve open source license information across GitHub. It provides endpoints to list the common licenses GitHub supports, get detailed m
  name: GitHub Licenses API
  phrasing_intents:
  - id: licenses/get-all-commonly-used
    intent: List commonly used open source licenses
    question: Which open source licenses are most commonly used on GitHub?
  - id: licenses/get
    intent: Get the details of one license
    question: What permissions, conditions and limitations does a specific license like MIT carry?
  - id: licenses/get-for-repo
    intent: Get a repository's license
    question: Which license does a particular repository use?
  phrasing_ops: 3
  slug: github-licenses-api
- baseURL: https://api.github.com/
  baseurl_source: declared
  description: The GitHub Markdown API is a REST service that converts Markdownespecially GitHub Flavored Markdowninto the same HTML GitHub renders in READMEs, issues, and pull requests, so external apps can display
  name: GitHub Markdown API
  phrasing_intents:
  - id: markdown/render
    intent: Render Markdown to HTML
    question: How do I turn Markdown into HTML the same way GitHub displays it?
  - id: markdown/render-raw
    intent: Render plain-text Markdown like a README
    question: Can I send Markdown as plain text instead of JSON and get HTML back?
  phrasing_ops: 2
  slug: github-markdown-api
- baseURL: https://api.github.com/
  baseurl_source: declared
  conformant_ops: 2
  description: Use the REST API to get meta information about GitHub, including the IP addresses of GitHub services.
  name: GitHub Meta API
  phrasing_intents:
  - id: meta/root
    intent: Discover the API's top-level resource links
    question: What resource URLs does the REST API root advertise?
  - id: meta/get
    intent: Get server meta information
    question: What meta information does my GitHub Enterprise Server instance publish about itself?
  - id: meta/get-octocat
    intent: Get the Octocat as ASCII art
    question: Can I get the Octocat drawn as ASCII art with my own message in a speech bubble?
  - id: meta/get-zen
    intent: Get a random Zen of GitHub saying
    question: What's a random line from the Zen of GitHub?
  phrasing_ops: 4
  slug: github-meta-api
- baseURL: https://api.github.com/
  baseurl_source: declared
  description: The GitHub Projects API enables developers to programmatically create and manage GitHub Projects, which are flexible tools for planning and tracking work using customizable boards, tables, and roadmap
  name: GitHub Projects API
  phrasing_intents:
  - id: listOrganizationProjects
    intent: List an organization's project boards
    question: Which classic project boards does an organization have?
  - id: getProjectCard
    intent: Get a project card
    question: What's on a specific project card, and which column is it in?
  - id: updateAnExistingProjectCard
    intent: Edit or archive a project card
    question: How do I archive a project card without deleting it?
  - id: deleteProjectCard
    intent: Delete a project card
    question: Can I permanently remove a card from a project board instead of archiving it?
  - id: moveProjectCard
    intent: Move a card within or between project columns
    question: How do I move a project card to the top or bottom of a column?
  - id: getProjectColumn
    intent: Get a project column
    question: What are the details of a specific column on a project board?
  - id: updateAnExistingProjectColumn
    intent: Rename a project column
    question: How do I rename a column on a project board?
  - id: deleteProjectColumn
    intent: Delete a project column
    question: Can I delete a whole column from a project board?
  phrasing_ops: 23
  slug: github-projects-api
- baseURL: https://api.github.com/
  baseurl_source: declared
  conformant_ops: 41
  description: The GitHub Repos API is a set of REST endpoints that let you programmatically create, read, update, and delete repositories and their resources, giving you control over a repos lifecycle and configura
  name: GitHub Repos API
  phrasing_intents:
  - id: repos/list-for-org
    intent: List an organization's repositories
    question: What repositories does my GitHub organization own?
  - id: repos/create-in-org
    intent: Create a repository in an organization
    question: How do I create a new repository under my organization rather than my personal account?
  - id: repos/get
    intent: Get a repository's details
    question: Where can I see a repository's default branch, visibility and settings?
  - id: repos/update
    intent: Update a repository's settings
    question: Can I rename a repository or change its description through the API?
  - id: repos/delete
    intent: Delete a repository
    question: How do I permanently delete a GitHub repository?
  - id: repos/list-autolinks
    intent: List a repository's autolinks
    question: Which autolink references are configured on my repository?
  - id: repos/create-autolink
    intent: Create an autolink reference
    question: How do I make ticket IDs like JIRA-123 in commits link to our tracker automatically?
  - id: repos/get-autolink
    intent: Get one autolink reference
    question: What URL template does a specific autolink use?
  phrasing_ops: 157
  slug: github-repos-api
- baseURL: https://api.github.com/
  baseurl_source: declared
  description: The GitHub Search API lets you programmatically find and filter content across GitHubincluding repositories, code, issues and pull requests, commits, users, topics, and labelsusing a powerful query la
  name: GitHub Search API
  phrasing_intents:
  - id: search/code
    intent: Search for code inside files
    question: How do I find where a function is defined across GitHub repositories?
  - id: search/commits
    intent: Search commits on default branches
    question: How can I find commits whose message mentions a bug number?
  - id: search/issues-and-pull-requests
    intent: Search issues and pull requests
    question: How do I find open issues mentioning a keyword across repositories?
  - id: search/labels
    intent: Search labels in a repository
    question: How do I find issue labels in one repository by name or description?
  - id: search/repos
    intent: Search repositories
    question: What are the most-starred repositories for a given topic or language?
  - id: search/topics
    intent: Search repository topics
    question: Which repository topics exist that relate to a keyword?
  - id: search/users
    intent: Search users
    question: How do I find GitHub users by login, name or public email?
  phrasing_ops: 7
  slug: github-search-api
- baseURL: https://api.github.com/
  baseurl_source: declared
  conformant_ops: 15
  description: The GitHub Users API (part of the REST API) lets applications read and, for the authenticated account, manage user-related data on GitHub. It can fetch public profiles for any user or the authenticate
  name: GitHub User API
  phrasing_intents:
  - id: users/get-authenticated
    intent: Get my own account profile
    question: Who am I signed in as, according to the token I'm using?
  - id: users/update-authenticated
    intent: Update my own profile
    question: Can I change my display name, bio or location on my profile through the API?
  - id: users/list-emails-for-authenticated-user
    intent: List all email addresses on my account
    question: Which email addresses are attached to my account, and which one is public?
  - id: users/add-email-for-authenticated-user
    intent: Add an email address to my account
    question: How do I add another email address to my account?
  - id: users/delete-email-for-authenticated-user
    intent: Remove an email address from my account
    question: Can I remove an old email address from my account?
  - id: users/list-followers-for-authenticated-user
    intent: List my followers
    question: Who follows me?
  - id: users/list-followed-by-authenticated-user
    intent: List the people I follow
    question: Which accounts am I following?
  - id: users/check-person-is-followed-by-authenticated
    intent: Check if I follow a user
    question: Am I already following a particular user?
  phrasing_ops: 36
  slug: github-user-api
- description: 'The GitHub Deployments API lets you create and manage deployments and deployment statuses for repositories. Deployments are requests to deploy a specific ref (branch, SHA, tag) to an environment, and '
  name: GitHub Deployments API
  slug: github-deployments-api
- baseURL: https://api.github.com
  baseurl_source: declared
  description: The GitHub Releases API lets you create, edit, and delete releases for a repository, as well as upload and manage release assets (binaries, installers, archives). Releases are based on Git tags and pr
  name: GitHub Releases API
  slug: github-releases-api
- description: The GitHub Pages API lets you manage GitHub Pages sites for repositories, including creating, updating, and deleting sites, configuring custom domains and HTTPS enforcement, and triggering and monitor
  name: GitHub Pages API
  slug: github-pages-api
- description: The GitHub Git Database API provides low-level access to Git objects (blobs, commits, refs, tags, and trees) in a repository. It lets you read and write raw Git data directly, enabling operations like
  name: GitHub Git Database API
  slug: github-git-database-api
- baseURL: https://api.github.com
  baseurl_source: declared
  conformant_ops: 8
  description: Endpoints to manage Codespaces using the REST API.
  name: GitHub Codespaces API
  phrasing_intents:
  - id: codespaces/list-in-organization
    intent: List codespaces in an organization
    question: Which codespaces does my organization have provisioned?
  - id: codespaces/set-codespaces-access
    intent: Set codespaces access for an organization
    question: How do I let only selected members use codespaces in my organization?
  - id: codespaces/set-codespaces-access-users
    intent: Grant codespaces billing to selected users
    question: How do I bill codespaces for specific organization members?
  - id: codespaces/delete-codespaces-access-users
    intent: Remove users from codespaces billing
    question: How do I stop billing codespaces for certain users?
  - id: codespaces/list-org-secrets
    intent: List organization codespaces secrets
    question: What codespaces secrets are defined at the organization level?
  - id: codespaces/get-org-public-key
    intent: Get the organization codespaces public key
    question: Where do I get the public key to encrypt a codespaces secret?
  - id: codespaces/get-org-secret
    intent: Get an organization codespaces secret
    question: Can I read an organization codespaces secret without its value?
  - id: codespaces/create-or-update-org-secret
    intent: Create or update an organization codespaces secret
    question: How do I store an encrypted secret for codespaces in my organization?
  phrasing_ops: 48
  slug: github-codespaces-api
- baseURL: https://api.github.com
  baseurl_source: declared
  conformant_ops: 4
  description: Endpoints to manage Copilot using the REST API.
  name: GitHub Copilot API
  phrasing_intents:
  - id: copilot/copilot-enterprise-one-day-usage-metrics
    intent: Download the Copilot usage report for one day
    question: Where can I download Copilot usage metrics for a single day?
  - id: copilot/copilot-enterprise-usage-metrics
    intent: Download the latest 28-day Copilot report
    question: Can I get the most recent 28-day Copilot usage report?
  - id: copilot/copilot-enterprise-repos-one-day-report
    intent: Download the per-repository Copilot report for a day
    question: Can I see Copilot pull request activity per repository for one day?
  - id: copilot/copilot-enterprise-user-teams-one-day-report
    intent: Download the user-team membership Copilot report for a day
    question: Can I get who joined Copilot teams on a specific day?
  - id: copilot/copilot-users-one-day-usage-metrics
    intent: Download the user-level Copilot report for a day
    question: Where can I get user-level Copilot usage for a single day?
  - id: copilot/copilot-users-usage-metrics
    intent: Download the latest 28-day user-level Copilot report
    question: Can I get the most recent 28-day user-level Copilot report?
  - id: copilot/get-enterprise-code-review-policy
    intent: Get the enterprise Copilot code review policy
    question: Is Copilot code review enabled across my enterprise?
  - id: copilot/set-enterprise-code-review-policy
    intent: Set the enterprise Copilot code review policy
    question: How do I turn Copilot code review on or off for the whole enterprise?
  phrasing_ops: 44
  slug: github-copilot-api
- baseURL: https://api.github.com
  baseurl_source: declared
  conformant_ops: 2
  description: Manage security advisories.
  name: GitHub Security Advisories API
  phrasing_intents:
  - id: security-advisories/list-global-advisories
    intent: List global security advisories
    question: Which GHSA advisories are published for a given ecosystem?
  - id: security-advisories/get-global-advisory
    intent: Get a global security advisory
    question: What does a particular GHSA advisory say about a vulnerability?
  - id: security-advisories/list-org-repository-advisories
    intent: List an organization's security advisories
    question: What security advisories has my organization published?
  - id: security-advisories/list-repository-advisories
    intent: List a repository's security advisories
    question: Which security advisories exist for a repository?
  - id: security-advisories/create-repository-advisory
    intent: Create a repository security advisory
    question: How do I publish a security advisory for a vulnerability in my repository?
  - id: security-advisories/create-private-vulnerability-report
    intent: Report a vulnerability privately to a repository
    question: How do I privately report a security vulnerability to a repository maintainer?
  - id: security-advisories/get-repository-advisory
    intent: Get a repository security advisory
    question: What does a specific GHSA advisory in my repository say?
  - id: security-advisories/update-repository-advisory
    intent: Update a repository security advisory
    question: How do I change the summary or description of an existing advisory?
  phrasing_ops: 14
  slug: github-security-advisories-api
- description: The GitHub Commits API lets you list, retrieve, and compare commits in a repository, as well as manage commit comments and commit statuses. It provides endpoints for viewing commit details, listing pu
  name: GitHub Commits API
  slug: github-commits-api
- description: The GitHub Deploy Keys API lets you manage deploy keys for repositories. Deploy keys are SSH keys that grant read-only or read-write access to a single repository, commonly used for automated deployme
  name: GitHub Deploy Keys API
  slug: github-deploy-keys-api
- description: The GitHub Metrics API lets you access community profile and repository statistics, including contributor activity, commit frequency, code frequency, participation data, punch card data, and community
  name: GitHub Metrics API
  slug: github-metrics-api
- baseURL: https://api.github.com
  baseurl_source: declared
  conformant_ops: 5
  description: Owner or admin management of users interactions.
  name: GitHub Interactions API
  phrasing_intents:
  - id: interactions/get-restrictions-for-org
    intent: Get an organization's interaction limits
    question: Who is allowed to interact with my organization's public repos right now?
  - id: interactions/set-restrictions-for-org
    intent: Set an organization's interaction limits
    question: How do I stop external users from opening issues in my organization?
  - id: interactions/remove-restrictions-for-org
    intent: Remove an organization's interaction limits
    question: How do I lift the interaction limit on my organization's repos?
  - id: interactions/get-pull-request-creation-cap-for-org
    intent: Get an organization's pull request cap
    question: How many open pull requests can a user have across my organization?
  - id: interactions/update-pull-request-creation-cap-for-org
    intent: Update an organization's pull request cap
    question: How do I raise the open pull request limit for my organization?
  - id: interactions/get-restrictions-for-repo
    intent: Get a repo's interaction restrictions
    question: Who is allowed to open issues in this repository?
  - id: interactions/set-restrictions-for-repo
    intent: Restrict interactions on a repo
    question: How do I limit who can open issues or pull requests in a repo?
  - id: interactions/remove-restrictions-for-repo
    intent: Remove a repo's interaction restrictions
    question: How do I lift all interaction restrictions from a repository?
  phrasing_ops: 16
  slug: github-interactions-api
- description: The GitHub Models API provides access to the GitHub Models catalog, letting you list and retrieve details about AI models available on the GitHub platform. It supports browsing model metadata includin
  name: GitHub Models API
  slug: github-models-api
- description: The GitHub GraphQL API provides a flexible query language for accessing GitHub data, allowing clients to request exactly the fields they need in a single request. It supports queries, mutations, and s
  name: GitHub GraphQL API
  slug: github-graphql-api
- baseURL: https://api.github.com
  baseurl_source: declared
  conformant_ops: 1
  description: Endpoints to manage campaigns via the REST API.
  name: GitHub Campaigns API
  phrasing_intents:
  - id: campaigns/list-org-campaigns
    intent: List an organization's security campaigns
    question: Which security campaigns exist in my organization?
  - id: campaigns/create-campaign
    intent: Create an organization security campaign
    question: How do I start a new security campaign in my organization?
  - id: campaigns/get-campaign-summary
    intent: Get an organization security campaign
    question: What are the details of a specific security campaign?
  - id: campaigns/update-campaign
    intent: Update an organization security campaign
    question: Can I change the end date of an existing campaign?
  - id: campaigns/delete-campaign
    intent: Delete an organization security campaign
    question: How do I delete a security campaign?
  phrasing_ops: 5
  slug: github-campaigns-api
- baseURL: https://api.github.com
  baseurl_source: declared
  description: Interact with GitHub Classroom.
  name: GitHub Classroom API
  phrasing_intents:
  - id: classroom/get-an-assignment
    intent: Get a Classroom assignment
    question: How do I read the details of a Classroom assignment?
  - id: classroom/list-accepted-assignments-for-an-assignment
    intent: List accepted Classroom submissions
    question: Which students have already accepted a Classroom assignment?
  - id: classroom/get-assignment-grades
    intent: Get grades for a Classroom assignment
    question: How do I get the grades for a Classroom assignment?
  - id: classroom/list-classrooms
    intent: List classrooms
    question: Which classrooms exist in my account?
  - id: classroom/get-a-classroom
    intent: Get a Classroom (closed)
    question: The classroom endpoint is closed — what is the sunset notice about?
  - id: classroom/list-assignments-for-a-classroom
    intent: List assignments in a classroom
    question: What assignments are in a classroom?
  phrasing_ops: 6
  slug: github-classroom-api
- baseURL: https://api.github.com
  baseurl_source: declared
  conformant_ops: 2
  description: Endpoints to manage Code security using the REST API.
  name: GitHub Code Security API
  phrasing_intents:
  - id: code-security/get-configurations-for-enterprise
    intent: List an enterprise's code security configurations
    question: Which code security configurations are available in my enterprise?
  - id: code-security/create-configuration-for-enterprise
    intent: Create an enterprise code security configuration
    question: How do I create a new code security configuration for my enterprise?
  - id: code-security/get-default-configurations-for-enterprise
    intent: List an enterprise's default code security configurations
    question: What default code security configurations does my enterprise have?
  - id: code-security/get-single-configuration-for-enterprise
    intent: Get an enterprise code security configuration
    question: How do I view one code security configuration in my enterprise?
  - id: code-security/update-enterprise-configuration
    intent: Update an enterprise code security configuration
    question: How do I change the settings of an existing enterprise code security configuration?
  - id: code-security/delete-configuration-for-enterprise
    intent: Delete an enterprise code security configuration
    question: How do I delete a code security configuration from my enterprise?
  - id: code-security/attach-enterprise-configuration
    intent: Attach an enterprise configuration to repositories
    question: How do I apply an enterprise code security configuration to repositories?
  - id: code-security/set-configuration-as-default-for-enterprise
    intent: Set an enterprise configuration as the default
    question: How do I make a code security configuration the default for new repositories in my enterprise?
  phrasing_ops: 20
  slug: github-code-security-api
- baseURL: https://api.github.com
  baseurl_source: declared
  description: Revoke compromised or leaked GitHub credentials.
  name: GitHub Credentials API
  phrasing_intents:
  - id: credentials/revoke
    intent: Revoke credentials exposed or left over
    question: How do I revoke a leaked personal access token?
  phrasing_ops: 1
  slug: github-credentials-api
- description: 'The GitHub Enterprise Teams API lets enterprise owners create and manage enterprise-level teams. It provides endpoints to list, create, get, update, and delete teams, manage team membership including '
  name: GitHub Enterprise Teams API
  slug: github-enterprise-teams-api
- baseURL: https://api.github.com
  baseurl_source: declared
  conformant_ops: 2
  description: Manage private registry configurations.
  name: GitHub Private Registries API
  phrasing_intents:
  - id: private-registries/list-org-private-registries
    intent: List an organization's private registries
    question: Which private registries are configured for my organization?
  - id: private-registries/create-org-private-registry
    intent: Create an organization private registry
    question: How do I add a private registry like npm or RubyGems to my organization?
  - id: private-registries/get-org-public-key
    intent: Get an organization's private registry public key
    question: Where do I get the public key to encrypt a private registry secret?
  - id: private-registries/get-org-private-registry
    intent: Get an organization private registry
    question: What URL and visibility does a specific private registry have?
  - id: private-registries/update-org-private-registry
    intent: Update an organization private registry
    question: Can I rotate the secret on an existing private registry?
  - id: private-registries/delete-org-private-registry
    intent: Delete an organization private registry
    question: How do I remove a private registry from my organization?
  phrasing_ops: 6
  slug: github-private-registries-api
- description: The GitHub Starring API lets you bookmark repositories and manage your starred list. It provides endpoints to list stargazers for a repository, list repositories starred by the authenticated user or a
  name: GitHub Starring API
  slug: github-starring-api
- description: The GitHub Watching API lets you subscribe to notifications for activity in a repository. It provides endpoints to list watchers of a repository, get and set a repository subscription, delete a subscr
  name: GitHub Watching API
  slug: github-watching-api
- baseURL: https://api.github.com
  baseurl_source: declared
  conformant_ops: 41
  description: Endpoints to manage GitHub Actions using the REST API.
  name: GitHub Actions API
  phrasing_intents:
  - id: actions/get-actions-cache-usage-for-org
    intent: Check Actions cache usage for an organization
    question: How much Actions cache storage is my organization using in total?
  - id: actions/get-actions-cache-usage-by-repo-for-org
    intent: List repos by Actions cache usage in an org
    question: Which repositories in my organization are using the most Actions cache?
  - id: actions/get-github-actions-permissions-organization
    intent: Get the Actions permissions policy for an org
    question: Which repositories in my organization are allowed to run GitHub Actions?
  - id: actions/set-github-actions-permissions-organization
    intent: Set the Actions permissions policy for an org
    question: Can I turn GitHub Actions on for only selected repositories in my organization?
  - id: actions/list-selected-repositories-enabled-github-actions-organization
    intent: List repos enabled for Actions in an org
    question: Which specific repositories have been picked to run Actions in my org?
  - id: actions/set-selected-repositories-enabled-github-actions-organization
    intent: Replace the repos enabled for Actions in an org
    question: Can I replace the whole list of repositories allowed to run Actions in my org at once?
  - id: actions/enable-selected-repository-github-actions-organization
    intent: Enable Actions for one repo in an org
    question: How do I let one more repository in my org start running GitHub Actions?
  - id: actions/disable-selected-repository-github-actions-organization
    intent: Disable Actions for one repo in an org
    question: How do I stop one repository in my org from running GitHub Actions?
  phrasing_ops: 130
  slug: github-actions-api
- baseURL: https://api.github.com
  baseurl_source: declared
  conformant_ops: 10
  description: The Activity API from GitHub — 25 operation(s) for activity.
  name: GitHub Activity API
  phrasing_intents:
  - id: activity/list-public-events
    intent: List recent public events across the server
    question: What public activity is happening across the whole GitHub instance right now?
  - id: activity/get-feeds
    intent: List the Atom feeds available to me
    question: Which Atom timeline feeds can I subscribe to as the signed-in user?
  - id: activity/list-public-events-for-repo-network
    intent: List public events for a repository's fork network
    question: What public activity is happening across a repository and all of its forks?
  - id: activity/list-notifications-for-authenticated-user
    intent: List my notifications
    question: What unread notifications do I have across all my repositories?
  - id: activity/mark-notifications-as-read
    intent: Mark all my notifications as read
    question: How do I clear every notification in my inbox at once?
  - id: activity/get-thread
    intent: Get one notification thread
    question: What is a particular notification thread about and why did I get it?
  - id: activity/mark-thread-as-read
    intent: Mark one notification thread as read
    question: Can I mark just a single notification as read without clearing the rest?
  - id: activity/get-thread-subscription-for-authenticated-user
    intent: Check my subscription to a notification thread
    question: Am I subscribed to a given notification thread, or have I ignored it?
  phrasing_ops: 31
  slug: github-activity-api
- baseURL: https://api.github.com
  baseurl_source: declared
  conformant_ops: 2
  description: The Apps API from GitHub — 23 operation(s) for apps.
  name: GitHub Apps API
  phrasing_intents:
  - id: apps/get-authenticated
    intent: Get the GitHub App I'm authenticated as
    question: Which GitHub App do my current JWT credentials belong to?
  - id: apps/create-from-manifest
    intent: Finish creating an app from a manifest
    question: How do I complete the app manifest flow after the user is redirected back with a code?
  - id: apps/get-webhook-config-for-app
    intent: View my app's webhook configuration
    question: Where is my app sending its webhook payloads?
  - id: apps/update-webhook-config-for-app
    intent: Change my app's webhook settings
    question: Can I point my app's webhook at a new URL?
  - id: apps/list-webhook-deliveries
    intent: List my app's webhook deliveries
    question: Which webhook deliveries has my app sent recently?
  - id: apps/get-webhook-delivery
    intent: Inspect one webhook delivery for my app
    question: What request and response were recorded for one of my app's webhook deliveries?
  - id: apps/redeliver-webhook-delivery
    intent: Redeliver a webhook from my app
    question: Can I resend a webhook my app already delivered once?
  - id: apps/list-installation-requests-for-authenticated-app
    intent: List pending installation requests for my app
    question: Who has asked to install my app but is still waiting for approval?
  phrasing_ops: 29
  slug: github-apps-api
- baseURL: https://api.github.com
  baseurl_source: declared
  conformant_ops: 0
  description: The GitHub Billing API lets you view billing and usage information for organizations and enterprises, including Actions minutes, Packages storage and data transfer, Codespaces usage, and shared storag
  name: GitHub Billing API
  slug: github-billing-api
- baseURL: https://api.github.com
  baseurl_source: declared
  description: 'The GitHub Checks API lets you create and manage check runs and check suites that report detailed status, annotations, and results for commits. It enables CI/CD tools and integrations to report build '
  name: GitHub Checks API
  phrasing_intents:
  - id: checks/create
    intent: Create a check run for a commit
    question: How does my app report a CI result against a specific commit?
  - id: checks/get
    intent: Get a check run
    question: What's the status and conclusion of a specific check run?
  - id: checks/update
    intent: Update or complete a check run
    question: How do I mark an in-progress check run as completed with a conclusion?
  - id: checks/list-annotations
    intent: List annotations on a check run
    question: What line-level warnings or failures did a check run annotate?
  - id: checks/rerequest-run
    intent: Re-run a single check run
    question: Can I re-run one failed check without pushing new code?
  - id: checks/create-suite
    intent: Create a check suite manually
    question: When would I need to create a check suite by hand instead of letting it happen automatically?
  - id: checks/set-suites-preferences
    intent: Change automatic check suite creation for a repo
    question: Can I stop check suites from being created automatically on every push?
  - id: checks/get-suite
    intent: Get a check suite
    question: What's the overall status and conclusion of a check suite?
  phrasing_ops: 12
  slug: github-checks-api
- baseURL: https://api.github.com
  baseurl_source: declared
  conformant_ops: 5
  description: Retrieve code scanning alerts from a repository.
  name: GitHub Code-Scanning API
  phrasing_intents:
  - id: code-scanning/list-alerts-for-org
    intent: List code scanning alerts across an organization
    question: Which repositories in our organization have critical code scanning alerts on the default branch?
  - id: code-scanning/list-alerts-for-repo
    intent: List code scanning alerts in a repository
    question: What code scanning alerts does a repository have right now?
  - id: code-scanning/get-alert
    intent: Get one code scanning alert
    question: What rule triggered a specific code scanning alert and where in the code is it?
  - id: code-scanning/update-alert
    intent: Dismiss or reopen a code scanning alert
    question: How do I dismiss a code scanning alert as a false positive?
  - id: code-scanning/list-alert-instances
    intent: List where a code scanning alert occurs
    question: On which branches and files does a single code scanning alert show up?
  - id: code-scanning/list-recent-analyses
    intent: List code scanning analyses for a repository
    question: When did code scanning last analyze my repository, and with which tool?
  - id: code-scanning/get-analysis
    intent: Get one code scanning analysis
    question: What did a single code scanning analysis find, and can I download it as SARIF?
  - id: code-scanning/delete-analysis
    intent: Delete a code scanning analysis
    question: Can I delete a bad code scanning analysis that was uploaded by mistake?
  phrasing_ops: 12
  slug: github-code-scanning-api
- baseURL: https://api.github.com
  baseurl_source: declared
  conformant_ops: 2
  description: The Codes-Of-Conduct API from GitHub — 2 operation(s) for codes-of-conduct.
  name: GitHub Codes-Of-Conduct API
  phrasing_intents:
  - id: codes-of-conduct/get-all-codes-of-conduct
    intent: List all available codes of conduct
    question: Which codes of conduct does GitHub offer for projects?
  - id: codes-of-conduct/get-conduct-code
    intent: Get a single code of conduct by key
    question: What does the full text of the Contributor Covenant code of conduct say?
  phrasing_ops: 2
  slug: github-codes-of-conduct-api
- baseURL: https://api.github.com
  baseurl_source: declared
  conformant_ops: 6
  description: Endpoints to manage Dependabot.
  name: GitHub Dependabot API
  phrasing_intents:
  - id: dependabot/list-alerts-for-enterprise
    intent: List Dependabot alerts across an enterprise
    question: Which vulnerable dependencies are open across every repo in our enterprise?
  - id: dependabot/list-alerts-for-org
    intent: List Dependabot alerts for an organization
    question: What Dependabot security alerts are open across my organization's repos?
  - id: dependabot/list-org-secrets
    intent: List an organization's Dependabot secrets
    question: What Dependabot secrets has my organization defined?
  - id: dependabot/get-org-public-key
    intent: Get the org key for encrypting Dependabot secrets
    question: Which public key do I encrypt an organization Dependabot secret with?
  - id: dependabot/get-org-secret
    intent: Get one organization Dependabot secret
    question: When was an org Dependabot secret last updated and who can use it?
  - id: dependabot/create-or-update-org-secret
    intent: Create or update an org Dependabot secret
    question: How do I add a private registry token as a Dependabot secret for my whole org?
  - id: dependabot/delete-org-secret
    intent: Delete an organization Dependabot secret
    question: How can I remove an organization-level Dependabot secret?
  - id: dependabot/list-selected-repos-for-org-secret
    intent: List repos allowed to use an org Dependabot secret
    question: Which repositories can use an org Dependabot secret set to selected visibility?
  phrasing_ops: 19
  slug: github-dependabot-api
- baseURL: https://api.github.com
  baseurl_source: declared
  description: The GitHub Dependency Graph API lets you view and submit dependency information for a repository. It provides endpoints to export the software bill of materials (SBOM) for a repository and to submit d
  name: GitHub Dependency Graph API
  phrasing_intents:
  - id: dependency-graph/diff-range
    intent: Compare dependency changes between two commits
    question: Which dependencies were added or removed between two commits in my repo?
  - id: dependency-graph/export-sbom
    intent: Export a repository's SBOM
    question: How do I get a software bill of materials for my GitHub repository?
  - id: dependency-graph/create-repository-snapshot
    intent: Submit a dependency snapshot for a repository
    question: How do I submit dependencies my build detected to the dependency graph?
  phrasing_ops: 3
  slug: github-dependency-graph-api
- baseURL: https://api.github.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Emojis API from GitHub — 1 operation(s) for emojis.
  name: GitHub Emojis API
  phrasing_intents:
  - id: emojis/get
    intent: List the emojis available to use
    question: Which emoji shortcodes can I use in issues and comments on my Enterprise Server?
  phrasing_ops: 1
  slug: github-emojis-api
- baseURL: https://api.github.com
  baseurl_source: declared
  description: Raw Git functionality.
  name: GitHub Git API
  phrasing_intents:
  - id: git/create-blob
    intent: Create a Git blob in a repository
    question: How do I upload raw file content as a Git blob without cloning the repo?
  - id: git/get-blob
    intent: Get a Git blob by its SHA
    question: How can I read a file's contents from the Git database by its blob SHA?
  - id: git/create-commit
    intent: Create a Git commit object
    question: How do I create a commit directly through the Git database from a tree SHA?
  - id: git/get-commit
    intent: Get a Git commit object by SHA
    question: How do I look up the raw Git commit object, including its tree and parents, for a SHA?
  - id: git/list-matching-refs
    intent: List Git references matching a prefix
    question: How do I find all branches whose names start with feature/?
  - id: git/get-ref
    intent: Get a single Git reference
    question: What commit SHA does a specific branch point to right now?
  - id: git/create-ref
    intent: Create a branch or tag reference
    question: How do I create a new branch from a commit SHA through the API?
  - id: git/update-ref
    intent: Move a reference to a new commit
    question: How do I point an existing branch at a different commit?
  phrasing_ops: 13
  slug: github-git-api
- baseURL: https://api.github.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Gitignore API from GitHub — 2 operation(s) for gitignore.
  name: GitHub Gitignore API
  phrasing_intents:
  - id: gitignore/get-all-templates
    intent: List available gitignore templates
    question: Which .gitignore templates can I choose from when creating a GitHub repository?
  - id: gitignore/get-template
    intent: Get the contents of a gitignore template
    question: What does the Python .gitignore template actually contain?
  phrasing_ops: 2
  slug: github-gitignore-api
- baseURL: https://api.github.com
  baseurl_source: declared
  conformant_ops: 2
  description: The GitHub Migrations API lets you migrate data to and from GitHub. It supports organization migrations that export repositories and metadata as downloadable archives, source imports that convert repo
  name: GitHub Migrations API
  phrasing_intents:
  - id: migrations/list-for-org
    intent: List an organization's recent migrations
    question: What migrations have been run for my organization recently, exports and imports alike?
  - id: migrations/start-for-org
    intent: Start an organization migration export
    question: How do I export several of my organization's repositories into a migration archive?
  - id: migrations/get-status-for-org
    intent: Check an organization migration's status
    question: Has my organization's migration export finished yet, or is it still exporting?
  - id: migrations/download-archive-for-org
    intent: Download an organization migration archive
    question: Where do I download the archive once my organization migration is exported?
  - id: migrations/delete-archive-for-org
    intent: Delete an organization migration archive
    question: Can I delete an organization migration archive before the seven-day automatic cleanup?
  - id: migrations/unlock-repo-for-org
    intent: Unlock a repository locked for migration
    question: My repository is still locked after an organization migration; how do I unlock it?
  - id: migrations/list-repos-for-org
    intent: List repositories in an organization migration
    question: Which repositories are included in a given organization migration?
  - id: migrations/list-for-authenticated-user
    intent: List my user migrations
    question: What personal account migrations have I started?
  phrasing_ops: 11
  slug: github-migrations-api
- baseURL: https://api.github.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Oidc API from GitHub — 1 operation(s) for oidc.
  name: GitHub Oidc API
  phrasing_intents:
  - id: oidc/get-oidc-custom-sub-template-for-org
    intent: Get an org's OIDC subject claim template
    question: Which claim keys make up the OIDC subject claim for my organization's Actions tokens?
  - id: oidc/update-oidc-custom-sub-template-for-org
    intent: Set an org's OIDC subject claim template
    question: Can I change which claims go into the OIDC subject claim for my org's workflows?
  phrasing_ops: 2
  slug: github-oidc-api
- baseURL: https://api.github.com
  baseurl_source: declared
  conformant_ops: 22
  description: The Orgs API from GitHub — 30 operation(s) for orgs.
  name: GitHub Orgs API
  phrasing_intents:
  - id: orgs/list
    intent: List every organization on the server
    question: Can I get a list of all organizations on our GitHub Enterprise Server in the order they were created?
  - id: orgs/get
    intent: Get an organization's profile and settings
    question: What details can I pull about a GitHub organization, like its plan, billing email and settings?
  - id: orgs/update
    intent: Update an organization's profile and settings
    question: How do I change the billing email or public profile details of an organization?
  - id: orgs/delete
    intent: Delete an organization and all its repositories
    question: What happens to the repositories when I delete a whole organization?
  - id: orgs/list-webhooks
    intent: List an organization's webhooks
    question: Which webhooks are configured at the organization level?
  - id: orgs/create-webhook
    intent: Create an organization webhook
    question: How do I get notified at my own URL whenever something happens across my organization?
  - id: orgs/get-webhook
    intent: Get an organization webhook
    question: Which events is a specific organization webhook subscribed to, and is it active?
  - id: orgs/update-webhook
    intent: Update an organization webhook's events or status
    question: Can I pause an organization webhook without deleting it?
  phrasing_ops: 38
  slug: github-orgs-api
- baseURL: https://api.github.com
  baseurl_source: declared
  description: The GitHub Packages API lets you manage packages and package versions in GitHub Packages, a software package hosting service that supports npm, Maven, Gradle, RubyGems, NuGet, Docker, and other packag
  name: GitHub Packages API
  phrasing_intents:
  - id: packages/list-docker-migration-conflicting-packages-for-organization
    intent: List an org's packages that conflicted in Docker migration
    question: Which of our organization's packages ran into a conflict when migrating from the Docker registry?
  - id: packages/list-packages-for-organization
    intent: List an organization's packages
    question: What npm, Maven or container packages does our organization publish?
  - id: packages/get-package-for-organization
    intent: Get one package owned by an organization
    question: What are the details of a specific package our organization publishes, like visibility and version count?
  - id: packages/delete-package-for-org
    intent: Delete an entire organization package
    question: How do I delete a whole package, every version, from our organization?
  - id: packages/restore-package-for-org
    intent: Restore a deleted organization package
    question: Can I bring back a package our organization deleted a couple of weeks ago?
  - id: packages/get-all-package-versions-for-package-owned-by-org
    intent: List versions of an organization package
    question: Which versions of an organization's package have been published?
  - id: packages/get-package-version-for-organization
    intent: Get one version of an organization package
    question: What are the details of one specific version of an org package, like its tags and creation date?
  - id: packages/delete-package-version-for-org
    intent: Delete one version of an organization package
    question: Can I delete just one bad version of an org package and keep the rest?
  phrasing_ops: 27
  slug: github-packages-api
- baseURL: https://api.github.com
  baseurl_source: declared
  conformant_ops: 3
  description: Interact with GitHub Pull Requests.
  name: GitHub Pulls API
  phrasing_intents:
  - id: pulls/list
    intent: List pull requests in a repository
    question: What pull requests are open in a repository right now?
  - id: pulls/create
    intent: Open a pull request
    question: How do I open a pull request from my feature branch into main?
  - id: pulls/list-review-comments-for-repo
    intent: List review comments across all PRs in a repo
    question: What line-level code review comments have been left across every pull request in a repository?
  - id: pulls/get-review-comment
    intent: Get one pull request review comment
    question: What does a specific inline review comment on a pull request diff say?
  - id: pulls/update-review-comment
    intent: Edit a pull request review comment
    question: Can I edit the text of an inline review comment on a pull request?
  - id: pulls/delete-review-comment
    intent: Delete a pull request review comment
    question: Can I delete an inline code review comment I left on a pull request diff?
  - id: pulls/get
    intent: Get a pull request by number
    question: What's the status, branches and mergeability of a specific pull request?
  - id: pulls/update
    intent: Edit, close or retarget a pull request
    question: Can I change the base branch a pull request merges into?
  phrasing_ops: 27
  slug: github-pulls-api
- baseURL: https://api.github.com
  baseurl_source: declared
  conformant_ops: 1
  description: Check your current rate limit status
  name: GitHub Rate-Limit API
  phrasing_intents:
  - id: rate-limit/get
    intent: Check my remaining API rate limit
    question: How many API requests do I have left before I get rate limited?
  phrasing_ops: 1
  slug: github-rate-limit-api
- baseURL: https://api.github.com
  baseurl_source: declared
  description: 'The GitHub Reactions API lets you create, list, and delete emoji reactions on issues, pull requests, issue comments, pull request review comments, commit comments, release assets, and team discussion '
  name: GitHub Reactions API
  phrasing_intents:
  - id: reactions/list-for-commit-comment
    intent: List reactions on a commit comment
    question: What reactions has a comment on a commit gotten?
  - id: reactions/create-for-commit-comment
    intent: React to a commit comment
    question: How do I add an emoji reaction to a comment on a commit?
  - id: reactions/delete-for-commit-comment
    intent: Remove a reaction from a commit comment
    question: Can I remove a reaction I added to a commit comment?
  - id: reactions/list-for-issue-comment
    intent: List reactions on an issue comment
    question: How many people reacted to a specific comment on an issue?
  - id: reactions/create-for-issue-comment
    intent: React to an issue comment
    question: How do I thumbs-up someone's comment on an issue?
  - id: reactions/delete-for-issue-comment
    intent: Remove a reaction from an issue comment
    question: Can I retract my emoji on someone's issue comment?
  - id: reactions/list-for-issue
    intent: List reactions on an issue
    question: How many thumbs-up votes does an issue have?
  - id: reactions/create-for-issue
    intent: React to an issue
    question: Can I upvote an issue with a reaction through the API?
  phrasing_ops: 15
  slug: github-reactions-api
- baseURL: https://api.github.com
  baseurl_source: declared
  conformant_ops: 3
  description: The GitHub Secret Scanning API lets you retrieve and manage secret scanning alerts for repositories, organizations, and enterprises. Secret scanning detects tokens, keys, and other credentials acciden
  name: GitHub Secret Scanning API
  phrasing_intents:
  - id: secret-scanning/list-alerts-for-org
    intent: List leaked-secret alerts across an organization
    question: Which repositories in our organization have exposed credentials that are still open?
  - id: secret-scanning/list-alerts-for-repo
    intent: List leaked-secret alerts in a repository
    question: Has anyone committed an API key or token to this repository?
  - id: secret-scanning/get-alert
    intent: Get one secret scanning alert
    question: What kind of secret triggered a specific alert, and has it been resolved?
  - id: secret-scanning/update-alert
    intent: Resolve or reopen a secret scanning alert
    question: How do I close a secret scanning alert after I've rotated the leaked credential?
  - id: secret-scanning/list-locations-for-alert
    intent: List where a leaked secret was found
    question: In which files and commits was a leaked secret found?
  phrasing_ops: 5
  slug: github-secret-scanning-api
- baseURL: https://api.github.com
  baseurl_source: declared
  conformant_ops: 2
  description: Interact with GitHub Teams.
  name: GitHub Teams API
  phrasing_intents:
  - id: listTeamProjects
    intent: List a team's projects
    question: Which organization projects does a team have access to?
  - id: checkTeamPermissionsForProject
    intent: Check a team's permission on a project
    question: Does my team have read, write or admin access to a given project?
  - id: addOrUpdateTeamProjectPermissions
    intent: Grant a team access to a project
    question: How do I give a team access to an organization project?
  - id: removeProjectFromTeam
    intent: Remove a project from a team
    question: How can I take a project away from a team?
  - id: listTeamProjectsLegacy
    intent: List team projects by team ID (legacy)
    question: Can I list a team's projects with only its numeric team ID?
  - id: checkTeamPermissionsForProjectLegacy
    intent: Check team project access by team ID (legacy)
    question: Can I check a team's project permission via the numeric team ID route?
  - id: addOrUpdateTeamProjectPermissionsLegacy
    intent: Grant a team project access by team ID (legacy)
    question: Can I add a project to a team through the numeric team ID route?
  - id: removeProjectFromTeamLegacy
    intent: Remove a project from a team by ID (legacy)
    question: Can I remove a project from a team via the numeric team ID route?
  phrasing_ops: 38
  slug: github-teams-api
- baseURL: https://api.github.com
  baseurl_source: declared
  conformant_ops: 1
  description: Endpoints to manage and interact with agent automations.
  name: GitHub Agent Automations API
  phrasing_intents:
  - id: agent-automations/list-automations
    intent: List my agent automations
    question: Which agent automations have I created across all my repositories?
  - id: agent-automations/list-repo-automations
    intent: List automations in a repository
    question: What agent automations exist in a particular repository?
  - id: agent-automations/create-repo-automation
    intent: Create an agent automation in a repository
    question: How do I create a personal agent automation in a repository?
  - id: agent-automations/list-available-repo-automation-tools
    intent: List tools available to automations in a repo
    question: Which tools can agent automations use in a repository?
  - id: agent-automations/list-available-repo-automation-triggers
    intent: List triggers available to automations in a repo
    question: What event triggers can agent automations in a repository be set up with?
  - id: agent-automations/get-repo-automation
    intent: Get an agent automation
    question: How do I view the configuration of one agent automation?
  - id: agent-automations/edit-repo-automation
    intent: Update an agent automation
    question: How do I change the prompt or triggers of an existing automation?
  - id: agent-automations/delete-repo-automation
    intent: Delete an agent automation
    question: How do I delete an agent automation from a repository?
  phrasing_ops: 12
  slug: github-agent-automations-api
- baseURL: https://api.github.com
  baseurl_source: declared
  conformant_ops: 2
  description: Endpoints to manage and interact with agent tasks.
  name: GitHub Agent Tasks API
  phrasing_intents:
  - id: agent-tasks/list-tasks-for-repo
    intent: List Copilot agent tasks in a repo
    question: Which Copilot agent tasks have been run in a specific repository?
  - id: agent-tasks/create-task-in-repo
    intent: Start a Copilot agent task in a repo
    question: How do I ask Copilot to write code for my repository?
  - id: agent-tasks/get-task-by-repo-and-id
    intent: Get a Copilot agent task in a repo
    question: What is the status of one agent task in a repository?
  - id: agent-tasks/list-tasks
    intent: List my Copilot agent tasks
    question: What agent tasks have I started across all my repositories?
  - id: agent-tasks/get-task-by-id
    intent: Get a Copilot agent task by ID
    question: How do I see the sessions of one agent task?
  phrasing_ops: 5
  slug: github-agent-tasks-api
- baseURL: https://api.github.com
  baseurl_source: declared
  conformant_ops: 8
  description: Endpoints for Agents secrets and variables.
  name: GitHub Agents API
  phrasing_intents:
  - id: agents/list-org-secrets
    intent: List an organization's agent secrets
    question: Which agent secrets are configured in my GitHub organization?
  - id: agents/get-org-public-key
    intent: Get an organization's public key for agent secrets
    question: How do I get the public key needed to encrypt an organization agent secret?
  - id: agents/get-org-secret
    intent: Get an organization agent secret
    question: What is the encrypted value of a specific organization agent secret?
  - id: agents/create-or-update-org-secret
    intent: Create or update an organization agent secret
    question: How do I set an encrypted agent secret for my organization?
  - id: agents/delete-org-secret
    intent: Delete an organization agent secret
    question: How do I delete an organization agent secret?
  - id: agents/list-selected-repos-for-org-secret
    intent: List repositories with an organization secret
    question: Which repositories have access to a given organization agent secret?
  - id: agents/set-selected-repos-for-org-secret
    intent: Set repositories for an organization secret
    question: How do I restrict an organization agent secret to specific repositories?
  - id: agents/add-selected-repo-to-org-secret
    intent: Add a repository to an organization secret
    question: How do I give one more repository access to an organization agent secret?
  phrasing_ops: 30
  slug: github-agents-api
- baseURL: https://api.github.com
  baseurl_source: declared
  conformant_ops: 1
  description: Insights into reliability, maintainability, and efficiency of your codebase.
  name: GitHub Code Quality API
  phrasing_intents:
  - id: code-quality/list-findings-for-repo
    intent: List code quality findings in a repo
    question: Which code quality findings exist in my repository?
  - id: code-quality/get-finding
    intent: Get one code quality finding
    question: What does a specific code quality finding report?
  - id: code-quality/get-setup
    intent: Get a repository's code quality setup
    question: What code quality setup is configured for my repository?
  - id: code-quality/update-setup
    intent: Update a repository's code quality setup
    question: How do I change the languages code quality analyzes in a repo?
  phrasing_ops: 4
  slug: github-code-quality-api
- baseURL: https://api.github.com
  baseurl_source: declared
  conformant_ops: 2
  description: Endpoints to manage Copilot Spaces using the REST API.
  name: GitHub Copilot Spaces API
  phrasing_intents:
  - id: copilot-spaces/list-for-org
    intent: List an organization's Copilot Spaces
    question: Which Copilot Spaces does my organization own?
  - id: copilot-spaces/create-for-org
    intent: Create an organization Copilot Space
    question: How do I create a shared Copilot Space for my organization?
  - id: copilot-spaces/get-for-org
    intent: Get an organization Copilot Space
    question: What are the details of a specific organization Copilot Space?
  - id: copilot-spaces/update-for-org
    intent: Update a Copilot Space in an organization
    question: How do I change the base role on an organization-owned Copilot Space?
  - id: copilot-spaces/delete-for-org
    intent: Delete an organization Copilot Space
    question: How do I permanently delete an organization Copilot Space?
  - id: copilot-spaces/list-collaborators-for-org
    intent: List collaborators on an organization Copilot Space
    question: Who has access to a specific organization Copilot Space?
  - id: copilot-spaces/add-collaborator-for-org
    intent: Add a user or team to an organization Copilot Space
    question: How do I give a team admin access to an organization-owned Copilot Space?
  - id: copilot-spaces/update-collaborator-for-org
    intent: Change a collaborator's role on an org Copilot Space
    question: Can I demote a team already in an organization Copilot Space?
  phrasing_ops: 28
  slug: github-copilot-spaces-api
- baseURL: https://api.github.com
  baseurl_source: declared
  description: Manage hosted compute networking resources.
  name: GitHub Hosted Compute API
  phrasing_intents:
  - id: hosted-compute/list-network-configurations-for-org
    intent: List hosted compute network configurations
    question: Which hosted compute network configurations are set up in my organization?
  - id: hosted-compute/create-network-configuration-for-org
    intent: Create a hosted compute network configuration
    question: How do I create a hosted compute network configuration for my organization?
  - id: hosted-compute/get-network-configuration-for-org
    intent: Get a hosted compute network configuration
    question: What compute service and network settings does a specific hosted compute network configuration use?
  - id: hosted-compute/update-network-configuration-for-org
    intent: Update a hosted compute network configuration
    question: How do I change the network settings on an existing hosted compute network configuration?
  - id: hosted-compute/delete-network-configuration-from-org
    intent: Delete a hosted compute network configuration
    question: How do I remove a hosted compute network configuration from my organization?
  - id: hosted-compute/get-network-settings-for-org
    intent: Get a hosted compute network settings resource
    question: What settings are applied to a hosted compute network settings resource?
  phrasing_ops: 6
  slug: github-hosted-compute-api
- baseURL: https://api.github.com
  baseurl_source: declared
  description: Interact with GitHub Merge Queues.
  name: GitHub Merge Queue API
  slug: github-merge-queue-api
- baseURL: https://api.github.com
  baseurl_source: declared
  description: Endpoints to manage Agent Merge enrollment for pull requests.
  name: GitHub Agent Merge API
  phrasing_intents:
  - id: agent-merge/get-agent-merge-enrollment
    intent: Get a pull request's Agent Merge config
    question: Is Agent Merge enabled on a pull request?
  - id: agent-merge/put-agent-merge-enrollment
    intent: Set Agent Merge allowed actions on a PR
    question: How do I let Copilot commit changes on a pull request?
  - id: agent-merge/delete-agent-merge-enrollment
    intent: Disable Agent Merge on a pull request
    question: How do I turn off Agent Merge on a pull request?
  phrasing_ops: 3
  slug: github-agent-merge-api
- baseURL: https://api.github.com/
  baseurl_source: declared
  description: The Applications API from GitHub, for applications.
  name: GitHub Applications API
  slug: github-applications-api
- baseURL: https://api.github.com/
  baseurl_source: declared
  description: The Attribute API from GitHub, for attribute.
  name: GitHub Attribute API
  slug: github-attribute-api
- baseURL: https://api.github.com/
  baseurl_source: declared
  description: The Authorization API from GitHub, for authorization.
  name: GitHub Authorization API
  slug: github-authorization-api
- baseURL: https://api.github.com/
  baseurl_source: declared
  description: The Card API from GitHub, for card.
  name: GitHub Card API
  slug: github-card-api
- baseURL: https://api.github.com/
  baseurl_source: declared
  description: The Cards API from GitHub, for cards.
  name: GitHub Cards API
  slug: github-cards-api
- baseURL: https://api.github.com/
  baseurl_source: declared
  description: The Collaborators API from GitHub, for collaborators.
  name: GitHub Collaborators API
  slug: github-collaborators-api
- baseURL: https://api.github.com/
  baseurl_source: declared
  description: The Column API from GitHub, for column.
  name: GitHub Column API
  slug: github-column-api
- baseURL: https://api.github.com/
  baseurl_source: declared
  description: The Columns API from GitHub, for columns.
  name: GitHub Columns API
  slug: github-columns-api
- baseURL: https://api.github.com/
  baseurl_source: declared
  description: The Configuration API from GitHub, for configuration.
  name: GitHub Configuration API
  slug: github-configuration-api
- baseURL: https://api.github.com/
  baseurl_source: declared
  description: The Disables API from GitHub, for disables.
  name: GitHub Disables API
  slug: github-disables-api
- baseURL: https://api.github.com/
  baseurl_source: declared
  description: Enterprise Administration
  name: GitHub Enterprise Admin API
  phrasing_intents:
  - id: enterprise-admin/list-global-webhooks
    intent: List global webhooks on the instance
    question: Which global webhooks are configured on our GitHub Enterprise Server instance?
  - id: enterprise-admin/create-global-webhook
    intent: Create a global webhook
    question: How do I set up an instance-wide webhook that fires on user and organization events?
  - id: enterprise-admin/get-global-webhook
    intent: Get a global webhook's details
    question: What events and delivery URL is a particular global webhook configured with?
  - id: enterprise-admin/update-global-webhook
    intent: Update a global webhook
    question: How do I change which events an existing global webhook listens to?
  - id: enterprise-admin/delete-global-webhook
    intent: Delete a global webhook
    question: How do I remove an instance-wide webhook we no longer use?
  - id: enterprise-admin/ping-global-webhook
    intent: Send a test ping to a global webhook
    question: How can I test that a global webhook's endpoint is receiving deliveries?
  - id: enterprise-admin/list-public-keys
    intent: List SSH public keys across the instance
    question: Which user SSH public keys exist on our enterprise instance?
  - id: enterprise-admin/delete-public-key
    intent: Delete a user's SSH public key
    question: As a site admin, how do I revoke a compromised SSH public key for a user?
  phrasing_ops: 94
  slug: github-enterprise-admin-api
- baseURL: https://api.github.com/
  baseurl_source: declared
  description: The Enterprise API from GitHub, for enterprise.
  name: GitHub Enterprise API
  slug: github-enterprise-api
- baseURL: https://api.github.com/
  baseurl_source: declared
  description: The Fingerprint API from GitHub, for fingerprint.
  name: GitHub Fingerprint API
  slug: github-fingerprint-api
- baseURL: https://api.github.com/
  baseurl_source: declared
  description: The Groups API from GitHub, for groups.
  name: GitHub Groups API
  slug: github-groups-api
- baseURL: https://api.github.com/
  baseurl_source: declared
  description: The Identities API from GitHub, for identities.
  name: GitHub Identities API
  slug: github-identities-api
- baseURL: https://api.github.com/
  baseurl_source: declared
  description: The Impersonation API from GitHub, for impersonation.
  name: GitHub Impersonation API
  slug: github-impersonation-api
- baseURL: https://api.github.com/
  baseurl_source: declared
  description: The Information API from GitHub, for information.
  name: GitHub Information API
  slug: github-information-api
- baseURL: https://api.github.com/
  baseurl_source: declared
  description: The Keys API from GitHub, for keys.
  name: GitHub Keys API
  slug: github-keys-api
- baseURL: https://api.github.com/
  baseurl_source: declared
  description: The Legacy API from GitHub, for legacy.
  name: GitHub Legacy API
  slug: github-legacy-api
- baseURL: https://api.github.com/
  baseurl_source: declared
  description: The Move API from GitHub, for move.
  name: GitHub Move API
  slug: github-move-api
- baseURL: https://api.github.com/
  baseurl_source: declared
  description: The Node API from GitHub, for node.
  name: GitHub Node API
  slug: github-node-api
- baseURL: https://api.github.com/
  baseurl_source: declared
  description: The Nodes API from GitHub, for nodes.
  name: GitHub Nodes API
  slug: github-nodes-api
- baseURL: https://github.com
  baseurl_source: declared
  description: The OAuth API from GitHub, for oauth.
  name: GitHub OAuth API
  slug: github-oauth-api
- baseURL: https://api.github.com/
  baseurl_source: declared
  description: OAuth Authorizations API
  name: GitHub OAuth Authorizations API
  phrasing_intents:
  - id: oauth-authorizations/list-grants
    intent: List the OAuth apps I've granted access
    question: Which OAuth applications have I granted access to my account?
  - id: oauth-authorizations/get-grant
    intent: Get one OAuth grant
    question: What scopes did I grant a particular OAuth app?
  - id: oauth-authorizations/delete-grant
    intent: Revoke an OAuth grant and its tokens
    question: How do I cut off an OAuth app's access to my account entirely?
  phrasing_ops: 3
  slug: github-oauth-authorizations-api
- baseURL: https://api.github.com/
  baseurl_source: declared
  description: The Organizations API from GitHub, for organizations.
  name: GitHub Organizations API
  slug: github-organizations-api
- baseURL: https://api.github.com/
  baseurl_source: declared
  description: The Permission API from GitHub, for permission.
  name: GitHub Permission API
  slug: github-permission-api
- baseURL: https://api.github.com/
  baseurl_source: declared
  description: The Permissions API from GitHub, for permissions.
  name: GitHub Permissions API
  slug: github-permissions-api
- baseURL: https://api.github.com/
  baseurl_source: declared
  description: The Project API from GitHub, for project.
  name: GitHub Project API
  slug: github-project-api
- baseURL: https://api.github.com/
  baseurl_source: declared
  description: The Provision API from GitHub, for provision.
  name: GitHub Provision API
  slug: github-provision-api
- baseURL: https://api.github.com/
  baseurl_source: declared
  description: The Provisioned API from GitHub, for provisioned.
  name: GitHub Provisioned API
  slug: github-provisioned-api
- baseURL: https://api.github.com/
  baseurl_source: declared
  description: The Provisioning API from GitHub, for provisioning.
  name: GitHub Provisioning API
  slug: github-provisioning-api
- baseURL: https://api.github.com/
  baseurl_source: declared
  description: The Replicas API from GitHub, for replicas.
  name: GitHub Replicas API
  slug: github-replicas-api
- baseURL: https://api.github.com/
  baseurl_source: declared
  description: The Repositories API from GitHub, for repositories.
  name: GitHub Repositories API
  slug: github-repositories-api
- baseURL: https://api.github.com/
  baseurl_source: declared
  description: The Running API from GitHub, for running.
  name: GitHub Running API
  slug: github-running-api
- baseURL: https://api.github.com/
  baseurl_source: declared
  description: The SCIM API from GitHub, for scim.
  name: GitHub SCIM API
  slug: github-scim-api
- baseURL: https://api.github.com/
  baseurl_source: declared
  description: The Settings API from GitHub, for settings.
  name: GitHub Settings API
  slug: github-settings-api
- baseURL: https://api.github.com/
  baseurl_source: declared
  description: The Setup API from GitHub, for setup.
  name: GitHub Setup API
  slug: github-setup-api
- baseURL: https://api.github.com/
  baseurl_source: declared
  description: The Single API from GitHub, for single.
  name: GitHub Single API
  slug: github-single-api
- baseURL: https://api.github.com/
  baseurl_source: declared
  description: The Specific API from GitHub, for specific.
  name: GitHub Specific API
  slug: github-specific-api
- baseURL: https://api.github.com/
  baseurl_source: declared
  description: The SSH API from GitHub, for ssh.
  name: GitHub SSH API
  slug: github-ssh-api
- baseURL: https://api.github.com/
  baseurl_source: declared
  description: The Status API from GitHub, for status.
  name: GitHub Status API
  slug: github-status-api
- baseURL: https://api.github.com/
  baseurl_source: declared
  description: The Tokens API from GitHub, for tokens.
  name: GitHub Tokens API
  slug: github-tokens-api
- baseURL: https://api.github.com/
  baseurl_source: declared
  description: The Versions API from GitHub, for versions.
  name: GitHub Versions API
  slug: github-versions-api
- baseURL: https://api.github.com/
  baseurl_source: declared
  description: The Add API from GitHub, for add.
  name: GitHub Add API
  slug: github-add-api
- baseURL: https://api.github.com/
  baseurl_source: declared
  description: The All API from GitHub, for all.
  name: GitHub All API
  slug: github-all-api
- baseURL: https://api.github.com/
  baseurl_source: declared
  description: The Authorized API from GitHub, for authorized.
  name: GitHub Authorized API
  slug: github-authorized-api
- baseURL: https://api.github.com/
  baseurl_source: declared
  description: The Create API from GitHub, for create.
  name: GitHub Create API
  slug: github-create-api
- baseURL: https://api.github.com/
  baseurl_source: declared
  description: The Delete API from GitHub, for delete.
  name: GitHub Delete API
  slug: github-delete-api
- baseURL: https://api.github.com/
  baseurl_source: declared
  description: The Existing API from GitHub, for existing.
  name: GitHub Existing API
  slug: github-existing-api
- baseURL: https://api.github.com/
  baseurl_source: declared
  description: The Get API from GitHub, for get.
  name: GitHub Get API
  slug: github-get-api
- baseURL: https://api.github.com/
  baseurl_source: declared
  description: The Lists API from GitHub, for lists.
  name: GitHub Lists API
  slug: github-lists-api
- baseURL: https://api.github.com/
  baseurl_source: declared
  description: The Remove API from GitHub, for remove.
  name: GitHub Remove API
  slug: github-remove-api
- baseURL: https://api.github.com/
  baseurl_source: declared
  description: The Sets API from GitHub, for sets.
  name: GitHub Sets API
  slug: github-sets-api
- baseURL: https://api.github.com/
  baseurl_source: declared
  description: The Update API from GitHub, for update.
  name: GitHub Update API
  slug: github-update-api
arazzos:
- description: Branch off the default branch and commit a new file to that branch.
  name: GitHub Commit a File to a New Branch
  slug: github-commit-file-to-new-branch-workflow
- description: Ensure a triage label exists, open an issue, and apply the label to it.
  name: GitHub Create Label and Triage an Issue
  slug: github-create-label-and-triage-issue-workflow
- description: Create a milestone, then open an issue assigned to that milestone.
  name: GitHub Create a Milestone and Assign an Issue to It
  slug: github-create-milestone-and-issue-workflow
- description: Create a repository inside an organization and open its first tracking issue.
  name: GitHub Create Organization Repository and Open First Issue
  slug: github-create-org-repository-and-issue-workflow
- description: Create a repository for the authenticated user and open its first tracking issue.
  name: GitHub Create Repository and Open First Issue
  slug: github-create-repository-and-issue-workflow
- description: Trigger a workflow_dispatch event, locate the resulting run, and poll it to completion.
  name: GitHub Dispatch a Workflow and Poll the Run
  slug: github-dispatch-workflow-and-poll-run-workflow
- description: Fork a repository, resolve the fork's default branch tip, and create a working branch.
  name: GitHub Fork a Repository and Create a Working Branch
  slug: github-fork-and-branch-workflow
- description: Fork an existing gist into your account and leave a comment on the fork.
  name: GitHub Fork a Gist and Comment on the Fork
  slug: github-fork-gist-and-comment-workflow
- description: List a branch's commits, take the newest, then fetch that commit's full detail.
  name: GitHub Inspect the Latest Commit on a Branch
  slug: github-inspect-latest-commit-workflow
- description: Confirm an organization exists, then set a user's membership role in it.
  name: GitHub Onboard a Member into an Organization
  slug: github-onboard-org-member-workflow
- description: Open a pull request from an existing branch and immediately merge it.
  name: GitHub Open and Auto-Merge a Pull Request
  slug: github-open-and-merge-pull-request-workflow
- description: Open a pull request from a branch, then request reviewers on it.
  name: GitHub Open a Pull Request and Request Reviewers
  slug: github-open-pull-request-and-request-reviewers-workflow
- description: Branch, commit a file, and open a pull request back to the base branch.
  name: GitHub Propose a Change via Pull Request
  slug: github-propose-change-pull-request-workflow
- description: Create an organization repository, then register an organization-level webhook.
  name: GitHub Provision an Org Repository and Register an Org Webhook
  slug: github-provision-org-repo-with-webhook-workflow
- description: Create a tagged release, then upload a binary asset to it.
  name: GitHub Publish a Release and Upload an Asset
  slug: github-publish-release-with-asset-workflow
- description: Open a bug issue and immediately add a follow-up comment with reproduction detail.
  name: GitHub Report a Bug and Add Follow-up Detail
  slug: github-report-bug-issue-workflow
- description: Fetch a pull request, confirm it is mergeable, then merge it.
  name: GitHub Check Mergeability and Merge a Pull Request
  slug: github-review-and-merge-pull-request-workflow
- description: Star a gist to bookmark it, then post a feedback comment on it.
  name: GitHub Star a Gist and Leave Feedback
  slug: github-star-and-comment-gist-workflow
- description: Resolve a branch tip, create a tag reference there, then cut a release on that tag.
  name: GitHub Tag a Commit and Cut a Release
  slug: github-tag-commit-and-release-workflow
- description: Confirm a head branch exists, then merge it into a base branch.
  name: GitHub Verify a Branch and Merge It
  slug: github-verify-and-merge-branch-workflow
artifact_total: 1479
asyncapis:
- description: GitHub Webhooks deliver HTTP POST payloads to a configured URL whenever specified events occur on GitHub, such as pushes, pull requests, issues, releases, and more. Webhooks can be configured at the r
  name: GitHub Webhooks
  slug: github-webhooks-asyncapi
collections:
- collection_type: postman
  name: GitHub Application API
  slug: postman-github-app-api
- collection_type: postman
  name: GitHub Auth API
  slug: postman-github-auth-api
- collection_type: postman
  name: GitHub Code of Conduct API
  slug: postman-github-code-of-conduct-api
- collection_type: postman
  name: GitHub Emojis API
  slug: postman-github-emojis
- collection_type: postman
  name: GitHub Events API
  slug: postman-github-events-api
- collection_type: postman
  name: GitHub Issues API
  slug: postman-github-issues-api
- collection_type: postman
  name: github-repo-actions-api
  slug: postman-github-repo-actions-api
- collection_type: postman
  name: github-repos-api
  slug: postman-github-repo-autolinks-api
- collection_type: postman
  name: github-repos-api
  slug: postman-github-repo-branches-api
- collection_type: postman
  name: github-repos-api
  slug: postman-github-repo-code-scanning-api
- collection_type: postman
  name: github-repos-api
  slug: postman-github-repo-collaborators-api
- collection_type: postman
  name: github-repos-api
  slug: postman-github-repo-dependabot-api
- collection_type: postman
  name: github-repo-hooks-api
  slug: postman-github-repo-hooks-api
- collection_type: postman
  name: github-repos-api
  slug: postman-github-repo-invitations-api
- collection_type: postman
  name: github-repos-api
  slug: postman-github-repo-pulls-api
- collection_type: postman
  name: github-repos-api
  slug: postman-github-repo-tags-api
- collection_type: postman
  name: github-repos-api
  slug: postman-github-repos-api
- collection_type: postman
  name: GitHub SCIM API
  slug: postman-github-scim
- collection_type: postman
  name: GitHub Search API
  slug: postman-github-search-api
- collection_type: postman
  name: GitHub Setup API
  slug: postman-github-setup
- collection_type: postman
  name: GitHub Teams API
  slug: postman-github-teams
- collection_type: postman
  name: GitHub User API
  slug: postman-github-users-api
- collection_type: postman
  name: GitHub Zen API
  slug: postman-github-zen
- collection_type: open
  name: Github About API
  slug: open-github-about-api
- collection_type: open
  name: Github Access API
  slug: open-github-access-api
- collection_type: open
  name: GitHub Installation Accessible API
  slug: open-github-accessible-api
- collection_type: open
  name: Github Actions API
  slug: open-github-actions-api
- collection_type: open
  name: GitHub Org Active API
  slug: open-github-active-api
- collection_type: open
  name: Github Activity API
  slug: open-github-activity-api
- collection_type: open
  name: Github Add API
  slug: open-github-add-api
- collection_type: open
  name: github-repos-api Administrative API
  slug: open-github-administrative-api
- collection_type: open
  name: GitHub Org Advanced API
  slug: open-github-advanced-api
- collection_type: open
  name: Github Alerts API
  slug: open-github-alerts-api
- collection_type: open
  name: Github All API
  slug: open-github-all-api
- collection_type: open
  name: Github Allowed API
  slug: open-github-allowed-api
- collection_type: open
  name: github-repos-api Analysis API
  slug: open-github-analysis-api
- collection_type: open
  name: github-repos-api Annotations API
  slug: open-github-annotations-api
- collection_type: open
  name: GitHub Org Announcement API
  slug: open-github-announcement-api
- collection_type: open
  name: GitHub Application API
  slug: open-github-app-api
- collection_type: open
  name: Github Applications API
  slug: open-github-applications-api
- collection_type: open
  name: GitHub v3 REST Apps API
  slug: open-github-apps-api
- collection_type: open
  name: Github Archive API
  slug: open-github-archive-api
- collection_type: open
  name: github-repo-actions-api Artifacts API
  slug: open-github-artifacts-api
- collection_type: open
  name: github-repos-api Assets API
  slug: open-github-assets-api
- collection_type: open
  name: Github Assigned API
  slug: open-github-assigned-api
- collection_type: open
  name: Github Assignees API
  slug: open-github-assignees-api
- collection_type: open
  name: github-repos-api Associated API
  slug: open-github-associated-api
- collection_type: open
  name: github-repo-actions-api Attempts API
  slug: open-github-attempts-api
- collection_type: open
  name: GitHub SCIM Attribute API
  slug: open-github-attribute-api
- collection_type: open
  name: GitHub Org Audit API
  slug: open-github-audit-api
- collection_type: open
  name: GitHub Auth API
  slug: open-github-auth-api
- collection_type: open
  name: Github Authenticated API
  slug: open-github-authenticated-api
- collection_type: open
  name: Github Authorization API
  slug: open-github-authorization-api
- collection_type: open
  name: Github Authorized API
  slug: open-github-authorized-api
- collection_type: open
  name: github-repos-api Autolinks API
  slug: open-github-autolinks-api
- collection_type: open
  name: GitHub Org Banner API
  slug: open-github-banner-api
- collection_type: open
  name: Github Between API
  slug: open-github-between-api
- collection_type: open
  name: github-repos-api Bill API
  slug: open-github-bill-api
- collection_type: open
  name: GitHub v3 REST Billing API
  slug: open-github-billing-api
- collection_type: open
  name: github-repos-api Blobs API
  slug: open-github-blobs-api
- collection_type: open
  name: Github Branches API
  slug: open-github-branches-api
- collection_type: open
  name: github-repos-api Builds API
  slug: open-github-builds-api
- collection_type: open
  name: Github Cache API
  slug: open-github-cache-api
- collection_type: open
  name: github-repo-actions-api Caches API
  slug: open-github-caches-api
- collection_type: open
  name: github-repo-actions-api Cancel API
  slug: open-github-cancel-api
- collection_type: open
  name: GitHub Projects Card API
  slug: open-github-card-api
- collection_type: open
  name: GitHub Projects Cards API
  slug: open-github-cards-api
- collection_type: open
  name: github-repos-api Check API
  slug: open-github-check-api
- collection_type: open
  name: Github Checks API
  slug: open-github-checks-api
- collection_type: open
  name: Github Child API
  slug: open-github-child-api
- collection_type: open
  name: Github Claims API
  slug: open-github-claims-api
- collection_type: open
  name: Github Code API
  slug: open-github-code-api
- collection_type: open
  name: GitHub Code of Conduct API
  slug: open-github-code-of-conduct-api
- collection_type: open
  name: github-repos-api Code Owners API
  slug: open-github-code-owners-api
- collection_type: open
  name: GitHub v3 REST Code Scanning API
  slug: open-github-code-scanning-api
- collection_type: open
  name: Github Codes Of Conduct API
  slug: open-github-codes-of-conduct-api
- collection_type: open
  name: GitHub codes
  slug: open-github-codes
- collection_type: open
  name: Github Collaborators API
  slug: open-github-collaborators-api
- collection_type: open
  name: GitHub Projects Column API
  slug: open-github-column-api
- collection_type: open
  name: GitHub Projects Columns API
  slug: open-github-columns-api
- collection_type: open
  name: github-repos-api Combined API
  slug: open-github-combined-api
- collection_type: open
  name: Github Comment API
  slug: open-github-comment-api
- collection_type: open
  name: Github Comments API
  slug: open-github-comments-api
- collection_type: open
  name: Github Commits API
  slug: open-github-commits-api
- collection_type: open
  name: GitHub Org Committers API
  slug: open-github-committers-api
- collection_type: open
  name: github-repos-api Compare API
  slug: open-github-compare-api
- collection_type: open
  name: GitHub Code Conduct API
  slug: open-github-conduct-api
- collection_type: open
  name: Github Configuration API
  slug: open-github-configuration-api
- collection_type: open
  name: GitHub Org Conflicting API
  slug: open-github-conflicting-api
- collection_type: open
  name: Github Connection API
  slug: open-github-connection-api
- collection_type: open
  name: github-repos-api Content API
  slug: open-github-content-api
- collection_type: open
  name: github-repos-api Contexts API
  slug: open-github-contexts-api
- collection_type: open
  name: github-repos-api Contributor API
  slug: open-github-contributor-api
- collection_type: open
  name: github-repos-api Contributors API
  slug: open-github-contributors-api
- collection_type: open
  name: GitHub Org Convert API
  slug: open-github-convert-api
- collection_type: open
  name: github-repos-api Count API
  slug: open-github-count-api
- collection_type: open
  name: Github Create API
  slug: open-github-create-api
- collection_type: open
  name: Github Custom API
  slug: open-github-custom-api
- collection_type: open
  name: Github Customizations API
  slug: open-github-customizations-api
- collection_type: open
  name: github-repos-api Data API
  slug: open-github-data-api
- collection_type: open
  name: github-repos-api Day API
  slug: open-github-day-api
- collection_type: open
  name: Github Delete API
  slug: open-github-delete-api
- collection_type: open
  name: Github Deliveries API
  slug: open-github-deliveries-api
- collection_type: open
  name: Github Dependabot API
  slug: open-github-dependabot-api
- collection_type: open
  name: github-repos-api Dependencies API
  slug: open-github-dependencies-api
- collection_type: open
  name: GitHub v3 REST Dependency Graph API
  slug: open-github-dependency-graph-api
- collection_type: open
  name: github-repos-api Deploy API
  slug: open-github-deploy-api
- collection_type: open
  name: Github Deployments API
  slug: open-github-deployments-api
- collection_type: open
  name: github-repos-api Directories API
  slug: open-github-directories-api
- collection_type: open
  name: Github Disables API
  slug: open-github-disables-api
- collection_type: open
  name: Github Discussions API
  slug: open-github-discussions-api
- collection_type: open
  name: github-repos-api Dismiss API
  slug: open-github-dismiss-api
- collection_type: open
  name: Github Dispatch API
  slug: open-github-dispatch-api
- collection_type: open
  name: GitHub Org Docker API
  slug: open-github-docker-api
- collection_type: open
  name: GitHub Markdown Documents API
  slug: open-github-documents-api
- collection_type: open
  name: Github Download API
  slug: open-github-download-api
- collection_type: open
  name: GitHub Org During API
  slug: open-github-during-api
- collection_type: open
  name: Github Emojis API
  slug: open-github-emojis-api
- collection_type: open
  name: GitHub Emojis API
  slug: open-github-emojis
- collection_type: open
  name: Github Enabled API
  slug: open-github-enabled-api
- collection_type: open
  name: Github Enables API
  slug: open-github-enables-api
- collection_type: open
  name: Github Enforcement API
  slug: open-github-enforcement-api
- collection_type: open
  name: GitHub v3 REST Enterprise Admin API
  slug: open-github-enterprise-admin-api
- collection_type: open
  name: GitHub v3 REST Enterprise-Admin - Scim API
  slug: open-github-enterprise-admin-scim-api
- collection_type: open
  name: Github Enterprise API
  slug: open-github-enterprise-api
- collection_type: open
  name: github-repos-api Environments API
  slug: open-github-environments-api
- collection_type: open
  name: Github Event API
  slug: open-github-event-api
- collection_type: open
  name: Github Events API
  slug: open-github-events-api
- collection_type: open
  name: Github Existing API
  slug: open-github-existing-api
- collection_type: open
  name: github-repos-api Export API
  slug: open-github-export-api
- collection_type: open
  name: Github External API
  slug: open-github-external-api
- collection_type: open
  name: github-repo-actions-api Failed API
  slug: open-github-failed-api
- collection_type: open
  name: GitHub Org Feature API
  slug: open-github-feature-api
- collection_type: open
  name: GitHub Feeds API
  slug: open-github-feeds-api
- collection_type: open
  name: GitHub Feeds API
  slug: open-github-feeds
- collection_type: open
  name: Github Files API
  slug: open-github-files-api
- collection_type: open
  name: GitHub Org Fine Grained API
  slug: open-github-fine-grained-api
- collection_type: open
  name: GitHub Auth Fingerprint API
  slug: open-github-fingerprint-api
- collection_type: open
  name: Github Forks API
  slug: open-github-forks-api
- collection_type: open
  name: github-repos-api Generate API
  slug: open-github-generate-api
- collection_type: open
  name: Github Get API
  slug: open-github-get-api
- collection_type: open
  name: Github Gists API
  slug: open-github-gists-api
- collection_type: open
  name: GitHub Gists API
  slug: open-github-gists
- collection_type: open
  name: Github Git API
  slug: open-github-git-api
- collection_type: open
  name: GitHub Application GitHub Application API API
  slug: open-github-github-application-api-api
- collection_type: open
  name: GitHub Auth GitHub Auth API API
  slug: open-github-github-auth-api-api
- collection_type: open
  name: GitHub Code of Conduct GitHub Code Of Conduct API API
  slug: open-github-github-code-of-conduct-api-api
- collection_type: open
  name: GitHub Codes API
  slug: open-github-github-codes-api
- collection_type: open
  name: GitHub Emojis GitHub Emojis API API
  slug: open-github-github-emojis-api-api
- collection_type: open
  name: GitHub Feeds GitHub Feeds API API
  slug: open-github-github-feeds-api-api
- collection_type: open
  name: GitHub Gists GitHub Gists API API
  slug: open-github-github-gists-api-api
- collection_type: open
  name: GitHub Gitignore Templates GitHub Gitignore Templates API API
  slug: open-github-github-gitignore-templates-api-api
- collection_type: open
  name: GitHub Installation GitHub Installation API API
  slug: open-github-github-installation-api-api
- collection_type: open
  name: GitHub Licenses GitHub Licenses API API
  slug: open-github-github-licenses-api-api
- collection_type: open
  name: GitHub Manage GitHub Manage API API
  slug: open-github-github-manage-api-api
- collection_type: open
  name: GitHub Markdown GitHub Markdown API API
  slug: open-github-github-markdown-api-api
- collection_type: open
  name: GitHub Meta GitHub Meta API API
  slug: open-github-github-meta-api-api
- collection_type: open
  name: GitHub Networks GitHub Networks API API
  slug: open-github-github-networks-api-api
- collection_type: open
  name: GitHub Notifications GitHub Notifications API API
  slug: open-github-github-notifications-api-api
- collection_type: open
  name: GitHub Projects GitHub Projects API API
  slug: open-github-github-projects-api-api
- collection_type: open
  name: GitHub SCIM GitHub SCIM API API
  slug: open-github-github-scim-api-api
- collection_type: open
  name: GitHub v3 REST GitHub V3 REST API API
  slug: open-github-github-v3-rest-api-api
- collection_type: open
  name: GitHub v3 REST Gitignore API
  slug: open-github-gitignore-api
- collection_type: open
  name: GitHub Gitignore Templates API
  slug: open-github-gitignore-templates
- collection_type: open
  name: GitHub Application Grants API
  slug: open-github-grants-api
- collection_type: open
  name: Github Groups API
  slug: open-github-groups-api
- collection_type: open
  name: github-repos-api Head API
  slug: open-github-head-api
- collection_type: open
  name: Github History API
  slug: open-github-history-api
- collection_type: open
  name: Github Hook API
  slug: open-github-hook-api
- collection_type: open
  name: Github Hooks API
  slug: open-github-hooks-api
- collection_type: open
  name: github-repos-api Hourly API
  slug: open-github-hourly-api
- collection_type: open
  name: github-repo-actions-api Identifiers API
  slug: open-github-identifiers-api
- collection_type: open
  name: GitHub SCIM Identities API
  slug: open-github-identities-api
- collection_type: open
  name: GitHub Auth Impersonation API
  slug: open-github-impersonation-api
- collection_type: open
  name: Github Information API
  slug: open-github-information-api
- collection_type: open
  name: GitHub Installation API
  slug: open-github-installation
- collection_type: open
  name: Github Installations API
  slug: open-github-installations-api
- collection_type: open
  name: github-repos-api Instances API
  slug: open-github-instances-api
- collection_type: open
  name: github-repos-api Invitation API
  slug: open-github-invitation-api
- collection_type: open
  name: github-repos-api Invitations API
  slug: open-github-invitations-api
- collection_type: open
  name: Github Issues API
  slug: open-github-issues-api
- collection_type: open
  name: github-repo-actions-api Jobs API
  slug: open-github-jobs-api
- collection_type: open
  name: Github Keys API
  slug: open-github-keys-api
- collection_type: open
  name: github-repo-actions-api Label API
  slug: open-github-label-api
- collection_type: open
  name: Github Labels API
  slug: open-github-labels-api
- collection_type: open
  name: github-repos-api Languages API
  slug: open-github-languages-api
- collection_type: open
  name: github-repos-api Large File Storage API
  slug: open-github-large-file-storage-api
- collection_type: open
  name: github-repos-api Last API
  slug: open-github-last-api
- collection_type: open
  name: github-repos-api Latest API
  slug: open-github-latest-api
- collection_type: open
  name: GitHub Teams Ldap API
  slug: open-github-ldap-api
- collection_type: open
  name: Github Legacy API
  slug: open-github-legacy-api
- collection_type: open
  name: github-repo-actions-api Levels API
  slug: open-github-levels-api
- collection_type: open
  name: Github Licenses API
  slug: open-github-licenses-api
- collection_type: open
  name: GitHub Licenses API
  slug: open-github-licenses
- collection_type: open
  name: GitHub Rate Limit API
  slug: open-github-limit-api
- collection_type: open
  name: Github Lists API
  slug: open-github-lists-api
- collection_type: open
  name: github-repos-api Locks API
  slug: open-github-locks-api
- collection_type: open
  name: GitHub Org Log API
  slug: open-github-log-api
- collection_type: open
  name: github-repo-actions-api Logs API
  slug: open-github-logs-api
- collection_type: open
  name: GitHub Setup Maintenance API
  slug: open-github-maintenance-api
- collection_type: open
  name: GitHub Manage API
  slug: open-github-manage
- collection_type: open
  name: Github Manager API
  slug: open-github-manager-api
- collection_type: open
  name: GitHub Application Manifest API
  slug: open-github-manifest-api
- collection_type: open
  name: GitHub Teams Mapping API
  slug: open-github-mapping-api
- collection_type: open
  name: Github Mark API
  slug: open-github-mark-api
- collection_type: open
  name: Github Markdown API
  slug: open-github-markdown-api
- collection_type: open
  name: GitHub Markdown API
  slug: open-github-markdown
- collection_type: open
  name: github-repos-api Matching API
  slug: open-github-matching-api
- collection_type: open
  name: github-repos-api Materials API
  slug: open-github-materials-api
- collection_type: open
  name: Github Member API
  slug: open-github-member-api
- collection_type: open
  name: Github Members API
  slug: open-github-members-api
- collection_type: open
  name: GitHub Org Membership API
  slug: open-github-membership-api
- collection_type: open
  name: Github Memberships API
  slug: open-github-memberships-api
- collection_type: open
  name: Github Merge API
  slug: open-github-merge-api
- collection_type: open
  name: github-repos-api Merged API
  slug: open-github-merged-api
- collection_type: open
  name: Github Meta API
  slug: open-github-meta-api
- collection_type: open
  name: GitHub Meta API
  slug: open-github-meta
- collection_type: open
  name: Github Migrations API
  slug: open-github-migrations-api
- collection_type: open
  name: github-repos-api Milestones API
  slug: open-github-milestones-api
- collection_type: open
  name: GitHub Markdown Mode API
  slug: open-github-mode-api
- collection_type: open
  name: GitHub Setup Modes API
  slug: open-github-modes-api
- collection_type: open
  name: GitHub Projects Move API
  slug: open-github-move-api
- collection_type: open
  name: Github Name API
  slug: open-github-name-api
- collection_type: open
  name: GitHub Networks Network API
  slug: open-github-network-api
- collection_type: open
  name: GitHub Networks API
  slug: open-github-networks
- collection_type: open
  name: GitHub Manage Node API
  slug: open-github-node-api
- collection_type: open
  name: GitHub Manage Nodes API
  slug: open-github-nodes-api
- collection_type: open
  name: github-repos-api Notes API
  slug: open-github-notes-api
- collection_type: open
  name: github-repos-api Notifications API
  slug: open-github-notifications-api
- collection_type: open
  name: GitHub Notifications API
  slug: open-github-notifications
- collection_type: open
  name: GitHub Auth OAUTH API
  slug: open-github-oauth-api
- collection_type: open
  name: GitHub v3 REST OAUTH Authorizations API
  slug: open-github-oauth-authorizations-api
- collection_type: open
  name: github-repos-api Objects API
  slug: open-github-objects-api
- collection_type: open
  name: GitHub Octocat API
  slug: open-github-octocat-api
- collection_type: open
  name: GitHub Octocat API
  slug: open-github-octocat
- collection_type: open
  name: GitHub v3 REST Oidc API
  slug: open-github-oidc-api
- collection_type: open
  name: Github Openid Connect API
  slug: open-github-openid-connect-api
- collection_type: open
  name: Github Organizations API
  slug: open-github-organizations-api
- collection_type: open
  name: GitHub Org API
  slug: open-github-organizations
- collection_type: open
  name: GitHub v3 REST Orgs API
  slug: open-github-orgs-api
- collection_type: open
  name: Github Outside API
  slug: open-github-outside-api
- collection_type: open
  name: GitHub Org Owned API
  slug: open-github-owned-api
- collection_type: open
  name: GitHub Org Package API
  slug: open-github-package-api
- collection_type: open
  name: Github Packages API
  slug: open-github-packages-api
- collection_type: open
  name: github-repos-api Pages API
  slug: open-github-pages-api
- collection_type: open
  name: Github Pending API
  slug: open-github-pending-api
- collection_type: open
  name: GitHub Projects Permission API
  slug: open-github-permission-api
- collection_type: open
  name: Github Permissions API
  slug: open-github-permissions-api
- collection_type: open
  name: Github Ping API
  slug: open-github-ping-api
- collection_type: open
  name: Github Policies API
  slug: open-github-policies-api
- collection_type: open
  name: Github Pre Receive API
  slug: open-github-pre-receive-api
- collection_type: open
  name: github-repos-api Preferences API
  slug: open-github-preferences-api
- collection_type: open
  name: GitHub Setup Process API
  slug: open-github-process-api
- collection_type: open
  name: Github Project API
  slug: open-github-project-api
- collection_type: open
  name: Github Projects API
  slug: open-github-projects-api
- collection_type: open
  name: GitHub Projects API
  slug: open-github-projects
- collection_type: open
  name: Github Protected API
  slug: open-github-protected-api
- collection_type: open
  name: Github Protections API
  slug: open-github-protections-api
- collection_type: open
  name: GitHub SCIM Provision API
  slug: open-github-provision-api
- collection_type: open
  name: GitHub SCIM Provisioned API
  slug: open-github-provisioned-api
- collection_type: open
  name: GitHub SCIM Provisioning API
  slug: open-github-provisioning-api
- collection_type: open
  name: Github Public API
  slug: open-github-public-api
- collection_type: open
  name: Github Pull API
  slug: open-github-pull-api
- collection_type: open
  name: GitHub v3 REST Pulls API
  slug: open-github-pulls-api
- collection_type: open
  name: github-repo-hooks-api Push API
  slug: open-github-push-api
- collection_type: open
  name: GitHub Limit Rate API
  slug: open-github-rate-api
- collection_type: open
  name: GitHub Rate Limit API
  slug: open-github-rate-limit-
- collection_type: open
  name: GitHub v3 REST Rate Limit API
  slug: open-github-rate-limit-api
- collection_type: open
  name: GitHub Markdown Raw API
  slug: open-github-raw-api
- collection_type: open
  name: Github Re Deliver API
  slug: open-github-re-deliver-api
- collection_type: open
  name: github-repos-api Re Request API
  slug: open-github-re-request-api
- collection_type: open
  name: github-repo-actions-api Re Run API
  slug: open-github-re-run-api
- collection_type: open
  name: github-repos-api Reaction API
  slug: open-github-reaction-api
- collection_type: open
  name: Github Reactions API
  slug: open-github-reactions-api
- collection_type: open
  name: Github Read API
  slug: open-github-read-api
- collection_type: open
  name: github-repos-api Readme API
  slug: open-github-readme-api
- collection_type: open
  name: Github References API
  slug: open-github-references-api
- collection_type: open
  name: Github Registration API
  slug: open-github-registration-api
- collection_type: open
  name: Github Releases API
  slug: open-github-releases-api
- collection_type: open
  name: Github Remove API
  slug: open-github-remove-api
- collection_type: open
  name: github-repos-api Rename API
  slug: open-github-rename-api
- collection_type: open
  name: GitHub Markdown Render API
  slug: open-github-render-api
- collection_type: open
  name: github-repos-api Replace API
  slug: open-github-replace-api
- collection_type: open
  name: GitHub Manage Replicas API
  slug: open-github-replicas-api
- collection_type: open
  name: github-repos-api Replication API
  slug: open-github-replication-api
- collection_type: open
  name: github-repos-api Reply API
  slug: open-github-reply-api
- collection_type: open
  name: github-repo-actions-api
  slug: open-github-repo-actions-api
- collection_type: open
  name: github-repos-api
  slug: open-github-repo-autolinks-api
- collection_type: open
  name: github-repos-api
  slug: open-github-repo-branches-api
- collection_type: open
  name: github-repos-api
  slug: open-github-repo-code-scanning-api
- collection_type: open
  name: github-repos-api
  slug: open-github-repo-collaborators-api
- collection_type: open
  name: github-repos-api
  slug: open-github-repo-dependabot-api
- collection_type: open
  name: github-repo-hooks-api
  slug: open-github-repo-hooks-api
- collection_type: open
  name: github-repos-api
  slug: open-github-repo-invitations-api
- collection_type: open
  name: github-repos-api
  slug: open-github-repo-issues-api
- collection_type: open
  name: github-repos-api
  slug: open-github-repo-projects-api
- collection_type: open
  name: github-repos-api
  slug: open-github-repo-pulls-api
- collection_type: open
  name: github-repos-api
  slug: open-github-repo-subscription-api
- collection_type: open
  name: github-repos-api
  slug: open-github-repo-tags-api
- collection_type: open
  name: Github Repos API
  slug: open-github-repos-api
- collection_type: open
  name: Github Repositories API
  slug: open-github-repositories-api
- collection_type: open
  name: github-repos-api Requested API
  slug: open-github-requested-api
- collection_type: open
  name: Github Requests API
  slug: open-github-requests-api
- collection_type: open
  name: github-repos-api Rerequest API
  slug: open-github-rerequest-api
- collection_type: open
  name: GitHub Application Reset API
  slug: open-github-reset-api
- collection_type: open
  name: GitHub Org Restore API
  slug: open-github-restore-api
- collection_type: open
  name: Github Restrictions API
  slug: open-github-restrictions-api
- collection_type: open
  name: GitHub Installation Revoke API
  slug: open-github-revoke-api
- collection_type: open
  name: GitHub Org Role API
  slug: open-github-role-api
- collection_type: open
  name: GitHub Org Roles API
  slug: open-github-roles-api
- collection_type: open
  name: Github Runners API
  slug: open-github-runners-api
- collection_type: open
  name: GitHub Manage Running API
  slug: open-github-running-api
- collection_type: open
  name: Github Runs API
  slug: open-github-runs-api
- collection_type: open
  name: Github Scanning API
  slug: open-github-scanning-api
- collection_type: open
  name: GitHub SCIM API
  slug: open-github-scim-api
- collection_type: open
  name: GitHub SCIM API
  slug: open-github-scim
- collection_type: open
  name: GitHub Application Scoped API
  slug: open-github-scoped-api
- collection_type: open
  name: Github Search API
  slug: open-github-search-api
- collection_type: open
  name: GitHub v3 REST Secret Scanning API
  slug: open-github-secret-scanning-api
- collection_type: open
  name: Github Secrets API
  slug: open-github-secrets-api
- collection_type: open
  name: GitHub Teams Security API
  slug: open-github-security-api
- collection_type: open
  name: GitHub Org Selected API
  slug: open-github-selected-api
- collection_type: open
  name: Github Self Hosted API
  slug: open-github-self-hosted-api
- collection_type: open
  name: Github Servers API
  slug: open-github-servers-api
- collection_type: open
  name: Github Sets API
  slug: open-github-sets-api
- collection_type: open
  name: Github Settings API
  slug: open-github-settings-api
- collection_type: open
  name: Github Setup API
  slug: open-github-setup-api
- collection_type: open
  name: GitHub Setup API
  slug: open-github-setup
- collection_type: open
  name: github-repos-api Signatures API
  slug: open-github-signatures-api
- collection_type: open
  name: Github Single API
  slug: open-github-single-api
- collection_type: open
  name: github-repos-api Sites API
  slug: open-github-sites-api
- collection_type: open
  name: github-repos-api Software API
  slug: open-github-software-api
- collection_type: open
  name: Github Specific API
  slug: open-github-specific-api
- collection_type: open
  name: Github Ssh API
  slug: open-github-ssh-api
- collection_type: open
  name: GitHub Gists Star API
  slug: open-github-star-api
- collection_type: open
  name: github-repos-api Stargazers API
  slug: open-github-stargazers-api
- collection_type: open
  name: GitHub Gists Starred API
  slug: open-github-starred-api
- collection_type: open
  name: Github Start API
  slug: open-github-start-api
- collection_type: open
  name: github-repos-api State API
  slug: open-github-state-api
- collection_type: open
  name: github-repos-api States API
  slug: open-github-states-api
- collection_type: open
  name: github-repos-api Static Analysis Results Interchange Format API
  slug: open-github-static-analysis-results-interchange-format-api
- collection_type: open
  name: Github Status API
  slug: open-github-status-api
- collection_type: open
  name: github-repos-api Statuses API
  slug: open-github-statuses-api
- collection_type: open
  name: Github Subject API
  slug: open-github-subject-api
- collection_type: open
  name: github-repos-api Submit API
  slug: open-github-submit-api
- collection_type: open
  name: Github Subscriptions API
  slug: open-github-subscriptions-api
- collection_type: open
  name: github-repos-api Suites API
  slug: open-github-suites-api
- collection_type: open
  name: Github Suspend API
  slug: open-github-suspend-api
- collection_type: open
  name: Github Sync API
  slug: open-github-sync-api
- collection_type: open
  name: github-repos-api Tar API
  slug: open-github-tar-api
- collection_type: open
  name: Github Teams API
  slug: open-github-teams-api
- collection_type: open
  name: GitHub Teams API
  slug: open-github-teams
- collection_type: open
  name: Github Templates API
  slug: open-github-templates-api
- collection_type: open
  name: github-repo-hooks-api Tests API
  slug: open-github-tests-api
- collection_type: open
  name: GitHub Notifications Thread API
  slug: open-github-thread-api
- collection_type: open
  name: github-repos-api Timelines API
  slug: open-github-timelines-api
- collection_type: open
  name: Github Tokens API
  slug: open-github-tokens-api
- collection_type: open
  name: github-repos-api Topics API
  slug: open-github-topics-api
- collection_type: open
  name: github-repos-api Transfers API
  slug: open-github-transfers-api
- collection_type: open
  name: github-repos-api Trees API
  slug: open-github-trees-api
- collection_type: open
  name: Github Unlock API
  slug: open-github-unlock-api
- collection_type: open
  name: GitHub Gists Unstar API
  slug: open-github-unstar-api
- collection_type: open
  name: Github Unsuspend API
  slug: open-github-unsuspend-api
- collection_type: open
  name: Github Update API
  slug: open-github-update-api
- collection_type: open
  name: GitHub Setup Upgrade API
  slug: open-github-upgrade-api
- collection_type: open
  name: Github Upload API
  slug: open-github-upload-api
- collection_type: open
  name: github-repos-api Upstream API
  slug: open-github-upstream-api
- collection_type: open
  name: Github Usage API
  slug: open-github-usage-api
- collection_type: open
  name: Github Users API
  slug: open-github-users-api
- collection_type: open
  name: Github Variables API
  slug: open-github-variables-api
- collection_type: open
  name: Github Versions API
  slug: open-github-versions-api
- collection_type: open
  name: github-repos-api Vulnerabilities API
  slug: open-github-vulnerabilities-api
- collection_type: open
  name: github-repos-api Watchers API
  slug: open-github-watchers-api
- collection_type: open
  name: Github Webhooks API
  slug: open-github-webhooks-api
- collection_type: open
  name: github-repos-api Weekly API
  slug: open-github-weekly-api
- collection_type: open
  name: Github Workflows API
  slug: open-github-workflows-api
- collection_type: open
  name: github-repos-api Year API
  slug: open-github-year-api
- collection_type: open
  name: GitHub Zen API
  slug: open-github-zen-api
- collection_type: open
  name: GitHub Zen API
  slug: open-github-zen
- collection_type: open
  name: GitHub v3 REST API
  slug: open-github
- collection_type: open
  name: GitHub Repos API
  slug: open-temp
common:
- group: other
  href: https://artifacts.apis.io/github/overlays/github-actions-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/github-actions-api-phrasing-overlay.yaml
- group: build
  href: https://artifacts.apis.io/github/cli/github-cli.yml
  title: ''
  type: CLI
  url: cli/github-cli.yml
- group: operate
  href: https://artifacts.apis.io/github/changelog/github-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/github-changelog.yml
- group: design
  href: https://artifacts.apis.io/github/conventions/github-conventions.yml
  title: ''
  type: Conventions
  url: conventions/github-conventions.yml
- group: auth
  href: https://artifacts.apis.io/github/security/github-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/github-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/github/scopes/github-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/github-scopes.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.github.com/en/rest/about-the-rest-api/api-versions
- group: design
  href: https://artifacts.apis.io/github/lifecycle/github-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/github-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/github/integrations/github-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/github-integration-edges.yml
- group: commercial
  href: https://artifacts.apis.io/github/finops/github-finops.yml
  title: ''
  type: FinOps
  url: finops/github-finops.yml
- group: design
  href: https://artifacts.apis.io/github/rules/github-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/github-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/github/rules/github-rules.yml
  title: ''
  type: Spectral
  url: rules/github-rules.yml
- group: design
  href: https://artifacts.apis.io/github/rules/github-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/github-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/github/rules/github-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/github-asyncapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/github/vocabulary/github-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/github-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/github/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/github/asyncapi/github-webhooks-asyncapi.yml
  title: ''
  type: Webhooks
  url: asyncapi/github-webhooks-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/github/data-model/github-data-model.yml
  title: ''
  type: DataModel
  url: data-model/github-data-model.yml
- group: design
  href: https://artifacts.apis.io/github/errors/github-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/github-problem-types.yml
- group: design
  href: https://artifacts.apis.io/github/conformance/github-conformance.yml
  title: ''
  type: Conformance
  url: conformance/github-conformance.yml
- group: agent
  href: https://artifacts.apis.io/github/well-known/github-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/github-well-known.yml
- group: other
  href: https://artifacts.apis.io/github/hosts/github-hosts.yml
  title: ''
  type: Hosts
  url: hosts/github-hosts.yml
- group: other
  href: https://artifacts.apis.io/github/vendors/github-vendors.yml
  title: ''
  type: Vendors
  url: vendors/github-vendors.yml
- group: build
  href: https://artifacts.apis.io/github/packages/github-packages.yml
  title: ''
  type: Packages
  url: packages/github-packages.yml
- group: other
  href: https://artifacts.apis.io/github/vendor-facets/github-vendor-facets.yml
  title: ''
  type: VendorFacets
  url: vendor-facets/github-vendor-facets.yml
- group: operate
  href: https://artifacts.apis.io/github/rate-limits/github-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/github-rate-limits.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://github.com/pricing
- group: commercial
  href: https://artifacts.apis.io/github/plans/github-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/github-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/github/capabilities/github-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/github-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/github/agentic-access/github-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/github-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/github/authentication/github-authentication.yml
  title: ''
  type: Authentication
  url: authentication/github-authentication.yml
- group: agent
  title: ''
  type: MCPServer
  url: https://api.githubcopilot.com/mcp/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/github/overview
- group: design
  href: https://artifacts.apis.io/github/arazzo/github-commit-file-to-new-branch-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/github-commit-file-to-new-branch-workflow.yml
- group: design
  href: https://artifacts.apis.io/github/arazzo/github-create-label-and-triage-issue-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/github-create-label-and-triage-issue-workflow.yml
- group: design
  href: https://artifacts.apis.io/github/arazzo/github-create-milestone-and-issue-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/github-create-milestone-and-issue-workflow.yml
- group: design
  href: https://artifacts.apis.io/github/arazzo/github-create-org-repository-and-issue-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/github-create-org-repository-and-issue-workflow.yml
- group: design
  href: https://artifacts.apis.io/github/arazzo/github-create-repository-and-issue-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/github-create-repository-and-issue-workflow.yml
- group: design
  href: https://artifacts.apis.io/github/arazzo/github-dispatch-workflow-and-poll-run-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/github-dispatch-workflow-and-poll-run-workflow.yml
- group: design
  href: https://artifacts.apis.io/github/arazzo/github-fork-and-branch-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/github-fork-and-branch-workflow.yml
- group: design
  href: https://artifacts.apis.io/github/arazzo/github-fork-gist-and-comment-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/github-fork-gist-and-comment-workflow.yml
- group: design
  href: https://artifacts.apis.io/github/arazzo/github-inspect-latest-commit-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/github-inspect-latest-commit-workflow.yml
- group: design
  href: https://artifacts.apis.io/github/arazzo/github-onboard-org-member-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/github-onboard-org-member-workflow.yml
- group: design
  href: https://artifacts.apis.io/github/arazzo/github-open-and-merge-pull-request-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/github-open-and-merge-pull-request-workflow.yml
- group: design
  href: https://artifacts.apis.io/github/arazzo/github-open-pull-request-and-request-reviewers-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/github-open-pull-request-and-request-reviewers-workflow.yml
- group: design
  href: https://artifacts.apis.io/github/arazzo/github-propose-change-pull-request-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/github-propose-change-pull-request-workflow.yml
- group: design
  href: https://artifacts.apis.io/github/arazzo/github-provision-org-repo-with-webhook-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/github-provision-org-repo-with-webhook-workflow.yml
- group: design
  href: https://artifacts.apis.io/github/arazzo/github-publish-release-with-asset-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/github-publish-release-with-asset-workflow.yml
- group: design
  href: https://artifacts.apis.io/github/arazzo/github-report-bug-issue-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/github-report-bug-issue-workflow.yml
- group: design
  href: https://artifacts.apis.io/github/arazzo/github-review-and-merge-pull-request-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/github-review-and-merge-pull-request-workflow.yml
- group: design
  href: https://artifacts.apis.io/github/arazzo/github-star-and-comment-gist-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/github-star-and-comment-gist-workflow.yml
- group: design
  href: https://artifacts.apis.io/github/arazzo/github-tag-commit-and-release-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/github-tag-commit-and-release-workflow.yml
- group: design
  href: https://artifacts.apis.io/github/arazzo/github-verify-and-merge-branch-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/github-verify-and-merge-branch-workflow.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/github
- group: commercial
  title: ''
  type: Plans
  url: https://github.com/pricing
- group: operate
  title: ''
  type: RoadMap
  url: https://github.com/github/roadmap
- group: company
  title: ''
  type: About
  url: https://github.com/about
- group: docs
  title: ''
  type: Documentation
  url: https://docs.github.com/en/get-started/exploring-integrations/about-building-integrations
- group: operate
  title: ''
  type: StatusPage
  url: https://www.githubstatus.com/
- group: build
  title: ''
  type: CLI
  url: https://cli.github.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/github
- group: operate
  title: ''
  type: Support
  url: https://support.github.com/
- group: company
  title: ''
  type: Partners
  url: https://github.com/partners/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://docs.github.com/en/site-policy/github-terms/github-terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement
- group: operate
  title: ''
  type: RateLimits
  url: https://docs.github.com/en/rest/using-the-rest-api/rate-limits-for-the-rest-api?apiVersion=2022-11-28
- group: design
  title: ''
  type: Pagination
  url: https://docs.github.com/en/rest/using-the-rest-api/using-pagination-in-the-rest-api?apiVersion=2022-11-28
- group: auth
  title: ''
  type: Authentication
  url: https://docs.github.com/en/rest/authentication/authenticating-to-the-rest-api?apiVersion=2022-11-28
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.github.com/en/rest/using-the-rest-api/getting-started-with-the-rest-api?apiVersion=2022-11-28
- group: build
  title: ''
  type: SDKs
  url: https://docs.github.com/en/rest/overview/libraries
- group: company
  title: ''
  type: Blog
  url: https://github.blog/
- group: company
  title: ''
  type: Website
  url: https://github.com
- group: start
  title: ''
  type: Login
  url: https://github.com/login
- group: start
  title: ''
  type: Signup
  url: https://github.com/signup
- group: start
  title: ''
  type: Portal
  url: https://docs.github.com/en/rest
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.blog/changelog/
- group: operate
  title: ''
  type: Community
  url: https://github.com/orgs/community/discussions
- group: operate
  title: ''
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/github-api
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/github
- group: auth
  title: ''
  type: Security
  url: https://github.com/security
- group: build
  title: ''
  type: DeveloperTools
  url: https://docs.github.com/en/graphql/overview/explorer
- group: docs
  title: ''
  type: OpenAPI
  url: https://github.com/github/rest-api-description
- group: design
  title: ''
  type: Versioning
  url: https://docs.github.com/en/rest/about-the-rest-api/api-versions
- group: design
  title: ''
  type: ErrorCodes
  url: https://docs.github.com/en/rest/using-the-rest-api/troubleshooting-the-rest-api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.github.com/en/rest/quickstart
- group: design
  title: ''
  type: Webhooks
  url: https://docs.github.com/en/webhooks
- group: other
  title: ''
  type: X
  url: https://x.com/github
- group: build
  title: ''
  type: SDKs
  url: https://github.com/octokit
- group: docs
  href: https://artifacts.apis.io/github/json-schema/github-repository-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/github-repository-schema.json
- group: docs
  href: https://artifacts.apis.io/github/json-schema/github-issue-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/github-issue-schema.json
- group: docs
  href: https://artifacts.apis.io/github/json-schema/github-pull-request-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/github-pull-request-schema.json
- group: docs
  href: https://artifacts.apis.io/github/json-schema/github-user-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/github-user-schema.json
- group: docs
  href: https://artifacts.apis.io/github/json-schema/github-organization-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/github-organization-schema.json
- group: docs
  href: https://artifacts.apis.io/github/json-schema/github-commit-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/github-commit-schema.json
- group: docs
  href: https://artifacts.apis.io/github/json-schema/github-webhook-delivery-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/github-webhook-delivery-schema.json
- group: design
  href: https://artifacts.apis.io/github/json-ld/github-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/github-context.jsonld
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.github.com/llms.txt
- group: commercial
  href: https://artifacts.apis.io/github/terms/github-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/github-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/github/privacy/github-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/github-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/github/deprecation/github-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/github-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/github/eligibility/github-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/github-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/github/ai-preferences/github-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/github-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/github/data-license/github-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/github-data-license.yml
created: 2024/04/14
description: The GitHub REST API allows developers to programmatically interact with GitHub resources including repositories, users, organizations, pull requests, issues, and more.
examples:
- key_count: 7
  name: GitHub App Api Application Grant Example
  slug: github-app-api-application-grant-example
- key_count: 10
  name: GitHub App Api Authorization Example
  slug: github-app-api-authorization-example
- key_count: 10
  name: GitHub App Api Hook Delivery Example
  slug: github-app-api-hook-delivery-example
- key_count: 10
  name: GitHub App Api Installation Example
  slug: github-app-api-installation-example
- key_count: 10
  name: GitHub App Api Integration Example
  slug: github-app-api-integration-example
- key_count: 4
  name: GitHub App Api Webhook Config Example
  slug: github-app-api-webhook-config-example
- key_count: 10
  name: GitHub Auth Api Global Hook 2 Example
  slug: github-auth-api-global-hook-2-example
- key_count: 10
  name: GitHub Auth Api Global Hook Example
  slug: github-auth-api-global-hook-example
- key_count: 10
  name: GitHub Auth Api Ldap Mapping Team Example
  slug: github-auth-api-ldap-mapping-team-example
- key_count: 10
  name: GitHub Auth Api Ldap Mapping User Example
  slug: github-auth-api-ldap-mapping-user-example
- key_count: 10
  name: GitHub Auth Api Organization Simple Example
  slug: github-auth-api-organization-simple-example
- key_count: 9
  name: GitHub Auth Api Pre Receive Environment Example
  slug: github-auth-api-pre-receive-environment-example
- key_count: 10
  name: GitHub Auth Api Public Key Full Example
  slug: github-auth-api-public-key-full-example
- key_count: 10
  name: GitHub Auth Api Root Example
  slug: github-auth-api-root-example
- key_count: 5
  name: GitHub Code Of Conduct Api Code Of Conduct Example
  slug: github-code-of-conduct-api-code-of-conduct-example
- key_count: 7
  name: GitHub Code Of Conduct Api Webhook Branch Protection Rule Created Example
  slug: github-code-of-conduct-api-webhook-branch-protection-rule-created-example
- key_count: 7
  name: GitHub Code Of Conduct Api Webhook Branch Protection Rule Deleted Example
  slug: github-code-of-conduct-api-webhook-branch-protection-rule-deleted-example
- key_count: 8
  name: GitHub Code Of Conduct Api Webhook Branch Protection Rule Edited Example
  slug: github-code-of-conduct-api-webhook-branch-protection-rule-edited-example
- key_count: 9
  name: GitHub Code Of Conduct Api Webhook Cache Sync Example
  slug: github-code-of-conduct-api-webhook-cache-sync-example
- key_count: 6
  name: GitHub Code Of Conduct Api Webhook Check Run Completed Example
  slug: github-code-of-conduct-api-webhook-check-run-completed-example
- key_count: 1
  name: GitHub Code Of Conduct Api Webhook Check Run Completed Form Encoded Example
  slug: github-code-of-conduct-api-webhook-check-run-completed-form-encoded-example
- key_count: 6
  name: GitHub Code Of Conduct Api Webhook Check Run Created Example
  slug: github-code-of-conduct-api-webhook-check-run-created-example
- key_count: 5
  name: GitHub Codes Code Of Conduct Example
  slug: github-codes-code-of-conduct-example
- key_count: 10
  name: GitHub Commit Example
  slug: github-commit-example
- key_count: 7
  name: GitHub Emojis Webhook Branch Protection Rule Created Example
  slug: github-emojis-webhook-branch-protection-rule-created-example
- key_count: 7
  name: GitHub Emojis Webhook Branch Protection Rule Deleted Example
  slug: github-emojis-webhook-branch-protection-rule-deleted-example
- key_count: 8
  name: GitHub Emojis Webhook Branch Protection Rule Edited Example
  slug: github-emojis-webhook-branch-protection-rule-edited-example
- key_count: 9
  name: GitHub Emojis Webhook Cache Sync Example
  slug: github-emojis-webhook-cache-sync-example
- key_count: 6
  name: GitHub Emojis Webhook Check Run Completed Example
  slug: github-emojis-webhook-check-run-completed-example
- key_count: 1
  name: GitHub Emojis Webhook Check Run Completed Form Encoded Example
  slug: github-emojis-webhook-check-run-completed-form-encoded-example
- key_count: 10
  name: GitHub Events Api Global Hook 2 Example
  slug: github-events-api-global-hook-2-example
- key_count: 10
  name: GitHub Events Api Global Hook Example
  slug: github-events-api-global-hook-example
- key_count: 10
  name: GitHub Events Api Ldap Mapping Team Example
  slug: github-events-api-ldap-mapping-team-example
- key_count: 10
  name: GitHub Events Api Ldap Mapping User Example
  slug: github-events-api-ldap-mapping-user-example
- key_count: 10
  name: GitHub Events Api Organization Simple Example
  slug: github-events-api-organization-simple-example
- key_count: 9
  name: GitHub Events Api Pre Receive Environment Example
  slug: github-events-api-pre-receive-environment-example
- key_count: 10
  name: GitHub Events Api Public Key Full Example
  slug: github-events-api-public-key-full-example
- key_count: 10
  name: GitHub Events Api Root Example
  slug: github-events-api-root-example
- key_count: 10
  name: GitHub Feeds Feed Example
  slug: github-feeds-feed-example
- key_count: 7
  name: GitHub Feeds Webhook Branch Protection Rule Created Example
  slug: github-feeds-webhook-branch-protection-rule-created-example
- key_count: 7
  name: GitHub Feeds Webhook Branch Protection Rule Deleted Example
  slug: github-feeds-webhook-branch-protection-rule-deleted-example
- key_count: 8
  name: GitHub Feeds Webhook Branch Protection Rule Edited Example
  slug: github-feeds-webhook-branch-protection-rule-edited-example
- key_count: 9
  name: GitHub Feeds Webhook Cache Sync Example
  slug: github-feeds-webhook-cache-sync-example
- key_count: 6
  name: GitHub Feeds Webhook Check Run Completed Example
  slug: github-feeds-webhook-check-run-completed-example
- key_count: 10
  name: GitHub Gists Base Gist Example
  slug: github-gists-base-gist-example
- key_count: 4
  name: GitHub Gists Basic Error Example
  slug: github-gists-basic-error-example
- key_count: 8
  name: GitHub Gists Gist Comment Example
  slug: github-gists-gist-comment-example
- key_count: 5
  name: GitHub Gists Gist Commit Example
  slug: github-gists-gist-commit-example
- key_count: 10
  name: GitHub Gists Gist Simple Example
  slug: github-gists-gist-simple-example
- key_count: 10
  name: GitHub Gists Public User Example
  slug: github-gists-public-user-example
- key_count: 3
  name: GitHub Gists Validation Error Example
  slug: github-gists-validation-error-example
- key_count: 7
  name: GitHub Gists Webhook Branch Protection Rule Created Example
  slug: github-gists-webhook-branch-protection-rule-created-example
- key_count: 2
  name: GitHub Gitignore Templates Gitignore Template Example
  slug: github-gitignore-templates-gitignore-template-example
- key_count: 7
  name: GitHub Gitignore Templates Webhook Branch Protection Rule Created Example
  slug: github-gitignore-templates-webhook-branch-protection-rule-created-example
- key_count: 7
  name: GitHub Gitignore Templates Webhook Branch Protection Rule Deleted Example
  slug: github-gitignore-templates-webhook-branch-protection-rule-deleted-example
- key_count: 8
  name: GitHub Gitignore Templates Webhook Branch Protection Rule Edited Example
  slug: github-gitignore-templates-webhook-branch-protection-rule-edited-example
- key_count: 9
  name: GitHub Gitignore Templates Webhook Cache Sync Example
  slug: github-gitignore-templates-webhook-cache-sync-example
- key_count: 6
  name: GitHub Gitignore Templates Webhook Check Run Completed Example
  slug: github-gitignore-templates-webhook-check-run-completed-example
- key_count: 1
  name: GitHub Gitignore Templates Webhook Check Run Completed Form Encoded Example
  slug: github-gitignore-templates-webhook-check-run-completed-form-encoded-example
- key_count: 6
  name: GitHub Gitignore Templates Webhook Check Run Created Example
  slug: github-gitignore-templates-webhook-check-run-created-example
- key_count: 10
  name: GitHub Installation App Permissions Example
  slug: github-installation-app-permissions-example
- key_count: 4
  name: GitHub Installation Basic Error Example
  slug: github-installation-basic-error-example
- key_count: 10
  name: GitHub Installation Installation Example
  slug: github-installation-installation-example
- key_count: 8
  name: GitHub Installation Installation Token Example
  slug: github-installation-installation-token-example
- key_count: 5
  name: GitHub Installation Integration Installation Request Example
  slug: github-installation-integration-installation-request-example
- key_count: 3
  name: GitHub Installation Validation Error Example
  slug: github-installation-validation-error-example
- key_count: 7
  name: GitHub Installation Webhook Branch Protection Rule Created Example
  slug: github-installation-webhook-branch-protection-rule-created-example
- key_count: 7
  name: GitHub Installation Webhook Branch Protection Rule Deleted Example
  slug: github-installation-webhook-branch-protection-rule-deleted-example
- key_count: 10
  name: GitHub Issue Example
  slug: github-issue-example
- key_count: 10
  name: GitHub Issues Api Global Hook 2 Example
  slug: github-issues-api-global-hook-2-example
- key_count: 10
  name: GitHub Issues Api Global Hook Example
  slug: github-issues-api-global-hook-example
- key_count: 10
  name: GitHub Issues Api Ldap Mapping Team Example
  slug: github-issues-api-ldap-mapping-team-example
- key_count: 10
  name: GitHub Issues Api Ldap Mapping User Example
  slug: github-issues-api-ldap-mapping-user-example
- key_count: 10
  name: GitHub Issues Api Organization Simple Example
  slug: github-issues-api-organization-simple-example
- key_count: 9
  name: GitHub Issues Api Pre Receive Environment Example
  slug: github-issues-api-pre-receive-environment-example
- key_count: 10
  name: GitHub Issues Api Public Key Full Example
  slug: github-issues-api-public-key-full-example
- key_count: 10
  name: GitHub Issues Api Root Example
  slug: github-issues-api-root-example
- key_count: 4
  name: GitHub Licenses Basic Error Example
  slug: github-licenses-basic-error-example
- key_count: 10
  name: GitHub Licenses License Example
  slug: github-licenses-license-example
- key_count: 7
  name: GitHub Licenses Webhook Branch Protection Rule Created Example
  slug: github-licenses-webhook-branch-protection-rule-created-example
- key_count: 7
  name: GitHub Licenses Webhook Branch Protection Rule Deleted Example
  slug: github-licenses-webhook-branch-protection-rule-deleted-example
- key_count: 8
  name: GitHub Licenses Webhook Branch Protection Rule Edited Example
  slug: github-licenses-webhook-branch-protection-rule-edited-example
- key_count: 9
  name: GitHub Licenses Webhook Cache Sync Example
  slug: github-licenses-webhook-cache-sync-example
- key_count: 6
  name: GitHub Licenses Webhook Check Run Completed Example
  slug: github-licenses-webhook-check-run-completed-example
- key_count: 1
  name: GitHub Licenses Webhook Check Run Completed Form Encoded Example
  slug: github-licenses-webhook-check-run-completed-form-encoded-example
- key_count: 2
  name: GitHub Manage Ghes Config Nodes Example
  slug: github-manage-ghes-config-nodes-example
- key_count: 2
  name: GitHub Manage Ghes Replication Status Example
  slug: github-manage-ghes-replication-status-example
- key_count: 7
  name: GitHub Manage Webhook Branch Protection Rule Created Example
  slug: github-manage-webhook-branch-protection-rule-created-example
- key_count: 7
  name: GitHub Manage Webhook Branch Protection Rule Deleted Example
  slug: github-manage-webhook-branch-protection-rule-deleted-example
- key_count: 8
  name: GitHub Manage Webhook Branch Protection Rule Edited Example
  slug: github-manage-webhook-branch-protection-rule-edited-example
- key_count: 9
  name: GitHub Manage Webhook Cache Sync Example
  slug: github-manage-webhook-cache-sync-example
- key_count: 6
  name: GitHub Manage Webhook Check Run Completed Example
  slug: github-manage-webhook-check-run-completed-example
- key_count: 7
  name: GitHub Markdown Webhook Branch Protection Rule Created Example
  slug: github-markdown-webhook-branch-protection-rule-created-example
- key_count: 7
  name: GitHub Markdown Webhook Branch Protection Rule Deleted Example
  slug: github-markdown-webhook-branch-protection-rule-deleted-example
- key_count: 8
  name: GitHub Markdown Webhook Branch Protection Rule Edited Example
  slug: github-markdown-webhook-branch-protection-rule-edited-example
- key_count: 9
  name: GitHub Markdown Webhook Cache Sync Example
  slug: github-markdown-webhook-cache-sync-example
- key_count: 6
  name: GitHub Markdown Webhook Check Run Completed Example
  slug: github-markdown-webhook-check-run-completed-example
- key_count: 1
  name: GitHub Markdown Webhook Check Run Completed Form Encoded Example
  slug: github-markdown-webhook-check-run-completed-form-encoded-example
- key_count: 6
  name: GitHub Markdown Webhook Check Run Created Example
  slug: github-markdown-webhook-check-run-created-example
- key_count: 1
  name: GitHub Markdown Webhook Check Run Created Form Encoded Example
  slug: github-markdown-webhook-check-run-created-form-encoded-example
- key_count: 5
  name: GitHub Meta Api Overview Example
  slug: github-meta-api-overview-example
- key_count: 7
  name: GitHub Meta Webhook Branch Protection Rule Created Example
  slug: github-meta-webhook-branch-protection-rule-created-example
- key_count: 7
  name: GitHub Meta Webhook Branch Protection Rule Deleted Example
  slug: github-meta-webhook-branch-protection-rule-deleted-example
- key_count: 8
  name: GitHub Meta Webhook Branch Protection Rule Edited Example
  slug: github-meta-webhook-branch-protection-rule-edited-example
- key_count: 9
  name: GitHub Meta Webhook Cache Sync Example
  slug: github-meta-webhook-cache-sync-example
- key_count: 6
  name: GitHub Meta Webhook Check Run Completed Example
  slug: github-meta-webhook-check-run-completed-example
- key_count: 1
  name: GitHub Meta Webhook Check Run Completed Form Encoded Example
  slug: github-meta-webhook-check-run-completed-form-encoded-example
- key_count: 6
  name: GitHub Meta Webhook Check Run Created Example
  slug: github-meta-webhook-check-run-created-example
- key_count: 4
  name: GitHub Networks Basic Error Example
  slug: github-networks-basic-error-example
- key_count: 8
  name: GitHub Networks Event Example
  slug: github-networks-event-example
- key_count: 7
  name: GitHub Networks Webhook Branch Protection Rule Created Example
  slug: github-networks-webhook-branch-protection-rule-created-example
- key_count: 7
  name: GitHub Networks Webhook Branch Protection Rule Deleted Example
  slug: github-networks-webhook-branch-protection-rule-deleted-example
- key_count: 8
  name: GitHub Networks Webhook Branch Protection Rule Edited Example
  slug: github-networks-webhook-branch-protection-rule-edited-example
- key_count: 9
  name: GitHub Networks Webhook Cache Sync Example
  slug: github-networks-webhook-cache-sync-example
- key_count: 6
  name: GitHub Networks Webhook Check Run Completed Example
  slug: github-networks-webhook-check-run-completed-example
- key_count: 1
  name: GitHub Networks Webhook Check Run Completed Form Encoded Example
  slug: github-networks-webhook-check-run-completed-form-encoded-example
- key_count: 4
  name: GitHub Notifications Basic Error Example
  slug: github-notifications-basic-error-example
- key_count: 9
  name: GitHub Notifications Thread Example
  slug: github-notifications-thread-example
- key_count: 7
  name: GitHub Notifications Thread Subscription Example
  slug: github-notifications-thread-subscription-example
- key_count: 7
  name: GitHub Notifications Webhook Branch Protection Rule Created Example
  slug: github-notifications-webhook-branch-protection-rule-created-example
- key_count: 7
  name: GitHub Notifications Webhook Branch Protection Rule Deleted Example
  slug: github-notifications-webhook-branch-protection-rule-deleted-example
- key_count: 8
  name: GitHub Notifications Webhook Branch Protection Rule Edited Example
  slug: github-notifications-webhook-branch-protection-rule-edited-example
- key_count: 9
  name: GitHub Notifications Webhook Cache Sync Example
  slug: github-notifications-webhook-cache-sync-example
- key_count: 6
  name: GitHub Notifications Webhook Check Run Completed Example
  slug: github-notifications-webhook-check-run-completed-example
- key_count: 10
  name: GitHub Openapi Global Hook 2 Example
  slug: github-openapi-global-hook-2-example
- key_count: 10
  name: GitHub Openapi Global Hook Example
  slug: github-openapi-global-hook-example
- key_count: 10
  name: GitHub Openapi Ldap Mapping Team Example
  slug: github-openapi-ldap-mapping-team-example
- key_count: 10
  name: GitHub Openapi Ldap Mapping User Example
  slug: github-openapi-ldap-mapping-user-example
- key_count: 10
  name: GitHub Openapi Organization Simple Example
  slug: github-openapi-organization-simple-example
- key_count: 9
  name: GitHub Openapi Pre Receive Environment Example
  slug: github-openapi-pre-receive-environment-example
- key_count: 10
  name: GitHub Openapi Public Key Full Example
  slug: github-openapi-public-key-full-example
- key_count: 10
  name: GitHub Openapi Root Example
  slug: github-openapi-root-example
- key_count: 10
  name: GitHub Organization Example
  slug: github-organization-example
- key_count: 4
  name: GitHub Organizations Basic Error Example
  slug: github-organizations-basic-error-example
- key_count: 8
  name: GitHub Organizations Organization Custom Repository Role Example
  slug: github-organizations-organization-custom-repository-role-example
- key_count: 10
  name: GitHub Organizations Organization Full Example
  slug: github-organizations-organization-full-example
- key_count: 10
  name: GitHub Organizations Organization Simple Example
  slug: github-organizations-organization-simple-example
- key_count: 6
  name: GitHub Organizations Scim Error Example
  slug: github-organizations-scim-error-example
- key_count: 10
  name: GitHub Organizations Simple User Example
  slug: github-organizations-simple-user-example
- key_count: 3
  name: GitHub Organizations Validation Error Example
  slug: github-organizations-validation-error-example
- key_count: 3
  name: GitHub Organizations Validation Error Simple Example
  slug: github-organizations-validation-error-simple-example
- key_count: 4
  name: GitHub Projects Basic Error Example
  slug: github-projects-basic-error-example
- key_count: 10
  name: GitHub Projects Project Card Example
  slug: github-projects-project-card-example
- key_count: 2
  name: GitHub Projects Project Collaborator Permission Example
  slug: github-projects-project-collaborator-permission-example
- key_count: 8
  name: GitHub Projects Project Column Example
  slug: github-projects-project-column-example
- key_count: 10
  name: GitHub Projects Project Example
  slug: github-projects-project-example
- key_count: 10
  name: GitHub Projects Team Project Example
  slug: github-projects-team-project-example
- key_count: 3
  name: GitHub Projects Validation Error Example
  slug: github-projects-validation-error-example
- key_count: 3
  name: GitHub Projects Validation Error Simple Example
  slug: github-projects-validation-error-simple-example
- key_count: 10
  name: GitHub Pull Request Example
  slug: github-pull-request-example
- key_count: 4
  name: GitHub Rate Limit  Basic Error Example
  slug: github-rate-limit--basic-error-example
- key_count: 4
  name: GitHub Rate Limit  Rate Limit Example
  slug: github-rate-limit--rate-limit-example
- key_count: 2
  name: GitHub Rate Limit  Rate Limit Overview Example
  slug: github-rate-limit--rate-limit-overview-example
- key_count: 4
  name: GitHub Repo Actions Api Basic Error Example
  slug: github-repo-actions-api-basic-error-example
- key_count: 5
  name: GitHub Repo Actions Api Code Of Conduct Example
  slug: github-repo-actions-api-code-of-conduct-example
- key_count: 6
  name: GitHub Repo Actions Api Nullable License Simple Example
  slug: github-repo-actions-api-nullable-license-simple-example
- key_count: 10
  name: GitHub Repo Actions Api Nullable Simple User Example
  slug: github-repo-actions-api-nullable-simple-user-example
- key_count: 10
  name: GitHub Repo Actions Api Repository Example
  slug: github-repo-actions-api-repository-example
- key_count: 6
  name: GitHub Repo Actions Api Scim Error Example
  slug: github-repo-actions-api-scim-error-example
- key_count: 10
  name: GitHub Repo Actions Api Simple User Example
  slug: github-repo-actions-api-simple-user-example
- key_count: 3
  name: GitHub Repo Actions Api Validation Error Simple Example
  slug: github-repo-actions-api-validation-error-simple-example
- key_count: 4
  name: GitHub Repo Autolinks Api Autolink Example
  slug: github-repo-autolinks-api-autolink-example
- key_count: 4
  name: GitHub Repo Autolinks Api Basic Error Example
  slug: github-repo-autolinks-api-basic-error-example
- key_count: 3
  name: GitHub Repo Autolinks Api Validation Error Example
  slug: github-repo-autolinks-api-validation-error-example
- key_count: 4
  name: GitHub Repo Branches Api Basic Error Example
  slug: github-repo-branches-api-basic-error-example
- key_count: 10
  name: GitHub Repo Branches Api Integration Example
  slug: github-repo-branches-api-integration-example
- key_count: 10
  name: GitHub Repo Branches Api Nullable Simple User Example
  slug: github-repo-branches-api-nullable-simple-user-example
- key_count: 10
  name: GitHub Repo Branches Api Nullable Team Simple Example
  slug: github-repo-branches-api-nullable-team-simple-example
- key_count: 10
  name: GitHub Repo Branches Api Simple User Example
  slug: github-repo-branches-api-simple-user-example
- key_count: 3
  name: GitHub Repo Branches Api Validation Error Example
  slug: github-repo-branches-api-validation-error-example
- key_count: 3
  name: GitHub Repo Branches Api Validation Error Simple Example
  slug: github-repo-branches-api-validation-error-simple-example
- key_count: 4
  name: GitHub Repo Code Scanning Api Basic Error Example
  slug: github-repo-code-scanning-api-basic-error-example
- key_count: 10
  name: GitHub Repo Code Scanning Api Nullable Simple User Example
  slug: github-repo-code-scanning-api-nullable-simple-user-example
- key_count: 6
  name: GitHub Repo Code Scanning Api Scim Error Example
  slug: github-repo-code-scanning-api-scim-error-example
- key_count: 4
  name: GitHub Repo Collaborators Api Basic Error Example
  slug: github-repo-collaborators-api-basic-error-example
- key_count: 10
  name: GitHub Repo Collaborators Api Collaborator Example
  slug: github-repo-collaborators-api-collaborator-example
- key_count: 10
  name: GitHub Repo Collaborators Api Nullable Collaborator Example
  slug: github-repo-collaborators-api-nullable-collaborator-example
- key_count: 3
  name: GitHub Repo Collaborators Api Repository Collaborator Permission Example
  slug: github-repo-collaborators-api-repository-collaborator-permission-example
- key_count: 3
  name: GitHub Repo Collaborators Api Validation Error Example
  slug: github-repo-collaborators-api-validation-error-example
- key_count: 4
  name: GitHub Repo Dependabot Api Basic Error Example
  slug: github-repo-dependabot-api-basic-error-example
- key_count: 10
  name: GitHub Repo Dependabot Api Nullable Simple User Example
  slug: github-repo-dependabot-api-nullable-simple-user-example
- key_count: 6
  name: GitHub Repo Dependabot Api Scim Error Example
  slug: github-repo-dependabot-api-scim-error-example
- key_count: 3
  name: GitHub Repo Dependabot Api Validation Error Simple Example
  slug: github-repo-dependabot-api-validation-error-simple-example
- key_count: 4
  name: GitHub Repo Hooks Api Basic Error Example
  slug: github-repo-hooks-api-basic-error-example
- key_count: 10
  name: GitHub Repo Hooks Api Hook Delivery Item Example
  slug: github-repo-hooks-api-hook-delivery-item-example
- key_count: 6
  name: GitHub Repo Hooks Api Scim Error Example
  slug: github-repo-hooks-api-scim-error-example
- key_count: 4
  name: GitHub Repo Hooks Api Webhook Config Example
  slug: github-repo-hooks-api-webhook-config-example
- key_count: 5
  name: GitHub Repo Invitations Api Code Of Conduct Example
  slug: github-repo-invitations-api-code-of-conduct-example
- key_count: 10
  name: GitHub Repo Invitations Api Minimal Repository Example
  slug: github-repo-invitations-api-minimal-repository-example
- key_count: 10
  name: GitHub Repo Invitations Api Nullable Simple User Example
  slug: github-repo-invitations-api-nullable-simple-user-example
- key_count: 10
  name: GitHub Repo Invitations Api Repository Invitation Example
  slug: github-repo-invitations-api-repository-invitation-example
- key_count: 3
  name: GitHub Repo Invitations Api Security And Analysis Example
  slug: github-repo-invitations-api-security-and-analysis-example
- key_count: 10
  name: GitHub Repo Invitations Api Simple User Example
  slug: github-repo-invitations-api-simple-user-example
- key_count: 4
  name: GitHub Repo Issues Api Basic Error Example
  slug: github-repo-issues-api-basic-error-example
- key_count: 10
  name: GitHub Repo Issues Api Integration Example
  slug: github-repo-issues-api-integration-example
- key_count: 6
  name: GitHub Repo Issues Api Nullable License Simple Example
  slug: github-repo-issues-api-nullable-license-simple-example
- key_count: 10
  name: GitHub Repo Issues Api Nullable Simple User Example
  slug: github-repo-issues-api-nullable-simple-user-example
- key_count: 10
  name: GitHub Repo Issues Api Repository Example
  slug: github-repo-issues-api-repository-example
- key_count: 6
  name: GitHub Repo Issues Api Scim Error Example
  slug: github-repo-issues-api-scim-error-example
- key_count: 10
  name: GitHub Repo Issues Api Simple User Example
  slug: github-repo-issues-api-simple-user-example
- key_count: 3
  name: GitHub Repo Issues Api Validation Error Example
  slug: github-repo-issues-api-validation-error-example
- key_count: 4
  name: GitHub Repo Projects Api Basic Error Example
  slug: github-repo-projects-api-basic-error-example
- key_count: 10
  name: GitHub Repo Projects Api Nullable Simple User Example
  slug: github-repo-projects-api-nullable-simple-user-example
- key_count: 10
  name: GitHub Repo Projects Api Project Example
  slug: github-repo-projects-api-project-example
- key_count: 3
  name: GitHub Repo Projects Api Validation Error Simple Example
  slug: github-repo-projects-api-validation-error-simple-example
- key_count: 4
  name: GitHub Repo Pulls Api Basic Error Example
  slug: github-repo-pulls-api-basic-error-example
- key_count: 6
  name: GitHub Repo Pulls Api Nullable License Simple Example
  slug: github-repo-pulls-api-nullable-license-simple-example
- key_count: 10
  name: GitHub Repo Pulls Api Nullable Milestone Example
  slug: github-repo-pulls-api-nullable-milestone-example
- key_count: 10
  name: GitHub Repo Pulls Api Nullable Simple User Example
  slug: github-repo-pulls-api-nullable-simple-user-example
- key_count: 10
  name: GitHub Repo Pulls Api Repository Example
  slug: github-repo-pulls-api-repository-example
- key_count: 10
  name: GitHub Repo Pulls Api Simple User Example
  slug: github-repo-pulls-api-simple-user-example
- key_count: 3
  name: GitHub Repo Pulls Api Validation Error Example
  slug: github-repo-pulls-api-validation-error-example
- key_count: 3
  name: GitHub Repo Pulls Api Validation Error Simple Example
  slug: github-repo-pulls-api-validation-error-simple-example
- key_count: 4
  name: GitHub Repo Subscription Api Basic Error Example
  slug: github-repo-subscription-api-basic-error-example
- key_count: 6
  name: GitHub Repo Subscription Api Repository Subscription Example
  slug: github-repo-subscription-api-repository-subscription-example
- key_count: 10
  name: GitHub Repo Tags Api App Permissions Example
  slug: github-repo-tags-api-app-permissions-example
- key_count: 4
  name: GitHub Repo Tags Api Basic Error Example
  slug: github-repo-tags-api-basic-error-example
- key_count: 10
  name: GitHub Repo Tags Api Enterprise Example
  slug: github-repo-tags-api-enterprise-example
- key_count: 10
  name: GitHub Repo Tags Api Nullable Simple User Example
  slug: github-repo-tags-api-nullable-simple-user-example
- key_count: 6
  name: GitHub Repo Tags Api Scim Error Example
  slug: github-repo-tags-api-scim-error-example
- key_count: 10
  name: GitHub Repo Tags Api Simple User Example
  slug: github-repo-tags-api-simple-user-example
- key_count: 3
  name: GitHub Repo Tags Api Validation Error Example
  slug: github-repo-tags-api-validation-error-example
- key_count: 3
  name: GitHub Repo Tags Api Validation Error Simple Example
  slug: github-repo-tags-api-validation-error-simple-example
- key_count: 10
  name: GitHub Repos Api App Permissions Example
  slug: github-repos-api-app-permissions-example
- key_count: 4
  name: GitHub Repos Api Basic Error Example
  slug: github-repos-api-basic-error-example
- key_count: 10
  name: GitHub Repos Api Enterprise Example
  slug: github-repos-api-enterprise-example
- key_count: 10
  name: GitHub Repos Api Nullable Simple User Example
  slug: github-repos-api-nullable-simple-user-example
- key_count: 6
  name: GitHub Repos Api Scim Error Example
  slug: github-repos-api-scim-error-example
- key_count: 10
  name: GitHub Repos Api Simple User Example
  slug: github-repos-api-simple-user-example
- key_count: 3
  name: GitHub Repos Api Validation Error Example
  slug: github-repos-api-validation-error-example
- key_count: 3
  name: GitHub Repos Api Validation Error Simple Example
  slug: github-repos-api-validation-error-simple-example
- key_count: 10
  name: GitHub Repository Example
  slug: github-repository-example
- key_count: 4
  name: GitHub Scim Group Response Example
  slug: github-scim-group-response-example
- key_count: 4
  name: GitHub Scim Meta Example
  slug: github-scim-meta-example
- key_count: 6
  name: GitHub Scim Scim Error Example
  slug: github-scim-scim-error-example
- key_count: 4
  name: GitHub Scim User Name Response Example
  slug: github-scim-user-name-response-example
- key_count: 8
  name: GitHub Scim User Response Example
  slug: github-scim-user-response-example
- key_count: 2
  name: GitHub Setup Configuration Status Example
  slug: github-setup-configuration-status-example
- key_count: 2
  name: GitHub Setup Enterprise Settings Example
  slug: github-setup-enterprise-settings-example
- key_count: 3
  name: GitHub Setup Maintenance Status Example
  slug: github-setup-maintenance-status-example
- key_count: 2
  name: GitHub Setup Ssh Key Example
  slug: github-setup-ssh-key-example
- key_count: 4
  name: GitHub Teams Basic Error Example
  slug: github-teams-basic-error-example
- key_count: 10
  name: GitHub Teams Ldap Mapping Team Example
  slug: github-teams-ldap-mapping-team-example
- key_count: 5
  name: GitHub Teams Reaction Example
  slug: github-teams-reaction-example
- key_count: 10
  name: GitHub Teams Team Discussion Comment Example
  slug: github-teams-team-discussion-comment-example
- key_count: 10
  name: GitHub Teams Team Discussion Example
  slug: github-teams-team-discussion-example
- key_count: 10
  name: GitHub Teams Team Example
  slug: github-teams-team-example
- key_count: 10
  name: GitHub Teams Team Full Example
  slug: github-teams-team-full-example
- key_count: 3
  name: GitHub Teams Validation Error Example
  slug: github-teams-validation-error-example
- key_count: 10
  name: GitHub User Example
  slug: github-user-example
- key_count: 4
  name: GitHub Users Api Basic Error Example
  slug: github-users-api-basic-error-example
- key_count: 10
  name: GitHub Users Api Ldap Mapping User Example
  slug: github-users-api-ldap-mapping-user-example
- key_count: 10
  name: GitHub Users Api Public User Example
  slug: github-users-api-public-user-example
- key_count: 6
  name: GitHub Users Api Scim Error Example
  slug: github-users-api-scim-error-example
- key_count: 10
  name: GitHub Users Api Simple User Example
  slug: github-users-api-simple-user-example
- key_count: 2
  name: GitHub Users Api Starred Repository Example
  slug: github-users-api-starred-repository-example
- key_count: 3
  name: GitHub Users Api Validation Error Example
  slug: github-users-api-validation-error-example
- key_count: 3
  name: GitHub Users Api Validation Error Simple Example
  slug: github-users-api-validation-error-simple-example
- key_count: 10
  name: GitHub Webhook Delivery Example
  slug: github-webhook-delivery-example
features:
- REST API and GraphQL API for repositories, issues, PRs, releases, and Actions
- GitHub Apps with up to 15,000 requests/hour on Enterprise Cloud
- OAuth App authorization and fine-grained personal access tokens
- GitHub Actions workflow execution with self-hosted and GitHub-hosted runners
- GitHub Packages container, npm, Maven, NuGet, RubyGems, and Gradle registries
- GitHub Codespaces cloud development environments
- GitHub Copilot AI pair programmer (separate per-seat licensing)
- Audit log API and webhook event delivery
- Branch protection, required reviewers, code owners, environments
- 'Secondary rate limits: 100 concurrent / 900 points-per-minute / 80 content-generating-per-minute'
- Git LFS API at 3,000 requests/minute (authenticated)
- Conditional requests with ETag/If-None-Match return 304 without consuming rate limit
- OIDC token exchange for cloud provider federation
- SAML SSO, SCIM, and SSH certificate authority on Enterprise Cloud
- GitHub Marketplace for app distribution and billing
finops:
- has_sources: true
  method: derived
  name: GitHub Finops
  primary_unit: user
  service_category: ''
  slug: github-finops
  template: false
graphqls:
- description: The GitHub GraphQL API provides a flexible query language for accessing GitHub data, allowing clients to request exactly the fields they need in a single request. It supports queries, mutations, and s
  name: GitHub GraphQL API
  slug: github-graphql
image: https://github.githubassets.com/images/modules/logos_page/GitHub-Mark.png
json_schemas:
- name: ActionsPublicKey
  property_count: 6
  slug: github-actions-public-key
- name: Actions Secret
  property_count: 3
  slug: github-actions-secret
- name: Actions Variable
  property_count: 4
  slug: github-actions-variable
- name: advanced-security-active-committers
  property_count: 3
  slug: github-advanced-security-active-committers
- name: Api Overview
  property_count: 5
  slug: github-api-overview
- name: application-grant
  property_count: 7
  slug: github-app-api-application-grant
- name: authorization
  property_count: 15
  slug: github-app-api-authorization
- name: hook-delivery
  property_count: 14
  slug: github-app-api-hook-delivery
- name: installation
  property_count: 20
  slug: github-app-api-installation
- name: integration
  property_count: 17
  slug: github-app-api-integration
- name: webhook-config
  property_count: 4
  slug: github-app-api-webhook-config
- name: App Permissions
  property_count: 45
  slug: github-app-permissions
- name: Application Grant
  property_count: 7
  slug: github-application-grant
- name: audit-log-event
  property_count: 43
  slug: github-audit-log-event
- name: global-hook-2
  property_count: 10
  slug: github-auth-api-global-hook-2
- name: global-hook
  property_count: 10
  slug: github-auth-api-global-hook
- name: ldap-mapping-team
  property_count: 13
  slug: github-auth-api-ldap-mapping-team
- name: ldap-mapping-user
  property_count: 42
  slug: github-auth-api-ldap-mapping-user
- name: organization-simple
  property_count: 12
  slug: github-auth-api-organization-simple
- name: pre-receive-environment
  property_count: 9
  slug: github-auth-api-pre-receive-environment
- name: public-key-full
  property_count: 11
  slug: github-auth-api-public-key-full
- name: root
  property_count: 33
  slug: github-auth-api-root
- name: Authorization
  property_count: 15
  slug: github-authorization
- name: Base Gist
  property_count: 20
  slug: github-base-gist
- name: Blob
  property_count: 7
  slug: github-blob
- name: Branch Restriction Policy
  property_count: 7
  slug: github-branch-restriction-policy
- name: Campaign state
  property_count: 0
  slug: github-campaign-state
- name: Campaign summary
  property_count: 13
  slug: github-campaign-summary
- name: Check Annotation
  property_count: 10
  slug: github-check-annotation
- name: CheckRun
  property_count: 17
  slug: github-check-run
- name: Check Suite Preference
  property_count: 2
  slug: github-check-suite-preference
- name: CheckSuite
  property_count: 19
  slug: github-check-suite
- name: code-of-conduct
  property_count: 5
  slug: github-code-of-conduct-api-code-of-conduct
- name: webhook-branch-protection-rule-created
  property_count: 7
  slug: github-code-of-conduct-api-webhook-branch-protection-rule-created
- name: webhook-branch-protection-rule-deleted
  property_count: 7
  slug: github-code-of-conduct-api-webhook-branch-protection-rule-deleted
- name: webhook-branch-protection-rule-edited
  property_count: 8
  slug: github-code-of-conduct-api-webhook-branch-protection-rule-edited
- name: webhook-cache-sync
  property_count: 9
  slug: github-code-of-conduct-api-webhook-cache-sync
- name: webhook-check-run-completed-form-encoded
  property_count: 1
  slug: github-code-of-conduct-api-webhook-check-run-completed-form-encoded
- name: webhook-check-run-completed
  property_count: 6
  slug: github-code-of-conduct-api-webhook-check-run-completed
- name: webhook-check-run-created
  property_count: 6
  slug: github-code-of-conduct-api-webhook-check-run-created
- name: Code Of Conduct
  property_count: 5
  slug: github-code-of-conduct
- name: code-quality-finding
  property_count: 7
  slug: github-code-quality-finding
- name: code-quality-setup
  property_count: 7
  slug: github-code-quality-setup
- name: code-quality-setup-update-response
  property_count: 2
  slug: github-code-quality-setup-update-response
- name: code-quality-setup-update
  property_count: 5
  slug: github-code-quality-setup-update
- name: code-scanning-alert-instance
  property_count: 10
  slug: github-code-scanning-alert-instance
- name: code-scanning-alert-items
  property_count: 15
  slug: github-code-scanning-alert-items
- name: code-scanning-alert
  property_count: 15
  slug: github-code-scanning-alert
- name: code-scanning-analysis
  property_count: 15
  slug: github-code-scanning-analysis
- name: code-scanning-default-setup-options
  property_count: 2
  slug: github-code-scanning-default-setup-options
- name: code-scanning-default-setup
  property_count: 4
  slug: github-code-scanning-default-setup
- name: code-scanning-options
  property_count: 1
  slug: github-code-scanning-options
- name: code-scanning-organization-alert-items
  property_count: 16
  slug: github-code-scanning-organization-alert-items
- name: Code Search Result Item
  property_count: 13
  slug: github-code-search-result-item
- name: code-security-configuration-for-repository
  property_count: 2
  slug: github-code-security-configuration-for-repository
- name: code-security-configuration-repositories
  property_count: 2
  slug: github-code-security-configuration-repositories
- name: code-security-configuration
  property_count: 32
  slug: github-code-security-configuration
- name: code-security-default-configurations
  property_count: 0
  slug: github-code-security-default-configurations
- name: code-of-conduct
  property_count: 5
  slug: github-codes-code-of-conduct
- name: Fetches information about an export of a codespace.
  property_count: 7
  slug: github-codespace-export-details
- name: Codespace machine
  property_count: 7
  slug: github-codespace-machine
- name: Codespace
  property_count: 32
  slug: github-codespace
- name: Codespace
  property_count: 31
  slug: github-codespace-with-full-repository
- name: GitHub Commit
  property_count: 11
  slug: github-commit
- name: Commit Search Result Item
  property_count: 12
  slug: github-commit-search-result-item
- name: Copilot Organization Details
  property_count: 7
  slug: github-copilot-organization-details
- name: Copilot Business Seat Detail
  property_count: 10
  slug: github-copilot-seat-details
- name: Copilot Space Collaborator
  property_count: 0
  slug: github-copilot-space-collaborator
- name: Copilot Space Resource
  property_count: 6
  slug: github-copilot-space-resource
- name: Space
  property_count: 13
  slug: github-copilot-space
- name: dependabot-alert
  property_count: 15
  slug: github-dependabot-alert
- name: dependabot-alert-with-repository
  property_count: 16
  slug: github-dependabot-alert-with-repository
- name: DependabotPublicKey
  property_count: 2
  slug: github-dependabot-public-key
- name: Dependabot Secret
  property_count: 3
  slug: github-dependabot-secret
- name: Dependency Graph Diff
  property_count: 0
  slug: github-dependency-graph-diff
- name: Dependency Graph SPDX SBOM
  property_count: 1
  slug: github-dependency-graph-spdx-sbom
- name: Deployment
  property_count: 18
  slug: github-deployment
- name: webhook-branch-protection-rule-created
  property_count: 7
  slug: github-emojis-webhook-branch-protection-rule-created
- name: webhook-branch-protection-rule-deleted
  property_count: 7
  slug: github-emojis-webhook-branch-protection-rule-deleted
- name: webhook-branch-protection-rule-edited
  property_count: 8
  slug: github-emojis-webhook-branch-protection-rule-edited
- name: webhook-cache-sync
  property_count: 9
  slug: github-emojis-webhook-cache-sync
- name: webhook-check-run-completed-form-encoded
  property_count: 1
  slug: github-emojis-webhook-check-run-completed-form-encoded
- name: webhook-check-run-completed
  property_count: 6
  slug: github-emojis-webhook-check-run-completed
- name: Empty Object
  property_count: 0
  slug: github-empty-object
- name: Enterprise Security Analysis Settings
  property_count: 5
  slug: github-enterprise-security-analysis-settings
- name: enterprise-settings
  property_count: 2
  slug: github-enterprise-settings
- name: Event
  property_count: 8
  slug: github-event
- name: global-hook-2
  property_count: 10
  slug: github-events-api-global-hook-2
- name: global-hook
  property_count: 10
  slug: github-events-api-global-hook
- name: ldap-mapping-team
  property_count: 13
  slug: github-events-api-ldap-mapping-team
- name: ldap-mapping-user
  property_count: 42
  slug: github-events-api-ldap-mapping-user
- name: organization-simple
  property_count: 12
  slug: github-events-api-organization-simple
- name: pre-receive-environment
  property_count: 9
  slug: github-events-api-pre-receive-environment
- name: public-key-full
  property_count: 11
  slug: github-events-api-public-key-full
- name: root
  property_count: 33
  slug: github-events-api-root
- name: ExternalGroup
  property_count: 5
  slug: github-external-group
- name: Feed
  property_count: 11
  slug: github-feed
- name: feed
  property_count: 11
  slug: github-feeds-feed
- name: webhook-branch-protection-rule-created
  property_count: 7
  slug: github-feeds-webhook-branch-protection-rule-created
- name: webhook-branch-protection-rule-deleted
  property_count: 7
  slug: github-feeds-webhook-branch-protection-rule-deleted
- name: webhook-branch-protection-rule-edited
  property_count: 8
  slug: github-feeds-webhook-branch-protection-rule-edited
- name: webhook-cache-sync
  property_count: 9
  slug: github-feeds-webhook-cache-sync
- name: webhook-check-run-completed
  property_count: 6
  slug: github-feeds-webhook-check-run-completed
- name: Full Repository
  property_count: 102
  slug: github-full-repository
- name: Gist Comment
  property_count: 8
  slug: github-gist-comment
- name: Gist Commit
  property_count: 5
  slug: github-gist-commit
- name: Gist Simple
  property_count: 21
  slug: github-gist-simple
- name: base-gist
  property_count: 20
  slug: github-gists-base-gist
- name: basic-error
  property_count: 4
  slug: github-gists-basic-error
- name: gist-comment
  property_count: 8
  slug: github-gists-gist-comment
- name: gist-commit
  property_count: 5
  slug: github-gists-gist-commit
- name: gist-simple
  property_count: 21
  slug: github-gists-gist-simple
- name: public-user
  property_count: 39
  slug: github-gists-public-user
- name: validation-error
  property_count: 3
  slug: github-gists-validation-error
- name: webhook-branch-protection-rule-created
  property_count: 7
  slug: github-gists-webhook-branch-protection-rule-created
- name: Git Commit
  property_count: 10
  slug: github-git-commit
- name: Git Reference
  property_count: 4
  slug: github-git-ref
- name: Git Tag
  property_count: 8
  slug: github-git-tag
- name: Git Tree
  property_count: 4
  slug: github-git-tree
- name: Gitignore Template
  property_count: 2
  slug: github-gitignore-template
- name: gitignore-template
  property_count: 2
  slug: github-gitignore-templates-gitignore-template
- name: webhook-branch-protection-rule-created
  property_count: 7
  slug: github-gitignore-templates-webhook-branch-protection-rule-created
- name: webhook-branch-protection-rule-deleted
  property_count: 7
  slug: github-gitignore-templates-webhook-branch-protection-rule-deleted
- name: webhook-branch-protection-rule-edited
  property_count: 8
  slug: github-gitignore-templates-webhook-branch-protection-rule-edited
- name: webhook-cache-sync
  property_count: 9
  slug: github-gitignore-templates-webhook-cache-sync
- name: webhook-check-run-completed-form-encoded
  property_count: 1
  slug: github-gitignore-templates-webhook-check-run-completed-form-encoded
- name: webhook-check-run-completed
  property_count: 6
  slug: github-gitignore-templates-webhook-check-run-completed
- name: webhook-check-run-created
  property_count: 6
  slug: github-gitignore-templates-webhook-check-run-created
- name: global-advisory
  property_count: 23
  slug: github-global-advisory
- name: GPG Key
  property_count: 15
  slug: github-gpg-key
- name: Simple webhook delivery
  property_count: 11
  slug: github-hook-delivery-item
- name: Webhook delivery
  property_count: 14
  slug: github-hook-delivery
- name: app-permissions
  property_count: 45
  slug: github-installation-app-permissions
- name: basic-error
  property_count: 4
  slug: github-installation-basic-error
- name: installation
  property_count: 20
  slug: github-installation-installation
- name: installation-token
  property_count: 8
  slug: github-installation-installation-token
- name: integration-installation-request
  property_count: 5
  slug: github-installation-integration-installation-request
- name: Installation
  property_count: 20
  slug: github-installation
- name: validation-error
  property_count: 3
  slug: github-installation-validation-error
- name: webhook-branch-protection-rule-created
  property_count: 7
  slug: github-installation-webhook-branch-protection-rule-created
- name: webhook-branch-protection-rule-deleted
  property_count: 7
  slug: github-installation-webhook-branch-protection-rule-deleted
- name: GitHub app
  property_count: 17
  slug: github-integration
- name: Interaction Limits Pull Request Bypass List
  property_count: 1
  slug: github-interaction-limit-pull-request-bypass-list
- name: Interaction Limits
  property_count: 3
  slug: github-interaction-limit-response
- name: Interaction Restrictions
  property_count: 2
  slug: github-interaction-limit
- name: Issue Comment
  property_count: 14
  slug: github-issue-comment
- name: Issue Event
  property_count: 22
  slug: github-issue-event
- name: GitHub Issue
  property_count: 24
  slug: github-issue
- name: Issue Search Result Item
  property_count: 35
  slug: github-issue-search-result-item
- name: global-hook-2
  property_count: 10
  slug: github-issues-api-global-hook-2
- name: global-hook
  property_count: 10
  slug: github-issues-api-global-hook
- name: ldap-mapping-team
  property_count: 13
  slug: github-issues-api-ldap-mapping-team
- name: ldap-mapping-user
  property_count: 42
  slug: github-issues-api-ldap-mapping-user
- name: organization-simple
  property_count: 12
  slug: github-issues-api-organization-simple
- name: pre-receive-environment
  property_count: 9
  slug: github-issues-api-pre-receive-environment
- name: public-key-full
  property_count: 11
  slug: github-issues-api-public-key-full
- name: root
  property_count: 33
  slug: github-issues-api-root
- name: Job
  property_count: 23
  slug: github-job
- name: Key
  property_count: 7
  slug: github-key
- name: Ldap Private User
  property_count: 42
  slug: github-ldap-mapping-user
- name: License Content
  property_count: 13
  slug: github-license-content
- name: License
  property_count: 13
  slug: github-license
- name: License Simple
  property_count: 6
  slug: github-license-simple
- name: basic-error
  property_count: 4
  slug: github-licenses-basic-error
- name: license
  property_count: 13
  slug: github-licenses-license
- name: webhook-branch-protection-rule-created
  property_count: 7
  slug: github-licenses-webhook-branch-protection-rule-created
- name: webhook-branch-protection-rule-deleted
  property_count: 7
  slug: github-licenses-webhook-branch-protection-rule-deleted
- name: webhook-branch-protection-rule-edited
  property_count: 8
  slug: github-licenses-webhook-branch-protection-rule-edited
- name: webhook-cache-sync
  property_count: 9
  slug: github-licenses-webhook-cache-sync
- name: webhook-check-run-completed-form-encoded
  property_count: 1
  slug: github-licenses-webhook-check-run-completed-form-encoded
- name: webhook-check-run-completed
  property_count: 6
  slug: github-licenses-webhook-check-run-completed
- name: ghes-config-nodes
  property_count: 2
  slug: github-manage-ghes-config-nodes
- name: ghes-replication-status
  property_count: 2
  slug: github-manage-ghes-replication-status
- name: webhook-branch-protection-rule-created
  property_count: 7
  slug: github-manage-webhook-branch-protection-rule-created
- name: webhook-branch-protection-rule-deleted
  property_count: 7
  slug: github-manage-webhook-branch-protection-rule-deleted
- name: webhook-branch-protection-rule-edited
  property_count: 8
  slug: github-manage-webhook-branch-protection-rule-edited
- name: webhook-cache-sync
  property_count: 9
  slug: github-manage-webhook-cache-sync
- name: webhook-check-run-completed
  property_count: 6
  slug: github-manage-webhook-check-run-completed
- name: webhook-branch-protection-rule-created
  property_count: 7
  slug: github-markdown-webhook-branch-protection-rule-created
- name: webhook-branch-protection-rule-deleted
  property_count: 7
  slug: github-markdown-webhook-branch-protection-rule-deleted
- name: webhook-branch-protection-rule-edited
  property_count: 8
  slug: github-markdown-webhook-branch-protection-rule-edited
- name: webhook-cache-sync
  property_count: 9
  slug: github-markdown-webhook-cache-sync
- name: webhook-check-run-completed-form-encoded
  property_count: 1
  slug: github-markdown-webhook-check-run-completed-form-encoded
- name: webhook-check-run-completed
  property_count: 6
  slug: github-markdown-webhook-check-run-completed
- name: webhook-check-run-created-form-encoded
  property_count: 1
  slug: github-markdown-webhook-check-run-created-form-encoded
- name: webhook-check-run-created
  property_count: 6
  slug: github-markdown-webhook-check-run-created
- name: api-overview
  property_count: 5
  slug: github-meta-api-overview
- name: webhook-branch-protection-rule-created
  property_count: 7
  slug: github-meta-webhook-branch-protection-rule-created
- name: webhook-branch-protection-rule-deleted
  property_count: 7
  slug: github-meta-webhook-branch-protection-rule-deleted
- name: webhook-branch-protection-rule-edited
  property_count: 8
  slug: github-meta-webhook-branch-protection-rule-edited
- name: webhook-cache-sync
  property_count: 9
  slug: github-meta-webhook-cache-sync
- name: webhook-check-run-completed-form-encoded
  property_count: 1
  slug: github-meta-webhook-check-run-completed-form-encoded
- name: webhook-check-run-completed
  property_count: 6
  slug: github-meta-webhook-check-run-completed
- name: webhook-check-run-created
  property_count: 6
  slug: github-meta-webhook-check-run-created
- name: Migration
  property_count: 18
  slug: github-migration
- name: Milestone
  property_count: 16
  slug: github-milestone
- name: Minimal Repository
  property_count: 87
  slug: github-minimal-repository
- name: Hosted compute network configuration
  property_count: 7
  slug: github-network-configuration
- name: Hosted compute network settings resource
  property_count: 5
  slug: github-network-settings
- name: basic-error
  property_count: 4
  slug: github-networks-basic-error
- name: event
  property_count: 8
  slug: github-networks-event
- name: webhook-branch-protection-rule-created
  property_count: 7
  slug: github-networks-webhook-branch-protection-rule-created
- name: webhook-branch-protection-rule-deleted
  property_count: 7
  slug: github-networks-webhook-branch-protection-rule-deleted
- name: webhook-branch-protection-rule-edited
  property_count: 8
  slug: github-networks-webhook-branch-protection-rule-edited
- name: webhook-cache-sync
  property_count: 9
  slug: github-networks-webhook-cache-sync
- name: webhook-check-run-completed-form-encoded
  property_count: 1
  slug: github-networks-webhook-check-run-completed-form-encoded
- name: webhook-check-run-completed
  property_count: 6
  slug: github-networks-webhook-check-run-completed
- name: basic-error
  property_count: 4
  slug: github-notifications-basic-error
- name: thread
  property_count: 9
  slug: github-notifications-thread
- name: thread-subscription
  property_count: 7
  slug: github-notifications-thread-subscription
- name: webhook-branch-protection-rule-created
  property_count: 7
  slug: github-notifications-webhook-branch-protection-rule-created
- name: webhook-branch-protection-rule-deleted
  property_count: 7
  slug: github-notifications-webhook-branch-protection-rule-deleted
- name: webhook-branch-protection-rule-edited
  property_count: 8
  slug: github-notifications-webhook-branch-protection-rule-edited
- name: webhook-cache-sync
  property_count: 9
  slug: github-notifications-webhook-cache-sync
- name: webhook-check-run-completed
  property_count: 6
  slug: github-notifications-webhook-check-run-completed
- name: Actions OIDC Subject customization
  property_count: 1
  slug: github-oidc-custom-sub
- name: global-hook-2
  property_count: 10
  slug: github-openapi-global-hook-2
- name: global-hook
  property_count: 10
  slug: github-openapi-global-hook
- name: ldap-mapping-team
  property_count: 13
  slug: github-openapi-ldap-mapping-team
- name: ldap-mapping-user
  property_count: 42
  slug: github-openapi-ldap-mapping-user
- name: organization-simple
  property_count: 12
  slug: github-openapi-organization-simple
- name: pre-receive-environment
  property_count: 9
  slug: github-openapi-pre-receive-environment
- name: public-key-full
  property_count: 11
  slug: github-openapi-public-key-full
- name: root
  property_count: 33
  slug: github-openapi-root
- name: Organization private registry
  property_count: 24
  slug: github-org-private-registry-configuration
- name: Organization private registry
  property_count: 25
  slug: github-org-private-registry-configuration-with-selected-repositories
- name: Actions Secret for an Organization
  property_count: 5
  slug: github-organization-actions-secret
- name: Actions Variable for an Organization
  property_count: 6
  slug: github-organization-actions-variable
- name: Organization Copilot Code Review Runner Configuration
  property_count: 5
  slug: github-organization-copilot-code-review-runner
- name: Organization Copilot Code Review Settings
  property_count: 2
  slug: github-organization-copilot-code-review-settings
- name: Dependabot Secret for an Organization
  property_count: 5
  slug: github-organization-dependabot-secret
- name: Organization Full
  property_count: 56
  slug: github-organization-full
- name: GitHub Organization
  property_count: 37
  slug: github-organization
- name: organization-secret-scanning-alert
  property_count: 18
  slug: github-organization-secret-scanning-alert
- name: basic-error
  property_count: 4
  slug: github-organizations-basic-error
- name: organization-custom-repository-role
  property_count: 8
  slug: github-organizations-organization-custom-repository-role
- name: organization-full
  property_count: 56
  slug: github-organizations-organization-full
- name: organization-simple
  property_count: 12
  slug: github-organizations-organization-simple
- name: scim-error
  property_count: 6
  slug: github-organizations-scim-error
- name: simple-user
  property_count: 21
  slug: github-organizations-simple-user
- name: validation-error
  property_count: 3
  slug: github-organizations-validation-error
- name: validation-error-simple
  property_count: 3
  slug: github-organizations-validation-error-simple
- name: Package
  property_count: 11
  slug: github-package
- name: Package Version
  property_count: 11
  slug: github-package-version
- name: Pending Deployment
  property_count: 5
  slug: github-pending-deployment
- name: Private User
  property_count: 42
  slug: github-private-user
- name: private-vulnerability-report-create
  property_count: 7
  slug: github-private-vulnerability-report-create
- name: Project Card
  property_count: 13
  slug: github-project-card
- name: Project Collaborator Permission
  property_count: 2
  slug: github-project-collaborator-permission
- name: Project Column
  property_count: 8
  slug: github-project-column
- name: Project
  property_count: 15
  slug: github-project
- name: basic-error
  property_count: 4
  slug: github-projects-basic-error
- name: project-card
  property_count: 13
  slug: github-projects-project-card
- name: project-collaborator-permission
  property_count: 2
  slug: github-projects-project-collaborator-permission
- name: project-column
  property_count: 8
  slug: github-projects-project-column
- name: project
  property_count: 15
  slug: github-projects-project
- name: team-project
  property_count: 16
  slug: github-projects-team-project
- name: validation-error
  property_count: 3
  slug: github-projects-validation-error
- name: validation-error-simple
  property_count: 3
  slug: github-projects-validation-error-simple
- name: Public User
  property_count: 39
  slug: github-public-user
- name: Pull Request Review Comment
  property_count: 29
  slug: github-pull-request-review-comment
- name: Pull Request Review
  property_count: 13
  slug: github-pull-request-review
- name: GitHub Pull Request
  property_count: 36
  slug: github-pull-request
- name: Pull Request Simple
  property_count: 36
  slug: github-pull-request-simple
- name: basic-error
  property_count: 4
  slug: github-rate-limit--basic-error
- name: rate-limit-overview
  property_count: 2
  slug: github-rate-limit--rate-limit-overview
- name: rate-limit
  property_count: 4
  slug: github-rate-limit--rate-limit
- name: Rate Limit Overview
  property_count: 2
  slug: github-rate-limit-overview
- name: Reaction
  property_count: 5
  slug: github-reaction
- name: basic-error
  property_count: 4
  slug: github-repo-actions-api-basic-error
- name: code-of-conduct
  property_count: 5
  slug: github-repo-actions-api-code-of-conduct
- name: nullable-license-simple
  property_count: 6
  slug: github-repo-actions-api-nullable-license-simple
- name: nullable-simple-user
  property_count: 21
  slug: github-repo-actions-api-nullable-simple-user
- name: repository
  property_count: 95
  slug: github-repo-actions-api-repository
- name: scim-error
  property_count: 6
  slug: github-repo-actions-api-scim-error
- name: simple-user
  property_count: 21
  slug: github-repo-actions-api-simple-user
- name: validation-error-simple
  property_count: 3
  slug: github-repo-actions-api-validation-error-simple
- name: autolink
  property_count: 4
  slug: github-repo-autolinks-api-autolink
- name: basic-error
  property_count: 4
  slug: github-repo-autolinks-api-basic-error
- name: validation-error
  property_count: 3
  slug: github-repo-autolinks-api-validation-error
- name: basic-error
  property_count: 4
  slug: github-repo-branches-api-basic-error
- name: integration
  property_count: 17
  slug: github-repo-branches-api-integration
- name: nullable-simple-user
  property_count: 21
  slug: github-repo-branches-api-nullable-simple-user
- name: nullable-team-simple
  property_count: 12
  slug: github-repo-branches-api-nullable-team-simple
- name: simple-user
  property_count: 21
  slug: github-repo-branches-api-simple-user
- name: validation-error
  property_count: 3
  slug: github-repo-branches-api-validation-error
- name: validation-error-simple
  property_count: 3
  slug: github-repo-branches-api-validation-error-simple
- name: basic-error
  property_count: 4
  slug: github-repo-code-scanning-api-basic-error
- name: nullable-simple-user
  property_count: 21
  slug: github-repo-code-scanning-api-nullable-simple-user
- name: scim-error
  property_count: 6
  slug: github-repo-code-scanning-api-scim-error
- name: basic-error
  property_count: 4
  slug: github-repo-collaborators-api-basic-error
- name: collaborator
  property_count: 22
  slug: github-repo-collaborators-api-collaborator
- name: nullable-collaborator
  property_count: 22
  slug: github-repo-collaborators-api-nullable-collaborator
- name: repository-collaborator-permission
  property_count: 3
  slug: github-repo-collaborators-api-repository-collaborator-permission
- name: validation-error
  property_count: 3
  slug: github-repo-collaborators-api-validation-error
- name: basic-error
  property_count: 4
  slug: github-repo-dependabot-api-basic-error
- name: nullable-simple-user
  property_count: 21
  slug: github-repo-dependabot-api-nullable-simple-user
- name: scim-error
  property_count: 6
  slug: github-repo-dependabot-api-scim-error
- name: validation-error-simple
  property_count: 3
  slug: github-repo-dependabot-api-validation-error-simple
- name: basic-error
  property_count: 4
  slug: github-repo-hooks-api-basic-error
- name: hook-delivery-item
  property_count: 12
  slug: github-repo-hooks-api-hook-delivery-item
- name: scim-error
  property_count: 6
  slug: github-repo-hooks-api-scim-error
- name: webhook-config
  property_count: 4
  slug: github-repo-hooks-api-webhook-config
- name: code-of-conduct
  property_count: 5
  slug: github-repo-invitations-api-code-of-conduct
- name: minimal-repository
  property_count: 87
  slug: github-repo-invitations-api-minimal-repository
- name: nullable-simple-user
  property_count: 21
  slug: github-repo-invitations-api-nullable-simple-user
- name: repository-invitation
  property_count: 10
  slug: github-repo-invitations-api-repository-invitation
- name: security-and-analysis
  property_count: 3
  slug: github-repo-invitations-api-security-and-analysis
- name: simple-user
  property_count: 21
  slug: github-repo-invitations-api-simple-user
- name: basic-error
  property_count: 4
  slug: github-repo-issues-api-basic-error
- name: integration
  property_count: 17
  slug: github-repo-issues-api-integration
- name: nullable-license-simple
  property_count: 6
  slug: github-repo-issues-api-nullable-license-simple
- name: nullable-simple-user
  property_count: 21
  slug: github-repo-issues-api-nullable-simple-user
- name: repository
  property_count: 95
  slug: github-repo-issues-api-repository
- name: scim-error
  property_count: 6
  slug: github-repo-issues-api-scim-error
- name: simple-user
  property_count: 21
  slug: github-repo-issues-api-simple-user
- name: validation-error
  property_count: 3
  slug: github-repo-issues-api-validation-error
- name: basic-error
  property_count: 4
  slug: github-repo-projects-api-basic-error
- name: nullable-simple-user
  property_count: 21
  slug: github-repo-projects-api-nullable-simple-user
- name: project
  property_count: 15
  slug: github-repo-projects-api-project
- name: validation-error-simple
  property_count: 3
  slug: github-repo-projects-api-validation-error-simple
- name: basic-error
  property_count: 4
  slug: github-repo-pulls-api-basic-error
- name: nullable-license-simple
  property_count: 6
  slug: github-repo-pulls-api-nullable-license-simple
- name: nullable-milestone
  property_count: 16
  slug: github-repo-pulls-api-nullable-milestone
- name: nullable-simple-user
  property_count: 21
  slug: github-repo-pulls-api-nullable-simple-user
- name: repository
  property_count: 95
  slug: github-repo-pulls-api-repository
- name: simple-user
  property_count: 21
  slug: github-repo-pulls-api-simple-user
- name: validation-error
  property_count: 3
  slug: github-repo-pulls-api-validation-error
- name: validation-error-simple
  property_count: 3
  slug: github-repo-pulls-api-validation-error-simple
- name: Repo Search Result Item
  property_count: 89
  slug: github-repo-search-result-item
- name: basic-error
  property_count: 4
  slug: github-repo-subscription-api-basic-error
- name: repository-subscription
  property_count: 6
  slug: github-repo-subscription-api-repository-subscription
- name: app-permissions
  property_count: 45
  slug: github-repo-tags-api-app-permissions
- name: basic-error
  property_count: 4
  slug: github-repo-tags-api-basic-error
- name: enterprise
  property_count: 10
  slug: github-repo-tags-api-enterprise
- name: nullable-simple-user
  property_count: 21
  slug: github-repo-tags-api-nullable-simple-user
- name: scim-error
  property_count: 6
  slug: github-repo-tags-api-scim-error
- name: simple-user
  property_count: 21
  slug: github-repo-tags-api-simple-user
- name: validation-error
  property_count: 3
  slug: github-repo-tags-api-validation-error
- name: validation-error-simple
  property_count: 3
  slug: github-repo-tags-api-validation-error-simple
- name: app-permissions
  property_count: 45
  slug: github-repos-api-app-permissions
- name: basic-error
  property_count: 4
  slug: github-repos-api-basic-error
- name: enterprise
  property_count: 10
  slug: github-repos-api-enterprise
- name: nullable-simple-user
  property_count: 21
  slug: github-repos-api-nullable-simple-user
- name: scim-error
  property_count: 6
  slug: github-repos-api-scim-error
- name: simple-user
  property_count: 21
  slug: github-repos-api-simple-user
- name: validation-error
  property_count: 3
  slug: github-repos-api-validation-error
- name: validation-error-simple
  property_count: 3
  slug: github-repos-api-validation-error-simple
- name: repository-advisory-create
  property_count: 9
  slug: github-repository-advisory-create
- name: repository-advisory
  property_count: 27
  slug: github-repository-advisory
- name: repository-advisory-update
  property_count: 11
  slug: github-repository-advisory-update
- name: Repository Copilot Code Review Settings
  property_count: 5
  slug: github-repository-copilot-code-review-settings
- name: GitHub Repository
  property_count: 35
  slug: github-repository
- name: Legacy Review Comment
  property_count: 28
  slug: github-review-comment
- name: root
  property_count: 33
  slug: github-root
- name: scim-enterprise-group-list
  property_count: 5
  slug: github-scim-enterprise-group-list
- name: group-response
  property_count: 4
  slug: github-scim-group-response
- name: meta
  property_count: 4
  slug: github-scim-meta
- name: scim-error
  property_count: 6
  slug: github-scim-scim-error
- name: user-name-response
  property_count: 4
  slug: github-scim-user-name-response
- name: user-response
  property_count: 8
  slug: github-scim-user-response
- name: secret-scanning-alert-resolution-comment
  property_count: 0
  slug: github-secret-scanning-alert-resolution-comment
- name: secret-scanning-alert-resolution
  property_count: 0
  slug: github-secret-scanning-alert-resolution
- name: secret-scanning-alert
  property_count: 17
  slug: github-secret-scanning-alert
- name: secret-scanning-alert-state
  property_count: 0
  slug: github-secret-scanning-alert-state
- name: secret-scanning-location
  property_count: 2
  slug: github-secret-scanning-location
- name: configuration-status
  property_count: 2
  slug: github-setup-configuration-status
- name: enterprise-settings
  property_count: 2
  slug: github-setup-enterprise-settings
- name: maintenance-status
  property_count: 3
  slug: github-setup-maintenance-status
- name: ssh-key
  property_count: 2
  slug: github-setup-ssh-key
- name: Short Blob
  property_count: 2
  slug: github-short-blob
- name: Simple User
  property_count: 21
  slug: github-simple-user
- name: snapshot
  property_count: 8
  slug: github-snapshot
- name: SSH Signing Key
  property_count: 4
  slug: github-ssh-signing-key
- name: Team Discussion
  property_count: 18
  slug: github-team-discussion
- name: Full Team
  property_count: 18
  slug: github-team-full
- name: Team Repository
  property_count: 89
  slug: github-team-repository
- name: basic-error
  property_count: 4
  slug: github-teams-basic-error
- name: ldap-mapping-team
  property_count: 13
  slug: github-teams-ldap-mapping-team
- name: reaction
  property_count: 5
  slug: github-teams-reaction
- name: team-discussion-comment
  property_count: 13
  slug: github-teams-team-discussion-comment
- name: team-discussion
  property_count: 18
  slug: github-teams-team-discussion
- name: team-full
  property_count: 18
  slug: github-teams-team-full
- name: team
  property_count: 13
  slug: github-teams-team
- name: validation-error
  property_count: 3
  slug: github-teams-validation-error
- name: Thread
  property_count: 9
  slug: github-thread
- name: Timeline Event
  property_count: 0
  slug: github-timeline-issue-events
- name: Topic Search Result Item
  property_count: 16
  slug: github-topic-search-result-item
- name: GitHub User
  property_count: 28
  slug: github-user
- name: User Search Result Item
  property_count: 34
  slug: github-user-search-result-item
- name: basic-error
  property_count: 4
  slug: github-users-api-basic-error
- name: ldap-mapping-user
  property_count: 42
  slug: github-users-api-ldap-mapping-user
- name: public-user
  property_count: 39
  slug: github-users-api-public-user
- name: scim-error
  property_count: 6
  slug: github-users-api-scim-error
- name: simple-user
  property_count: 21
  slug: github-users-api-simple-user
- name: starred-repository
  property_count: 2
  slug: github-users-api-starred-repository
- name: validation-error
  property_count: 3
  slug: github-users-api-validation-error
- name: validation-error-simple
  property_count: 3
  slug: github-users-api-validation-error-simple
- name: GitHub Webhook Delivery
  property_count: 14
  slug: github-webhook-delivery
- name: Workflow Run
  property_count: 36
  slug: github-workflow-run
json_structures:
- name: GitHub App Api Application Grant Structure
  property_count: 7
  slug: github-app-api-application-grant-structure
- name: GitHub App Api Authorization Structure
  property_count: 15
  slug: github-app-api-authorization-structure
- name: GitHub App Api Hook Delivery Structure
  property_count: 14
  slug: github-app-api-hook-delivery-structure
- name: GitHub App Api Installation Structure
  property_count: 20
  slug: github-app-api-installation-structure
- name: GitHub App Api Integration Structure
  property_count: 17
  slug: github-app-api-integration-structure
- name: GitHub App Api Webhook Config Structure
  property_count: 4
  slug: github-app-api-webhook-config-structure
- name: GitHub Auth Api Global Hook 2 Structure
  property_count: 10
  slug: github-auth-api-global-hook-2-structure
- name: GitHub Auth Api Global Hook Structure
  property_count: 10
  slug: github-auth-api-global-hook-structure
- name: GitHub Auth Api Ldap Mapping Team Structure
  property_count: 13
  slug: github-auth-api-ldap-mapping-team-structure
- name: GitHub Auth Api Ldap Mapping User Structure
  property_count: 42
  slug: github-auth-api-ldap-mapping-user-structure
- name: GitHub Auth Api Organization Simple Structure
  property_count: 12
  slug: github-auth-api-organization-simple-structure
- name: GitHub Auth Api Pre Receive Environment Structure
  property_count: 9
  slug: github-auth-api-pre-receive-environment-structure
- name: GitHub Auth Api Public Key Full Structure
  property_count: 11
  slug: github-auth-api-public-key-full-structure
- name: GitHub Auth Api Root Structure
  property_count: 33
  slug: github-auth-api-root-structure
- name: GitHub Code Of Conduct Api Code Of Conduct Structure
  property_count: 5
  slug: github-code-of-conduct-api-code-of-conduct-structure
- name: GitHub Code Of Conduct Api Webhook Branch Protection Rule Created Structure
  property_count: 7
  slug: github-code-of-conduct-api-webhook-branch-protection-rule-created-structure
- name: GitHub Code Of Conduct Api Webhook Branch Protection Rule Deleted Structure
  property_count: 7
  slug: github-code-of-conduct-api-webhook-branch-protection-rule-deleted-structure
- name: GitHub Code Of Conduct Api Webhook Branch Protection Rule Edited Structure
  property_count: 8
  slug: github-code-of-conduct-api-webhook-branch-protection-rule-edited-structure
- name: GitHub Code Of Conduct Api Webhook Cache Sync Structure
  property_count: 9
  slug: github-code-of-conduct-api-webhook-cache-sync-structure
- name: GitHub Code Of Conduct Api Webhook Check Run Completed Form Encoded Structure
  property_count: 1
  slug: github-code-of-conduct-api-webhook-check-run-completed-form-encoded-structure
- name: GitHub Code Of Conduct Api Webhook Check Run Completed Structure
  property_count: 6
  slug: github-code-of-conduct-api-webhook-check-run-completed-structure
- name: GitHub Code Of Conduct Api Webhook Check Run Created Structure
  property_count: 6
  slug: github-code-of-conduct-api-webhook-check-run-created-structure
- name: GitHub Codes Code Of Conduct Structure
  property_count: 5
  slug: github-codes-code-of-conduct-structure
- name: GitHub Commit Structure
  property_count: 11
  slug: github-commit-structure
- name: GitHub Emojis Webhook Branch Protection Rule Created Structure
  property_count: 7
  slug: github-emojis-webhook-branch-protection-rule-created-structure
- name: GitHub Emojis Webhook Branch Protection Rule Deleted Structure
  property_count: 7
  slug: github-emojis-webhook-branch-protection-rule-deleted-structure
- name: GitHub Emojis Webhook Branch Protection Rule Edited Structure
  property_count: 8
  slug: github-emojis-webhook-branch-protection-rule-edited-structure
- name: GitHub Emojis Webhook Cache Sync Structure
  property_count: 9
  slug: github-emojis-webhook-cache-sync-structure
- name: GitHub Emojis Webhook Check Run Completed Form Encoded Structure
  property_count: 1
  slug: github-emojis-webhook-check-run-completed-form-encoded-structure
- name: GitHub Emojis Webhook Check Run Completed Structure
  property_count: 6
  slug: github-emojis-webhook-check-run-completed-structure
- name: GitHub Events Api Global Hook 2 Structure
  property_count: 10
  slug: github-events-api-global-hook-2-structure
- name: GitHub Events Api Global Hook Structure
  property_count: 10
  slug: github-events-api-global-hook-structure
- name: GitHub Events Api Ldap Mapping Team Structure
  property_count: 13
  slug: github-events-api-ldap-mapping-team-structure
- name: GitHub Events Api Ldap Mapping User Structure
  property_count: 42
  slug: github-events-api-ldap-mapping-user-structure
- name: GitHub Events Api Organization Simple Structure
  property_count: 12
  slug: github-events-api-organization-simple-structure
- name: GitHub Events Api Pre Receive Environment Structure
  property_count: 9
  slug: github-events-api-pre-receive-environment-structure
- name: GitHub Events Api Public Key Full Structure
  property_count: 11
  slug: github-events-api-public-key-full-structure
- name: GitHub Events Api Root Structure
  property_count: 33
  slug: github-events-api-root-structure
- name: GitHub Feeds Feed Structure
  property_count: 11
  slug: github-feeds-feed-structure
- name: GitHub Feeds Webhook Branch Protection Rule Created Structure
  property_count: 7
  slug: github-feeds-webhook-branch-protection-rule-created-structure
- name: GitHub Feeds Webhook Branch Protection Rule Deleted Structure
  property_count: 7
  slug: github-feeds-webhook-branch-protection-rule-deleted-structure
- name: GitHub Feeds Webhook Branch Protection Rule Edited Structure
  property_count: 8
  slug: github-feeds-webhook-branch-protection-rule-edited-structure
- name: GitHub Feeds Webhook Cache Sync Structure
  property_count: 9
  slug: github-feeds-webhook-cache-sync-structure
- name: GitHub Feeds Webhook Check Run Completed Structure
  property_count: 6
  slug: github-feeds-webhook-check-run-completed-structure
- name: GitHub Gists Base Gist Structure
  property_count: 20
  slug: github-gists-base-gist-structure
- name: GitHub Gists Basic Error Structure
  property_count: 4
  slug: github-gists-basic-error-structure
- name: GitHub Gists Gist Comment Structure
  property_count: 8
  slug: github-gists-gist-comment-structure
- name: GitHub Gists Gist Commit Structure
  property_count: 5
  slug: github-gists-gist-commit-structure
- name: GitHub Gists Gist Simple Structure
  property_count: 21
  slug: github-gists-gist-simple-structure
- name: GitHub Gists Public User Structure
  property_count: 39
  slug: github-gists-public-user-structure
- name: GitHub Gists Validation Error Structure
  property_count: 3
  slug: github-gists-validation-error-structure
- name: GitHub Gists Webhook Branch Protection Rule Created Structure
  property_count: 7
  slug: github-gists-webhook-branch-protection-rule-created-structure
- name: GitHub Gitignore Templates Gitignore Template Structure
  property_count: 2
  slug: github-gitignore-templates-gitignore-template-structure
- name: GitHub Gitignore Templates Webhook Branch Protection Rule Created Structure
  property_count: 7
  slug: github-gitignore-templates-webhook-branch-protection-rule-created-structure
- name: GitHub Gitignore Templates Webhook Branch Protection Rule Deleted Structure
  property_count: 7
  slug: github-gitignore-templates-webhook-branch-protection-rule-deleted-structure
- name: GitHub Gitignore Templates Webhook Branch Protection Rule Edited Structure
  property_count: 8
  slug: github-gitignore-templates-webhook-branch-protection-rule-edited-structure
- name: GitHub Gitignore Templates Webhook Cache Sync Structure
  property_count: 9
  slug: github-gitignore-templates-webhook-cache-sync-structure
- name: GitHub Gitignore Templates Webhook Check Run Completed Form Encoded Structure
  property_count: 1
  slug: github-gitignore-templates-webhook-check-run-completed-form-encoded-structure
- name: GitHub Gitignore Templates Webhook Check Run Completed Structure
  property_count: 6
  slug: github-gitignore-templates-webhook-check-run-completed-structure
- name: GitHub Gitignore Templates Webhook Check Run Created Structure
  property_count: 6
  slug: github-gitignore-templates-webhook-check-run-created-structure
- name: GitHub Installation App Permissions Structure
  property_count: 45
  slug: github-installation-app-permissions-structure
- name: GitHub Installation Basic Error Structure
  property_count: 4
  slug: github-installation-basic-error-structure
- name: GitHub Installation Installation Structure
  property_count: 20
  slug: github-installation-installation-structure
- name: GitHub Installation Installation Token Structure
  property_count: 8
  slug: github-installation-installation-token-structure
- name: GitHub Installation Integration Installation Request Structure
  property_count: 5
  slug: github-installation-integration-installation-request-structure
- name: GitHub Installation Validation Error Structure
  property_count: 3
  slug: github-installation-validation-error-structure
- name: GitHub Installation Webhook Branch Protection Rule Created Structure
  property_count: 7
  slug: github-installation-webhook-branch-protection-rule-created-structure
- name: GitHub Installation Webhook Branch Protection Rule Deleted Structure
  property_count: 7
  slug: github-installation-webhook-branch-protection-rule-deleted-structure
- name: GitHub Issue Structure
  property_count: 24
  slug: github-issue-structure
- name: GitHub Issues Api Global Hook 2 Structure
  property_count: 10
  slug: github-issues-api-global-hook-2-structure
- name: GitHub Issues Api Global Hook Structure
  property_count: 10
  slug: github-issues-api-global-hook-structure
- name: GitHub Issues Api Ldap Mapping Team Structure
  property_count: 13
  slug: github-issues-api-ldap-mapping-team-structure
- name: GitHub Issues Api Ldap Mapping User Structure
  property_count: 42
  slug: github-issues-api-ldap-mapping-user-structure
- name: GitHub Issues Api Organization Simple Structure
  property_count: 12
  slug: github-issues-api-organization-simple-structure
- name: GitHub Issues Api Pre Receive Environment Structure
  property_count: 9
  slug: github-issues-api-pre-receive-environment-structure
- name: GitHub Issues Api Public Key Full Structure
  property_count: 11
  slug: github-issues-api-public-key-full-structure
- name: GitHub Issues Api Root Structure
  property_count: 33
  slug: github-issues-api-root-structure
- name: GitHub Licenses Basic Error Structure
  property_count: 4
  slug: github-licenses-basic-error-structure
- name: GitHub Licenses License Structure
  property_count: 13
  slug: github-licenses-license-structure
- name: GitHub Licenses Webhook Branch Protection Rule Created Structure
  property_count: 7
  slug: github-licenses-webhook-branch-protection-rule-created-structure
- name: GitHub Licenses Webhook Branch Protection Rule Deleted Structure
  property_count: 7
  slug: github-licenses-webhook-branch-protection-rule-deleted-structure
- name: GitHub Licenses Webhook Branch Protection Rule Edited Structure
  property_count: 8
  slug: github-licenses-webhook-branch-protection-rule-edited-structure
- name: GitHub Licenses Webhook Cache Sync Structure
  property_count: 9
  slug: github-licenses-webhook-cache-sync-structure
- name: GitHub Licenses Webhook Check Run Completed Form Encoded Structure
  property_count: 1
  slug: github-licenses-webhook-check-run-completed-form-encoded-structure
- name: GitHub Licenses Webhook Check Run Completed Structure
  property_count: 6
  slug: github-licenses-webhook-check-run-completed-structure
- name: GitHub Manage Ghes Config Nodes Structure
  property_count: 2
  slug: github-manage-ghes-config-nodes-structure
- name: GitHub Manage Ghes Replication Status Structure
  property_count: 2
  slug: github-manage-ghes-replication-status-structure
- name: GitHub Manage Webhook Branch Protection Rule Created Structure
  property_count: 7
  slug: github-manage-webhook-branch-protection-rule-created-structure
- name: GitHub Manage Webhook Branch Protection Rule Deleted Structure
  property_count: 7
  slug: github-manage-webhook-branch-protection-rule-deleted-structure
- name: GitHub Manage Webhook Branch Protection Rule Edited Structure
  property_count: 8
  slug: github-manage-webhook-branch-protection-rule-edited-structure
- name: GitHub Manage Webhook Cache Sync Structure
  property_count: 9
  slug: github-manage-webhook-cache-sync-structure
- name: GitHub Manage Webhook Check Run Completed Structure
  property_count: 6
  slug: github-manage-webhook-check-run-completed-structure
- name: GitHub Markdown Webhook Branch Protection Rule Created Structure
  property_count: 7
  slug: github-markdown-webhook-branch-protection-rule-created-structure
- name: GitHub Markdown Webhook Branch Protection Rule Deleted Structure
  property_count: 7
  slug: github-markdown-webhook-branch-protection-rule-deleted-structure
- name: GitHub Markdown Webhook Branch Protection Rule Edited Structure
  property_count: 8
  slug: github-markdown-webhook-branch-protection-rule-edited-structure
- name: GitHub Markdown Webhook Cache Sync Structure
  property_count: 9
  slug: github-markdown-webhook-cache-sync-structure
- name: GitHub Markdown Webhook Check Run Completed Form Encoded Structure
  property_count: 1
  slug: github-markdown-webhook-check-run-completed-form-encoded-structure
- name: GitHub Markdown Webhook Check Run Completed Structure
  property_count: 6
  slug: github-markdown-webhook-check-run-completed-structure
- name: GitHub Markdown Webhook Check Run Created Form Encoded Structure
  property_count: 1
  slug: github-markdown-webhook-check-run-created-form-encoded-structure
- name: GitHub Markdown Webhook Check Run Created Structure
  property_count: 6
  slug: github-markdown-webhook-check-run-created-structure
- name: GitHub Meta Api Overview Structure
  property_count: 5
  slug: github-meta-api-overview-structure
- name: GitHub Meta Webhook Branch Protection Rule Created Structure
  property_count: 7
  slug: github-meta-webhook-branch-protection-rule-created-structure
- name: GitHub Meta Webhook Branch Protection Rule Deleted Structure
  property_count: 7
  slug: github-meta-webhook-branch-protection-rule-deleted-structure
- name: GitHub Meta Webhook Branch Protection Rule Edited Structure
  property_count: 8
  slug: github-meta-webhook-branch-protection-rule-edited-structure
- name: GitHub Meta Webhook Cache Sync Structure
  property_count: 9
  slug: github-meta-webhook-cache-sync-structure
- name: GitHub Meta Webhook Check Run Completed Form Encoded Structure
  property_count: 1
  slug: github-meta-webhook-check-run-completed-form-encoded-structure
- name: GitHub Meta Webhook Check Run Completed Structure
  property_count: 6
  slug: github-meta-webhook-check-run-completed-structure
- name: GitHub Meta Webhook Check Run Created Structure
  property_count: 6
  slug: github-meta-webhook-check-run-created-structure
- name: GitHub Networks Basic Error Structure
  property_count: 4
  slug: github-networks-basic-error-structure
- name: GitHub Networks Event Structure
  property_count: 8
  slug: github-networks-event-structure
- name: GitHub Networks Webhook Branch Protection Rule Created Structure
  property_count: 7
  slug: github-networks-webhook-branch-protection-rule-created-structure
- name: GitHub Networks Webhook Branch Protection Rule Deleted Structure
  property_count: 7
  slug: github-networks-webhook-branch-protection-rule-deleted-structure
- name: GitHub Networks Webhook Branch Protection Rule Edited Structure
  property_count: 8
  slug: github-networks-webhook-branch-protection-rule-edited-structure
- name: GitHub Networks Webhook Cache Sync Structure
  property_count: 9
  slug: github-networks-webhook-cache-sync-structure
- name: GitHub Networks Webhook Check Run Completed Form Encoded Structure
  property_count: 1
  slug: github-networks-webhook-check-run-completed-form-encoded-structure
- name: GitHub Networks Webhook Check Run Completed Structure
  property_count: 6
  slug: github-networks-webhook-check-run-completed-structure
- name: GitHub Notifications Basic Error Structure
  property_count: 4
  slug: github-notifications-basic-error-structure
- name: GitHub Notifications Thread Structure
  property_count: 9
  slug: github-notifications-thread-structure
- name: GitHub Notifications Thread Subscription Structure
  property_count: 7
  slug: github-notifications-thread-subscription-structure
- name: GitHub Notifications Webhook Branch Protection Rule Created Structure
  property_count: 7
  slug: github-notifications-webhook-branch-protection-rule-created-structure
- name: GitHub Notifications Webhook Branch Protection Rule Deleted Structure
  property_count: 7
  slug: github-notifications-webhook-branch-protection-rule-deleted-structure
- name: GitHub Notifications Webhook Branch Protection Rule Edited Structure
  property_count: 8
  slug: github-notifications-webhook-branch-protection-rule-edited-structure
- name: GitHub Notifications Webhook Cache Sync Structure
  property_count: 9
  slug: github-notifications-webhook-cache-sync-structure
- name: GitHub Notifications Webhook Check Run Completed Structure
  property_count: 6
  slug: github-notifications-webhook-check-run-completed-structure
- name: GitHub Openapi Global Hook 2 Structure
  property_count: 10
  slug: github-openapi-global-hook-2-structure
- name: GitHub Openapi Global Hook Structure
  property_count: 10
  slug: github-openapi-global-hook-structure
- name: GitHub Openapi Ldap Mapping Team Structure
  property_count: 13
  slug: github-openapi-ldap-mapping-team-structure
- name: GitHub Openapi Ldap Mapping User Structure
  property_count: 42
  slug: github-openapi-ldap-mapping-user-structure
- name: GitHub Openapi Organization Simple Structure
  property_count: 12
  slug: github-openapi-organization-simple-structure
- name: GitHub Openapi Pre Receive Environment Structure
  property_count: 9
  slug: github-openapi-pre-receive-environment-structure
- name: GitHub Openapi Public Key Full Structure
  property_count: 11
  slug: github-openapi-public-key-full-structure
- name: GitHub Openapi Root Structure
  property_count: 33
  slug: github-openapi-root-structure
- name: GitHub Organization Structure
  property_count: 37
  slug: github-organization-structure
- name: GitHub Organizations Basic Error Structure
  property_count: 4
  slug: github-organizations-basic-error-structure
- name: GitHub Organizations Organization Custom Repository Role Structure
  property_count: 8
  slug: github-organizations-organization-custom-repository-role-structure
- name: GitHub Organizations Organization Full Structure
  property_count: 56
  slug: github-organizations-organization-full-structure
- name: GitHub Organizations Organization Simple Structure
  property_count: 12
  slug: github-organizations-organization-simple-structure
- name: GitHub Organizations Scim Error Structure
  property_count: 6
  slug: github-organizations-scim-error-structure
- name: GitHub Organizations Simple User Structure
  property_count: 21
  slug: github-organizations-simple-user-structure
- name: GitHub Organizations Validation Error Simple Structure
  property_count: 3
  slug: github-organizations-validation-error-simple-structure
- name: GitHub Organizations Validation Error Structure
  property_count: 3
  slug: github-organizations-validation-error-structure
- name: GitHub Projects Basic Error Structure
  property_count: 4
  slug: github-projects-basic-error-structure
- name: GitHub Projects Project Card Structure
  property_count: 13
  slug: github-projects-project-card-structure
- name: GitHub Projects Project Collaborator Permission Structure
  property_count: 2
  slug: github-projects-project-collaborator-permission-structure
- name: GitHub Projects Project Column Structure
  property_count: 8
  slug: github-projects-project-column-structure
- name: GitHub Projects Project Structure
  property_count: 15
  slug: github-projects-project-structure
- name: GitHub Projects Team Project Structure
  property_count: 16
  slug: github-projects-team-project-structure
- name: GitHub Projects Validation Error Simple Structure
  property_count: 3
  slug: github-projects-validation-error-simple-structure
- name: GitHub Projects Validation Error Structure
  property_count: 3
  slug: github-projects-validation-error-structure
- name: GitHub Pull Request Structure
  property_count: 36
  slug: github-pull-request-structure
- name: GitHub Rate Limit  Basic Error Structure
  property_count: 4
  slug: github-rate-limit--basic-error-structure
- name: GitHub Rate Limit  Rate Limit Overview Structure
  property_count: 2
  slug: github-rate-limit--rate-limit-overview-structure
- name: GitHub Rate Limit  Rate Limit Structure
  property_count: 4
  slug: github-rate-limit--rate-limit-structure
- name: GitHub Repo Actions Api Basic Error Structure
  property_count: 4
  slug: github-repo-actions-api-basic-error-structure
- name: GitHub Repo Actions Api Code Of Conduct Structure
  property_count: 5
  slug: github-repo-actions-api-code-of-conduct-structure
- name: GitHub Repo Actions Api Nullable License Simple Structure
  property_count: 6
  slug: github-repo-actions-api-nullable-license-simple-structure
- name: GitHub Repo Actions Api Nullable Simple User Structure
  property_count: 21
  slug: github-repo-actions-api-nullable-simple-user-structure
- name: GitHub Repo Actions Api Repository Structure
  property_count: 95
  slug: github-repo-actions-api-repository-structure
- name: GitHub Repo Actions Api Scim Error Structure
  property_count: 6
  slug: github-repo-actions-api-scim-error-structure
- name: GitHub Repo Actions Api Simple User Structure
  property_count: 21
  slug: github-repo-actions-api-simple-user-structure
- name: GitHub Repo Actions Api Validation Error Simple Structure
  property_count: 3
  slug: github-repo-actions-api-validation-error-simple-structure
- name: GitHub Repo Autolinks Api Autolink Structure
  property_count: 4
  slug: github-repo-autolinks-api-autolink-structure
- name: GitHub Repo Autolinks Api Basic Error Structure
  property_count: 4
  slug: github-repo-autolinks-api-basic-error-structure
- name: GitHub Repo Autolinks Api Validation Error Structure
  property_count: 3
  slug: github-repo-autolinks-api-validation-error-structure
- name: GitHub Repo Branches Api Basic Error Structure
  property_count: 4
  slug: github-repo-branches-api-basic-error-structure
- name: GitHub Repo Branches Api Integration Structure
  property_count: 17
  slug: github-repo-branches-api-integration-structure
- name: GitHub Repo Branches Api Nullable Simple User Structure
  property_count: 21
  slug: github-repo-branches-api-nullable-simple-user-structure
- name: GitHub Repo Branches Api Nullable Team Simple Structure
  property_count: 12
  slug: github-repo-branches-api-nullable-team-simple-structure
- name: GitHub Repo Branches Api Simple User Structure
  property_count: 21
  slug: github-repo-branches-api-simple-user-structure
- name: GitHub Repo Branches Api Validation Error Simple Structure
  property_count: 3
  slug: github-repo-branches-api-validation-error-simple-structure
- name: GitHub Repo Branches Api Validation Error Structure
  property_count: 3
  slug: github-repo-branches-api-validation-error-structure
- name: GitHub Repo Code Scanning Api Basic Error Structure
  property_count: 4
  slug: github-repo-code-scanning-api-basic-error-structure
- name: GitHub Repo Code Scanning Api Nullable Simple User Structure
  property_count: 21
  slug: github-repo-code-scanning-api-nullable-simple-user-structure
- name: GitHub Repo Code Scanning Api Scim Error Structure
  property_count: 6
  slug: github-repo-code-scanning-api-scim-error-structure
- name: GitHub Repo Collaborators Api Basic Error Structure
  property_count: 4
  slug: github-repo-collaborators-api-basic-error-structure
- name: GitHub Repo Collaborators Api Collaborator Structure
  property_count: 22
  slug: github-repo-collaborators-api-collaborator-structure
- name: GitHub Repo Collaborators Api Nullable Collaborator Structure
  property_count: 22
  slug: github-repo-collaborators-api-nullable-collaborator-structure
- name: GitHub Repo Collaborators Api Repository Collaborator Permission Structure
  property_count: 3
  slug: github-repo-collaborators-api-repository-collaborator-permission-structure
- name: GitHub Repo Collaborators Api Validation Error Structure
  property_count: 3
  slug: github-repo-collaborators-api-validation-error-structure
- name: GitHub Repo Dependabot Api Basic Error Structure
  property_count: 4
  slug: github-repo-dependabot-api-basic-error-structure
- name: GitHub Repo Dependabot Api Nullable Simple User Structure
  property_count: 21
  slug: github-repo-dependabot-api-nullable-simple-user-structure
- name: GitHub Repo Dependabot Api Scim Error Structure
  property_count: 6
  slug: github-repo-dependabot-api-scim-error-structure
- name: GitHub Repo Dependabot Api Validation Error Simple Structure
  property_count: 3
  slug: github-repo-dependabot-api-validation-error-simple-structure
- name: GitHub Repo Hooks Api Basic Error Structure
  property_count: 4
  slug: github-repo-hooks-api-basic-error-structure
- name: GitHub Repo Hooks Api Hook Delivery Item Structure
  property_count: 12
  slug: github-repo-hooks-api-hook-delivery-item-structure
- name: GitHub Repo Hooks Api Scim Error Structure
  property_count: 6
  slug: github-repo-hooks-api-scim-error-structure
- name: GitHub Repo Hooks Api Webhook Config Structure
  property_count: 4
  slug: github-repo-hooks-api-webhook-config-structure
- name: GitHub Repo Invitations Api Code Of Conduct Structure
  property_count: 5
  slug: github-repo-invitations-api-code-of-conduct-structure
- name: GitHub Repo Invitations Api Minimal Repository Structure
  property_count: 87
  slug: github-repo-invitations-api-minimal-repository-structure
- name: GitHub Repo Invitations Api Nullable Simple User Structure
  property_count: 21
  slug: github-repo-invitations-api-nullable-simple-user-structure
- name: GitHub Repo Invitations Api Repository Invitation Structure
  property_count: 10
  slug: github-repo-invitations-api-repository-invitation-structure
- name: GitHub Repo Invitations Api Security And Analysis Structure
  property_count: 3
  slug: github-repo-invitations-api-security-and-analysis-structure
- name: GitHub Repo Invitations Api Simple User Structure
  property_count: 21
  slug: github-repo-invitations-api-simple-user-structure
- name: GitHub Repo Issues Api Basic Error Structure
  property_count: 4
  slug: github-repo-issues-api-basic-error-structure
- name: GitHub Repo Issues Api Integration Structure
  property_count: 17
  slug: github-repo-issues-api-integration-structure
- name: GitHub Repo Issues Api Nullable License Simple Structure
  property_count: 6
  slug: github-repo-issues-api-nullable-license-simple-structure
- name: GitHub Repo Issues Api Nullable Simple User Structure
  property_count: 21
  slug: github-repo-issues-api-nullable-simple-user-structure
- name: GitHub Repo Issues Api Repository Structure
  property_count: 95
  slug: github-repo-issues-api-repository-structure
- name: GitHub Repo Issues Api Scim Error Structure
  property_count: 6
  slug: github-repo-issues-api-scim-error-structure
- name: GitHub Repo Issues Api Simple User Structure
  property_count: 21
  slug: github-repo-issues-api-simple-user-structure
- name: GitHub Repo Issues Api Validation Error Structure
  property_count: 3
  slug: github-repo-issues-api-validation-error-structure
- name: GitHub Repo Projects Api Basic Error Structure
  property_count: 4
  slug: github-repo-projects-api-basic-error-structure
- name: GitHub Repo Projects Api Nullable Simple User Structure
  property_count: 21
  slug: github-repo-projects-api-nullable-simple-user-structure
- name: GitHub Repo Projects Api Project Structure
  property_count: 15
  slug: github-repo-projects-api-project-structure
- name: GitHub Repo Projects Api Validation Error Simple Structure
  property_count: 3
  slug: github-repo-projects-api-validation-error-simple-structure
- name: GitHub Repo Pulls Api Basic Error Structure
  property_count: 4
  slug: github-repo-pulls-api-basic-error-structure
- name: GitHub Repo Pulls Api Nullable License Simple Structure
  property_count: 6
  slug: github-repo-pulls-api-nullable-license-simple-structure
- name: GitHub Repo Pulls Api Nullable Milestone Structure
  property_count: 16
  slug: github-repo-pulls-api-nullable-milestone-structure
- name: GitHub Repo Pulls Api Nullable Simple User Structure
  property_count: 21
  slug: github-repo-pulls-api-nullable-simple-user-structure
- name: GitHub Repo Pulls Api Repository Structure
  property_count: 95
  slug: github-repo-pulls-api-repository-structure
- name: GitHub Repo Pulls Api Simple User Structure
  property_count: 21
  slug: github-repo-pulls-api-simple-user-structure
- name: GitHub Repo Pulls Api Validation Error Simple Structure
  property_count: 3
  slug: github-repo-pulls-api-validation-error-simple-structure
- name: GitHub Repo Pulls Api Validation Error Structure
  property_count: 3
  slug: github-repo-pulls-api-validation-error-structure
- name: GitHub Repo Subscription Api Basic Error Structure
  property_count: 4
  slug: github-repo-subscription-api-basic-error-structure
- name: GitHub Repo Subscription Api Repository Subscription Structure
  property_count: 6
  slug: github-repo-subscription-api-repository-subscription-structure
- name: GitHub Repo Tags Api App Permissions Structure
  property_count: 45
  slug: github-repo-tags-api-app-permissions-structure
- name: GitHub Repo Tags Api Basic Error Structure
  property_count: 4
  slug: github-repo-tags-api-basic-error-structure
- name: GitHub Repo Tags Api Enterprise Structure
  property_count: 10
  slug: github-repo-tags-api-enterprise-structure
- name: GitHub Repo Tags Api Nullable Simple User Structure
  property_count: 21
  slug: github-repo-tags-api-nullable-simple-user-structure
- name: GitHub Repo Tags Api Scim Error Structure
  property_count: 6
  slug: github-repo-tags-api-scim-error-structure
- name: GitHub Repo Tags Api Simple User Structure
  property_count: 21
  slug: github-repo-tags-api-simple-user-structure
- name: GitHub Repo Tags Api Validation Error Simple Structure
  property_count: 3
  slug: github-repo-tags-api-validation-error-simple-structure
- name: GitHub Repo Tags Api Validation Error Structure
  property_count: 3
  slug: github-repo-tags-api-validation-error-structure
- name: GitHub Repos Api App Permissions Structure
  property_count: 45
  slug: github-repos-api-app-permissions-structure
- name: GitHub Repos Api Basic Error Structure
  property_count: 4
  slug: github-repos-api-basic-error-structure
- name: GitHub Repos Api Enterprise Structure
  property_count: 10
  slug: github-repos-api-enterprise-structure
- name: GitHub Repos Api Nullable Simple User Structure
  property_count: 21
  slug: github-repos-api-nullable-simple-user-structure
- name: GitHub Repos Api Scim Error Structure
  property_count: 6
  slug: github-repos-api-scim-error-structure
- name: GitHub Repos Api Simple User Structure
  property_count: 21
  slug: github-repos-api-simple-user-structure
- name: GitHub Repos Api Validation Error Simple Structure
  property_count: 3
  slug: github-repos-api-validation-error-simple-structure
- name: GitHub Repos Api Validation Error Structure
  property_count: 3
  slug: github-repos-api-validation-error-structure
- name: GitHub Repository Structure
  property_count: 35
  slug: github-repository-structure
- name: GitHub Scim Group Response Structure
  property_count: 4
  slug: github-scim-group-response-structure
- name: GitHub Scim Meta Structure
  property_count: 4
  slug: github-scim-meta-structure
- name: GitHub Scim Scim Error Structure
  property_count: 6
  slug: github-scim-scim-error-structure
- name: GitHub Scim User Name Response Structure
  property_count: 4
  slug: github-scim-user-name-response-structure
- name: GitHub Scim User Response Structure
  property_count: 8
  slug: github-scim-user-response-structure
- name: GitHub Setup Configuration Status Structure
  property_count: 2
  slug: github-setup-configuration-status-structure
- name: GitHub Setup Enterprise Settings Structure
  property_count: 2
  slug: github-setup-enterprise-settings-structure
- name: GitHub Setup Maintenance Status Structure
  property_count: 3
  slug: github-setup-maintenance-status-structure
- name: GitHub Setup Ssh Key Structure
  property_count: 2
  slug: github-setup-ssh-key-structure
- name: GitHub Teams Basic Error Structure
  property_count: 4
  slug: github-teams-basic-error-structure
- name: GitHub Teams Ldap Mapping Team Structure
  property_count: 13
  slug: github-teams-ldap-mapping-team-structure
- name: GitHub Teams Reaction Structure
  property_count: 5
  slug: github-teams-reaction-structure
- name: GitHub Teams Team Discussion Comment Structure
  property_count: 13
  slug: github-teams-team-discussion-comment-structure
- name: GitHub Teams Team Discussion Structure
  property_count: 18
  slug: github-teams-team-discussion-structure
- name: GitHub Teams Team Full Structure
  property_count: 18
  slug: github-teams-team-full-structure
- name: GitHub Teams Team Structure
  property_count: 13
  slug: github-teams-team-structure
- name: GitHub Teams Validation Error Structure
  property_count: 3
  slug: github-teams-validation-error-structure
- name: GitHub User Structure
  property_count: 28
  slug: github-user-structure
- name: GitHub Users Api Basic Error Structure
  property_count: 4
  slug: github-users-api-basic-error-structure
- name: GitHub Users Api Ldap Mapping User Structure
  property_count: 42
  slug: github-users-api-ldap-mapping-user-structure
- name: GitHub Users Api Public User Structure
  property_count: 39
  slug: github-users-api-public-user-structure
- name: GitHub Users Api Scim Error Structure
  property_count: 6
  slug: github-users-api-scim-error-structure
- name: GitHub Users Api Simple User Structure
  property_count: 21
  slug: github-users-api-simple-user-structure
- name: GitHub Users Api Starred Repository Structure
  property_count: 2
  slug: github-users-api-starred-repository-structure
- name: GitHub Users Api Validation Error Simple Structure
  property_count: 3
  slug: github-users-api-validation-error-simple-structure
- name: GitHub Users Api Validation Error Structure
  property_count: 3
  slug: github-users-api-validation-error-structure
- name: GitHub Webhook Delivery Structure
  property_count: 14
  slug: github-webhook-delivery-structure
jsonld:
- class_count: 85
  name: Github Context
  property_count: 451
  slug: github-context
layout: provider
mcp_servers:
- description: GitHub's official MCP server connects AI tools to repositories, issues, pull requests, Actions, and code security; remote OAuth endpoint plus a local Docker image, with modular toolsets and a read-onl
  name: MCP Server
  slug: mcp-server
modified: '2026-09-16'
name: GitHub
nav: Providers
network: true
overview: 'GitHub publishes 8 API contracts, indexed on the [APIs.io](https://apis.io/) network as 113 APIs, including Gists API, Issues API, Licenses API, and 110 more. Tagged areas include Code, Developer Tools, Pipelines, Platform, and Software Development.


  The GitHub catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 4 Spectral governance rulesets.


  GitHub''s developer surface includes CLI, changelog, pricing, authentication, documentation, support, getting-started guide, and 96 more developer resources.'
plans:
- name: GitHub Plans Pricing
  plan_count: 6
  slug: github-plans-pricing
- name: GitHub Price Estimates
  plan_count: 0
  slug: github-price-estimates
random_paper: 27
rate_limits:
- limit_count: 18
  name: GitHub Rate Limits
  slug: github-rate-limits
rules:
- authorship: generated
  effective_rule_count: 34
  extends:
  - spectral:asyncapi
  name: GitHub — asyncapi rules
  rule_count: 7
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 6
  slug: github-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: GitHub — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 5
  slug: github-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: GitHub API Rules
  rule_count: 65
  severity_counts:
    error: 42
    hint: 0
    info: 5
    warn: 18
  slug: github-rules
- authorship: unmarked
  effective_rule_count: 20
  extends: []
  name: GitHub API Rules
  rule_count: 20
  severity_counts:
    error: 14
    hint: 0
    info: 3
    warn: 3
  slug: github-spectral-rules
scopes:
- name: GitHub Scopes
  scope_count: 35
  slug: github-scopes
  summary_line: 35 scopes
score:
  band: exemplar
  composite: 85.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.77
      facet: regulatory
      mean: 15.1
      score: 40.2
      weight: 0.15
    - against: peer mean
      contribution: 5.4
      facet: upsert
      mean: 7.06
      score: 61.1
      weight: 0.1
    base: 76.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 85.18
  coverage:
    artifact_dirs: 55
    catalog_earned: 91.0
    catalog_earned_first_party: 24.0
    catalog_gap: 24.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 83.0
    contract_governance: 31.8
    contract_quality: 84.2
    developer_ergonomics: 75.0
    discoverability: 71.7
    operational_transparency: 95.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 85.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 102
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 40.2
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: true
    score: 61.1
screenshot: https://apis.io/screenshots/github/github-2026-06-20T181834.png
security:
- kind: authentication
  name: GitHub Authentication
  slug: github-authentication
  summary_line: http · 1 scheme
- kind: vulnerability-disclosure
  name: GitHub Vulnerability Disclosure
  slug: github-vulnerability-disclosure
  summary_line: Hackerone · contact published
skill_count: 4
skills:
- name: github-create-and-star-gist
  slug: github-create-and-star-gist
- name: github-create-issue-with-labels-and-assignees
  slug: github-create-issue-with-labels-and-assignees
- name: github-create-org-repo-and-list-branches
  slug: github-create-org-repo-and-list-branches
- name: github-create-repo-project-with-column-and-card
  slug: github-create-repo-project-with-column-and-card
slug: github
solutions:
- description: Free tier with unlimited public and private repos, Actions minutes, and Packages storage.
  name: GitHub Free
- description: Advanced tools for individual developers with more Actions minutes and Packages.
  name: GitHub Pro
- description: Collaboration features for teams with code owners, required reviews, and Pages.
  name: GitHub Team
- description: Enterprise features with SAML SSO, audit log streaming, and advanced security.
  name: GitHub Enterprise
tags:
- Code
- Developer Tools
- Pipelines
- Platform
- Software Development
- Version Control
- T1
- GitHub
use_cases:
- description: Automate build, test, and deployment pipelines with GitHub Actions API.
  name: CI/CD Automation
- description: Programmatically create, configure, and manage repositories and branches.
  name: Repository Management
- description: Create, update, and query issues, labels, milestones, and project boards.
  name: Issue and Project Tracking
- description: Automate pull request reviews, checks, and merge workflows.
  name: Code Review Automation
- description: Access Dependabot alerts, code scanning results, and secret scanning alerts.
  name: Security Scanning
- description: Build GitHub Apps, CLI extensions, and IDE integrations.
  name: Developer Tools
- description: Manage teams, members, permissions, and audit logs for organizations.
  name: Organization Management
- description: Publish and manage packages across multiple package registries.
  name: Package Publishing
---
