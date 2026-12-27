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
    auth_clarity: negotiable
    cli: full
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: listed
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 88
  human_in_the_loop: 0
  name: Microsoft Agentic Access
  operation_count: 178
  slug: microsoft-agentic-access
  summary_line: 178 operations · 88 acting
api_count: 17
apis:
- baseURL: https://graph.microsoft.com
  baseurl_source: declared
  description: Manage business accounts
  name: Microsoft Accounts API
  phrasing_intents:
  - id: listAccounts
    intent: List accounts
    question: Which company accounts are in our Dynamics 365 instance?
  - id: createAccount
    intent: Create an account
    question: How do I add a new company account to Dynamics 365?
  - id: getAccount
    intent: Get an account
    question: What are the details of a specific account?
  - id: updateAccount
    intent: Update an account
    question: How do I change an existing account's revenue or phone number?
  - id: deleteAccount
    intent: Delete an account
    question: How do I remove a company account?
  phrasing_ops: 5
  slug: microsoft-accounts-api
- baseURL: https://graph.microsoft.com
  baseurl_source: declared
  description: Transcribe and translate audio
  name: Microsoft Audio API
  phrasing_intents:
  - id: createTranscription
    intent: Transcribe an audio file into text
    question: How do I turn an audio recording into text?
  - id: createTranslation
    intent: Translate and transcribe audio into English
    question: How do I translate a non-English audio recording into English text?
  phrasing_ops: 2
  slug: microsoft-audio-api
- baseURL: https://graph.microsoft.com
  baseurl_source: declared
  description: Manage channels within teams
  name: Microsoft Channels API
  phrasing_intents:
  - id: listChannels
    intent: List channels in a team
    question: What channels exist in a Teams team?
  - id: createChannel
    intent: Create a channel in a team
    question: How do I add a new channel to a team?
  - id: getChannel
    intent: Get a channel's details
    question: What are the details of one channel in a team?
  - id: deleteChannel
    intent: Delete a channel from a team
    question: How do I remove a channel from a team?
  phrasing_ops: 4
  slug: microsoft-channels-api
- baseURL: https://graph.microsoft.com
  baseurl_source: declared
  description: Manage chat threads and messages
  name: Microsoft Chat API
  phrasing_intents:
  - id: createChatThread
    intent: Start a new chat thread
    question: How do I start a new group chat thread for a topic?
  - id: listChatThreads
    intent: List my chat threads
    question: Which chat threads do I have in Azure Communication Services Chat?
  - id: sendChatMessage
    intent: Send a message to a chat thread
    question: How do I post a message in an existing chat thread?
  - id: listChatMessages
    intent: List messages in a chat thread
    question: What messages have been sent in a particular chat thread?
  phrasing_ops: 4
  slug: microsoft-chat-api
- baseURL: https://graph.microsoft.com
  baseurl_source: declared
  description: Create chat completions using conversational models
  name: Microsoft Chat Completions API
  phrasing_intents:
  - id: createChatCompletion
    intent: Send a chat message and get a completion
    question: How do I send a chat message to an Azure OpenAI deployment and get a reply?
  phrasing_ops: 1
  slug: microsoft-chat-completions-api
- baseURL: https://graph.microsoft.com
  baseurl_source: declared
  description: Create text completions
  name: Microsoft Completions API
  phrasing_intents:
  - id: createCompletion
    intent: Generate a text completion
    question: How do I get a model to finish a prompt I give it?
  phrasing_ops: 1
  slug: microsoft-completions-api
- baseURL: https://graph.microsoft.com
  baseurl_source: declared
  description: Analyze images and extract visual features
  name: Microsoft Computer Vision API
  phrasing_intents:
  - id: analyzeImage
    intent: Analyze an image for visual features
    question: How do I detect objects, faces and colors in an image?
  - id: recognizeText
    intent: Extract text from an image with OCR
    question: How do I read text out of a scanned document image?
  phrasing_ops: 2
  slug: microsoft-computer-vision-api
- baseURL: https://graph.microsoft.com
  baseurl_source: declared
  description: Manage Power BI dashboards
  name: Microsoft Dashboards API
  phrasing_intents:
  - id: listDashboards
    intent: List my Power BI dashboards
    question: Which dashboards are in my Power BI workspace?
  - id: getDashboard
    intent: Get a dashboard
    question: How do I open one specific dashboard by its ID?
  - id: listTiles
    intent: List the tiles on a dashboard
    question: What tiles are on a given dashboard?
  phrasing_ops: 3
  slug: microsoft-dashboards-api
- baseURL: https://graph.microsoft.com
  baseurl_source: declared
  description: Manage Power BI datasets
  name: Microsoft Datasets API
  phrasing_intents:
  - id: listDatasets
    intent: List my Power BI datasets
    question: Which datasets do I have in my workspace?
  - id: getDataset
    intent: Get a dataset
    question: How do I look up one dataset by its ID?
  - id: deleteDataset
    intent: Delete a dataset
    question: Can I delete a dataset from my workspace?
  - id: refreshDataset
    intent: Trigger a dataset refresh
    question: How do I force a dataset to refresh?
  - id: listRefreshHistory
    intent: List a dataset's refresh history
    question: When did my dataset last refresh?
  phrasing_ops: 5
  slug: microsoft-datasets-api
- baseURL: https://graph.microsoft.com
  baseurl_source: declared
  description: Manage ARM template deployments
  name: Microsoft Deployments API
  phrasing_intents:
  - id: createOrUpdateDeployment
    intent: Create or update a resource group deployment
    question: How do I deploy an ARM template into a resource group?
  phrasing_ops: 1
  slug: microsoft-deployments-api
- baseURL: https://graph.microsoft.com
  baseurl_source: declared
  description: Manage compliance policies
  name: Microsoft Device Compliance API
  phrasing_intents:
  - id: listCompliancePolicies
    intent: List device compliance policies
    question: What compliance policies are configured for my devices?
  phrasing_ops: 1
  slug: microsoft-device-compliance-api
- baseURL: https://graph.microsoft.com
  baseurl_source: declared
  description: Manage device configuration profiles
  name: Microsoft Device Configuration API
  phrasing_intents:
  - id: listDeviceConfigurations
    intent: List device configurations
    question: Which device configurations are deployed in my tenant?
  phrasing_ops: 1
  slug: microsoft-device-configuration-api
- baseURL: https://graph.microsoft.com
  baseurl_source: declared
  description: Access OneDrive files and folders
  name: Microsoft Drive API
  phrasing_intents:
  - id: getMyDrive
    intent: Get the current user's OneDrive
    question: How do I find the ID of the signed-in user's OneDrive?
  - id: listDriveRootChildren
    intent: List files and folders in the current user's OneDrive root
    question: What files and folders sit in the root of my OneDrive?
  - id: getDriveItem
    intent: Get a file or folder in a OneDrive
    question: How do I look up a file or folder in a OneDrive by its ID?
  - id: updateDriveItem
    intent: Rename, move or update a OneDrive item
    question: How do I rename a file in OneDrive?
  - id: deleteDriveItem
    intent: Move a file or folder to the recycle bin
    question: Does deleting a file from OneDrive remove it permanently?
  phrasing_ops: 5
  slug: microsoft-drive-api
- baseURL: https://graph.microsoft.com
  baseurl_source: declared
  description: Access drives (OneDrive or document libraries)
  name: Microsoft Drives API
  phrasing_intents:
  - id: getCurrentUserDrive
    intent: Get my OneDrive
    question: How do I get the ID of my OneDrive?
  phrasing_ops: 1
  slug: microsoft-drives-api
- baseURL: https://graph.microsoft.com
  baseurl_source: declared
  description: Send email messages
  name: Microsoft Email API
  phrasing_intents:
  - id: sendEmail
    intent: Send an email to recipients
    question: How do I queue an email for sending through Azure Communication Services?
  phrasing_ops: 1
  slug: microsoft-email-api
- baseURL: https://graph.microsoft.com
  baseurl_source: declared
  description: Create vector embeddings from text
  name: Microsoft Embeddings API
  phrasing_intents:
  - id: createEmbedding
    intent: Get vector embeddings for text
    question: How do I turn a piece of text into a vector embedding?
  phrasing_ops: 1
  slug: microsoft-embeddings-api
