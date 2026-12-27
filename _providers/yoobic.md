---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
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
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.yoobic.com/public/api
  baseurl_source: declared
  description: <a id="group-answers"></a> Answers are the users’ replies to the questions raised by their colleagues in the Questions menu. Other users can vote for answers they think are best, like them, and a user
  name: Yoobic Answers API
  phrasing_intents:
  - id: Get
    intent: Get an answer
    question: How do I fetch one answer by its ID?
  - id: GetAll
    intent: List all answers
    question: How do I list all the answers in YOOBIC?
  - id: Count
    intent: Count answers matching a filter
    question: How many answers exist in total?
  - id: Export
    intent: Export answers to a file
    question: How do I export all answers to CSV or Excel?
  phrasing_ops: 4
  slug: yoobic-answers-api
- baseURL: https://api.yoobic.com/public/api
  baseurl_source: declared
  description: '<a id="group-badges"></a> A badge is a customized reward earned by a learner after completing a lesson. ### Fields | Field | Type | Required | Readonly | OrderBy | Description | |---------------------'
  name: Yoobic Badges API
  phrasing_intents:
  - id: Get
    intent: Get a public badge
    question: How do I look up one public badge by its id?
  - id: GetAll
    intent: List badges matching a filter
    question: Which badges exist on the platform right now?
  - id: Count
    intent: Count badges
    question: How many badges are there in total?
  - id: Export
    intent: Export badges as a file
    question: Can I export all badges into a CSV or Excel file?
  phrasing_ops: 4
  slug: yoobic-badges-api
- baseURL: https://api.yoobic.com/public/api
  baseurl_source: declared
  description: <a id="group-bot_messages"></a> Bot analytics allow you to improve your bots by understanding how your teams use them and how satisfied they are with the answers. The key metrics available can be used
  name: Yoobic Bot Messages API
  phrasing_intents:
  - id: GetWithNoAnswer
    intent: Get analytics for unanswered bot messages
    question: How many times has my bot answered 'I don't know'?
  - id: GetWithNegativeFeedback
    intent: Get analytics for bot messages with negative feedback
    question: Which bot messages received negative feedback?
  - id: Export
    intent: Export the bot messages analytics report
    question: Can I download all my bot analytics as CSV or Excel?
  phrasing_ops: 3
  slug: yoobic-bot-messages-api
- baseURL: https://api.yoobic.com/public/api
  baseurl_source: declared
  description: <a id="group-bots"></a> This API is exclusively used to handle bots external to YOOBIC. External bots are an AI feature of the YOOBIC chat that enhances user interactions by automating workflows and s
  name: Yoobic Bots API
  phrasing_intents:
  - id: Get
    intent: Get a bot
    question: How do I look up one bot by its id?
  - id: GetAll
    intent: List bots
    question: What bots are registered in YOOBIC?
  - id: Count
    intent: Count bots
    question: How many bots are there in total?
  - id: Export
    intent: Export bots as a file
    question: Can I export all bots into a CSV or Excel file?
  phrasing_ops: 4
  slug: yoobic-bots-api
- baseURL: https://api.yoobic.com/public/api
  baseurl_source: declared
  description: <a id="group-salesdata"></a> Business KPIs data allows integration of external business data per location. This is the data that will be used to display Business KPIs in the Activity Hub or Today's fo
  name: Yoobic Business KPIs data - salesdata API
  phrasing_intents:
  - id: Get
    intent: Get a sales data record
    question: Can I fetch one sales data record by its id?
  - id: Delete
    intent: Delete a sales data record
    question: How do I remove a sales data record?
  - id: PartialUpdate
    intent: Update a sales data record
    question: Can I change just the value of a sales data record?
  - id: GetAll
    intent: List all sales data records
    question: What sales data records exist across all stores?
  - id: Count
    intent: Count sales data records
    question: How many sales data records are there?
  - id: Create
    intent: Create sales data records
    question: How do I add a new sales data record?
  - id: Export
    intent: Export sales data to a file
    question: Can I export all sales data as a CSV or Excel file?
  - id: Import
    intent: Import sales data from a CSV or Excel file
    question: How do I upload a CSV file of sales figures to load KPI data into YOOBIC?
  phrasing_ops: 8
  slug: yoobic-business-kpis-data-salesdata-api
- baseURL: https://api.yoobic.com/public/api
  baseurl_source: declared
  description: <a id="group-campaigns"></a> A campaign is the main structure used to send tasks to frontline teams and collect data about how they execute them. It is essentially a configurable form with instruction
  name: Yoobic Campaigns API
  phrasing_intents:
  - id: Get
    intent: Get a campaign
    question: How do I look up one campaign by its id?
  - id: PartialUpdate
    intent: Update a campaign's title, description or questions
    question: Can I change just the title or description of a campaign?
  - id: Delete
    intent: Delete a campaign
    question: How do I delete a campaign?
  - id: Create
    intent: Create a campaign
    question: How do I create a new campaign?
  - id: Publish
    intent: Publish a campaign's missions
    question: How do I publish a campaign's missions to its stores?
  - id: ExportDataForACampaign
    intent: Export a campaign's mission data to a file
    question: Can I extract the published missions of one campaign into Excel or CSV?
  - id: Import(update)DataForACampaign
    intent: Import modified mission data into a campaign
    question: Can I update published missions by uploading an edited export file?
  - id: CreateQuestion
    intent: Add a question to a mission campaign
    question: How do I add a question to a mission campaign?
  phrasing_ops: 15
  slug: yoobic-campaigns-api