- baseURL: https://graph.microsoft.com
  baseurl_source: declared
  description: CRUD operations on Dataverse entities
  name: Microsoft Entities API
  phrasing_intents:
  - id: listAccounts
    intent: List accounts in Dataverse
    question: How do I list all accounts in a Dataverse environment?
  - id: createAccount
    intent: Create an account record
    question: How do I create a new account record?
  - id: getAccount
    intent: Get an account record
    question: How do I look up one account by its ID?
  - id: updateAccount
    intent: Update an account record
    question: How do I change an existing account's revenue or industry?
  - id: deleteAccount
    intent: Delete an account record
    question: How do I delete an account record?
  - id: listContacts
    intent: List contacts in Dataverse
    question: How do I list all contacts in a Dataverse environment?
  phrasing_ops: 6
  slug: microsoft-entities-api
- baseURL: https://graph.microsoft.com
  baseurl_source: declared
  description: Manage Git repositories
  name: Microsoft Git API
  phrasing_intents:
  - id: listRepositories
    intent: List Git repositories in a project
    question: Which Git repositories exist in my Azure DevOps project?
  - id: createRepository
    intent: Create a Git repository in a project
    question: How do I create a new Git repo in an Azure DevOps project?
  phrasing_ops: 2
  slug: microsoft-git-api
- baseURL: https://graph.microsoft.com
  baseurl_source: declared
  description: Create and manage communication identities
  name: Microsoft Identity API
  phrasing_intents:
  - id: createIdentity
    intent: Create a Communication Services identity
    question: How do I create a new identity for my app to send SMS or chat messages?
  - id: deleteIdentity
    intent: Delete a Communication Services identity
    question: How do I revoke all tokens by deleting a Communication Services identity?
  - id: issueAccessToken
    intent: Issue an access token for an identity
    question: How do I get a fresh access token for an existing identity?
  phrasing_ops: 3
  slug: microsoft-identity-api
- baseURL: https://graph.microsoft.com
  baseurl_source: declared
  description: Search for images
  name: Microsoft Image Search API
  phrasing_intents:
  - id: imageSearch
    intent: Search for images
    question: How do I find images matching a keyword?
  phrasing_ops: 1
  slug: microsoft-image-search-api
- baseURL: https://graph.microsoft.com
  baseurl_source: declared
  description: Generate images from text descriptions
  name: Microsoft Images API
  phrasing_intents:
  - id: createImageGeneration
    intent: Generate an image from a prompt
    question: How do I generate an image from a text description using DALL-E in Azure OpenAI?
  phrasing_ops: 1
  slug: microsoft-images-api
- baseURL: https://graph.microsoft.com
  baseurl_source: declared
  description: Import content into Power BI
  name: Microsoft Imports API
  phrasing_intents:
  - id: importFile
    intent: Import a PBIX file into My workspace
    question: How do I import a Power BI .pbix file into my workspace?
  phrasing_ops: 1
  slug: microsoft-imports-api
- baseURL: https://graph.microsoft.com
  baseurl_source: declared
  description: Manage leads
  name: Microsoft Leads API
  phrasing_intents:
  - id: listLeads
    intent: List leads
    question: How do I get a list of leads in Dynamics 365?
  - id: createLead
    intent: Create a lead
    question: How do I add a new lead from an email address?
  phrasing_ops: 2
  slug: microsoft-leads-api
- baseURL: https://graph.microsoft.com
  baseurl_source: declared
  description: Manage SharePoint lists
  name: Microsoft Lists API
  phrasing_intents:
  - id: listLists
    intent: List all SharePoint lists
    question: Which lists exist in my SharePoint site?
  - id: getListByTitle
    intent: Get a SharePoint list by title
    question: How do I fetch one list by its title?
  phrasing_ops: 2
  slug: microsoft-lists-api
- baseURL: https://graph.microsoft.com
  baseurl_source: declared
  description: Manage enrolled devices
  name: Microsoft Managed Devices API
  phrasing_intents:
  - id: listManagedDevices
    intent: List managed devices
    question: Which devices are enrolled in Intune and what state are they in?
  - id: getManagedDevice
    intent: Get a managed device
    question: What is the operating system and compliance status of one managed device?
  - id: wipeManagedDevice
    intent: Wipe a managed device
    question: How do I erase all data from a lost or stolen device?
  - id: retireManagedDevice
    intent: Retire a managed device
    question: Can I remove managed data from a device without touching the user's personal files?
  phrasing_ops: 4
  slug: microsoft-managed-devices-api
- baseURL: https://graph.microsoft.com
  baseurl_source: declared
  description: Manage team membership
  name: Microsoft Members API
  phrasing_intents:
  - id: listTeamMembers
    intent: List the members of a team
    question: Who are the members of a Teams team?
  - id: addTeamMember
    intent: Add a member to a team
    question: How do I add a new person to a Teams team?
  phrasing_ops: 2
  slug: microsoft-members-api
- baseURL: https://graph.microsoft.com
  baseurl_source: declared
  description: Send and manage channel messages
  name: Microsoft Messages API
  phrasing_intents:
  - id: listChannelMessages
    intent: List messages in a channel
    question: What messages have been posted in a Teams channel?
  - id: sendChannelMessage
    intent: Send a message to a channel
    question: How do I post a message into a Teams channel?
  phrasing_ops: 2
  slug: microsoft-messages-api
- baseURL: https://graph.microsoft.com
  baseurl_source: declared
  description: Entity and attribute metadata
  name: Microsoft Metadata API
  phrasing_intents:
  - id: listEntityDefinitions
    intent: List metadata for all entities
    question: What entity definitions exist in my environment?
  phrasing_ops: 1
  slug: microsoft-metadata-api
- baseURL: https://graph.microsoft.com
  baseurl_source: declared
  description: Manage mobile applications
  name: Microsoft Mobile Apps API
  phrasing_intents:
  - id: listMobileApps
    intent: List mobile apps in Intune
    question: Which mobile apps are deployed in my Intune tenant?
  phrasing_ops: 1
  slug: microsoft-mobile-apps-api
- baseURL: https://graph.microsoft.com
  baseurl_source: declared
  description: Search for news articles
  name: Microsoft News Search API
  phrasing_intents:
  - id: newsSearch
    intent: Search news articles
    question: Can I search the latest news articles about a topic?
  phrasing_ops: 1
  slug: microsoft-news-search-api
- baseURL: https://graph.microsoft.com
  baseurl_source: declared
  description: Manage OAuth2 permission grants
  name: Microsoft OAuth2 Permissions API
  phrasing_intents:
  - id: listOAuth2PermissionGrants
    intent: List delegated permission grants
    question: Which apps have been granted delegated permissions to my tenant?
  - id: createOAuth2PermissionGrant
    intent: Grant an app delegated permissions
    question: How do I let an app call my API on behalf of a user?
  phrasing_ops: 2
  slug: microsoft-oauth2-permissions-api
- baseURL: https://graph.microsoft.com
  baseurl_source: declared
  description: Manage sales opportunities
  name: Microsoft Opportunities API
  phrasing_intents:
  - id: listOpportunities
    intent: List sales opportunities
    question: What sales opportunities do we have in Dynamics 365?
  - id: createOpportunity
    intent: Create a sales opportunity
    question: How do I add a new sales opportunity?
  phrasing_ops: 2
  slug: microsoft-opportunities-api
- baseURL: https://graph.microsoft.com
  baseurl_source: declared
  description: Manage build and release pipelines
  name: Microsoft Pipelines API
  phrasing_intents:
  - id: listPipelines
    intent: List pipelines in a project
    question: Which pipelines are defined in my Azure DevOps project?
  - id: runPipeline
    intent: Run a pipeline
    question: How do I trigger a pipeline run on demand?
  phrasing_ops: 2
  slug: microsoft-pipelines-api
- baseURL: https://graph.microsoft.com
  baseurl_source: declared
  description: Manage team projects
  name: Microsoft Projects API
  phrasing_intents:
  - id: listProjects
    intent: List projects in the organization
    question: Which projects exist in my Azure DevOps organization?
  - id: createProject
    intent: Create a project
    question: How do I create a new project in Azure DevOps?
  - id: getProject
    intent: Get a project
    question: How do I look up a project by its ID or name?
  phrasing_ops: 3
  slug: microsoft-projects-api
- baseURL: https://graph.microsoft.com
  baseurl_source: declared
  description: Manage Power BI reports
  name: Microsoft Reports API
  phrasing_intents:
  - id: listReports
    intent: List my Power BI reports
    question: What reports do I have in My workspace?
  - id: getReport
    intent: Get a report
    question: How do I open a specific report by its ID?
  - id: deleteReport
    intent: Delete a report
    question: How do I delete a report I no longer need?
  phrasing_ops: 3
  slug: microsoft-reports-api
- baseURL: https://graph.microsoft.com
  baseurl_source: declared
  description: Manage Azure resource groups
  name: Microsoft Resource Groups API
  phrasing_intents:
  - id: listResourceGroups
    intent: List resource groups in a subscription
    question: Which resource groups exist in my Azure subscription?
  - id: getResourceGroup
    intent: Get a resource group
    question: What location and tags does one resource group have?
  - id: createOrUpdateResourceGroup
    intent: Create or update a resource group
    question: How do I create a new resource group in a region?
  - id: deleteResourceGroup
    intent: Delete a resource group and its resources
    question: How do I delete a resource group and everything in it?
  phrasing_ops: 4
  slug: microsoft-resource-groups-api
- baseURL: https://graph.microsoft.com
  baseurl_source: declared
  description: Manage Azure resources
  name: Microsoft Resources API
  phrasing_intents:
  - id: listResources
    intent: List all resources in a subscription
    question: Which resources exist across my whole Azure subscription?
  phrasing_ops: 1
  slug: microsoft-resources-api
- baseURL: https://graph.microsoft.com
  baseurl_source: declared
  description: Manage service principals
  name: Microsoft Service Principals API
  phrasing_intents:
  - id: listServicePrincipals
    intent: List service principals
    question: Which service principals exist in my Entra tenant?
  - id: createServicePrincipal
    intent: Create a service principal for an app
    question: How do I create a service principal for an app registration?
  phrasing_ops: 2
  slug: microsoft-service-principals-api
- baseURL: https://graph.microsoft.com
  baseurl_source: declared
  description: Share files and folders
  name: Microsoft Sharing API
  phrasing_intents:
  - id: createSharingLink
    intent: Create a sharing link for a file
    question: How do I generate a link to share a file in OneDrive?
  phrasing_ops: 1
  slug: microsoft-sharing-api
- baseURL: https://graph.microsoft.com
  baseurl_source: declared
  description: Access SharePoint sites via Microsoft Graph
  name: Microsoft Sites API
  phrasing_intents:
  - id: getWeb
    intent: Get the current SharePoint site
    question: What are the properties of the current SharePoint site?
  phrasing_ops: 1
  slug: microsoft-sites-api
- baseURL: https://graph.microsoft.com
  baseurl_source: declared
  description: Send SMS messages
  name: Microsoft SMS API
  phrasing_intents:
  - id: sendSms
    intent: Send an SMS message
    question: How do I send a text message to a phone number?
  phrasing_ops: 1
  slug: microsoft-sms-api
- baseURL: https://graph.microsoft.com
  baseurl_source: declared
  description: Manage Azure subscriptions
  name: Microsoft Subscriptions API
  phrasing_intents:
  - id: listSubscriptions
    intent: List all subscriptions in a tenant
    question: Which Azure subscriptions does my tenant have?
  - id: getSubscription
    intent: Get a subscription's details
    question: How do I look up the details of one subscription?
  phrasing_ops: 2
  slug: microsoft-subscriptions-api
- baseURL: https://graph.microsoft.com
  baseurl_source: declared
  description: Manage Microsoft Teams resources
  name: Microsoft Teams API
  phrasing_intents:
  - id: listTeams
    intent: List Teams in the organization
    question: Which Teams exist across our organization?
  - id: createTeam
    intent: Create a new Team
    question: How do I create a new Team for a project?
  - id: getTeam
    intent: Get a team's details (versioned path)
    question: What does Microsoft Teams API return for a team when I call with the old hyphenated path?
  - id: updateTeam
    intent: Update a Team by its ID
    question: Can I rename an existing Team?
  - id: deleteTeam
    intent: Delete a Team by its ID
    question: How do I delete a Team and its group?
  - id: getTeam
    intent: Get a team's details (team-id path)
    question: How do I retrieve a Microsoft Teams team with its hyphenated path?
  - id: updateTeam
    intent: Update a team's settings
    question: How do I change a team's description or visibility?
  - id: deleteTeam
    intent: Delete a team
    question: Is a deleted team recoverable, and for how long?
  phrasing_ops: 12
  slug: microsoft-teams-api
- baseURL: https://graph.microsoft.com
  baseurl_source: declared
  description: Extract insights from text including sentiment and entities
  name: Microsoft Text Analytics API
  phrasing_intents:
  - id: analyzeSentiment
    intent: Analyze sentiment of text
    question: How do I tell whether a customer review is positive or negative?
  - id: recognizeEntities
    intent: Recognize named entities in text
    question: Which people, places and organizations are mentioned in a customer's complaint?
  - id: extractKeyPhrases
    intent: Extract key phrases from text
    question: What are the main talking points in a long customer message?
  phrasing_ops: 3
  slug: microsoft-text-analytics-api
- baseURL: https://graph.microsoft.com
  baseurl_source: declared
  description: Translate text between languages
  name: Microsoft Translator API
  phrasing_intents:
  - id: translateText
    intent: Translate text into other languages
    question: How do I translate a piece of text from English into French?
  - id: getLanguages
    intent: List languages supported by Translator
    question: Which languages does Microsoft Translator support?
  phrasing_ops: 2
  slug: microsoft-translator-api
- baseURL: https://graph.microsoft.com
  baseurl_source: declared
  description: Manage Microsoft Entra user accounts and profiles
  name: Microsoft Users API
  phrasing_intents:
  - id: listUsers
    intent: List users in the directory
    question: How do I list all users in my Microsoft 365 tenant?
  - id: createUser
    intent: Create a new user account
    question: How do I add a new user to my tenant with a password?
  - id: getUser
    intent: Get a user's profile
    question: How do I look up one user's profile by ID?
  - id: updateUser
    intent: Update a user account
    question: How do I change a user's job title or department?
  - id: deleteUser
    intent: Delete a user account
    question: How do I remove a user from my tenant?
  - id: getUserManager
    intent: Get a user's manager
    question: Who is a given user's manager?
  - id: listUserDirectReports
    intent: List a user's direct reports
    question: Who reports directly to a given manager?
  - id: listUserMemberOf
    intent: List a user's group memberships
    question: Which groups and roles is a user a member of?
  phrasing_ops: 8
  slug: microsoft-users-api
- baseURL: https://graph.microsoft.com
  baseurl_source: declared
  description: Search for videos
  name: Microsoft Video Search API
  phrasing_intents:
  - id: videoSearch
    intent: Search videos by keyword
    question: How do I find videos about a given topic?
  phrasing_ops: 1
  slug: microsoft-video-search-api
- baseURL: https://graph.microsoft.com
  baseurl_source: declared
  description: Search the web for relevant results
  name: Microsoft Web Search API
  phrasing_intents:
  - id: webSearch
    intent: Search the web for a query
    question: How do I get web results for a search term?
  phrasing_ops: 1
  slug: microsoft-web-search-api
- baseURL: https://graph.microsoft.com
  baseurl_source: declared
  description: Manage work items and queries
  name: Microsoft Work Items API
  phrasing_intents:
  - id: createWorkItem
    intent: Create a work item
    question: How do I log a bug or task in Azure DevOps?
  - id: getWorkItem
    intent: Get a work item
    question: How do I read one work item's details?
  phrasing_ops: 2
  slug: microsoft-work-items-api