- baseURL: https://api.yoobic.com/public/api
  baseurl_source: declared
  description: '<a id="group-catalogs"></a> Holds a list of catalogs and their relevant data. Each catalog contains a list of [`products`](#group-products). ### Fields | Field | Type | Required | Readonly | OrderBy |'
  name: Yoobic Catalogs API
  phrasing_intents:
  - id: Get
    intent: Get a public catalog
    question: How do I look up a public catalog by its ID?
  - id: Delete
    intent: Delete a public catalog
    question: Can I delete a public catalog I no longer need?
  - id: PartialUpdate
    intent: Rename or update a public catalog
    question: Can I rename a public catalog without resending all its fields?
  - id: GetAll
    intent: List public catalogs
    question: Which public catalogs exist in my YOOBIC account?
  - id: Count
    intent: Count public catalogs
    question: How many public catalogs are there?
  - id: Create
    intent: Create public catalogs
    question: How do I create a new public catalog?
  - id: Export
    intent: Export public catalogs to a file
    question: Can I export public catalogs as CSV or Excel?
  - id: Import
    intent: Import public catalogs from a file
    question: Can I bulk import public catalogs from a CSV or Excel file?
  phrasing_ops: 8
  slug: yoobic-catalogs-api
- baseURL: https://api.yoobic.com/public/api
  baseurl_source: declared
  description: '<a id="group-chats"></a> Chats are used for internal communication between users directly in the YOOBIC app. ### Fields | Field | Type | Required | Readonly | OrderBy | Description | |-------|:----:|:'
  name: Yoobic Chats API
  phrasing_intents:
  - id: Create
    intent: Send a chat message between users
    question: How do I send a private message from one user to another?
  phrasing_ops: 1
  slug: yoobic-chats-api
- baseURL: https://api.yoobic.com/public/api
  baseurl_source: declared
  description: '<a id="group-comments"></a> Get all feeds comments. ### Fields | Field | Type | Required | Readonly | OrderBy | Description | |----------------------|:--------------:|:--------:|:--------:|:-------:|-'
  name: Yoobic Comments API
  phrasing_intents:
  - id: Get
    intent: Get a public comment
    question: How do I read one public comment by its ID?
  - id: GetAll
    intent: List comments with an optional filter
    question: How do I fetch every comment in YOOBIC?
  - id: Count
    intent: Count comments matching a where filter
    question: How many comments exist in total?
  - id: Export
    intent: Export comments to a CSV or Excel file
    question: How do I export comments as a CSV or Excel file?
  phrasing_ops: 4
  slug: yoobic-comments-api
- baseURL: https://api.yoobic.com/public/api
  baseurl_source: declared
  description: <a id="group-communities"></a> Communities are a sub-section of the general Newsfeed tab in YOOBIC. Unlike the Newsfeed, where you can read all the posts shared for your company, a community can be na
  name: Yoobic Communities API
  phrasing_intents:
  - id: Get
    intent: Get a community
    question: How do I look up a community by its id?
  - id: GetAllCommunitites
    intent: List all communities
    question: How do I get a list of all communities in Yoobic?
  - id: Create
    intent: Create a community
    question: How do I create a new community?
  - id: NominateACommunityManager
    intent: Nominate a community manager
    question: How do I make someone a community manager?
  - id: Count
    intent: Count communities matching a filter
    question: How many communities exist in total?
  - id: Export
    intent: Export public communities to a file
    question: How do I export public communities as a CSV or Excel file?
  phrasing_ops: 6
  slug: yoobic-communities-api