- baseURL: https://graph.microsoft.com
  baseurl_source: declared
  description: LinkedIn Marketing APIs
  name: Microsoft Marketing API
  phrasing_intents:
  - id: listAdAccounts
    intent: List my LinkedIn ad accounts
    question: Which LinkedIn ad accounts are available to me?
  phrasing_ops: 1
  slug: microsoft-marketing-api
- baseURL: https://graph.microsoft.com
  baseurl_source: declared
  description: Manage organization pages
  name: Microsoft Organizations API
  phrasing_intents:
  - id: listOrganizationAccess
    intent: List organizations I administer
    question: Which company pages do I have admin access to?
  - id: getOrganization
    intent: Get an organization's page details
    question: What are the details of a company page?
  phrasing_ops: 2
  slug: microsoft-organizations-api
- baseURL: https://graph.microsoft.com
  baseurl_source: declared
  description: Create and manage posts
  name: Microsoft Posts API
  phrasing_intents:
  - id: createPost
    intent: Create a post on LinkedIn
    question: How do I post a status update on LinkedIn?
  phrasing_ops: 1
  slug: microsoft-posts-api
- baseURL: https://graph.microsoft.com
  baseurl_source: declared
  description: Access member profile information
  name: Microsoft Profile API
  phrasing_intents:
  - id: getCurrentMember
    intent: Get my own LinkedIn profile
    question: What does my own LinkedIn profile look like?
  - id: getMemberById
    intent: Get a member's profile by ID
    question: How do I look up someone's profile from their person ID?
  phrasing_ops: 2
  slug: microsoft-profile-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: Manage application registrations
  name: Microsoft Applications API
  phrasing_intents:
  - id: listApplications
    intent: List application registrations
    question: Which application registrations exist in my Entra tenant?
  - id: createApplication
    intent: Register a new application
    question: How do I register a new application registration for my tenant?
  - id: getApplication
    intent: Get an application registration
    question: What are the properties of a specific application registration?
  - id: updateApplication
    intent: Update an application registration
    question: Can I rename an existing application registration?
  - id: deleteApplication
    intent: Delete an application registration
    question: How do I delete an application registration?
  - id: getApplication
    intent: Get an application object
    question: What does an application object look like with its relationships?
  - id: updateApplication
    intent: Update an application object
    question: Can I update an application object's API permissions?
  - id: deleteApplication
    intent: Delete an application object
    question: How do I delete an application object?
  phrasing_ops: 8
  slug: microsoft-applications-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: Access and manage Outlook calendar events
  name: Microsoft Calendar API
  phrasing_intents:
  - id: listEvents
    intent: List my calendar events
    question: What meetings are on my calendar this week?
  - id: createEvent
    intent: Create an event in my default calendar
    question: How do I schedule a meeting in my default calendar?
  - id: getEvent
    intent: Get a calendar event
    question: What are the details of one specific event?
  - id: updateEvent
    intent: Update a calendar event
    question: Can I reschedule an existing meeting?
  - id: deleteEvent
    intent: Delete a calendar event
    question: How do I remove an event from my calendar?
  - id: listCalendarView
    intent: List events in a date range
    question: Which meetings fall between two dates?
  - id: listEvents
    intent: List events from the user's default calendar
    question: What events are in my default calendar?
  - id: createEvent
    intent: Create a calendar event
    question: How do I add an appointment to my calendar?
  phrasing_ops: 8
  slug: microsoft-calendar-api
- baseURL: https://graph.microsoft.com
  baseurl_source: declared
  description: Manage contacts
  name: Microsoft Contacts API
  phrasing_intents:
  - id: listContacts
    intent: List contacts
    question: How do I list all contacts in Dynamics 365?
  - id: createContact
    intent: Create a contact
    question: How do I add a new contact with a name and email?
  phrasing_ops: 2
  slug: microsoft-contacts-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: Manage Microsoft Entra groups including Microsoft 365 groups and security groups
  name: Microsoft Groups API
  phrasing_intents:
  - id: listGroups
    intent: List groups in the organization
    question: Which Microsoft 365 groups exist in our organization?
  - id: createGroup
    intent: Create a group
    question: How do I create a new Microsoft 365 group?
  - id: getGroup
    intent: Get a group's properties
    question: What are the display name and mail nickname of a group?
  - id: updateGroup
    intent: Update a group's properties
    question: How do I change a group's display name or mail nickname?
  - id: deleteGroup
    intent: Delete a group
    question: How do I delete a group?
  - id: listGroupMembers
    intent: List a group's members
    question: Who are the members of a group?
  - id: addGroupMember
    intent: Add a member to a group
    question: How do I add a user to a Microsoft 365 group?
  - id: listGroupOwners
    intent: List a group's owners
    question: Who are the owners of a group?
  phrasing_ops: 8
  slug: microsoft-groups-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: Manage files and folders
  name: Microsoft Items API
  phrasing_intents:
  - id: listRootChildren
    intent: List files and folders in the root
    question: What files and folders are in my OneDrive root?
  - id: getDriveItem
    intent: Get a file or folder
    question: How do I look up a file by its ID?
  - id: updateDriveItem
    intent: Rename or redescribe a file or folder
    question: Can I rename a file in OneDrive?
  - id: deleteDriveItem
    intent: Delete a file or folder
    question: How do I delete a file from my OneDrive?
  - id: listChildren
    intent: List the contents of a folder
    question: What files are inside a particular folder?
  - id: downloadFile
    intent: Download a file's content
    question: How do I download the contents of a file?
  - id: uploadFile
    intent: Upload or replace a file's content
    question: How do I upload a file to OneDrive?
  - id: searchDriveItems
    intent: Search files and folders by text
    question: How do I find files by name across my drive?
  phrasing_ops: 13
  slug: microsoft-items-api
- baseURL: https://graph.microsoft.com/v1.0
  baseurl_source: declared
  description: Access and manage Outlook mail messages and folders
  name: Microsoft Mail API
  phrasing_intents:
  - id: listMessages
    intent: List my signed-in user's messages
    question: How do I list all the messages in my mailbox, including Deleted Items and Clutter?
  - id: createMessage
    intent: Create a draft message
    question: How do I draft a new email without sending it?
  - id: getMessage
    intent: Get a message in my mailbox
    question: How do I read one message from my signed-in user's mailbox?
  - id: updateMessage
    intent: Update a message in my mailbox
    question: How do I mark a message in my signed-in user's mailbox as read?
  - id: deleteMessage
    intent: Delete a message from my mailbox
    question: How do I delete a message from my signed-in user's mailbox?
  - id: sendMail
    intent: Send a drafted message
    question: How do I send an email I drafted earlier?
  - id: listMailFolders
    intent: List my signed-in user's mail folders
    question: What mail folders exist in my signed-in user's mailbox?
  - id: listMessages
    intent: List messages in my mailbox (legacy)
    question: Is there an older endpoint that lists messages in my mailbox?
  phrasing_ops: 13
  slug: microsoft-mail-api
artifact_total: 256
collections:
- collection_type: postman
  name: Microsoft Azure Cognitive Services Accounts API
  slug: postman-microsoft-accounts-api
- collection_type: postman
  name: Microsoft Azure Cognitive Services Accounts Applications API
  slug: postman-microsoft-applications-api
- collection_type: postman
  name: Microsoft Azure Cognitive Services Accounts Audio API
  slug: postman-microsoft-audio-api
- collection_type: postman
  name: Microsoft Azure Cognitive Services Accounts Calendar API
  slug: postman-microsoft-calendar-api
- collection_type: postman
  name: Microsoft Azure Cognitive Services Accounts Channels API
  slug: postman-microsoft-channels-api
- collection_type: postman
  name: Microsoft Azure Cognitive Services Accounts Chat API
  slug: postman-microsoft-chat-api
- collection_type: postman
  name: Microsoft Azure Cognitive Services Accounts Chat Completions API
  slug: postman-microsoft-chat-completions-api
- collection_type: postman
  name: Microsoft Azure Cognitive Services Accounts Completions API
  slug: postman-microsoft-completions-api
- collection_type: postman
  name: Microsoft Azure Cognitive Services Accounts Computer Vision API
  slug: postman-microsoft-computer-vision-api
- collection_type: postman
  name: Microsoft Azure Cognitive Services Accounts Contacts API
  slug: postman-microsoft-contacts-api
- collection_type: postman
  name: Microsoft Azure Cognitive Services Accounts Dashboards API
  slug: postman-microsoft-dashboards-api
- collection_type: postman
  name: Microsoft Azure Cognitive Services Accounts Datasets API
  slug: postman-microsoft-datasets-api
- collection_type: postman
  name: Microsoft Azure Cognitive Services Accounts Deployments API
  slug: postman-microsoft-deployments-api
- collection_type: postman
  name: Microsoft Azure Cognitive Services Accounts Device Compliance API
  slug: postman-microsoft-device-compliance-api
- collection_type: postman
  name: Microsoft Azure Cognitive Services Accounts Device Configuration API
  slug: postman-microsoft-device-configuration-api
- collection_type: postman
  name: Microsoft Azure Cognitive Services Accounts Drive API
  slug: postman-microsoft-drive-api
- collection_type: postman
  name: Microsoft Azure Cognitive Services Accounts Drives API
  slug: postman-microsoft-drives-api
- collection_type: postman
  name: Microsoft Azure Cognitive Services Accounts Email API
  slug: postman-microsoft-email-api
- collection_type: postman
  name: Microsoft Azure Cognitive Services Accounts Embeddings API
  slug: postman-microsoft-embeddings-api
- collection_type: postman
  name: Microsoft Azure Cognitive Services Accounts Entities API
  slug: postman-microsoft-entities-api
- collection_type: postman
  name: Microsoft Azure Cognitive Services Accounts Git API
  slug: postman-microsoft-git-api
- collection_type: postman
  name: Microsoft Azure Cognitive Services Accounts Groups API
  slug: postman-microsoft-groups-api
- collection_type: postman
  name: Microsoft Azure Cognitive Services Accounts Identity API
  slug: postman-microsoft-identity-api
- collection_type: postman
  name: Microsoft Azure Cognitive Services Accounts Image Search API
  slug: postman-microsoft-image-search-api
- collection_type: postman
  name: Microsoft Azure Cognitive Services Accounts Images API
  slug: postman-microsoft-images-api
- collection_type: postman
  name: Microsoft Azure Cognitive Services Accounts Imports API
  slug: postman-microsoft-imports-api
- collection_type: postman
  name: Microsoft Azure Cognitive Services Accounts Items API
  slug: postman-microsoft-items-api
- collection_type: postman
  name: Microsoft Azure Cognitive Services Accounts Leads API
  slug: postman-microsoft-leads-api
- collection_type: postman
  name: Microsoft Azure Cognitive Services Accounts Lists API
  slug: postman-microsoft-lists-api
- collection_type: postman
  name: Microsoft Azure Cognitive Services Accounts Mail API
  slug: postman-microsoft-mail-api
- collection_type: postman
  name: Microsoft Azure Cognitive Services Accounts Managed Devices API
  slug: postman-microsoft-managed-devices-api
- collection_type: postman
  name: Microsoft Azure Cognitive Services Accounts Members API
  slug: postman-microsoft-members-api
- collection_type: postman
  name: Microsoft Azure Cognitive Services Accounts Messages API
  slug: postman-microsoft-messages-api
- collection_type: postman
  name: Microsoft Azure Cognitive Services Accounts Metadata API
  slug: postman-microsoft-metadata-api
- collection_type: postman
  name: Microsoft Azure Cognitive Services Accounts Mobile Apps API
  slug: postman-microsoft-mobile-apps-api
- collection_type: postman
  name: Microsoft Azure Cognitive Services Accounts News Search API
  slug: postman-microsoft-news-search-api
- collection_type: postman
  name: Microsoft Azure Cognitive Services Accounts OAuth2 Permissions API
  slug: postman-microsoft-oauth2-permissions-api
- collection_type: postman
  name: Microsoft Azure Cognitive Services Accounts Opportunities API
  slug: postman-microsoft-opportunities-api
- collection_type: postman
  name: Microsoft Azure Cognitive Services Accounts Pipelines API
  slug: postman-microsoft-pipelines-api
- collection_type: postman
  name: Microsoft Azure Cognitive Services Accounts Projects API
  slug: postman-microsoft-projects-api
- collection_type: postman
  name: Microsoft Azure Cognitive Services Accounts Reports API
  slug: postman-microsoft-reports-api
- collection_type: postman
  name: Microsoft Azure Cognitive Services Accounts Resource Groups API
  slug: postman-microsoft-resource-groups-api
- collection_type: postman
  name: Microsoft Azure Cognitive Services Accounts Resources API
  slug: postman-microsoft-resources-api
- collection_type: postman
  name: Microsoft Azure Cognitive Services Accounts Service Principals API
  slug: postman-microsoft-service-principals-api
- collection_type: postman
  name: Microsoft Azure Cognitive Services Accounts Sharing API
  slug: postman-microsoft-sharing-api
- collection_type: postman
  name: Microsoft Azure Cognitive Services Accounts Sites API
  slug: postman-microsoft-sites-api
- collection_type: postman
  name: Microsoft Azure Cognitive Services Accounts SMS API
  slug: postman-microsoft-sms-api
- collection_type: postman
  name: Microsoft Azure Cognitive Services Accounts Subscriptions API
  slug: postman-microsoft-subscriptions-api
- collection_type: postman
  name: Microsoft Azure Cognitive Services Accounts Teams API
  slug: postman-microsoft-teams-api
- collection_type: postman
  name: Microsoft Azure Cognitive Services Accounts Text Analytics API
  slug: postman-microsoft-text-analytics-api
- collection_type: postman
  name: Microsoft Azure Cognitive Services Accounts Translator API
  slug: postman-microsoft-translator-api
- collection_type: postman
  name: Microsoft Azure Cognitive Services Accounts Users API
  slug: postman-microsoft-users-api
- collection_type: postman
  name: Microsoft Azure Cognitive Services Accounts Video Search API
  slug: postman-microsoft-video-search-api
- collection_type: postman
  name: Microsoft Azure Cognitive Services Accounts Web Search API
  slug: postman-microsoft-web-search-api
- collection_type: postman
  name: Microsoft Azure Cognitive Services Accounts Work Items API
  slug: postman-microsoft-work-items-api
- collection_type: open
  name: Microsoft Azure Cognitive Services Accounts API
  slug: open-microsoft-accounts-api
- collection_type: open
  name: Microsoft Azure Cognitive Services Accounts Applications API
  slug: open-microsoft-applications-api
- collection_type: open
  name: Microsoft Azure Cognitive Services Accounts Audio API
  slug: open-microsoft-audio-api
- collection_type: open
  name: Microsoft Azure Cognitive Services API
  slug: open-microsoft-azure-cognitive-services
- collection_type: open
  name: Microsoft Azure Communication Services API
  slug: open-microsoft-azure-communication-services
- collection_type: open
  name: Microsoft Azure DevOps REST API
  slug: open-microsoft-azure-devops
- collection_type: open
  name: Microsoft Azure OpenAI Service API
  slug: open-microsoft-azure-openai
- collection_type: open
  name: Microsoft Azure REST API
  slug: open-microsoft-azure-rest
- collection_type: open
  name: Microsoft Bing Search APIs
  slug: open-microsoft-bing-search
- collection_type: open
  name: Microsoft Azure Cognitive Services Accounts Calendar API
  slug: open-microsoft-calendar-api
- collection_type: open
  name: Microsoft Azure Cognitive Services Accounts Channels API
  slug: open-microsoft-channels-api
- collection_type: open
  name: Microsoft Azure Cognitive Services Accounts Chat API
  slug: open-microsoft-chat-api
- collection_type: open
  name: Microsoft Azure Cognitive Services Accounts Chat Completions API
  slug: open-microsoft-chat-completions-api
- collection_type: open
  name: Microsoft Azure Cognitive Services Accounts Completions API
  slug: open-microsoft-completions-api
- collection_type: open
  name: Microsoft Azure Cognitive Services Accounts Computer Vision API
  slug: open-microsoft-computer-vision-api
- collection_type: open
  name: Microsoft Azure Cognitive Services Accounts Contacts API
  slug: open-microsoft-contacts-api