- baseURL: https://api.yoobic.com/public/api
  baseurl_source: declared
  description: <a id="group-community-posts"></a> The posts made in the communities appear both in the community newsfeed and in the main newsfeed, along with the posts in the normal newsfeed (unless otherwise confi
  name: Yoobic Community Posts API
  phrasing_intents:
  - id: Get
    intent: Get a community post
    question: How do I read one community post by its ID?
  - id: GetAllPosts
    intent: List community posts
    question: What is the way to fetch every public community post?
  - id: GetAllPostComments
    intent: List comments on a community post
    question: How do I see all comments left on a public post?
  - id: CreateAPost
    intent: Create a community post
    question: How do I publish a new post in a community?
  - id: CreateAPostComment
    intent: Comment on a community post
    question: How do I reply to a community post?
  - id: Count
    intent: Count community posts
    question: How many public community posts exist?
  - id: Export
    intent: Export community posts to a CSV or Excel file
    question: Can I download all community posts as an Excel or CSV file?
  phrasing_ops: 7
  slug: yoobic-community-posts-api
- baseURL: https://api.yoobic.com/public/api
  baseurl_source: declared
  description: '<a id="group-competencies"></a> A competency of a course allows measuring the success rate of a learner on all courses linked to that competency. Each course can be linked to only one competency. ### '
  name: Yoobic Competencies API
  phrasing_intents:
  - id: Get
    intent: Get a competency
    question: What does a single competency contain?
  - id: GetAll
    intent: List competencies
    question: Which competencies exist in my YOOBIC account?
  - id: Count
    intent: Count competencies
    question: How many competencies match a given condition?
  - id: Export
    intent: Export competencies to a file
    question: Can I export all competencies as a CSV or Excel file?
  phrasing_ops: 4
  slug: yoobic-competencies-api
- baseURL: https://api.yoobic.com/public/api
  baseurl_source: declared
  description: '<a id="group-course-categories"></a> Category in courses allows grouping available courses by topics or themes in the Discover section of the app. Each course can be linked to only one category. ### F'
  name: Yoobic Course Categories API
  phrasing_intents:
  - id: Get
    intent: Get a course category
    question: How do I look up one course category by its ID?
  - id: GetAll
    intent: List course categories
    question: What course categories exist in YOOBIC?
  - id: Count
    intent: Count course categories
    question: How many course categories are there?
  - id: Export
    intent: Export course categories to a file
    question: Can I export the course categories as a CSV or Excel file?
  phrasing_ops: 4
  slug: yoobic-course-categories-api
- baseURL: https://api.yoobic.com/public/api
  baseurl_source: declared
  description: '<a id="group-courses"></a> When a plan is assigned to a user it creates a course. ### Fields | Field | Type | Required | Readonly | OrderBy | Description | |----------------------|:--------------:|:--'
  name: Yoobic Courses API
  phrasing_intents:
  - id: Get
    intent: Get a course
    question: How do I look up one course by id?
  - id: GetAll
    intent: List all courses
    question: What courses are available to me?
  - id: Count
    intent: Count the courses
    question: How many courses exist in total?
  - id: Export
    intent: Export all courses as a file
    question: Can I download all courses as a CSV or Excel file?
  phrasing_ops: 4
  slug: yoobic-courses-api
- baseURL: https://api.yoobic.com/public/api
  baseurl_source: declared
  description: '<a id="group-custom_model_instances"></a> Datasets are where all your data is stored. They have some similarities to spreadsheets, for example they look similar and support some of the same functions '
  name: Yoobic Custom Model Instances - Datasets API
  slug: yoobic-custom-model-instances-datasets-api
- baseURL: https://api.yoobic.com/public/api
  baseurl_source: declared
  description: '<a id="group-events"></a> Events can be created and managed through the YOOBIC app and are displayed in the calendar. Events can be public (visible to all users sharing at least one group with it) or '
  name: Yoobic Events API
  phrasing_intents:
  - id: Get
    intent: Get an event
    question: How do I fetch the details of one event by its id?
  - id: PartialUpdate
    intent: Update an event's timezone or tags
    question: Can I change an event's timezone without resending everything?
  - id: Delete
    intent: Delete an event
    question: How do I delete an event I no longer need?
  - id: Invitees
    intent: List invitees to an event
    question: Who has been invited to a particular event?
  - id: GetAll
    intent: List events with a filter
    question: Which events match a JSON filter?
  - id: Create
    intent: Create events
    question: Can I create a single event or an array of events?
  - id: Count
    intent: Count events matching a filter
    question: How many events match a filter?
  - id: Export
    intent: Export events to CSV or Excel
    question: Can I export events to a CSV or Excel file?
  phrasing_ops: 9
  slug: yoobic-events-api
- baseURL: https://api.yoobic.com/public/api
  baseurl_source: declared
  description: '<a id="group-files"></a> Files provides information about the external files used in the application. ### Fields | Field | Type | Required | Readonly | OrderBy | Description | |----------------------|'
  name: Yoobic Files API
  phrasing_intents:
  - id: Get
    intent: Get a public file
    question: How do I fetch a public file by its id?
  - id: Create
    intent: Upload a file to YOOBIC Documents
    question: How do I upload a photo or document to YOOBIC Documents?
  - id: GetAll
    intent: List public files
    question: What public files exist in the Documents API?
  - id: Count
    intent: Count public files
    question: How many public files are there?
  - id: Export
    intent: Export public files as CSV or Excel
    question: How do I export all public files to a CSV or Excel file?
  phrasing_ops: 5
  slug: yoobic-files-api
- baseURL: https://api.yoobic.com/public/api
  baseurl_source: declared
  description: '<a id="group-geofilters"></a> provides a mapping between users and the stores they have permission to visit - Each user may have more than one store mapped. If enabled, users could only book missions '
  name: Yoobic Geofilters API
  phrasing_intents:
  - id: Get
    intent: Get a geofilter
    question: How do I look up one geofilter by id?
  - id: Delete
    intent: Delete a geofilter
    question: How do I remove a geofilter?
  - id: PartialUpdate
    intent: Update a geofilter
    question: Can I change which store client ids a geofilter covers?
  - id: GetAll
    intent: List geofilters
    question: Which geofilters are currently defined?
  - id: Count
    intent: Count geofilters
    question: How many geofilters are there?
  - id: Create
    intent: Create geofilters
    question: How do I create a new geofilter?
  - id: Export
    intent: Export geofilters to a file
    question: How do I download all geofilters as a CSV or Excel file?
  - id: Import
    intent: Import geofilters from a file
    question: How do I bulk import geofilters from a CSV or Excel file?
  phrasing_ops: 8
  slug: yoobic-geofilters-api
- baseURL: https://api.yoobic.com/public/api
  baseurl_source: declared
  description: <a id="group-groups"></a> Groups are used to manage users. This is VERY important as Groups are what make using the application much simpler. By adding Users to Groups, when you need to modify sets of
  name: Yoobic Groups API
  phrasing_intents:
  - id: Get
    intent: Get a public group
    question: How do I look up a public group by its ID?
  - id: Delete
    intent: Delete a public group
    question: How do I delete a public group?
  - id: PartialUpdate
    intent: Rename or relabel a public group
    question: Can I change a public group's title or icon without touching its members?
  - id: AddGroupsToGroup
    intent: Add subgroups to a public group
    question: How do I nest other groups inside a public group?
  - id: RemoveGroupsFromGroup
    intent: Remove subgroups from a public group
    question: How do I take subgroups out of a public group?
  - id: AddUsersToGroup
    intent: Add users to a public group
    question: How do I add users to a public group?
  - id: RemoveUsersFromGroup
    intent: Remove users from a public group
    question: How do I take users out of a public group?
  - id: GetAll
    intent: List all groups with an optional filter
    question: Which groups exist on the YOOBIC platform?
  phrasing_ops: 12
  slug: yoobic-groups-api
- baseURL: https://api.yoobic.com/public/api
  baseurl_source: declared
  description: <a id="group-incentives-kpi"></a> Incentives-KPIs are an indicator for users’ progress within an incentive. Each incentives-kpi represents the sale of one or more items of a single product. When a use
  name: Yoobic Incentives Kpi API
  phrasing_intents:
  - id: Get
    intent: Get an incentive KPI
    question: How do I look up one incentive KPI by id?
  - id: Delete
    intent: Delete an incentive KPI
    question: How do I remove an incentive KPI?
  - id: PartialUpdate
    intent: Update an incentive KPI
    question: How do I change the total or count of an incentive KPI?
  - id: GetAll
    intent: List incentive KPIs
    question: Which incentive KPIs exist in the system?
  - id: Count
    intent: Count incentive KPIs
    question: How many incentive KPIs are there?
  - id: Create
    intent: Create incentive KPIs
    question: How do I create an incentive KPI for a participant?
  - id: Export
    intent: Export incentive KPIs to a file
    question: How do I export incentive KPIs as a CSV or Excel file?
  - id: Import
    intent: Import incentive KPIs from a file
    question: How do I bulk import incentive KPIs from a CSV or Excel file?
  phrasing_ops: 8
  slug: yoobic-incentives-kpi-api
- baseURL: https://api.yoobic.com/public/api
  baseurl_source: declared
  description: <a id="group-inventory"></a> An Inventory is a custom data structure to manage and use data in a similar way as in a spreadsheet or database directly from the YOOBIC Platform. Each inventory has a def
  name: Yoobic Inventory API
  phrasing_intents:
  - id: Get
    intent: Get an inventory
    question: Can I fetch one inventory by its id?
  - id: GetAll
    intent: List all inventories
    question: How do I pull every inventory record in one call?
  - id: Count
    intent: Count inventory records
    question: How many inventory records exist that match a condition?
  - id: Export
    intent: Export the full inventory
    question: Can I export every inventory record as a CSV or Excel file?
  phrasing_ops: 4
  slug: yoobic-inventory-api
- baseURL: https://api.yoobic.com/public/api
  baseurl_source: declared
  description: <a id="group-jobs"></a> The Jobs endpoint allows you to query the status of your asynchronous jobs, whether they are queued, running, completed, or expired. The `id` required to request status is retu
  name: Yoobic Jobs API
  phrasing_intents:
  - id: ViewStatusOfAJob
    intent: Check a job's status
    question: Has my job finished yet?
  phrasing_ops: 1
  slug: yoobic-jobs-api
- baseURL: https://api.yoobic.com/public/api
  baseurl_source: declared
  description: '<a id="group-lessons"></a> Lessons are the activities the users perform during their trainings. ### Fields | Field | Type | Required | Readonly | OrderBy | Description | |----------------------|:-----'
  name: Yoobic Lessons API
  phrasing_intents:
  - id: Get
    intent: Get a lesson
    question: How do I fetch one lesson by its id?
  - id: GetAll
    intent: List all lessons
    question: How do I get every lesson from the YOOBIC lessons collection?
  - id: Count
    intent: Count lessons
    question: How many lessons exist in total?
  - id: Export
    intent: Export lessons to a file
    question: How do I export all lessons as a CSV or Excel file?
  phrasing_ops: 4
  slug: yoobic-lessons-api
- baseURL: https://api.yoobic.com/public/api
  baseurl_source: declared
  description: '<a id="group-mission_comments"></a> Perform operations on comments linked to missions. ### Fields | Field | Type | Required | Readonly | OrderBy | Description | |----------------------|:--------------'
  name: Yoobic Mission Comments API
  phrasing_intents:
  - id: Get
    intent: Get a mission comment
    question: How do I read one mission comment by id?
  - id: Delete
    intent: Delete a mission comment
    question: How do I delete a mission comment?
  - id: PartialUpdate
    intent: Edit a mission comment
    question: Can I change one part of a mission comment without resending it all?
  - id: GetAll
    intent: List mission comments
    question: What do people say in mission comments?
  - id: Count
    intent: Count mission comments
    question: How many mission comments exist?
  - id: Create
    intent: Create mission comments
    question: How do I post a new comment on a mission?
  - id: Export
    intent: Export mission comments to a file
    question: Can I download all mission comments as CSV?
  - id: Import
    intent: Import mission comments from a file
    question: How do I bulk import mission comments from a CSV or Excel file?
  phrasing_ops: 8
  slug: yoobic-mission-comments-api
- baseURL: https://api.yoobic.com/public/api
  baseurl_source: declared
  description: <a id="group-missions"></a> Missions are the basic campaign type. The store users will receive missions with fields to complete, for example send a photo of their display or change the location of the
  name: Yoobic Missions API
  phrasing_intents:
  - id: Get
    intent: Get a mission
    question: How do I look up one mission by its ID?
  - id: Delete
    intent: Delete a mission
    question: Can I permanently delete a mission?
  - id: PartialUpdate
    intent: Update some mission fields
    question: Can I change just the score or answers on a mission?
  - id: FindMission'sTasks
    intent: List a todo mission's tasks
    question: What tasks are on a todo mission?
  - id: ReplaceMission'sTasks
    intent: Replace a todo mission's tasks
    question: How do I overwrite all the tasks on a todo mission?
  - id: Book
    intent: Book an available mission
    question: How do I book a mission that is still available?
  - id: Unbook
    intent: Make a booked mission available again
    question: Can I unbook a mission so someone else can take it?
  - id: Assign
    intent: Assign a mission to a user
    question: How do I assign an available mission to a user?
  phrasing_ops: 17
  slug: yoobic-missions-api
- baseURL: https://api.yoobic.com/public/api
  baseurl_source: declared
  description: '<a id="group-news"></a> Contains information coming from the news feed tab ### Fields | Field | Type | Required | Readonly | OrderBy | Description | |----------------------|:--------------:|:--------:'
  name: Yoobic News API
  phrasing_intents:
  - id: Get
    intent: Get a news article
    question: How do I read one news article by id?
  - id: Delete
    intent: Delete a news article
    question: How do I delete a news article?
  - id: PartialUpdate
    intent: Partially update a news article
    question: Can I change only some properties of an existing news article?
  - id: GetAll
    intent: List news articles
    question: What news articles are published?
  - id: Count
    intent: Count news articles
    question: How many news articles exist?
  - id: Create
    intent: Publish a news article
    question: How do I publish a single news article?
  - id: Export
    intent: Export news articles
    question: How do I download all news articles as a file?
  phrasing_ops: 7
  slug: yoobic-news-api
- baseURL: https://api.yoobic.com/public/api
  baseurl_source: declared
  description: '<a id="group-notifications"></a> Notifications provide information about the internal notifications sent to users in the application. ### Fields | Field | Type | Required | Readonly | OrderBy | Descri'
  name: Yoobic Notifications API
  phrasing_intents:
  - id: Get
    intent: Get a notification
    question: How do I read one notification by its ID?
  - id: GetAll
    intent: List my YOOBIC notifications
    question: What notifications are in my YOOBIC account?
  - id: Create
    intent: Send a notification
    question: How do I send a notification to a user or group?
  - id: Count
    intent: Count notifications
    question: How many notifications exist in total?
  - id: Export
    intent: Export notifications as a file
    question: Can I export my notifications to a CSV or Excel file?
  phrasing_ops: 5
  slug: yoobic-notifications-api
- baseURL: https://api.yoobic.com/public/api
  baseurl_source: declared
  description: '<a id="group-photos"></a> contains information about uploaded photos and photos taken as part of a mission and its relations to the mission. ### Fields | Field | Type | Required | Readonly | OrderBy |'
  name: Yoobic Photos API
  phrasing_intents:
  - id: Get
    intent: Get a public photo
    question: How do I fetch a public photo by its ID?
  - id: Create
    intent: Upload a public photo
    question: How do I upload an image so it can be shared publicly?
  - id: GetAll
    intent: List public photos
    question: Which public photos exist?
  - id: Count
    intent: Count public photos
    question: How many public photos are there?
  - id: Export
    intent: Export public photos to a file
    question: Can I download all public photos as a CSV or Excel file?
  phrasing_ops: 5
  slug: yoobic-photos-api
- baseURL: https://api.yoobic.com/public/api
  baseurl_source: declared
  description: '<a id="group-plans"></a> A plan is the main description of a course that''s assigned to users. ### Fields | Field | Type | Required | Readonly | OrderBy | Description | |----------------------|:-------'
  name: Yoobic Plans API
  phrasing_intents:
  - id: Get
    intent: Get a learning plan
    question: What does a particular learning plan contain?
  - id: Assign
    intent: Assign a plan to users
    question: How do I assign a learning plan to several users at once?
  - id: GetAll
    intent: List all learning plans
    question: Which learning plans are available?
  - id: Count
    intent: Count learning plans
    question: How many learning plans exist?
  - id: Export
    intent: Export learning plans to a file
    question: Can I export all learning plans to a CSV or Excel file?
  phrasing_ops: 5
  slug: yoobic-plans-api
- baseURL: https://api.yoobic.com/public/api
  baseurl_source: declared
  description: '<a id="group-products"></a> Products represent usually physical products and are organised by [`catalog`](#group-catalogs) ### Fields | Field | Type | Required | Readonly | OrderBy | Description | |--'
  name: Yoobic Products API
  phrasing_intents:
  - id: Get
    intent: Get a product
    question: How do I look up a single product by its id?
  - id: GetAll
    intent: List product data
    question: Which products match a json filter?
  - id: Count
    intent: Count products
    question: How many products exist in the catalog?
  - id: Export
    intent: Export product data to a file
    question: Can I export the product catalog to CSV or Excel?
  - id: Import
    intent: Import products from a file
    question: How do I bulk import products from a CSV or Excel file?
  phrasing_ops: 5
  slug: yoobic-products-api
- baseURL: https://api.yoobic.com/public/api
  baseurl_source: declared
  description: <a id="group-questions"></a> Questions are a Social Learning feature, allowing users to learn tips / expertise from each other. They can ask questions and others can reply to them. Admins and managers
  name: Yoobic Questions API
  phrasing_intents:
  - id: Get
    intent: Get a public question
    question: How do I fetch one public question by its ID?
  - id: GetAll
    intent: List all questions
    question: How do I get a full list of the questions in YOOBIC?
  - id: Count
    intent: Count questions matching a condition
    question: How many questions are there in total?
  - id: Export
    intent: Export public questions to file
    question: Can I export all public questions to Excel?
  phrasing_ops: 4
  slug: yoobic-questions-api
- baseURL: https://api.yoobic.com/public/api
  baseurl_source: declared
  description: <a id="group-roles"></a> Get the list of Roles available for the users in your organization. The roles are defined by a combination of `client_role` and `client_role_extension` The `client_role` refer
  name: Yoobic Roles API
  phrasing_intents:
  - id: Get
    intent: Get an ACL role
    question: How do I look up one role by its ID?
  - id: GetAll
    intent: List all ACL roles
    question: What roles are defined in my YOOBIC account?
  - id: Count
    intent: Count ACL roles
    question: How many ACL roles exist in YOOBIC?
  - id: Export
    intent: Export ACL roles to a file
    question: Can I export my ACL roles to a CSV or Excel file?
  phrasing_ops: 4
  slug: yoobic-roles-api
- baseURL: https://api.yoobic.com/public/api
  baseurl_source: declared
  description: <a id="group-security"></a> This endpoint exposes the login method in order to create a valid access token for subsequents call to the API, as well as an endpoint for invalidating the current access t
  name: Yoobic Security API
  phrasing_intents:
  - id: Login
    intent: Log in and get a JWT
    question: How do I get a JSON Web Token for the Yoobic API?
  - id: InvalidateToken
    intent: Invalidate my current JWT
    question: How do I revoke the API token I just used?
  phrasing_ops: 2
  slug: yoobic-security-api
- baseURL: https://api.yoobic.com/public/api
  baseurl_source: declared
  description: <a id="group-shifts"></a> A shift object represents a scheduled period of time in which a specific employee is expected to work at a specific store. The object includes information about the start and
  name: Yoobic Shifts API
  phrasing_intents:
  - id: Get
    intent: Get a public shift
    question: What does a public shift look like?
  - id: Create
    intent: Create a public shift
    question: How do I create a public shift?
  - id: PartialUpdate
    intent: Update a public shift
    question: Can I change just the title of a public shift?
  - id: GetAll
    intent: List YOOBIC shifts with an optional filter
    question: What shifts exist in YOOBIC for a given location?
  - id: Count
    intent: Count shifts matching a where filter
    question: How many shifts match a given condition?
  - id: Export
    intent: Export shifts to a CSV or Excel file
    question: Can I download all shifts as a CSV or Excel file?
  - id: Import
    intent: Import public shifts from a file
    question: How do I bulk import public shifts?
  phrasing_ops: 7
  slug: yoobic-shifts-api
- baseURL: https://api.yoobic.com/public/api
  baseurl_source: declared
  description: <a id="group-store_types"></a> Stores always belong to specific Store Type. Store Types determine which stores users can potentially see. They will be linked to one or several user groups. Store types
  name: Yoobic Store Types API
  phrasing_intents:
  - id: Get
    intent: Get a store type
    question: What does a particular store type contain?
  - id: Delete
    intent: Delete a store type
    question: How do I remove a store type?
  - id: PartialUpdate
    intent: Rename a store type
    question: Can I rename a store type?
  - id: GetAll
    intent: List store types
    question: Which store types exist in the store types index?
  - id: Count
    intent: Count store types
    question: How many store types are there?
  - id: Create
    intent: Create store types
    question: How do I add a new store type?
  - id: Export
    intent: Export store types as a file
    question: Can I export all store types to a CSV or Excel file?
  - id: Import
    intent: Import store types from a file
    question: Can I bulk add store types from a CSV or Excel file?
  phrasing_ops: 8
  slug: yoobic-store-types-api
- baseURL: https://api.yoobic.com/public/api
  baseurl_source: declared
  description: <a id="group-stores"></a> Stores are a very important part of the application. They represent physical locations of stores. They are the entities which receive missions (not the users). The users asso
  name: Yoobic Stores API
  slug: yoobic-stores-api
- baseURL: https://api.yoobic.com/public/api
  baseurl_source: declared
  description: '<a id="group-tenants"></a> Exposes tenant level information. ### Fields | Field | Type | Required | Readonly | OrderBy | Description | |----------------------|:--------------:|:--------:|:--------:|:-'
  name: Yoobic Tenants API
  phrasing_intents:
  - id: GetAll
    intent: List tenant data with an optional filter
    question: How do I get all the tenant data from YOOBIC?
  phrasing_ops: 1
  slug: yoobic-tenants-api
- baseURL: https://api.yoobic.com/public/api
  baseurl_source: declared
  description: '<a id="group-translations"></a> Contains translations of common keys used in the app to different languages. ### Table Translations | Field | Type | Required | Readonly | OrderBy | Description | |----'
  name: Yoobic Translations API
  phrasing_intents:
  - id: Get
    intent: Get one translation by id
    question: Can I fetch a single translation by its id?
  - id: Delete
    intent: Delete a translation
    question: How do I remove a translation I no longer need?
  - id: PartialUpdate
    intent: Update a subset of a translation
    question: Can I partially edit just the English or French text of a translation?
  - id: GetAll
    intent: List all translations
    question: Which translations exist in the system?
  - id: Create
    intent: Create translations
    question: How do I add a new translation to the system?
  - id: Count
    intent: Count translations
    question: How many translations are recorded?
  - id: Export
    intent: Export translations as CSV or Excel
    question: Can I export all translations to a file in the background?
  - id: Import
    intent: Import translations from a file
    question: How do I bulk import translations from a CSV or Excel file?
  phrasing_ops: 8
  slug: yoobic-translations-api
- baseURL: https://api.yoobic.com/public/api
  baseurl_source: declared
  description: '<a id="group-users"></a> Expose users for your company. Remember: - Users are the people at your company with access to the YOOBIC mobile and/or web apps. - Users can be assigned to one or more groups'
  name: Yoobic Users API
  phrasing_intents:
  - id: Get
    intent: Get the user behind my token
    question: Which company name should I use as the tenant prefix for new groups?
  - id: getPublicApiUsersById
    intent: Look up a user by id
    question: Can I fetch a user's record when I only have their id?
  - id: Delete
    intent: Delete a user
    question: How do I permanently remove a user account?
  - id: PartialUpdate
    intent: Update a user's tags, roles or schedule
    question: Can I change a user's tags or store types without resending their password?
  - id: ChangePassword
    intent: Change a user's password
    question: How do I reset a user's password?
  - id: PasswordHistory
    intent: List when a user changed their password
    question: When did a given user last change their password?
  - id: Archive
    intent: Archive a user
    question: How do I archive a user so they can't log in?
  - id: Unarchive
    intent: Restore an archived user
    question: Can I bring back a user I archived earlier?
  phrasing_ops: 22
  slug: yoobic-users-api
- baseURL: https://api.yoobic.com/public/api
  baseurl_source: declared
  description: '<a id="group-visits"></a> Through this endpoint the details and/or the approval of the visit could be set. By default, the visits will be shown as pending until they are approved (`compliant`). Below '
  name: Yoobic Visits API
  phrasing_intents:
  - id: Get
    intent: Get a visit
    question: Can I look up one visit by its id?
  - id: PartialUpdate
    intent: Update a visit
    question: Can I change just the start time of a visit?
  - id: GetAll
    intent: List visits
    question: Which visits match a filter?
  - id: Count
    intent: Count visits
    question: How many visits exist in the store?
  - id: Create
    intent: Create a visit or batch of visits
    question: How do I record a single visit?
  - id: Export
    intent: Export visits to a file
    question: Can I download all visits as a CSV or Excel file?
  - id: Import
    intent: Import visits from a file
    question: Can I bulk import visits from a CSV or Excel file?
  phrasing_ops: 7
  slug: yoobic-visits-api
- baseURL: https://api.yoobic.com/public/api
  baseurl_source: declared
  description: '<a id="group-webhooks"></a> You can create webhooks with HTTP targets to build integrations with the services or with your back-end system. Examples: - Alert your team in Slack when a mission is creat'
  name: Yoobic Webhooks API
  phrasing_intents:
  - id: Get
    intent: Get a webhook
    question: How do I look up one webhook by its ID?
  - id: PartialUpdate
    intent: Activate or deactivate a webhook
    question: Can I turn a webhook on or off without resending it?
  - id: GetAll
    intent: List webhooks
    question: Which webhooks are registered in my YOOBIC account?
  - id: Create
    intent: Create a webhook
    question: How do I create a webhook that posts to my URL when a mission is created?
  - id: Count
    intent: Count webhooks matching a filter
    question: How many webhooks do I have in YOOBIC?
  - id: Export
    intent: Export webhooks to a file
    question: How do I export all my webhooks as a CSV or Excel file?
  - id: Import
    intent: Import webhooks from a file
    question: How do I bulk import webhooks from a CSV or Excel file?
  phrasing_ops: 7
  slug: yoobic-webhooks-api
artifact_total: 93
asyncapis:
- description: ''
  name: Yoobic Webhooks
  slug: yoobic-webhooks
collections:
- collection_type: open
  name: YOOBIC Public Answers API
  slug: open-yoobic-answers-api
- collection_type: open
  name: YOOBIC Public Answers Badges API
  slug: open-yoobic-badges-api
- collection_type: open
  name: YOOBIC Public Answers Bot Messages API
  slug: open-yoobic-bot-messages-api
- collection_type: open
  name: YOOBIC Public Answers Bots API
  slug: open-yoobic-bots-api
- collection_type: open
  name: YOOBIC Public Answers Business KPIs data - salesdata API
  slug: open-yoobic-business-kpis-data-salesdata-api
- collection_type: open
  name: YOOBIC Public Answers Campaigns API
  slug: open-yoobic-campaigns-api
- collection_type: open
  name: YOOBIC Public Answers Catalogs API
  slug: open-yoobic-catalogs-api
- collection_type: open
  name: YOOBIC Public Answers Chats API
  slug: open-yoobic-chats-api
- collection_type: open
  name: YOOBIC Public Answers Comments API
  slug: open-yoobic-comments-api
- collection_type: open
  name: YOOBIC Public Answers Communities API
  slug: open-yoobic-communities-api
- collection_type: open
  name: YOOBIC Public Answers Community Posts API
  slug: open-yoobic-community-posts-api
- collection_type: open
  name: YOOBIC Public Answers Competencies API
  slug: open-yoobic-competencies-api
- collection_type: open
  name: YOOBIC Public Answers Course Categories API
  slug: open-yoobic-course-categories-api
- collection_type: open
  name: YOOBIC Public Answers Courses API
  slug: open-yoobic-courses-api
- collection_type: open
  name: YOOBIC Public Answers Custom Model Instances - Datasets API
  slug: open-yoobic-custom-model-instances-datasets-api
- collection_type: open
  name: YOOBIC Public Answers Events API
  slug: open-yoobic-events-api
- collection_type: open
  name: YOOBIC Public Answers Files API
  slug: open-yoobic-files-api
- collection_type: open
  name: YOOBIC Public Answers Geofilters API
  slug: open-yoobic-geofilters-api
- collection_type: open
  name: YOOBIC Public Answers Groups API
  slug: open-yoobic-groups-api
- collection_type: open
  name: YOOBIC Public Answers Incentives Kpi API
  slug: open-yoobic-incentives-kpi-api
- collection_type: open
  name: YOOBIC Public Answers Inventory API
  slug: open-yoobic-inventory-api
- collection_type: open
  name: YOOBIC Public Answers Jobs API
  slug: open-yoobic-jobs-api
- collection_type: open
  name: YOOBIC Public Answers Lessons API
  slug: open-yoobic-lessons-api
- collection_type: open
  name: YOOBIC Public Answers Mission Comments API
  slug: open-yoobic-mission-comments-api
- collection_type: open
  name: YOOBIC Public Answers Missions API
  slug: open-yoobic-missions-api
- collection_type: open
  name: YOOBIC Public Answers News API
  slug: open-yoobic-news-api
- collection_type: open
  name: YOOBIC Public Answers Notifications API
  slug: open-yoobic-notifications-api
- collection_type: open
  name: YOOBIC Public Answers Photos API
  slug: open-yoobic-photos-api
- collection_type: open
  name: YOOBIC Public Answers Plans API
  slug: open-yoobic-plans-api
- collection_type: open
  name: YOOBIC Public Answers Products API
  slug: open-yoobic-products-api
- collection_type: open
  name: YOOBIC Public Answers Questions API
  slug: open-yoobic-questions-api
- collection_type: open
  name: YOOBIC Public Answers Roles API
  slug: open-yoobic-roles-api
- collection_type: open
  name: YOOBIC Public Answers Security API
  slug: open-yoobic-security-api
- collection_type: open
  name: YOOBIC Public Answers Shifts API
  slug: open-yoobic-shifts-api
- collection_type: open
  name: YOOBIC Public Answers Store Types API
  slug: open-yoobic-store-types-api
- collection_type: open
  name: YOOBIC Public Answers Stores API
  slug: open-yoobic-stores-api
- collection_type: open
  name: YOOBIC Public Answers Tenants API
  slug: open-yoobic-tenants-api
- collection_type: open
  name: YOOBIC Public Answers Translations API
  slug: open-yoobic-translations-api
- collection_type: open
  name: YOOBIC Public Answers Users API
  slug: open-yoobic-users-api
- collection_type: open
  name: YOOBIC Public Answers Visits API
  slug: open-yoobic-visits-api
- collection_type: open
  name: YOOBIC Public Answers Webhooks API
  slug: open-yoobic-webhooks-api
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://yoobic.com/feed/
- group: commercial
  href: https://artifacts.apis.io/yoobic/plans/yoobic-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/yoobic-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/yoobic/capabilities/yoobic-capability-edges.yml
  title: Yoobic Business Capability Map
  type: CapabilityMap
  url: capabilities/yoobic-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/yoobic/skills/yoobic-manage-missions.md
  title: ''
  type: AgentSkill
  url: skills/yoobic-manage-missions.md
- group: agent
  href: https://artifacts.apis.io/yoobic/mcp/yoobic-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/yoobic-mcp.yml
- group: other
  href: https://artifacts.apis.io/yoobic/overlays/yoobic-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/yoobic-openapi-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.yoobic.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.yoobic.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.yoobic.com/api.html
- group: company
  title: ''
  type: Blog
  url: https://yoobic.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/yoobic
- group: commercial
  title: ''
  type: Pricing
  url: https://www.yoobic.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://yoobic.com/book-a-demo/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://info.yoobic.com/privacy-policy
- group: operate
  title: ''
  type: Support
  url: mailto:support@yoobic.com
- group: operate
  title: ''
  type: StatusPage
  url: https://status.yoobic.com/
- group: agent
  href: https://artifacts.apis.io/yoobic/llms/yoobic-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/yoobic-llms.txt
- group: agent
  href: https://artifacts.apis.io/yoobic/well-known/yoobic-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/yoobic-well-known.yml
- group: auth
  href: https://artifacts.apis.io/yoobic/authentication/yoobic-authentication.yml
  title: ''
  type: Authentication
  url: authentication/yoobic-authentication.yml
- group: auth
  href: https://artifacts.apis.io/yoobic/security/yoobic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/yoobic-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/yoobic/security/yoobic-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/yoobic-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/yoobic/security/yoobic-trust-center.yml
  title: ''
  type: Compliance
  url: security/yoobic-trust-center.yml
- group: other
  href: https://artifacts.apis.io/yoobic/privacy/yoobic-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/yoobic-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/yoobic/compliance/yoobic-compliance.yml
  title: ''
  type: Attestations
  url: compliance/yoobic-compliance.yml
created: '2026-07-17'
description: YOOBIC is an AI-powered frontline employee experience and retail operations platform that unifies task management, internal communications, and mobile microlearning, giving headquarters real-time visibility and frontline teams the tools to execute in-store. It serves retail, grocery, fashion and luxury, convenience, pharmacy, restaurant/QSR, and fitness brands. The YOOBIC Public API is a RESTful JSON API (OpenAPI 3.0, 230 paths / 265 operations across 41 resource groups) for programmatically managing users, stores, missions, campaigns, learning, communities, and webhooks, secured with JWT bearer tokens.
finops:
- has_sources: true
  method: derived
  name: Yoobic Finops
  primary_unit: ''
  service_category: ''
  slug: yoobic-finops
  template: true
image: https://yoobic.com/wp-content/uploads/2025/11/cropped-favicon-1-1-270x270.png
layout: provider
modified: '2026-10-06'
name: Yoobic
nav: Providers
network: true
overview: 'Yoobic publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 41 APIs, including Answers API, Badges API, Bot Messages API, and 38 more. Tagged areas include Company, Retail, Frontline Operations, Task Management, and Workforce.


  The Yoobic catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Yoobic''s developer surface includes documentation, engineering blog, pricing, signup flow, support, authentication, and 18 more developer resources.'
plans:
- name: Yoobic Plans Pricing
  plan_count: 0
  slug: yoobic-plans-pricing
random_paper: 5
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Yoobic API Rules
  rule_count: 57
  severity_counts:
    error: 44
    hint: 0
    info: 3
    warn: 10
  slug: yoobic-rules
score:
  band: developing
  composite: 52.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.84
      facet: regulatory
      mean: 15.1
      score: 20.7
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 51.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.66
  coverage:
    artifact_dirs: 32
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 18.2
    contract_quality: 61.4
    developer_ergonomics: 57.6
    discoverability: 73.2
    operational_transparency: 40.5
  previous_composite: 52.7
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 41
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/yoobic/yoobic-2026-08-17T083024.png
security:
- kind: authentication
  name: Yoobic Authentication
  slug: yoobic-authentication
  summary_line: http-bearer · 2 schemes
- kind: domain-security
  name: Yoobic Domain Security
  slug: yoobic-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Yoobic Trust Center
  slug: yoobic-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, ISO 27018, GDPR
skill_count: 4
skills:
- name: Assign and validate YOOBIC missions
  slug: yoobic-manage-missions
  url: https://artifacts.apis.io/yoobic/skills/yoobic-manage-missions.md
- name: Provision YOOBIC users
  slug: yoobic-provision-users
  url: https://artifacts.apis.io/yoobic/skills/yoobic-provision-users.md
- name: Register a YOOBIC webhook subscription
  slug: yoobic-register-webhook
  url: https://artifacts.apis.io/yoobic/skills/yoobic-register-webhook.md
- name: Publish a YOOBIC campaign
  slug: yoobic-run-campaign
  url: https://artifacts.apis.io/yoobic/skills/yoobic-run-campaign.md
slug: yoobic
tags:
- Company
- Retail
- Frontline Operations
- Task Management
- Workforce
- Microlearning
- Employee Experience
- REST
- Webhook
- SCIM
website: https://www.yoobic.com/
---