- collection_type: open
  name: Microsoft Azure Cognitive Services Accounts Dashboards API
  slug: open-microsoft-dashboards-api
- collection_type: open
  name: Microsoft Azure Cognitive Services Accounts Datasets API
  slug: open-microsoft-datasets-api
- collection_type: open
  name: Microsoft Azure Cognitive Services Accounts Deployments API
  slug: open-microsoft-deployments-api
- collection_type: open
  name: Microsoft Azure Cognitive Services Accounts Device Compliance API
  slug: open-microsoft-device-compliance-api
- collection_type: open
  name: Microsoft Azure Cognitive Services Accounts Device Configuration API
  slug: open-microsoft-device-configuration-api
- collection_type: open
  name: Microsoft Azure Cognitive Services Accounts Drive API
  slug: open-microsoft-drive-api
- collection_type: open
  name: Microsoft Azure Cognitive Services Accounts Drives API
  slug: open-microsoft-drives-api
- collection_type: open
  name: Microsoft Dynamics 365 REST API
  slug: open-microsoft-dynamics-365
- collection_type: open
  name: Microsoft Azure Cognitive Services Accounts Email API
  slug: open-microsoft-email-api
- collection_type: open
  name: Microsoft Azure Cognitive Services Accounts Embeddings API
  slug: open-microsoft-embeddings-api
- collection_type: open
  name: Microsoft Azure Cognitive Services Accounts Entities API
  slug: open-microsoft-entities-api
- collection_type: open
  name: Microsoft Entra ID API
  slug: open-microsoft-entra-id
- collection_type: open
  name: Microsoft Azure Cognitive Services Accounts Git API
  slug: open-microsoft-git-api
- collection_type: open
  name: Microsoft Graph API
  slug: open-microsoft-graph
- collection_type: open
  name: Microsoft Azure Cognitive Services Accounts Groups API
  slug: open-microsoft-groups-api
- collection_type: open
  name: Microsoft Azure Cognitive Services Accounts Identity API
  slug: open-microsoft-identity-api
- collection_type: open
  name: Microsoft Azure Cognitive Services Accounts Image Search API
  slug: open-microsoft-image-search-api
- collection_type: open
  name: Microsoft Azure Cognitive Services Accounts Images API
  slug: open-microsoft-images-api
- collection_type: open
  name: Microsoft Azure Cognitive Services Accounts Imports API
  slug: open-microsoft-imports-api
- collection_type: open
  name: Microsoft Intune API
  slug: open-microsoft-intune
- collection_type: open
  name: Microsoft Azure Cognitive Services Accounts Items API
  slug: open-microsoft-items-api
- collection_type: open
  name: Microsoft Azure Cognitive Services Accounts Leads API
  slug: open-microsoft-leads-api
- collection_type: open
  name: Microsoft Azure Cognitive Services Accounts Lists API
  slug: open-microsoft-lists-api
- collection_type: open
  name: Microsoft Azure Cognitive Services Accounts Mail API
  slug: open-microsoft-mail-api
- collection_type: open
  name: Microsoft Azure Cognitive Services Accounts Managed Devices API
  slug: open-microsoft-managed-devices-api
- collection_type: open
  name: LinkedIn Marketing API
  slug: open-microsoft-marketing-api
- collection_type: open
  name: Microsoft Azure Cognitive Services Accounts Members API
  slug: open-microsoft-members-api
- collection_type: open
  name: Microsoft Azure Cognitive Services Accounts Messages API
  slug: open-microsoft-messages-api
- collection_type: open
  name: Microsoft Azure Cognitive Services Accounts Metadata API
  slug: open-microsoft-metadata-api
- collection_type: open
  name: Microsoft Azure Cognitive Services Accounts Mobile Apps API
  slug: open-microsoft-mobile-apps-api
- collection_type: open
  name: Microsoft Azure Cognitive Services Accounts News Search API
  slug: open-microsoft-news-search-api
- collection_type: open
  name: Microsoft Azure Cognitive Services Accounts OAuth2 Permissions API
  slug: open-microsoft-oauth2-permissions-api
- collection_type: open
  name: Microsoft OneDrive API
  slug: open-microsoft-onedrive
- collection_type: open
  name: Microsoft Azure Cognitive Services Accounts Opportunities API
  slug: open-microsoft-opportunities-api
- collection_type: open
  name: LinkedIn Organizations API
  slug: open-microsoft-organizations-api
- collection_type: open
  name: Microsoft Outlook API
  slug: open-microsoft-outlook
- collection_type: open
  name: Microsoft Azure Cognitive Services Accounts Pipelines API
  slug: open-microsoft-pipelines-api
- collection_type: open
  name: LinkedIn Posts API
  slug: open-microsoft-posts-api
- collection_type: open
  name: Microsoft Power BI REST API
  slug: open-microsoft-power-bi
- collection_type: open
  name: Microsoft Power Platform API
  slug: open-microsoft-power-platform
- collection_type: open
  name: LinkedIn Profile API
  slug: open-microsoft-profile-api
- collection_type: open
  name: Microsoft Azure Cognitive Services Accounts Projects API
  slug: open-microsoft-projects-api
- collection_type: open
  name: Microsoft Azure Cognitive Services Accounts Reports API
  slug: open-microsoft-reports-api
- collection_type: open
  name: Microsoft Azure Cognitive Services Accounts Resource Groups API
  slug: open-microsoft-resource-groups-api
- collection_type: open
  name: Microsoft Azure Cognitive Services Accounts Resources API
  slug: open-microsoft-resources-api
- collection_type: open
  name: Microsoft Azure Cognitive Services Accounts Service Principals API
  slug: open-microsoft-service-principals-api
- collection_type: open
  name: Microsoft SharePoint REST API
  slug: open-microsoft-sharepoint
- collection_type: open
  name: Microsoft Azure Cognitive Services Accounts Sharing API
  slug: open-microsoft-sharing-api
- collection_type: open
  name: Microsoft Azure Cognitive Services Accounts Sites API
  slug: open-microsoft-sites-api
- collection_type: open
  name: Microsoft Azure Cognitive Services Accounts SMS API
  slug: open-microsoft-sms-api
- collection_type: open
  name: Microsoft Azure Cognitive Services Accounts Subscriptions API
  slug: open-microsoft-subscriptions-api
- collection_type: open
  name: Microsoft Azure Cognitive Services Accounts Teams API
  slug: open-microsoft-teams-api
- collection_type: open
  name: Microsoft Teams API
  slug: open-microsoft-teams
- collection_type: open
  name: Microsoft Azure Cognitive Services Accounts Text Analytics API
  slug: open-microsoft-text-analytics-api
- collection_type: open
  name: Microsoft Azure Cognitive Services Accounts Translator API
  slug: open-microsoft-translator-api
- collection_type: open
  name: Microsoft Azure Cognitive Services Accounts Users API
  slug: open-microsoft-users-api
- collection_type: open
  name: Microsoft Azure Cognitive Services Accounts Video Search API
  slug: open-microsoft-video-search-api
- collection_type: open
  name: Microsoft Azure Cognitive Services Accounts Web Search API
  slug: open-microsoft-web-search-api
- collection_type: open
  name: Microsoft Azure Cognitive Services Accounts Work Items API
  slug: open-microsoft-work-items-api
common:
- group: build
  href: https://artifacts.apis.io/microsoft/cli/microsoft-cli.yml
  title: ''
  type: CLI
  url: cli/microsoft-cli.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://learn.microsoft.com/en-us/graph/versioning-and-support
- group: design
  href: https://artifacts.apis.io/microsoft/lifecycle/microsoft-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/microsoft-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/microsoft/integrations/microsoft-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/microsoft-integration-edges.yml
- group: commercial
  href: https://artifacts.apis.io/microsoft/finops/microsoft-finops.yml
  title: ''
  type: FinOps
  url: finops/microsoft-finops.yml
- group: operate
  href: https://artifacts.apis.io/microsoft/rate-limits/microsoft-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/microsoft-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/microsoft/rules/microsoft-rules.yml
  title: ''
  type: Spectral
  url: rules/microsoft-rules.yml
- group: design
  href: https://artifacts.apis.io/microsoft/rules/microsoft-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/microsoft-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/microsoft/vocabulary/microsoft-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/microsoft-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/microsoft/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/microsoft/data-model/microsoft-data-model.yml
  title: ''
  type: DataModel
  url: data-model/microsoft-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.microsoft.com/en-us/trust-center
- group: design
  href: https://artifacts.apis.io/microsoft/errors/microsoft-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/microsoft-problem-types.yml
- group: design
  href: https://artifacts.apis.io/microsoft/conformance/microsoft-conformance.yml
  title: ''
  type: Conformance
  url: conformance/microsoft-conformance.yml
- group: agent
  href: https://artifacts.apis.io/microsoft/llms/microsoft-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/microsoft-llms.txt
- group: auth
  href: https://artifacts.apis.io/microsoft/well-known/microsoft-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/microsoft-security.txt
- group: agent
  href: https://artifacts.apis.io/microsoft/well-known/microsoft-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/microsoft-well-known.yml
- group: other
  href: https://artifacts.apis.io/microsoft/hosts/microsoft-hosts.yml
  title: ''
  type: Hosts
  url: hosts/microsoft-hosts.yml
- group: other
  href: https://artifacts.apis.io/microsoft/vendors/microsoft-vendors.yml
  title: ''
  type: Vendors
  url: vendors/microsoft-vendors.yml
- group: build
  href: https://artifacts.apis.io/microsoft/packages/microsoft-packages.yml
  title: ''
  type: Packages
  url: packages/microsoft-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://www.microsoft.com/security
- group: other
  title: ''
  type: Leadership
  url: https://news.microsoft.com/leadership
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.microsoft.com/en-us/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://learn.microsoft.com/en-us/adaptive-cards/sdk/rendering-cards/android/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://docs.microsoft.com/
- group: auth
  href: https://artifacts.apis.io/microsoft/security/microsoft-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/microsoft-trust-center.yml
- group: commercial
  href: https://artifacts.apis.io/microsoft/plans/microsoft-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/microsoft-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://www.microsoft.com/
- group: other
  href: https://artifacts.apis.io/microsoft/capabilities/microsoft-capability-edges.yml
  title: Microsoft Business Capability Map
  type: CapabilityMap
  url: capabilities/microsoft-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/microsoft/overview
- group: agent
  href: https://artifacts.apis.io/microsoft/agentic-access/microsoft-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/microsoft-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/microsoft/security/microsoft-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/microsoft-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/microsoft/security/microsoft-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/microsoft-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/microsoft/authentication/microsoft-authentication.yml
  title: ''
  type: Authentication
  url: authentication/microsoft-authentication.yml
- group: auth
  href: https://artifacts.apis.io/microsoft/scopes/microsoft-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/microsoft-scopes.yml
- group: agent
  title: MCP Server for Enterprise
  type: MCPServer
  url: https://learn.microsoft.com/en-us/graph/mcp-server/overview
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.microsoft.com/
- group: start
  title: ''
  type: Azure Portal
  url: https://portal.azure.com
- group: operate
  title: ''
  type: StatusPage
  url: https://status.azure.com/
- group: operate
  title: ''
  type: Support
  url: https://support.microsoft.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://privacy.microsoft.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.microsoft.com/en-us/legal/terms-of-use
- group: company
  title: ''
  type: Blog
  url: https://devblogs.microsoft.com/
- group: auth
  title: ''
  type: Authentication
  url: https://learn.microsoft.com/en-us/entra/identity-platform/
- group: start
  title: ''
  type: Signup
  url: https://developer.microsoft.com/en-us/microsoft-365/dev-program
- group: operate
  title: ''
  type: Forums
  url: https://learn.microsoft.com/en-us/answers/
- group: commercial
  title: ''
  type: Pricing
  url: https://azure.microsoft.com/en-us/pricing/calculator/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/microsoft
- group: design
  href: https://artifacts.apis.io/microsoft/json-ld/microsoft-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/microsoft-context.jsonld
- group: design
  href: https://artifacts.apis.io/microsoft/json-ld/microsoft-graph-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/microsoft-graph-context.jsonld
- group: docs
  href: https://artifacts.apis.io/microsoft/json-schema/microsoft-graph-user-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/microsoft-graph-user-schema.json
- group: docs
  href: https://artifacts.apis.io/microsoft/json-schema/microsoft-graph-group-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/microsoft-graph-group-schema.json
- group: docs
  href: https://artifacts.apis.io/microsoft/json-schema/microsoft-azure-resource-group-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/microsoft-azure-resource-group-schema.json
- group: docs
  href: https://artifacts.apis.io/microsoft/json-schema/microsoft-teams-team-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/microsoft-teams-team-schema.json
- group: docs
  href: https://artifacts.apis.io/microsoft/json-schema/microsoft-drive-item-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/microsoft-drive-item-schema.json
- group: docs
  href: https://artifacts.apis.io/microsoft/json-schema/microsoft-managed-device-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/microsoft-managed-device-schema.json
- group: build
  title: ''
  type: Integrations
  url: https://www.microsoft.com/en-us/marketplace
- group: commercial
  href: https://artifacts.apis.io/microsoft/terms/microsoft-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/microsoft-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/microsoft/compliance/microsoft-compliance.yml
  title: ''
  type: Attestations
  url: compliance/microsoft-compliance.yml
- group: other
  href: https://artifacts.apis.io/microsoft/eligibility/microsoft-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/microsoft-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/microsoft/ai-preferences/microsoft-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/microsoft-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/microsoft/data-license/microsoft-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/microsoft-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/microsoft/SkillOpt
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/microsoft/skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/microsoft/azure-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/microsoft/Dataverse-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/microsoft/msagljs
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/microsoft/cat-agent-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/microsoft/aspire-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/microsoft/postgres-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/microsoft/agent365-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/microsoft/amplifier-bundle-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/microsoft/ai-agents-for-beginners
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/microsoft/agent-lightning
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/microsoft/agent-governance-toolkit
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/microsoft/flint-chart
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/microsoft/apm
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/microsoft/agent-academy
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/microsoft/intelligent-terminal
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/microsoft/agentrc
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/microsoft/Agents
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/microsoft/nvx
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/microsoft/TypeAgent
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/microsoft/agent-framework-go
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/microsoft/DebugMCP
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/microsoft/agent-host-protocol
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/microsoft/Sico
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/microsoft/finnts
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/microsoft/agent-framework
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/microsoft/XBOX-Godot-Sample
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/microsoft/FastTrack
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/microsoft/sre-agent
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/microsoft/ArgusAgent
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/microsoft/Agent365-Samples
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/microsoft/agentic-agile-template
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/microsoft/scope
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/microsoft/Agent365-devTools
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/microsoft/upgrade-agent-plugins
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/microsoft/sqlsimtools
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/microsoft/Agent365-python
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/microsoft/Employee-Self-Service-Agent-Developer-Kit
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/microsoft/frontiertour27-ILL335-building-deploying-ai-agents-with-microsoft-foundry
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/microsoft/AgentHosting.Cli
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/microsoft/neuro-formal-verification
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/microsoft/voice-agent
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/microsoft/BC-ALAgents
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/microsoft/entrabot
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/microsoft/amplifier-agent
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/microsoft/aibast-agents-library
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/microsoft/Tandem
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/microsoft/Genesia
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/microsoft/frontier-sre-agent-rvas
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/microsoft/frontier-ghcp-rvas
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/microsoft/agent-host-protocol-contrib
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/microsoft/frontiertour27-LTG291-turn-your-data-into-production-apps-with-rayfin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/microsoft/agent-experience
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/microsoft/github-vteam-industry-demos
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/microsoft/amplifier-acp-minecraft
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/microsoft/frontier-tuning-ghcp-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/microsoft/FixLab
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/microsoft/generative-ai-for-beginners
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/microsoft/graphrag
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/microsoft/data-formulator
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/microsoft/PyRIT
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/microsoft/SynapseML
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/microsoft/AI-Engineering-Coach
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/microsoft/ResearchStudio
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/microsoft/mcp
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/microsoft/pg_durable
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/microsoft/hve-core
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/microsoft/waza
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/microsoft/aspire-samples
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/microsoft/work-iq
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/microsoft/wassette
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/microsoft/mscclpp
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/microsoft/conductor
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/microsoft/quicksand
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/microsoft/RAMPART
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/microsoft/tui-test
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/microsoft/BCQuality
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/microsoft/Huabu
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/microsoft/simplechat
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/microsoft/physical-ai-toolchain
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/microsoft/llmwiki
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/microsoft/edge-ai
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/microsoft/benchmark-qed
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/microsoft/onnxruntime
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/microsoft/vscode-team-kit
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/microsoft/wiqd
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/microsoft/DataFactory.MCP
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/microsoft/DKI_LLM
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/microsoft/DocAtlas-Harness
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/microsoft/ShadowFrog
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/microsoft/hve-squad
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/microsoft/apm-action
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/microsoft/mcp-azure-security-guide
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/microsoft/Snapfeed
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/microsoft/amplifier-smart-tools
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/microsoft/agora-workbench
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/microsoft/purview-dlm-mcp
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/microsoft/junco
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/microsoft/amplifier-app-paperclip
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/microsoft/mobile-use
created: '2024'
description: Collection of Microsoft's primary APIs and developer resources.
features:
- 'Microsoft (Azure + 365 + Foundry + Graph): hundreds of services across Cloud + Productivity + AI'
- 'Detailed pricing: see https://www.microsoft.com/en-us/microsoft-365/business/compare-all-plans'
- 'Service: Virtual Machines'
- 'Service: Blob Storage'
- 'Service: SQL Database'
- 'Service: Cosmos DB'
- 'Service: Functions'
- 'Service: API Management'
- 'Service: Front Door (CDN)'
- 'Service: DNS'
- 'Service: Virtual Network'
- 'Service: Entra ID (formerly AD)'
- 'Service: Key Vault'
- 'Service: Monitor'
- 'Service: Log Analytics'
- 'Service: AKS (Kubernetes)'
- 'Service: Container Apps'
- 'Service: Container Registry'
- 'Service: Service Bus'
- 'Service: Event Grid'
- 'Service: Event Hubs'
- 'Service: Microsoft Foundry / OpenAI Service'
- 'Service: Cognitive Services (Speech, Vision, Language, Translator)'
- 'Service: Synapse Analytics'
- 'Service: Data Factory'
- 'Service: Stream Analytics'
- 'Service: Databricks (Azure)'
- 'Service: Power BI'
- 'Service: Bot Service'
- 'Service: Communication Services'
- 'Service: Microsoft 365 (Business / Enterprise)'
- 'Service: Microsoft Graph API'
- 'Service: Bing Search API'
- 'Service: Microsoft Foundry (OpenAI + Mistral + others)'
- 'Service: Power Platform APIs'
- 'Service: Dynamics 365 APIs'
- 'Service: Microsoft Defender APIs'
- 'Service: Intune'
- 'Service: Teams'
- 'Service: GitHub (separate billing)'
finops:
- has_sources: true
  method: derived
  name: Microsoft Finops
  primary_unit: ''
  service_category: ''
  slug: microsoft-finops
  template: true
image: https://www.microsoft.com/favicon.ico
json_schemas:
- name: AdAccount
  property_count: 7
  slug: microsoft-ad-account
- name: Azure Resource Group
  property_count: 7
  slug: microsoft-azure-resource-group
- name: CreatePostRequest
  property_count: 5
  slug: microsoft-create-post-request
- name: Microsoft OneDrive DriveItem
  property_count: 19
  slug: microsoft-drive-item
- name: Microsoft Graph Group
  property_count: 43
  slug: microsoft-graph-group
- name: Microsoft Graph User
  property_count: 52
  slug: microsoft-graph-user
- name: Microsoft Intune Managed Device
  property_count: 28
  slug: microsoft-managed-device
- name: MemberProfile
  property_count: 6
  slug: microsoft-member-profile
- name: Organization
  property_count: 8
  slug: microsoft-organization
- name: Microsoft Teams Team
  property_count: 16
  slug: microsoft-teams-team
jsonld:
- class_count: 0
  name: Microsoft Context
  property_count: 15
  slug: microsoft-context
- class_count: 0
  name: Microsoft Graph Context
  property_count: 8
  slug: microsoft-graph-context
layout: provider
mcp_servers:
- description: Microsoft's remote MCP Server for Enterprise turns natural language into read-only Microsoft Graph queries over an Entra tenant, using delegated Entra permissions.
  name: MCP Server for Enterprise
  slug: mcp-server-for-enterprise
modified: '2026-05-19'
name: Microsoft
nav: Providers
network: true
overview: 'Microsoft publishes 17 API contracts, indexed on the [APIs.io](https://apis.io/) network as 59 APIs, including Accounts API, Audio API, Channels API, and 56 more. Tagged areas include Fortune 100, Microsoft, Software, and Cloud.


  The Microsoft catalog on APIs.io includes 2 JSON-LD contexts and 2 Spectral governance rulesets.


  Microsoft''s developer surface includes CLI, changelog, getting-started guide, documentation, authentication, support, engineering blog, and 157 more developer resources.'
plans:
- name: Microsoft Plans Pricing
  plan_count: 0
  slug: microsoft-plans-pricing
press:
- date: ''
  title: Microsoft Source
  url: https://news.microsoft.com/source/
- date: ''
  title: Latest news - Source
  url: https://news.microsoft.com/source/view-all/
- date: ''
  title: The Microsoft Cloud Blog | Build the future of your business ...
  url: https://www.microsoft.com/en-us/microsoft-cloud/blog/
- date: ''
  title: Microsoft AI - Business Solutions and Tools
  url: https://www.microsoft.com/en-us/ai
- date: ''
  title: Microsoft announces $5.5 billion spend and new ...
  url: https://news.microsoft.com/source/asia/2026/04/01/microsoft-announces-5-5-billion-spend-and-new-microsoft-elevate-programs-to-support-every-tertiary-student-educator-and-nonprofit-to-power-singapores-ai-future/
random_paper: 22
rate_limits:
- limit_count: 2
  name: Microsoft Rate Limits
  slug: microsoft-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Microsoft — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: microsoft-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 115
  extends:
  - spectral:oas
  name: Microsoft API Rules
  rule_count: 74
  severity_counts:
    error: 55
    hint: 0
    info: 7
    warn: 12
  slug: microsoft-rules
scopes:
- name: Microsoft Scopes
  scope_count: 42
  slug: microsoft-scopes
  summary_line: 42 scopes · authorizationCode/clientCredentials
score:
  band: exemplar
  composite: 72.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.62
      facet: regulatory
      mean: 15.1
      score: 45.9
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 65.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 72.01
  coverage:
    artifact_dirs: 45
    catalog_earned: 54.8
    catalog_earned_first_party: 0.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 22.0
    contract_quality: 76.7
    developer_ergonomics: 84.3
    discoverability: 73.2
    operational_transparency: 54.8
  previous_composite: 72.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 4
      marker_coverage: 6.8
      total: 59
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
    score: 22.2
screenshot: https://apis.io/screenshots/microsoft/microsoft-2026-06-20T185341.png
security:
- kind: authentication
  name: Microsoft Authentication
  slug: microsoft-authentication
  summary_line: apiKey/http/oauth2 · 7 schemes
- kind: domain-security
  name: Microsoft Domain Security
  slug: microsoft-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Microsoft Vulnerability Disclosure
  slug: microsoft-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Microsoft Trust Center
  slug: microsoft-trust-center
  summary_line: GDPR
skill_count: 3
skills:
- name: microsoft-entity-crud
  slug: microsoft-entity-crud
  url: https://artifacts.apis.io/microsoft/skills/microsoft-entity-crud.md
- name: microsoft-leads-list-and-create
  slug: microsoft-leads-list-and-create
  url: https://artifacts.apis.io/microsoft/skills/microsoft-leads-list-and-create.md
- name: microsoft-manage-list-items
  slug: microsoft-manage-list-items
  url: https://artifacts.apis.io/microsoft/skills/microsoft-manage-list-items.md
slug: microsoft
tags:
- Fortune 100
- Microsoft
- Software
- Cloud
website: https://www.microsoft.com/
---
