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
  - scopes
  - rate-limits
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
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 59.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 246
  human_in_the_loop: 1
  name: ClickFunnels Agentic Access
  operation_count: 468
  slug: clickfunnels-agentic-access
  summary_line: 468 operations · 246 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://{subdomain}.myclickfunnels.com/api/v2
  baseurl_source: declared
  description: '> Countries are a global reference list used when setting addresses. The Addresses::Country API provides read-only access to the list of countries, each with its ISO 3166-1 alpha-2 code (iso2). Use a '
  name: ClickFunnels Addresses::Country API
  phrasing_intents:
  - id: listAddressesCountries
    intent: List countries for addresses
    question: Which countries can I set as an address country?
  - id: getAddressesCountries
    intent: Get a country by its ISO 2 code
    question: How do I look up a country by its ISO 2 code?
  phrasing_ops: 2
  slug: clickfunnels-addresses-country-api
- baseURL: https://{subdomain}.myclickfunnels.com/api/v2
  baseurl_source: declared
  description: '> Regions are the states/provinces of a country. The Addresses::Region API provides read-only access to the regions of a country. Use a region''s code or name as the address region value. Many countrie'
  name: ClickFunnels Addresses::Region API
  phrasing_intents:
  - id: listAddressesCountriesRegions
    intent: List a country's states or provinces
    question: What states or provinces does a country have?
  phrasing_ops: 1
  slug: clickfunnels-addresses-region-api
- baseURL: https://{subdomain}.myclickfunnels.com/api/v2
  baseurl_source: declared
  description: '> Scheduled Appointment Events represent set meeting events The Appointment Scheduled Event represents a scheduled meeting between a ClickFunnels user and a contact on a specific day and time.'
  name: ClickFunnels Appointments::Scheduled Event API
  phrasing_intents:
  - id: listAppointmentsScheduledEvents
    intent: List scheduled appointment events
    question: What appointments are scheduled in my workspace?
  phrasing_ops: 1
  slug: clickfunnels-appointments-scheduledevent-api
- baseURL: https://{subdomain}.myclickfunnels.com/api/v2
  baseurl_source: declared
  description: '> Blogs represent a blog resource belonging to a workspace site A Blog is a top-level container for blog posts, categories, tags, and authors. Each workspace site can have one or more blogs, each with'
  name: ClickFunnels Blog API
  phrasing_intents:
  - id: listBlogs
    intent: List blogs in a workspace
    question: Which blogs exist in my workspace?
  - id: getBlog
    intent: Fetch a blog
    question: How do I read the details of one blog?
  - id: updateBlog
    intent: Update a blog's metadata
    question: Can I change a blog's SEO title or description?
  phrasing_ops: 3
  slug: clickfunnels-blog-api
- baseURL: https://{subdomain}.myclickfunnels.com/api/v2
  baseurl_source: declared
  description: Blog Authors. See [Authors (read-only)](https://accounts.myclickfunnels.com/.well-known/blogs/skill.md#authors-read-only) in the [Blogs Skill](https://accounts.myclickfunnels.com/.well-known/blogs/ski
  name: ClickFunnels Blogs::Author API
  phrasing_intents:
  - id: listBlogsAuthors
    intent: List the authors of a blog
    question: Who are the writers on my blog?
  - id: getBlogAuthor
    intent: Get a blog author
    question: How do I look up one blog author by ID?
  phrasing_ops: 2
  slug: clickfunnels-blogs-author-api
- baseURL: https://{subdomain}.myclickfunnels.com/api/v2
  baseurl_source: declared
  description: Blog Categories. See [Categories (read-only)](https://accounts.myclickfunnels.com/.well-known/blogs/skill.md#categories-read-only) in the [Blogs Skill](https://accounts.myclickfunnels.com/.well-known/
  name: ClickFunnels Blogs::Category API
  phrasing_intents:
  - id: listBlogsCategories
    intent: List categories of a blog
    question: What categories exist on a blog?
  - id: getBlogCategory
    intent: Fetch a blog category
    question: How do I look up one blog category by id?
  phrasing_ops: 2
  slug: clickfunnels-blogs-category-api
- baseURL: https://{subdomain}.myclickfunnels.com/api/v2
  baseurl_source: declared
  description: '> Blog Posts are the individual articles published within a Blog Blog posts support rich content via PML markup, visibility controls, SEO settings, categories, tags, and authors. Use `expand[]=markup`'
  name: ClickFunnels Blogs::Post API
  phrasing_intents:
  - id: listBlogsPosts
    intent: List blog posts
    question: What posts are on a blog?
  - id: createBlogPost
    intent: Create a blog post
    question: How do I add a new blog post to a blog?
  - id: getBlogPost
    intent: Fetch a blog post
    question: How do I read one blog post?
  - id: updateBlogPost
    intent: Update a blog post
    question: How do I edit the content of an existing blog post?
  - id: deleteBlogPost
    intent: Delete a blog post
    question: How do I permanently remove a blog post?
  phrasing_ops: 5
  slug: clickfunnels-blogs-post-api
- baseURL: https://{subdomain}.myclickfunnels.com/api/v2
  baseurl_source: declared
  description: Blog Tags. See [Tags (list / show / create)](https://accounts.myclickfunnels.com/.well-known/blogs/skill.md#tags-list--show--create) in the [Blogs Skill](https://accounts.myclickfunnels.com/.well-know
  name: ClickFunnels Blogs::Tag API
  phrasing_intents:
  - id: listBlogsTags
    intent: List tags on a blog
    question: What tags are used on a blog?
  - id: createBlogTag
    intent: Create a tag on a blog
    question: How do I add a new tag to a blog?
  - id: getBlogTag
    intent: Fetch a blog tag
    question: How do I look up one blog tag by id?
  phrasing_ops: 3
  slug: clickfunnels-blogs-tag-api
- baseURL: https://{subdomain}.myclickfunnels.com/api/v2
  baseurl_source: declared
  description: '> Bans prevent a Contact from accessing a Community. A Ban records which Contact is banned, who issued the ban, the scope of the ban (`bannable_type`/`bannable_id`), and an optional reason. The `banne'
  name: ClickFunnels Communities::Ban API
  phrasing_intents:
  - id: listCommunitiesBans
    intent: List bans on a community
    question: Who is banned from my community?
  - id: createCommunitiesBans
    intent: Ban a contact from a community
    question: How do I ban a member from a community?
  - id: getCommunitiesBans
    intent: Get a community ban
    question: What are the details of one community ban?
  - id: removeCommunitiesBans
    intent: Unban a contact from a community
    question: How do I lift a ban on a community member?
  phrasing_ops: 4
  slug: clickfunnels-communities-ban-api
- baseURL: https://{subdomain}.myclickfunnels.com/api/v2
  baseurl_source: declared
  description: '> Async bulk action that exports community ban data to a file in the background. Creating an ExportAction enqueues a background job and immediately returns an action record. Poll the `show` endpoint u'
  name: ClickFunnels Communities::Bans::Export Action API
  phrasing_intents:
  - id: listCommunitiesBansExportActions
    intent: List ban export actions for a community
    question: What ban export actions have been run on a community?
  - id: createCommunitiesBansExportActions
    intent: Export a community's ban data to a file
    question: How do I export a community's ban data to a file?
  - id: getCommunitiesBansExportActions
    intent: Check a ban export action's status
    question: Has my ban export finished?
  phrasing_ops: 3
  slug: clickfunnels-communities-bans-exportaction-api
- baseURL: https://{subdomain}.myclickfunnels.com/api/v2
  baseurl_source: declared
  description: '> Async bulk action that unbans multiple contacts from a community in the background. Creating an UnbanAction enqueues a background job and immediately returns an action record. Poll the `show` endpoi'
  name: ClickFunnels Communities::Bans::Unban Action API
  phrasing_intents:
  - id: createCommunitiesBansUnbanActions
    intent: Unban contacts from a community
    question: How do I get a banned community member unbanned?
  - id: getCommunitiesBansUnbanActions
    intent: Check a ban unban job
    question: Has the ban unban job finished?
  phrasing_ops: 2
  slug: clickfunnels-communities-bans-unbanaction-api
- baseURL: https://{subdomain}.myclickfunnels.com/api/v2
  baseurl_source: declared
  description: '> Memberships represent a Contact''s membership in a Community. A Membership joins a Contact to a Community and tracks whether that member has moderator privileges. Creating or updating a membership al'
  name: ClickFunnels Communities::Membership API
  phrasing_intents:
  - id: listCommunitiesMemberships
    intent: List a community's memberships
    question: Who are the members of a community?
  - id: createCommunitiesMemberships
    intent: Add a contact as a community member
    question: How do I add a contact to a community?
  - id: getCommunitiesMemberships
    intent: Fetch a community membership
    question: What are the details of one community membership?
  - id: updateCommunitiesMemberships
    intent: Update a community membership
    question: Can I change a member's moderator status?
  - id: removeCommunitiesMemberships
    intent: Remove a contact from a community
    question: How do I remove a member from a community?
  phrasing_ops: 5
  slug: clickfunnels-communities-membership-api
- baseURL: https://{subdomain}.myclickfunnels.com/api/v2
  baseurl_source: declared
  description: '> Async bulk action that adds multiple members to one or more community spaces (groups) in the background. Creating an AddToGroupAction enqueues a background job and immediately returns an action reco'
  name: ClickFunnels Communities::Memberships::Add To Group Action API
  phrasing_intents:
  - id: createCommunitiesMembershipsAddToGroupActions
    intent: Add members to community groups
    question: How do I add a member to a community group?
  - id: getCommunitiesMembershipsAddToGroupActions
    intent: Check a group add job
    question: Has my add-to-group job finished?
  phrasing_ops: 2
  slug: clickfunnels-communities-memberships-addtogroupaction-api
- baseURL: https://{subdomain}.myclickfunnels.com/api/v2
  baseurl_source: declared
  description: '> Async bulk action that bans multiple community members in the background. Creating a BanAction enqueues a background job and immediately returns an action record. Poll the `show` endpoint using the '
  name: ClickFunnels Communities::Memberships::Ban Action API
  phrasing_intents:
  - id: createCommunitiesMembershipsBanActions
    intent: Ban community members from a membership
    question: How do I ban a member from a community membership?
  - id: getCommunitiesMembershipsBanActions
    intent: Check a membership ban action's status
    question: Has my membership ban action finished?
  phrasing_ops: 2
  slug: clickfunnels-communities-memberships-banaction-api
- baseURL: https://{subdomain}.myclickfunnels.com/api/v2
  baseurl_source: declared
  description: '> Async bulk action that exports community membership data to a file in the background. Creating an ExportAction enqueues a background job and immediately returns an action record. Poll the `show` end'
  name: ClickFunnels Communities::Memberships::Export Action API
  phrasing_intents:
  - id: listCommunitiesMembershipsExportActions
    intent: List membership export actions
    question: Which membership export jobs have run on my community?
  - id: createCommunitiesMembershipsExportActions
    intent: Export a community's membership data
    question: How do I export all members of a community to a file?
  - id: getCommunitiesMembershipsExportActions
    intent: Check a membership export job
    question: Has my membership export finished?
  phrasing_ops: 3
  slug: clickfunnels-communities-memberships-exportaction-api
- baseURL: https://{subdomain}.myclickfunnels.com/api/v2
  baseurl_source: declared
  description: '> Async bulk action that removes multiple members from one or more community spaces (groups) in the background. Creating a RemoveFromGroupAction enqueues a background job and immediately returns an ac'
  name: ClickFunnels Communities::Memberships::Remove From Group Action API
  phrasing_intents:
  - id: createCommunitiesMembershipsRemoveFromGroupActions
    intent: Remove members from community groups
    question: How do I kick members out of a community group?
  - id: getCommunitiesMembershipsRemoveFromGroupActions
    intent: Check a remove-from-group action
    question: Has the group removal job finished?
  phrasing_ops: 2
  slug: clickfunnels-communities-memberships-removefromgroupaction-api
- baseURL: https://{subdomain}.myclickfunnels.com/api/v2
  baseurl_source: declared
  description: '> Spaces (Topics) are the individual discussion areas within a Space Group. A Space is a single discussion channel or topic area within a Space Group. Members post, comment, and interact inside Spaces'
  name: ClickFunnels Communities::Space API
  phrasing_intents:
  - id: listCommunitiesSpaces
    intent: List spaces in a community space group
    question: What spaces are in a community space group?
  - id: createCommunitiesSpaces
    intent: Create a space in a community space group
    question: How do I create a new space inside a community space group?
  - id: getCommunitiesSpaces
    intent: Fetch a community space
    question: How do I look up one space in a community?
  - id: updateCommunitiesSpaces
    intent: Update a community space
    question: Can I rename or edit an existing community space?
  - id: removeCommunitiesSpaces
    intent: Delete a community space
    question: How do I delete a space from a community?
  phrasing_ops: 5
  slug: clickfunnels-communities-space-api
- baseURL: https://{subdomain}.myclickfunnels.com/api/v2
  baseurl_source: declared
  description: '> Space Groups are named sections within a Community that contain Spaces (Topics). A Space Group is a logical grouping of Spaces (Topics) within a Community. Use Space Groups to organize community con'
  name: ClickFunnels Communities::Space Group API
  phrasing_intents:
  - id: listCommunitiesSpaceGroups
    intent: List a community's space groups
    question: What discussion groups exist in a community?
  - id: createCommunitiesSpaceGroups
    intent: Create a space group in a community
    question: How do I create a new discussion group in a community?
  - id: getCommunitiesSpaceGroups
    intent: Get a space group
    question: What are the details of one space group?
  - id: updateCommunitiesSpaceGroups
    intent: Update a space group
    question: How do I rename or edit a discussion group?
  - id: removeCommunitiesSpaceGroups
    intent: Delete a space group
    question: How do I delete a discussion group from a community?
  phrasing_ops: 5
  slug: clickfunnels-communities-spacegroup-api
- baseURL: https://{subdomain}.myclickfunnels.com/api/v2
  baseurl_source: declared
  description: '> Posts are member-created content items within a Community Space. A Post belongs to a Space and is authored by a Contact. Posts support rich HTML body content, optional titles, pinning, and cover ima'
  name: ClickFunnels Communities::Spaces::Post API
  phrasing_intents:
  - id: listCommunitiesSpacesPosts
    intent: List posts in a community space
    question: What posts have been posted in a community space?
  - id: createCommunitiesSpacesPosts
    intent: Create a post in a community space
    question: How do I post a message in a community space?
  - id: getCommunitiesSpacesPosts
    intent: Get a community space post
    question: How do I read one post from a community space?
  - id: updateCommunitiesSpacesPosts
    intent: Update a community space post
    question: Can I edit a post a community member already made?
  - id: removeCommunitiesSpacesPosts
    intent: Delete a community space post
    question: How do I delete a post from a community space?
  - id: approveCommunitiesSpacesPost
    intent: Approve a community post
    question: How do I approve a draft post in a community space?
  - id: declineCommunitiesSpacesPost
    intent: Decline a community post
    question: How do I reject a post in a community space?
  - id: dismissReportsCommunitiesSpacesPost
    intent: Dismiss reports on a community post
    question: How do I clear the moderation flags on a community post?
  phrasing_ops: 10
  slug: clickfunnels-communities-spaces-post-api
- baseURL: https://{subdomain}.myclickfunnels.com/api/v2
  baseurl_source: declared
  description: '> Comments are member replies on a Community Post. A Comment belongs to a Post and is authored by a Contact. Comments support rich HTML body content and threaded replies via `parent_comment_id`. Comme'
  name: ClickFunnels Communities::Spaces::Post::Comment API
  phrasing_intents:
  - id: listCommunitiesSpacesPostsComments
    intent: List comments on a post
    question: What comments have been posted on a community post?
  - id: createCommunitiesSpacesPostsComments
    intent: Comment on a Spaces post
    question: How do I post a comment on a post in a community space?
  - id: approveCommunitiesSpacesPostsComment
    intent: Approve a comment
    question: How do I approve a flagged comment so it shows up?
  - id: declineCommunitiesSpacesPostsComment
    intent: Decline a comment
    question: How do I reject a comment that violates the community rules?
  - id: dismissReportsCommunitiesSpacesPostsComment
    intent: Clear report flags on a comment
    question: How do I clear the report flags on a comment?
  - id: getCommunitiesSpacesPostsComments
    intent: Fetch a comment
    question: What does a specific comment say?
  - id: updateCommunitiesSpacesPostsComments
    intent: Edit a comment
    question: Can I edit a comment after posting it?
  - id: removeCommunitiesSpacesPostsComments
    intent: Delete a comment
    question: How do I delete a comment?
  phrasing_ops: 8
  slug: clickfunnels-communities-spaces-post-comment-api
- baseURL: https://{subdomain}.myclickfunnels.com/api/v2
  baseurl_source: declared
  description: '> Comment Likes record a Contact''s like reaction on a Post Comment. A Comment Like belongs to a Comment and is authored by a Contact. Likes have no update operation — create one to like, delete it to '
  name: ClickFunnels Communities::Spaces::Post::Comment::Like API
  phrasing_intents:
  - id: listCommunitiesSpacesPostsCommentsLikes
    intent: List likes on a comment
    question: Who has liked a particular comment in a community space?
  - id: createCommunitiesSpacesPostsCommentsLikes
    intent: Like a comment
    question: How do I like a comment in a community space?
  - id: removeCommunitiesSpacesPostsCommentsLikes
    intent: Unlike a comment
    question: How do I take back a like on a comment?
  phrasing_ops: 3
  slug: clickfunnels-communities-spaces-post-comment-like-api
- baseURL: https://{subdomain}.myclickfunnels.com/api/v2
  baseurl_source: declared
  description: '> Post Likes record a Contact''s like reaction on a Community Post. A Post Like belongs to a Post and is authored by a Contact. Likes have no update operation — create one to like, delete it to unlike.'
  name: ClickFunnels Communities::Spaces::Post::Like API
  phrasing_intents:
  - id: listCommunitiesSpacesPostsLikes
    intent: List likes on a post
    question: Who has liked a post in a community space?
  - id: createCommunitiesSpacesPostsLikes
    intent: Like a post
    question: How do I like a post in a community space?
  - id: removeCommunitiesSpacesPostsLikes
    intent: Unlike a post
    question: How do I take back a like on a post?
  phrasing_ops: 3
  slug: clickfunnels-communities-spaces-post-like-api
- baseURL: https://{subdomain}.myclickfunnels.com/api/v2
  baseurl_source: declared
  description: '> Video Embeds attach a hosted video to a Community Post. A Video Embed belongs to a Post and stores the provider name, source URL, and optional provider-specific metadata. Video Embeds have no update'
  name: ClickFunnels Communities::Spaces::Post::Video Embed API
  phrasing_intents:
  - id: listCommunitiesSpacesPostsVideoEmbeds
    intent: List video embeds on a post
    question: Which videos are embedded in a community post?
  - id: createCommunitiesSpacesPostsVideoEmbeds
    intent: Embed a video in a post
    question: How do I add a video to a community post?
  - id: getCommunitiesSpacesPostsVideoEmbeds
    intent: Fetch a video embed
    question: What URL and type does a specific video embed have?
  - id: removeCommunitiesSpacesPostsVideoEmbeds
    intent: Remove a video embed from a post
    question: How do I take a video out of a community post?
  phrasing_ops: 4
  slug: clickfunnels-communities-spaces-post-videoembed-api
- baseURL: https://{subdomain}.myclickfunnels.com/api/v2
  baseurl_source: declared
  description: '> Communities are membership-based spaces where contacts can post, interact, and engage. A Community is the top-level container for community content. It belongs to a workspace site and holds one or m'
  name: ClickFunnels Community API
  phrasing_intents:
  - id: listCommunities
    intent: List a workspace's communities
    question: Which communities exist in my workspace?
  - id: createCommunities
    intent: Create a community
    question: How do I create a new community in a workspace?
  - id: getCommunities
    intent: Fetch a community
    question: How do I look up one community by ID?
  - id: updateCommunities
    intent: Update a community
    question: Can I rename or edit an existing community?
  phrasing_ops: 4
  slug: clickfunnels-community-api
- baseURL: https://{subdomain}.myclickfunnels.com/api/v2
  baseurl_source: declared
  description: Contact
  name: ClickFunnels Contact API
  phrasing_intents:
  - id: listContacts
    intent: List contacts in a workspace
    question: How do I get all the contacts in a workspace?
  - id: createContacts
    intent: Add a new contact to a workspace
    question: How do I add a new person to my workspace contacts?
  - id: getContacts
    intent: Fetch a contact
    question: How do I look up one contact by ID?
  - id: updateContacts
    intent: Update a contact
    question: How do I change a contact's email or phone number?
  - id: removeContacts
    intent: Delete a contact (soft delete)
    question: How do I remove a contact from my workspace?
  - id: gdpr_destroyContacts
    intent: Redact a contact's PII
    question: How do I erase a contact's name and phone number for GDPR?
  - id: upsertContacts
    intent: Create or update a contact by email
    question: How do I add a new contact to ClickFunnels when I have their email?
  phrasing_ops: 7
  slug: clickfunnels-contact-api
- baseURL: https://{subdomain}.myclickfunnels.com/api/v2
  baseurl_source: declared
  description: '> Contact Applied Tags The Contact Applied Tags APIs allow you to list, apply and remove tags associated with a specific contact. To utilize this, first obtain the Tag IDs for all the Contact Tags for'
  name: ClickFunnels Contacts::Applied Tag API
  phrasing_intents:
  - id: listContactsAppliedTags
    intent: List tags applied to a contact
    question: Which tags are applied to a particular contact?
  - id: createContactsAppliedTags
    intent: Apply a tag to a contact
    question: How do I tag a contact with a custom tag?
  - id: getContactsAppliedTags
    intent: Get one applied tag on a contact
    question: What does a specific applied tag on a contact contain?
  - id: removeContactsAppliedTags
    intent: Remove a tag from a contact
    question: How do I untag a contact by deleting an applied tag?
  phrasing_ops: 4
  slug: clickfunnels-contacts-appliedtag-api
- baseURL: https://{subdomain}.myclickfunnels.com/api/v2
  baseurl_source: declared
  description: '> Bulk-enroll contacts into course sections An Enroll Action enrolls an entire audience of contacts into one or more course sections in a single async operation. Pass `course_ids` to enroll in every s'
  name: ClickFunnels Contacts::Enroll Action API
  phrasing_intents:
  - id: listContactsEnrollActions
    intent: List contact enroll actions
    question: Which course enrollments have I scheduled for my contacts?
  - id: createContactsEnrollActions
    intent: Enroll contacts into course sections
    question: How do I bulk-enroll contacts into a course's sections?
  - id: getContactsEnrollActions
    intent: Check a contact enroll action's progress
    question: Has my contact enrollment action finished yet?
  - id: removeContactsEnrollActions
    intent: Delete a contact enroll action
    question: Can I delete a contact enrollment action I scheduled by mistake?
  phrasing_ops: 4
  slug: clickfunnels-contacts-enrollaction-api
- baseURL: https://{subdomain}.myclickfunnels.com/api/v2
  baseurl_source: declared
  description: '> Bulk-export contacts to a CSV file An Export Action generates a CSV of an audience of contacts in a single async operation. Supply `fields` to control which contact columns appear in the CSV (includ'
  name: ClickFunnels Contacts::Export Action API
  phrasing_intents:
  - id: listContactsExportActions
    intent: List contact export actions
    question: Which actions have I run to export my contacts to CSV?
  - id: createContactsExportActions
    intent: Export contacts to CSV
    question: How do I export a list of contacts to a CSV file?
  - id: getContactsExportActions
    intent: Check a contact export action
    question: Has my contact export finished yet?
  - id: removeContactsExportActions
    intent: Delete a contact export action
    question: How do I delete an old contact export action?
  phrasing_ops: 4
  slug: clickfunnels-contacts-exportaction-api
- baseURL: https://{subdomain}.myclickfunnels.com/api/v2
  baseurl_source: declared
  description: '> AI-generated contact filters Translate a natural-language audience description into a ClickFunnels contact filter using an AI model. The model can use the full range of contact filter conditions — i'
  name: ClickFunnels Contacts::Filter API
  phrasing_intents:
  - id: generateContactFilter
    intent: Turn an audience description into a contact filter
    question: How do I turn a natural-language audience description into a reusable contact filter?
  - id: getContactFilter
    intent: Fetch a saved contact filter
    question: How do I look up a contact filter I saved earlier?
  phrasing_ops: 2
  slug: clickfunnels-contacts-filter-api
- baseURL: https://{subdomain}.myclickfunnels.com/api/v2
  baseurl_source: declared
  description: '> Bulk-trigger a workflow across a filtered set of contacts A Run Workflow Action enqueues an entire audience of contacts into a workflow in a single async operation. Requires a `workflow_id`. Set `fo'
  name: ClickFunnels Contacts::Run Workflow Action API
  phrasing_intents:
  - id: listContactsRunWorkflowActions
    intent: List contact workflow run actions
    question: Which workflow actions have been run against contacts in my workspace?
  - id: createContactsRunWorkflowActions
    intent: Run a workflow against contacts
    question: How do I send a workflow to a list of contacts?
  - id: getContactsRunWorkflowActions
    intent: Check a contact workflow run action
    question: Has my workflow run against contacts finished yet?
  - id: removeContactsRunWorkflowActions
    intent: Delete a contact workflow run action
    question: Can I delete a workflow action against contacts?
  phrasing_ops: 4
  slug: clickfunnels-contacts-runworkflowaction-api
- baseURL: https://{subdomain}.myclickfunnels.com/api/v2
  baseurl_source: declared
  description: '# Contact Tags Contact Tags are unique to each workspace, allowing for customized organization of your Contacts. Once created, these tags can be applied to any contact within the same workspace using '
  name: ClickFunnels Contacts::Tag API
  phrasing_intents:
  - id: listContactsTags
    intent: List contact tags
    question: What contact tags exist in my workspace?
  - id: createContactsTags
    intent: Create a contact tag
    question: How do I add a new tag to group contacts?
  - id: getContactsTags
    intent: Fetch a contact tag
    question: What name and ID does a particular contact tag have?
  - id: updateContactsTags
    intent: Update a contact tag
    question: Can I rename an existing contact tag?
  - id: removeContactsTags
    intent: Delete a contact tag
    question: How do I delete a contact tag I no longer use?
  phrasing_ops: 5
  slug: clickfunnels-contacts-tag-api
- baseURL: https://{subdomain}.myclickfunnels.com/api/v2
  baseurl_source: declared
  description: '> Bulk apply or remove tags across a filtered set of contacts A Tag Action applies (or removes) one or more Contact Tags across an entire audience in a single async operation. Instead of looping over '
  name: ClickFunnels Contacts::Tag Action API
  phrasing_intents:
  - id: listContactsTagActions
    intent: List contact tag actions
    question: Which contact tag actions have been run in my workspace?
  - id: createContactsTagActions
    intent: Apply or remove tags across contacts
    question: How do I tag every contact in a funnel with a label?
  - id: getContactsTagActions
    intent: Check a contact tag action's progress
    question: Has my bulk tag action finished running?
  - id: removeContactsTagActions
    intent: Delete a contact tag action
    question: Can I delete a contact tag action I no longer need?
  phrasing_ops: 4
  slug: clickfunnels-contacts-tagaction-api
- baseURL: https://{subdomain}.myclickfunnels.com/api/v2
  baseurl_source: declared
  description: '> Bulk-unsubscribe contacts from email An Unsubscribe Action marks an entire audience of contacts as unsubscribed from email in a single async operation. **Target selection** — supply exactly one of: '
  name: ClickFunnels Contacts::Unsubscribe Action API
  phrasing_intents:
  - id: listContactsUnsubscribeActions
    intent: List contact unsubscribe actions
    question: Which contacts have been unsubscribed from email?
  - id: createContactsUnsubscribeActions
    intent: Bulk unsubscribe contacts from email
    question: How do I unsubscribe a batch of contacts from email?
  - id: getContactsUnsubscribeActions
    intent: Check progress of an unsubscribe action
    question: Has my bulk unsubscribe finished?
  - id: removeContactsUnsubscribeActions
    intent: Delete an unsubscribe action
    question: Can I delete an unsubscribe action I created?
  phrasing_ops: 4
  slug: clickfunnels-contacts-unsubscribeaction-api
- baseURL: https://{subdomain}.myclickfunnels.com/api/v2
  baseurl_source: declared
  description: '> Represents the volume of educational material The course is the top-level layer of a concept for educational material. It is the _thing_ to be sold to a customer. Once a customer purchases or otherw'
  name: ClickFunnels Course API
  phrasing_intents:
  - id: listCourses
    intent: List a workspace's courses
    question: Which courses exist in my workspace?
  - id: createCourses
    intent: Create a course
    question: How do I create a new course in a workspace?
  - id: getCourses
    intent: Fetch a course
    question: What are the settings of a specific course?
  - id: updateCourses
    intent: Update a course's settings
    question: How do I change a course's title or description?
  - id: publishCourse
    intent: Publish a course
    question: How do I make a course live?
  phrasing_ops: 5
  slug: clickfunnels-course-api
- baseURL: https://{subdomain}.myclickfunnels.com/api/v2
  baseurl_source: declared
  description: '> Controls access to course sections and lessons By purchasing or otherwise opting into a course, an enrollment record is created. Enrollments dictate which sections, sub-sections, and lessons the stu'
  name: ClickFunnels Courses::Enrollment API
  phrasing_intents:
  - id: listCoursesEnrollments
    intent: List enrollments in a course
    question: Who is enrolled in a particular course?
  - id: createCoursesEnrollments
    intent: Enroll someone in a course
    question: How do I add a student to a course?
  - id: getCoursesEnrollments
    intent: Get a course enrollment
    question: What are the details of one course enrollment?
  - id: updateCoursesEnrollments
    intent: Update a course enrollment
    question: How do I change a student's enrollment status?
  phrasing_ops: 4
  slug: clickfunnels-courses-enrollment-api
- baseURL: https://{subdomain}.myclickfunnels.com/api/v2
  baseurl_source: declared
  description: '> Represents the material within a Course The lesson is the part of the course which teaches the material described within the course. Completing lessons can unlock access to other lessons or sections'
  name: ClickFunnels Courses::Lesson API
  phrasing_intents:
  - id: listCoursesLessons
    intent: List lessons in a course section
    question: What lessons are in a course section?
  - id: createCoursesLessons
    intent: Add a lesson to a course section
    question: How do I add a lesson to a course section?
  - id: getCoursesLessons
    intent: Fetch a course lesson
    question: How do I read one lesson's content?
  - id: updateCoursesLessons
    intent: Update a course lesson
    question: How do I edit a lesson's content?
  - id: publishCoursesLessons
    intent: Publish a course lesson
    question: How do I make a lesson live?
  phrasing_ops: 5
  slug: clickfunnels-courses-lesson-api
- baseURL: https://{subdomain}.myclickfunnels.com/api/v2
  baseurl_source: declared
  description: '> Marks a lesson as completed for enrollment. To mark a lesson as completed by an enrollment, create an `Courses::LessonCompletion` record. To undo this, the `Courses::LessonCompletion` record must be'
  name: ClickFunnels Courses::Lesson Completion API
  phrasing_intents:
  - id: listCoursesLessonCompletions
    intent: List lesson completions in a course
    question: Which students have finished which lessons in my course?
  - id: createCoursesLessonCompletions
    intent: Mark a lesson as completed
    question: How do I record that a student finished a lesson?
  - id: getCoursesLessonCompletions
    intent: Get one lesson completion record
    question: What does a single lesson completion record show?
  - id: removeCoursesLessonCompletions
    intent: Unmark a lesson as completed
    question: How do I undo a student's lesson completion?
  phrasing_ops: 4
  slug: clickfunnels-courses-lessoncompletion-api
- baseURL: https://{subdomain}.myclickfunnels.com/api/v2
  baseurl_source: declared
  description: '> Represents the modules within a Course The section is the organization layer of a course where the content is accessed and managed for a customer. Sections can have sub-sections and will have one or'
  name: ClickFunnels Courses::Section API
  phrasing_intents:
  - id: listCoursesSections
    intent: List a course's sections
    question: What modules make up a course?
  - id: createCoursesSections
    intent: Add a section to a course
    question: How do I add a new module to a course?
  - id: getCoursesSections
    intent: Get a course section
    question: What are the details of one section in a course?
  - id: updateCoursesSections
    intent: Update a course section
    question: How do I rename or reorder a course section?
  - id: publishCoursesSections
    intent: Publish a course section
    question: How do I make a course section live?
  phrasing_ops: 5
  slug: clickfunnels-courses-section-api
- baseURL: https://{subdomain}.myclickfunnels.com/api/v2
  baseurl_source: declared
  description: '> Publishes course sections (and their lessons) in bulk. A Publish Action selects one or more course sections — either by explicit `target_ids` (course-section public IDs) or `target_all` — and publis'
  name: ClickFunnels Courses::Sections::Publish Action API
  phrasing_intents:
  - id: listCoursesSectionsPublishActions
    intent: List course-section publish actions
    question: Which course sections have been published and when?
  - id: createCoursesSectionsPublishActions
    intent: Publish course sections
    question: How do I publish a course section and its lessons?
  - id: getCoursesSectionsPublishActions
    intent: Check a section publish action
    question: Has a course-section publish action finished?
  - id: removeCoursesSectionsPublishActions
    intent: Delete a section publish action
    question: Can I delete a course-section publish action record?
  phrasing_ops: 4
  slug: clickfunnels-courses-sections-publishaction-api
- baseURL: https://{subdomain}.myclickfunnels.com/api/v2
  baseurl_source: declared
  description: '> A reusable, workspace-scoped discount the checkout applies on top of a price. A Discount is the right tool for a coupon code, a percentage/amount off, or a time-boxed sale - anything you would other'
  name: ClickFunnels Discount API
  phrasing_intents:
  - id: listDiscounts
    intent: List a workspace's discounts
    question: What discount codes are set up in my workspace?
  - id: createDiscounts
    intent: Create a discount code
    question: How do I create a new discount code for a funnel?
  - id: getDiscounts
    intent: Fetch a discount
    question: How do I look up one discount by ID?
  - id: updateDiscounts
    intent: Update a discount
    question: Can I rename a discount code or change its amount after it has been used?
  - id: removeDiscounts
    intent: Delete a discount
    question: How do I delete a discount code I no longer use?
  phrasing_ops: 5
  slug: clickfunnels-discount-api
- baseURL: https://{subdomain}.myclickfunnels.com/api/v2
  baseurl_source: declared
  description: '> Domains represent custom domains connected to a workspace. The Domains API provides read-only access to the domains configured for a workspace. Use this API to look up domain IDs for use with other '
  name: ClickFunnels Domain API
  phrasing_intents:
  - id: listDomains
    intent: List a workspace's domains
    question: Which website hosting domains are connected to my workspace?
  - id: getDomain
    intent: Fetch a domain
    question: How do I look up one domain by its ID?
  phrasing_ops: 2
  slug: clickfunnels-domain-api
- baseURL: https://{subdomain}.myclickfunnels.com/api/v2
  baseurl_source: declared
  description: '> Downloads are workspace files that can be granted through product variants. Use the Download''s `asset_id` when configuring digital-asset access through the `Products::Variant` resource.'
  name: ClickFunnels Download API
  phrasing_intents:
  - id: listDownloads
    intent: List digital downloads in a workspace
    question: Which digital downloads are available for my product variants?
  - id: getDownloads
    intent: Get a digital download
    question: What asset ID does a specific download use?
  phrasing_ops: 2
  slug: clickfunnels-download-api
- baseURL: https://{subdomain}.myclickfunnels.com/api/v2
  baseurl_source: declared
  description: '> Email Addresses Email Addresses represent sender addresses in your workspace. These are used as "from" and "reply-to" addresses when sending email broadcasts. Select a from-address whose `usable_as_'
  name: ClickFunnels Emails::Address API
  phrasing_intents:
  - id: listEmailsAddresses
    intent: List sender email addresses
    question: Which sender addresses are set up in my workspace?
  - id: createEmailsAddresses
    intent: Add a sender email address
    question: How do I add a new sender address to my workspace?
  - id: getEmailsAddresses
    intent: Get a sender email address
    question: What name and domain does a particular sender address use?
  - id: updateEmailsAddresses
    intent: Update a sender email address
    question: How do I change the from-name on an existing sender address?
  - id: removeEmailsAddresses
    intent: Archive a sender email address
    question: How do I stop using a sender address without deleting it permanently?
  phrasing_ops: 5
  slug: clickfunnels-emails-address-api
- baseURL: https://{subdomain}.myclickfunnels.com/api/v2
  baseurl_source: declared
  description: '> Email Broadcasts Email Broadcasts allow you to send one-time email campaigns to your contacts. Broadcasts are created in draft status and can be sent immediately or scheduled for later delivery. To '
  name: ClickFunnels Emails::Broadcast API
  phrasing_intents:
  - id: listEmailsBroadcasts
    intent: List email broadcasts
    question: Which email broadcasts have I scheduled in ClickFunnels?
  - id: createEmailsBroadcast
    intent: Create an email broadcast
    question: How do I create a new email broadcast that isn't sent yet?
  - id: getEmailsBroadcast
    intent: Get an email broadcast
    question: What are the subject and status of a specific email broadcast?
  - id: updateEmailsBroadcast
    intent: Update an email broadcast
    question: Can I edit an email broadcast that is still in draft?
  - id: removeEmailsBroadcast
    intent: Delete an email broadcast
    question: Can I delete an email broadcast that hasn't been sent?
  - id: getEmailsBroadcastStats
    intent: Get stats for an email broadcast
    question: How many people opened and clicked my email broadcast?
  phrasing_ops: 6
  slug: clickfunnels-emails-broadcast-api
- baseURL: https://{subdomain}.myclickfunnels.com/api/v2
  baseurl_source: declared
  description: '> Send Actions trigger the actual delivery of an email broadcast. A Send Action is the trigger that sends (or schedules) the parent broadcast — the same action the ClickFunnels dashboard fires when yo'
  name: ClickFunnels Emails::Broadcasts::Send Action API
  phrasing_intents:
  - id: listEmailsBroadcastsSendActions
    intent: List send actions for an email broadcast
    question: How do I see the delivery attempts made for an email broadcast?
  - id: createEmailsBroadcastsSendActions
    intent: Send or schedule an email broadcast
    question: How do I send an email broadcast right away?
  - id: getEmailsBroadcastsSendActions
    intent: Check delivery progress of a send action
    question: Has my email broadcast finished being delivered?
  - id: removeEmailsBroadcastsSendActions
    intent: Cancel a scheduled email broadcast
    question: Can I cancel a scheduled email broadcast before it starts?
  phrasing_ops: 4
  slug: clickfunnels-emails-broadcasts-sendaction-api
- baseURL: https://{subdomain}.myclickfunnels.com/api/v2
  baseurl_source: declared
  description: '> Email Domains represent the sending domains (DKIM/SPF/DMARC) available to a workspace for outbound email. One domain name has two independent jobs, and sending needs both. This resource covers email'
  name: ClickFunnels Emails::Domain API
  phrasing_intents:
  - id: listEmailsDomains
    intent: List email sending domains
    question: Which custom domains am I sending email from?
  - id: createEmailsDomains
    intent: Add a custom domain for sending email
    question: How do I start sending email from my own domain?
  - id: getEmailsDomains
    intent: Get an email sending domain's DNS records
    question: What DNS records do I need to add for my email sending domain?
  - id: verifyEmailsDomains
    intent: Re-run DNS checks on an email sending domain
    question: My DNS records changed; how do I re-check DKIM and SPF?
  phrasing_ops: 4
  slug: clickfunnels-emails-domain-api
- baseURL: https://{subdomain}.myclickfunnels.com/api/v2
  baseurl_source: declared
  description: '> Email Settings Email Settings represent your workspace''s email configuration, including default from and reply-to addresses for system and marketing emails. See the [Business mailing address prerequ'
  name: ClickFunnels Emails::Settings API
  phrasing_intents:
  - id: getEmailsSettings
    intent: Get a workspace's email settings
    question: What business mailing address is configured for my workspace?
  - id: updateEmailsSettings
    intent: Set a workspace's email settings
    question: How do I set the business mailing address for my workspace?
  phrasing_ops: 2
  slug: clickfunnels-emails-settings-api
- baseURL: https://{subdomain}.myclickfunnels.com/api/v2
  baseurl_source: declared
  description: '> Email Templates Email Templates are reusable email content that can be used with broadcasts. See [Templates](https://accounts.myclickfunnels.com/.well-known/emails/skill.md#templates) in the [Emails'
  name: ClickFunnels Emails::Template API
  phrasing_intents:
  - id: listEmailsTemplates
    intent: List email templates in a workspace
    question: What email templates exist in my workspace?
  - id: createEmailsTemplate
    intent: Create an email template from HTML and text
    question: How do I create an email template from HTML and plain text?
  - id: getEmailsTemplate
    intent: Fetch an email template
    question: How do I read the HTML and text of a single email template?
  - id: updateEmailsTemplate
    intent: Update an email template
    question: How do I change the HTML of an existing email template?
  - id: deleteEmailsTemplate
    intent: Delete an email template
    question: How do I delete an email template?
  phrasing_ops: 5
  slug: clickfunnels-emails-template-api
- baseURL: https://{subdomain}.myclickfunnels.com/api/v2
  baseurl_source: declared
  description: '> Email Topics Email Topics are used for email broadcast categorization and subscriber preferences. See [Sending or scheduling a broadcast](https://accounts.myclickfunnels.com/.well-known/emails/skill'
  name: ClickFunnels Emails::Topic API
  phrasing_intents:
  - id: listEmailsTopics
    intent: List email topics in a workspace
    question: What email topics exist in my workspace?
  - id: createEmailsTopic
    intent: Create an email topic
    question: How do I create a new email topic?
  - id: getEmailsTopic
    intent: Get an email topic
    question: What are the details of a specific email topic?
  - id: updateEmailsTopic
    intent: Update an email topic
    question: How do I rename or edit an email topic?
  - id: archiveEmailsTopic
    intent: Archive an email topic
    question: How do I archive an email topic?
  phrasing_ops: 5
  slug: clickfunnels-emails-topic-api
- baseURL: https://{subdomain}.myclickfunnels.com/api/v2
  baseurl_source: declared
  description: '> Manage Forms, FieldSets, Fields, Submissions and Answers The Forms API and it''s related resources allow you to manage in detail all parts of your ClickFunnels forms.'
  name: ClickFunnels Form API
  phrasing_intents:
  - id: listForms
    intent: List forms in a workspace
    question: What forms exist in my ClickFunnels workspace?
  - id: createForms
    intent: Create a form
    question: How do I add a new form to a workspace?
  - id: getForms
    intent: Fetch a form
    question: How do I see the details of one form?
  - id: updateForms
    intent: Update a form
    question: How do I change an existing form?
  - id: removeForms
    intent: Delete a form
    question: How do I delete a form?
  phrasing_ops: 5
  slug: clickfunnels-form-api
- baseURL: https://{subdomain}.myclickfunnels.com/api/v2
  baseurl_source: declared
  description: Form Fields
  name: ClickFunnels Forms::Field API
  phrasing_intents:
  - id: listFormsFields
    intent: List the fields in a form field set
    question: What fields are included in a particular form field set?
  - id: createFormsFields
    intent: Add a field to a form field set
    question: How do I add a new field to a form field set?
  - id: getFormsFields
    intent: Fetch a form field
    question: How do I look up one field in a form field set?
  - id: updateFormsFields
    intent: Update a form field
    question: How do I change the label or type of an existing field?
  - id: removeFormsFields
    intent: Delete a form field
    question: How do I delete a field from a form field set?
  - id: reorderFormsFields
    intent: Reorder the fields in a field set
    question: How do I change the order of fields in a form field set?
  phrasing_ops: 6
  slug: clickfunnels-forms-field-api
- baseURL: https://{subdomain}.myclickfunnels.com/api/v2
  baseurl_source: declared
  description: Form Field Options
  name: ClickFunnels Forms::Fields::Option API
  phrasing_intents:
  - id: listFormsFieldsOptions
    intent: List options for a form field
    question: What choices are available on a dropdown or radio field in my form?
  - id: createFormsFieldsOptions
    intent: Add an option to a form field
    question: How do I add a new choice to a dropdown field?
  - id: getFormsFieldsOptions
    intent: Get one option of a form field
    question: How do I look up a single option on a form field?
  - id: updateFormsFieldsOptions
    intent: Update a form field option
    question: Can I change the label of an existing option on a form field?
  - id: removeFormsFieldsOptions
    intent: Delete a form field option
    question: How do I remove a choice from a form field?
  phrasing_ops: 5
  slug: clickfunnels-forms-fields-option-api
- baseURL: https://{subdomain}.myclickfunnels.com/api/v2
  baseurl_source: declared
  description: Form FieldSets
  name: ClickFunnels Forms::Field Set API
  phrasing_intents:
  - id: listFormsFieldSets
    intent: List field sets on a form
    question: What field sets are on a form?
  - id: createFormsFieldSets
    intent: Add a field set to a form
    question: How do I add a new field set to a form?
  - id: getFormsFieldSets
    intent: Get a field set
    question: How do I fetch one field set?
  - id: updateFormsFieldSets
    intent: Update a field set
    question: Can I rename a field set?
  - id: removeFormsFieldSets
    intent: Delete a field set
    question: How do I delete a field set from a form?
  phrasing_ops: 5
  slug: clickfunnels-forms-fieldset-api
- baseURL: https://{subdomain}.myclickfunnels.com/api/v2
  baseurl_source: declared
  description: '> Allows to submit and analyze forms programmatically The `Forms::Submission` resource together with the `Form` and other `Forms::` allows you to create form submission programmatically outside of Cli'
  name: ClickFunnels Forms::Submission API
  phrasing_intents:
  - id: listFormsSubmissions
    intent: List a form's submissions
    question: What entries have been submitted to a form?
  - id: createFormsSubmissions
    intent: Submit a form
    question: How do I add a new entry to a form?
  - id: getFormsSubmissions
    intent: Get a form submission
    question: How do I view one submission to a form?
  - id: updateFormsSubmissions
    intent: Update a form submission
    question: How do I edit an existing form submission?
  - id: removeFormsSubmissions
    intent: Delete a form submission
    question: How do I delete a form submission?
  phrasing_ops: 5
  slug: clickfunnels-forms-submission-api
- baseURL: https://{subdomain}.myclickfunnels.com/api/v2
  baseurl_source: declared
  description: Form Submission Answers
  name: ClickFunnels Forms::Submissions::Answer API
  phrasing_intents:
  - id: listFormsSubmissionsAnswers
    intent: List answers to a form submission
    question: What answers did a visitor give on a form submission?
  - id: createFormsSubmissionsAnswers
    intent: Add an answer to a form submission
    question: How do I add a new answer to a form submission?
  - id: getFormsSubmissionsAnswers
    intent: Get one answer on a form submission
    question: What does a single answer on a form submission say?
  - id: updateFormsSubmissionsAnswers
    intent: Update an answer on a form submission
    question: How do I correct an answer a visitor gave on a form?
  - id: removeFormsSubmissionsAnswers
    intent: Delete an answer from a form submission
    question: How do I remove an answer from a form submission?
  phrasing_ops: 5
  slug: clickfunnels-forms-submissions-answer-api
- baseURL: https://{subdomain}.myclickfunnels.com/api/v2
  baseurl_source: declared
  description: '> Presents submitted forms including the detailed data breakdown The `FormSubmission` resource is a log of all the form submissions that happened for a given workspace. You can retrieve the form submi'
  name: ClickFunnels Form Submission API
  phrasing_intents:
  - id: listFormSubmissions
    intent: List form submissions in a workspace
    question: How do I pull every form submission from a workspace?
  - id: getFormSubmissions
    intent: Get one form submission
    question: How do I look up a single form submission?
  phrasing_ops: 2
  slug: clickfunnels-formsubmission-api
- baseURL: https://{subdomain}.myclickfunnels.com/api/v2
  baseurl_source: declared
  description: '> Fulfillments allow fulfilling orders and managing shipments. Please refer to [our Fulfillments guide](https://developers.myclickfunnels.com/docs/fulfillments) for more information.'
  name: ClickFunnels Fulfillment API
  phrasing_intents:
  - id: listFulfillments
    intent: List order fulfillments
    question: Which orders have been fulfilled in my workspace?
  - id: createFulfillments
    intent: Fulfill an order
    question: How do I mark an order as fulfilled?
  - id: getFulfillments
    intent: Get a fulfillment
    question: What status is a particular fulfillment in?
  - id: updateFulfillments
    intent: Update a fulfillment
    question: Can I change the details of an existing fulfillment?
  - id: removeFulfillments
    intent: Delete a fulfillment
    question: Can I delete a fulfillment I recorded by mistake?
  - id: cancelFulfillments
    intent: Cancel a fulfilled fulfillment
    question: Can I cancel a fulfillment that was already fulfilled?
  phrasing_ops: 6
  slug: clickfunnels-fulfillment-api
- baseURL: https://{subdomain}.myclickfunnels.com/api/v2
  baseurl_source: declared
  description: Fulfillment Locations
  name: ClickFunnels Fulfillments::Location API
  phrasing_intents:
  - id: listFulfillmentsLocations
    intent: List fulfillment locations
    question: What fulfillment locations are set up for my workspace?
  - id: createFulfillmentsLocations
    intent: Create a fulfillment location
    question: How do I add a new fulfillment location?
  - id: getFulfillmentsLocations
    intent: Fetch a fulfillment location
    question: What are the details of one fulfillment location?
  - id: updateFulfillmentsLocations
    intent: Update a fulfillment location
    question: How do I change an existing fulfillment location?
  - id: removeFulfillmentsLocations
    intent: Remove a fulfillment location
    question: How do I delete a fulfillment location?
  phrasing_ops: 5
  slug: clickfunnels-fulfillments-location-api
- baseURL: https://{subdomain}.myclickfunnels.com/api/v2
  baseurl_source: declared
  description: '> The Funnel resource contains relevant metadata about funnels. Funnel-level analytics are available via the Fetch Funnel Stats endpoint (`GET /funnels/{funnel_id}/stats`); per-page analytics via the '
  name: ClickFunnels Funnel API
  phrasing_intents:
  - id: listFunnels
    intent: List funnels in a workspace
    question: Which funnels exist in my workspace?
  - id: createFunnel
    intent: Create a funnel
    question: How do I create a new funnel in a workspace?
  - id: getFunnels
    intent: Fetch a funnel
    question: How do I look up one funnel by id?
  - id: updateFunnels
    intent: Update a funnel's settings
    question: Can I change a funnel's path, favicon or domain?
  - id: destroyFunnels
    intent: Permanently delete an empty funnel
    question: Can I delete a funnel that still has pages in it?
  - id: archiveFunnels
    intent: Archive a funnel
    question: How do I archive a funnel so it stops getting traffic?
  - id: unarchiveFunnels
    intent: Restore an archived funnel
    question: Can I restore a funnel that was archived?
  - id: getFunnelStructure
    intent: Get a funnel's steps as a flat list
    question: How are the steps of a funnel laid out in order?
  phrasing_ops: 9
  slug: clickfunnels-funnel-api
- baseURL: https://{subdomain}.myclickfunnels.com/api/v2
  baseurl_source: declared
  description: '> Conditional split steps route contacts down a "matched" or "unmatched" branch based on a RefineFilter condition. Conditional split steps live inside a funnel''s workflow. Each step exposes a `conditi'
  name: ClickFunnels Funnels::Conditional Split Step API
  phrasing_intents:
  - id: listFunnelConditionalSplitSteps
    intent: List a funnel's conditional split steps
    question: What conditions and branches are set up in my funnel?
  - id: createFunnelConditionalSplitStep
    intent: Add a conditional split step to a funnel
    question: How do I send contacts down different funnel paths based on a filter?
  - id: getFunnelConditionalSplitStep
    intent: Get a funnel conditional split
    question: How is a specific conditional split step configured on a funnel?
  - id: updateFunnelConditionalSplitStep
    intent: Update a conditional split step
    question: How do I change the condition on an existing funnel split?
  - id: destroyFunnelConditionalSplitStep
    intent: Remove a conditional split step
    question: How do I delete a funnel split and keep the unmatched branch?
  phrasing_ops: 5
  slug: clickfunnels-funnels-conditionalsplitstep-api
- baseURL: https://{subdomain}.myclickfunnels.com/api/v2
  baseurl_source: declared
  description: '> Split test steps wrap an existing funnel page in a two-branch A/B split with configurable traffic weights. Split test steps live inside a funnel''s workflow. Each step exposes a 2-entry `variants` ar'
  name: ClickFunnels Funnels::Split Test Step API
  phrasing_intents:
  - id: listFunnelSplitTestSteps
    intent: List split test steps in a funnel
    question: What split tests are running on my funnel?
  - id: createFunnelSplitTestStep
    intent: Start a split test on a funnel page
    question: How do I split a funnel page into two variants?
  - id: getFunnelSplitTestStep
    intent: Get a split test step
    question: Which variants and weights does a split test step have?
  - id: updateFunnelSplitTestStep
    intent: Update a split test step's variants
    question: How do I attach a page to an empty split test branch?
  - id: destroyFunnelSplitTestStep
    intent: Remove a split test from a funnel
    question: How do I remove a split test from my funnel?
  phrasing_ops: 5
  slug: clickfunnels-funnels-splitteststep-api
- baseURL: https://{subdomain}.myclickfunnels.com/api/v2
  baseurl_source: declared
  description: '> Funnels::Tag are used to distinguish, segment and run additional automations on your funnels and the users who go through them.'
  name: ClickFunnels Funnels::Tag API
  phrasing_intents:
  - id: listFunnelsTags
    intent: List funnel tags
    question: What tags are assigned to funnels in my workspace?
  - id: createFunnelsTags
    intent: Create a funnel tag
    question: How do I create a new tag for funnel funnels?
  - id: getFunnelsTags
    intent: Fetch a funnel tag
    question: What name and settings does a funnel tag have?
  - id: updateFunnelsTags
    intent: Update a funnel tag
    question: How do I rename or edit an existing funnel tag?
  - id: removeFunnelsTags
    intent: Remove a funnel tag
    question: How do I delete a funnel tag I no longer use?
  phrasing_ops: 5
  slug: clickfunnels-funnels-tag-api
- baseURL: https://{subdomain}.myclickfunnels.com/api/v2
  baseurl_source: declared
  description: '> Images can be used in a variety of use cases. An image can be created or updated from a URL by defining the `upload_source_url` parameter. The response returns the hosted `url` and the Image `id`. F'
  name: ClickFunnels Image API
  phrasing_intents:
  - id: listImages
    intent: List images in a workspace
    question: What images are stored in my ClickFunnels workspace?
  - id: createImages
    intent: Upload an image to a workspace
    question: How do I upload a new image into a workspace?
  - id: getImages
    intent: Fetch an image
    question: How do I get the details of one image?
  - id: updateImages
    intent: Update an image
    question: How do I change an image's details?
  - id: removeImages
    intent: Delete an image
    question: How do I delete an image from a workspace?
  phrasing_ops: 5
  slug: clickfunnels-image-api
- baseURL: https://{subdomain}.myclickfunnels.com/api/v2
  baseurl_source: declared
  description: '> Orders describe a purchase made by a contact. Please refer to the [Orders Overview Guide](https://developers.myclickfunnels.com/docs/orders) for more information. See the [Orders Skill](https://acco'
  name: ClickFunnels Order API
  phrasing_intents:
  - id: listOrders
    intent: List orders in a workspace
    question: What orders have been placed in my workspace?
  - id: createOrders
    intent: Create an external order
    question: How do I import an order I paid for outside ClickFunnels?
  - id: getOrders
    intent: Fetch an order
    question: What are the details of a specific order?
  - id: updateOrders
    intent: Update an order
    question: Can I change the trial end date of an external order?
  - id: cancelOrder
    intent: Cancel a subscription order
    question: How do I cancel a subscription so the payment processor is notified?
  phrasing_ops: 5
  slug: clickfunnels-order-api
- baseURL: https://{subdomain}.myclickfunnels.com/api/v2
  baseurl_source: declared
  description: '> Order Applied Tags The Order Applied Tags APIs allow you to list, apply and remove tags associated with a specific order. To utilize this, first obtain the Tag IDs for all the Order Tags for your wo'
  name: ClickFunnels Orders::Applied Tag API
  phrasing_intents:
  - id: listOrdersAppliedTags
    intent: List tags applied to an order
    question: Which tags have been applied to a particular order?
  - id: createOrdersAppliedTags
    intent: Apply a tag to an order
    question: How do I tag an order with a custom label?
  - id: getOrdersAppliedTags
    intent: Fetch one applied tag on an order
    question: What does a specific applied tag on an order contain?
  - id: removeOrdersAppliedTags
    intent: Remove a tag from an order
    question: How do I untag an order by deleting an applied tag?
  phrasing_ops: 4
  slug: clickfunnels-orders-appliedtag-api
- baseURL: https://{subdomain}.myclickfunnels.com/api/v2
  baseurl_source: declared
  description: '> Invoices track payments for orders. Order Invoices are the invoices issued against Orders. For more information please consult our [Orders Overview guide](https://developers.myclickfunnels.com/docs/'
  name: ClickFunnels Orders::Invoice API
  phrasing_intents:
  - id: listOrdersInvoices
    intent: List invoices for an order
    question: What invoices have been issued against a particular order?
  - id: createOrdersInvoices
    intent: Create an invoice for an external order
    question: How do I add an invoice to an order I process payments for outside ClickFunnels?
  - id: getOrdersInvoices
    intent: Fetch an order invoice
    question: How do I look up one invoice on an order?
  - id: updateOrdersInvoices
    intent: Update an invoice on an external order
    question: Can I change the amount or due date on an invoice for an external order?
  - id: abandonOrdersInvoices
    intent: Abandon an unpaid order invoice
    question: How do I stop the dunning retries on an unpaid invoice?
  - id: listWorkspaceOrdersInvoices
    intent: List all invoices in a workspace
    question: Which invoices exist across my whole workspace?
  phrasing_ops: 6
  slug: clickfunnels-orders-invoice-api
- baseURL: https://{subdomain}.myclickfunnels.com/api/v2
  baseurl_source: declared
  description: '> Restocks make it possible to restock in case a priorly issued fulfillment is not going to be fulfilled. If a customer pays for an invoice that will not get fulfilled (e.g. the invoice may have been '
  name: ClickFunnels Orders::Invoices::Restock API
  phrasing_intents:
  - id: listRestocks
    intent: List restock requests for an order invoice
    question: What restock requests have been filed for an order invoice?
  - id: getRestock
    intent: Fetch a restock request
    question: How do I look up one restock request?
  phrasing_ops: 2
  slug: clickfunnels-orders-invoices-restock-api
- baseURL: https://{subdomain}.myclickfunnels.com/api/v2
  baseurl_source: declared
  description: '> Preview and commit variant/price changes on existing subscription line items. A self-serve flow for switching the variant or price on a subscription line item. The surface has three endpoints — disc'
  name: ClickFunnels Orders::Line Items::Change API
  phrasing_intents:
  - id: previewOrdersLineItemsChange
    intent: Preview a subscription line item change
    question: How much will a customer pay next if I change their subscription line item?
  - id: performOrdersLineItemsChange
    intent: Change a subscription line item's variant or price
    question: How do I commit a variant or price change to a subscription line item?
  phrasing_ops: 2
  slug: clickfunnels-orders-lineitems-change-api
- baseURL: https://{subdomain}.myclickfunnels.com/api/v2
  baseurl_source: declared
  description: '> Order Tags Order Tags are unique to each workspace, allowing for customized organization of your orders. Once created, these tags can be applied to any order within the same workspace. This API allo'
  name: ClickFunnels Orders::Tag API
  phrasing_intents:
  - id: listOrdersTags
    intent: List order tags
    question: What order tags exist in my workspace?
  - id: createOrdersTags
    intent: Create an order tag
    question: How do I add a new tag to categorize orders?
  - id: getOrdersTags
    intent: Fetch an order tag
    question: What name and ID does a specific order tag have?
  - id: updateOrdersTags
    intent: Update an order tag
    question: How do I rename an existing order tag?
  - id: removeOrdersTags
    intent: Delete an order tag
    question: How do I remove an order tag I no longer use?
  phrasing_ops: 5
  slug: clickfunnels-orders-tag-api
- baseURL: https://{subdomain}.myclickfunnels.com/api/v2
  baseurl_source: declared
  description: Order Transactions
  name: ClickFunnels Orders::Transaction API
  phrasing_intents:
  - id: listOrdersTransactions
    intent: List a subscription order's transactions
    question: What transactions have been recorded against a subscription order?
  - id: getOrdersTransactions
    intent: Retrieve an order transaction
    question: How do I look up one transaction on an order?
  - id: refundOrdersTransactions
    intent: Refund an order transaction
    question: How do I refund a charge through the in-app refund path?
  phrasing_ops: 3
  slug: clickfunnels-orders-transaction-api
- baseURL: https://{subdomain}.myclickfunnels.com/api/v2
  baseurl_source: declared
  description: '> Page offers extra information about ClickFunnels pages, like those that are part of funnels. It''s the main element that the user modifies when editing a Page in the ClickFunnels editor. You can also'
  name: ClickFunnels Page API
  phrasing_intents:
  - id: listPages
    intent: List pages in a workspace
    question: What pages are in my workspace?
  - id: createPage
    intent: Create an internal landing page
    question: How do I create a standalone landing page in a workspace?
  - id: createExternalPage
    intent: Create an externally hosted page
    question: How do I register a page hosted on my own domain?
  - id: createCustomHtmlPage
    intent: Create a custom HTML page
    question: How do I serve my own HTML document as a funnel step?
  - id: getPages
    intent: Fetch a page
    question: What are the details of a page?
  - id: updatePages
    intent: Update a page
    question: How do I change the content of an existing page?
  - id: deletePage
    intent: Delete a page
    question: How do I delete a page?
  - id: getPageCustomHtml
    intent: Get a custom HTML page's body
    question: How do I read the HTML source of a custom HTML page?
  phrasing_ops: 10
  slug: clickfunnels-page-api
- baseURL: https://{subdomain}.myclickfunnels.com/api/v2
  baseurl_source: declared
  description: '> Products can be used to create and edit sellable goods. Products have a few boolean attributes including `archived`, `visible_in_store`, and `visible_in_customer_center`. Products that are not `arch'
  name: ClickFunnels Product API
  phrasing_intents:
  - id: listProducts
    intent: List products in a workspace
    question: What products are in my workspace?
  - id: createProducts
    intent: Create a product
    question: How do I add a new product to a workspace?
  - id: getProducts
    intent: Get a product
    question: How do I look up one product by ID?
  - id: updateProducts
    intent: Update a product
    question: How do I edit an existing product?
  - id: archiveProducts
    intent: Archive a product
    question: How do I archive a product that's not live?
  - id: unarchiveProducts
    intent: Unarchive a product
    question: How do I bring an archived product back?
  phrasing_ops: 6
  slug: clickfunnels-product-api
- baseURL: https://{subdomain}.myclickfunnels.com/api/v2
  baseurl_source: declared
  description: Product Collections
  name: ClickFunnels Products::Collection API
  phrasing_intents:
  - id: listProductsCollections
    intent: List product collections
    question: What product collections exist in my workspace?
  - id: createProductsCollections
    intent: Create a product collection
    question: How do I group products into a collection?
  - id: getProductsCollections
    intent: Fetch a product collection
    question: What are the details of one product collection?
  - id: updateProductsCollections
    intent: Update a product collection
    question: How do I rename or edit a product collection?
  phrasing_ops: 4
  slug: clickfunnels-products-collection-api
- baseURL: https://{subdomain}.myclickfunnels.com/api/v2
  baseurl_source: declared
  description: Product Prices
  name: ClickFunnels Products::Price API
  phrasing_intents:
  - id: listProductsPrices
    intent: List the prices of a product
    question: What prices are available for a product?
  - id: getProductsPrices
    intent: Get a product price
    question: How do I look up one price?
  - id: updateProductsPrices
    intent: Update a product price
    question: Can I change an existing price?
  - id: createProductsPrices
    intent: Create a price for a variant
    question: How do I add a new price to a product variant?
  phrasing_ops: 4
  slug: clickfunnels-products-price-api
- baseURL: https://{subdomain}.myclickfunnels.com/api/v2
  baseurl_source: declared
  description: '> Allowed variant/price upgrade and downgrade targets for a source price. Merchant-configured rows define which variant + price combinations a subscription using a given source price may switch to. Th'
  name: ClickFunnels Products::Prices::Change Option API
  phrasing_intents:
  - id: listProductsPricesChangeOptions
    intent: List upgrade and downgrade options for a price
    question: Which plan variants can a customer switch to from a given price?
  phrasing_ops: 1
  slug: clickfunnels-products-prices-changeoption-api
- baseURL: https://{subdomain}.myclickfunnels.com/api/v2
  baseurl_source: declared
  description: Product Tags
  name: ClickFunnels Products::Tag API
  phrasing_intents:
  - id: listProductsTags
    intent: List tags on a product
    question: What tags are attached to a product?
  - id: createProductsTags
    intent: Add a tag to a product
    question: How do I tag a product?
  - id: getProductsTags
    intent: Get a product tag
    question: What is a specific tag on a product?
  - id: updateProductsTags
    intent: Update a product tag
    question: How do I rename a tag on a product?
  - id: removeProductsTags
    intent: Delete a product tag
    question: How do I remove a tag from a product?
  phrasing_ops: 5
  slug: clickfunnels-products-tag-api
- baseURL: https://{subdomain}.myclickfunnels.com/api/v2
  baseurl_source: declared
  description: '> Product variants If there are multiple variants of a product (like when a T-shirt can come in many sizes or colors), then these should be created as `Products::Variant` records related to the `Produ'
  name: ClickFunnels Products::Variant API
  phrasing_intents:
  - id: listProductsVariants
    intent: List a product's variants
    question: What variants exist for a product?
  - id: createProductsVariants
    intent: Create a variant for a product
    question: How do I add a new variant to a product?
  - id: getProductsVariants
    intent: Get a product variant
    question: How do I look up one variant of a product?
  - id: updateProductsVariants
    intent: Update a product variant
    question: How do I change the price of an existing variant?
  phrasing_ops: 4
  slug: clickfunnels-products-variant-api
- baseURL: https://{subdomain}.myclickfunnels.com/api/v2
  baseurl_source: declared
  description: '> Reusable audience filters that scope contacts for conditional splits, email broadcasts, workflow branches, and other ClickFunnels surfaces. A RefineFilter stores a named, conjunctive set of criteria'
  name: ClickFunnels Refine Filter API
  phrasing_intents:
  - id: listWorkspaceRefineFilters
    intent: List saved refine filters in a workspace
    question: Which saved filters exist in my workspace?
  - id: createWorkspaceRefineFilter
    intent: Create a saved refine filter
    question: How do I save a filter for contacts so I can reuse it?
  - id: getRefineFilter
    intent: Fetch a saved refine filter
    question: What criteria does a saved filter use?
  - id: updateRefineFilter
    intent: Update a saved refine filter
    question: Can I change the criteria of an existing filter?
  - id: destroyRefineFilter
    intent: Delete a saved refine filter
    question: How do I delete a filter I no longer use?
  phrasing_ops: 5
  slug: clickfunnels-refinefilter-api
- baseURL: https://{subdomain}.myclickfunnels.com/api/v2
  baseurl_source: declared
  description: Sales Opportunity Notes
  name: ClickFunnels Sales::Opportunities::Note API
  phrasing_intents:
  - id: listSalesOpportunitiesNotes
    intent: List notes on a sales opportunity
    question: What notes have been added to a sales opportunity?
  - id: createSalesOpportunitiesNotes
    intent: Add a note to a sales opportunity
    question: How do I add a note to a sales opportunity?
  - id: getSalesOpportunitiesNotes
    intent: Fetch a sales opportunity note
    question: What does a specific note on a sales opportunity say?
  - id: updateSalesOpportunitiesNotes
    intent: Update a sales opportunity note
    question: How do I edit a note on a sales opportunity?
  - id: removeSalesOpportunitiesNotes
    intent: Delete a sales opportunity note
    question: How do I delete a note from a sales opportunity?
  phrasing_ops: 5
  slug: clickfunnels-sales-opportunities-note-api
- baseURL: https://{subdomain}.myclickfunnels.com/api/v2
  baseurl_source: declared
  description: '> Sales Opportunities Sales Opportunities are initially created in a specific stage of a Pipeline and can be moved between different stages within that Pipeline. Each Sales Opportunity requires a name'
  name: ClickFunnels Sales::Opportunity API
  phrasing_intents:
  - id: listSalesOpportunities
    intent: List sales opportunities
    question: What sales opportunities exist in my workspace?
  - id: createSalesOpportunities
    intent: Create a sales opportunity
    question: How do I add a new sales opportunity?
  - id: getSalesOpportunities
    intent: Get a sales opportunity
    question: What are the details of one sales opportunity?
  - id: updateSalesOpportunities
    intent: Update a sales opportunity
    question: How do I change the stage or value of an existing opportunity?
  - id: removeSalesOpportunities
    intent: Delete a sales opportunity
    question: How do I remove a sales opportunity?
  phrasing_ops: 5
  slug: clickfunnels-sales-opportunity-api
- baseURL: https://{subdomain}.myclickfunnels.com/api/v2
  baseurl_source: declared
  description: '> Sales Pipelines Pipelines allow you to organize, track and advance Opportunies between different Stages. A Pipeline consists of multiple Stages. When creating a Pipeline, you must specify one or mor'
  name: ClickFunnels Sales::Pipeline API
  phrasing_intents:
  - id: listSalesPipelines
    intent: List sales pipelines in a workspace
    question: What sales pipelines exist in my workspace?
  - id: createSalesPipelines
    intent: Create a sales pipeline
    question: How do I add a new sales pipeline to a workspace?
  - id: getSalesPipelines
    intent: Fetch a sales pipeline
    question: What stages does a particular pipeline have?
  - id: updateSalesPipelines
    intent: Update a sales pipeline
    question: Can I rename a pipeline or change its stages?
  - id: removeSalesPipelines
    intent: Delete a sales pipeline and its stages
    question: How do I delete a pipeline that still has opportunities in it?
  phrasing_ops: 5
  slug: clickfunnels-sales-pipeline-api
- baseURL: https://{subdomain}.myclickfunnels.com/api/v2
  baseurl_source: declared
  description: '> Sales Pipeline Stages Stages belong to a Pipeline, and allow you to track and advance Opportunities. You can re-order Stages in a Pipeline by updating the `sort_order` attribute of a Stage, giving t'
  name: ClickFunnels Sales::Pipelines::Stage API
  phrasing_intents:
  - id: listSalesPipelinesStages
    intent: List stages of a sales pipeline
    question: What stages are in my sales pipeline?
  - id: createSalesPipelinesStages
    intent: Add a stage to a sales pipeline
    question: How do I add a new stage to a sales pipeline?
  - id: getSalesPipelinesStages
    intent: Fetch a sales pipeline stage
    question: What are the details of one stage in a pipeline?
  - id: updateSalesPipelinesStages
    intent: Update a sales pipeline stage
    question: How do I rename or edit a stage in a sales pipeline?
  - id: removeSalesPipelinesStages
    intent: Remove a sales pipeline stage
    question: How do I delete a stage from a sales pipeline?
  phrasing_ops: 5
  slug: clickfunnels-sales-pipelines-stage-api
- baseURL: https://{subdomain}.myclickfunnels.com/api/v2
  baseurl_source: declared
  description: Shipping LocationGroup
  name: ClickFunnels Shipping::Location Group API
  phrasing_intents:
  - id: listShippingLocationGroups
    intent: List shipping location groups
    question: Which shipping location groups are set up for a profile?
  - id: getShippingLocationGroups
    intent: Fetch a shipping location group
    question: How do I look up one shipping location group by ID?
  phrasing_ops: 2
  slug: clickfunnels-shipping-locationgroup-api
- baseURL: https://{subdomain}.myclickfunnels.com/api/v2
  baseurl_source: declared
  description: Shipping Package
  name: ClickFunnels Shipping::Package API
  phrasing_intents:
  - id: listShippingPackages
    intent: List shipping packages
    question: What shipping packages are set up in my workspace?
  - id: createShippingPackages
    intent: Create a shipping package
    question: How do I add a new shipping package to a workspace?
  - id: getShippingPackages
    intent: Get a shipping package
    question: How do I look up one shipping package by ID?
  - id: updateShippingPackages
    intent: Update a shipping package
    question: How do I change an existing shipping package?
  - id: removeShippingPackages
    intent: Delete a shipping package
    question: How do I delete a shipping package?
  phrasing_ops: 5
  slug: clickfunnels-shipping-package-api
- baseURL: https://{subdomain}.myclickfunnels.com/api/v2
  baseurl_source: declared
  description: Shipping Profile
  name: ClickFunnels Shipping::Profile API
  phrasing_intents:
  - id: listShippingProfiles
    intent: List shipping profiles
    question: What shipping profiles are set up for my workspace?
  - id: createShippingProfiles
    intent: Create a shipping profile
    question: How do I add a new shipping profile to a workspace?
  - id: getShippingProfiles
    intent: Get a shipping profile
    question: How do I look up one shipping profile by ID?
  - id: updateShippingProfiles
    intent: Update a shipping profile
    question: Can I change the rates on an existing shipping profile?
  - id: removeShippingProfiles
    intent: Delete a shipping profile
    question: How do I delete a shipping profile I no longer use?
  phrasing_ops: 5
  slug: clickfunnels-shipping-profile-api
- baseURL: https://{subdomain}.myclickfunnels.com/api/v2
  baseurl_source: declared
  description: Shipping Rate
  name: ClickFunnels Shipping::Rate API
  phrasing_intents:
  - id: listShippingRates
    intent: List shipping rates for a zone
    question: What shipping rates are set up for a zone?
  - id: createShippingRates
    intent: Add a shipping rate to a zone
    question: How do I add a new shipping rate to a zone?
  - id: getShippingRates
    intent: Fetch a shipping rate
    question: How do I look up one shipping rate?
  - id: updateShippingRates
    intent: Update a shipping rate
    question: How do I change an existing shipping rate?
  - id: removeShippingRates
    intent: Delete a shipping rate
    question: How do I delete a shipping rate from a zone?
  phrasing_ops: 5
  slug: clickfunnels-shipping-rate-api
- baseURL: https://{subdomain}.myclickfunnels.com/api/v2
  baseurl_source: declared
  description: Shipping Rate Names
  name: ClickFunnels Shipping::Rates::Name API
  phrasing_intents:
  - id: listShippingRatesNames
    intent: List names of shipping rates
    question: What rate names are defined for my shipping profiles?
  - id: createShippingRatesNames
    intent: Add a shipping rate name
    question: How do I add a new name to a shipping profile's rate list?
  - id: getShippingRatesNames
    intent: Fetch a shipping rate name
    question: What are the details of one shipping rate name?
  - id: updateShippingRatesNames
    intent: Update a shipping rate name
    question: Can I rename a shipping rate name?
  - id: removeShippingRatesNames
    intent: Delete a shipping rate name
    question: How do I remove a rate name from a shipping profile?
  phrasing_ops: 5
  slug: clickfunnels-shipping-rates-name-api
- baseURL: https://{subdomain}.myclickfunnels.com/api/v2
  baseurl_source: declared
  description: Shipping Zone
  name: ClickFunnels Shipping::Zone API
  phrasing_intents:
  - id: listShippingZones
    intent: List zones in a location group
    question: Which zones are in a shipping location group?
  - id: createShippingZones
    intent: Add a zone to a location group
    question: How do I add a new zone to a shipping location group?
  - id: getShippingZones
    intent: Fetch a shipping zone
    question: What are the details of one shipping zone?
  - id: updateShippingZones
    intent: Update a shipping zone
    question: How do I change an existing zone in a location group?
  - id: removeShippingZones
    intent: Delete a shipping zone
    question: How do I delete a zone from a location group?
  phrasing_ops: 5
  slug: clickfunnels-shipping-zone-api
- baseURL: https://{subdomain}.myclickfunnels.com/api/v2
  baseurl_source: declared
  description: '> Sites represent a workspace''s website configuration containing global code settings.'
  name: ClickFunnels Site API
  phrasing_intents:
  - id: getSite
    intent: Get a workspace's site settings
    question: What global code settings apply to all pages and funnels in a workspace?
  - id: updateSite
    intent: Update a workspace's site settings
    question: How do I inject custom code into a workspace's head or footer?
  phrasing_ops: 2
  slug: clickfunnels-site-api
- baseURL: https://{subdomain}.myclickfunnels.com/api/v2
  baseurl_source: declared
  description: '> Stores'
  name: ClickFunnels Store API
  phrasing_intents:
  - id: listStores
    intent: List stores in a workspace
    question: Which stores exist in my ClickFunnels workspace?
  - id: createStores
    intent: Create a store
    question: How do I create a new store?
  - id: getStores
    intent: Fetch a store
    question: How do I look up one store by ID?
  - id: updateStores
    intent: Update a store
    question: How do I change a store's details?
  - id: removeStores
    intent: Delete a store
    question: How do I delete a store?
  phrasing_ops: 5
  slug: clickfunnels-store-api
- baseURL: https://{subdomain}.myclickfunnels.com/api/v2
  baseurl_source: declared
  description: '> Styles determine some CSS specifics for a theme.'
  name: ClickFunnels Style API
  phrasing_intents:
  - id: listStyles
    intent: List styles in a workspace
    question: What styles are available in my workspace?
  phrasing_ops: 1
  slug: clickfunnels-style-api
- baseURL: https://{subdomain}.myclickfunnels.com/api/v2
  baseurl_source: declared
  description: Teams
  name: ClickFunnels Team API
  phrasing_intents:
  - id: listTeams
    intent: List teams in the account
    question: Which teams exist in my ClickFunnels account?
  - id: fetchTeam
    intent: Get one team
    question: How do I look up a single team by ID?
  - id: updateTeam
    intent: Update a team
    question: Can I rename or edit a team's details?
  phrasing_ops: 3
  slug: clickfunnels-team-api
- baseURL: https://{subdomain}.myclickfunnels.com/api/v2
  baseurl_source: declared
  description: '> Themes determine the look of the user-facing ClickFunnels pages. A theme bundles the relevant site pages, like home page, storefront, course pages, etc.'
  name: ClickFunnels Theme API
  phrasing_intents:
  - id: listThemes
    intent: List themes in a workspace
    question: Which themes are available in my workspace?
  - id: getThemes
    intent: Get a theme
    question: How do I fetch one theme by its ID?
  - id: updateThemes
    intent: Update a theme
    question: Can I change the settings of an existing theme?
  - id: set_defaultThemes
    intent: Set a theme as the default
    question: How do I make a theme the default for my workspace?
  phrasing_ops: 4
  slug: clickfunnels-theme-api
- baseURL: https://{subdomain}.myclickfunnels.com/api/v2
  baseurl_source: declared
  description: Users
  name: ClickFunnels User API
  phrasing_intents:
  - id: listUsers
    intent: List users on the account
    question: Which users are on my ClickFunnels account?
  - id: fetchUser
    intent: Get a user
    question: How do I look up one user by ID?
  - id: fetchMyUser
    intent: Get the authenticated user
    question: How do I find out who I am logged in as?
  phrasing_ops: 3
  slug: clickfunnels-user-api
- baseURL: https://{subdomain}.myclickfunnels.com/api/v2
  baseurl_source: declared
  description: Webhook Outgoing Endpoints
  name: ClickFunnels Webhooks::Outgoing::Endpoint API
  phrasing_intents:
  - id: listWebhooksOutgoingEndpoints
    intent: List outgoing webhook endpoints
    question: Which outgoing webhook endpoints are configured in my workspace?
  - id: createWebhooksOutgoingEndpoints
    intent: Add an outgoing webhook endpoint
    question: How do I send events from my workspace to an external URL?
  - id: getWebhooksOutgoingEndpoints
    intent: Fetch an outgoing webhook endpoint
    question: What URL and settings does one outgoing webhook endpoint use?
  - id: updateWebhooksOutgoingEndpoints
    intent: Update an outgoing webhook endpoint
    question: How do I change the URL of an existing outgoing webhook endpoint?
  - id: removeWebhooksOutgoingEndpoints
    intent: Delete an outgoing webhook endpoint
    question: How do I stop sending events to a webhook URL?
  phrasing_ops: 5
  slug: clickfunnels-webhooks-outgoing-endpoint-api
- baseURL: https://{subdomain}.myclickfunnels.com/api/v2
  baseurl_source: declared
  description: Webhooks Outgoing Events
  name: ClickFunnels Webhooks::Outgoing::Event API
  phrasing_intents:
  - id: listWebhooksOutgoingEvents
    intent: List outgoing webhook events
    question: Which outgoing webhook events has my workspace sent?
  - id: getWebhooksOutgoingEvents
    intent: Fetch an outgoing webhook event
    question: What payload did a specific outgoing webhook event send?
  phrasing_ops: 2
  slug: clickfunnels-webhooks-outgoing-event-api
- baseURL: https://{subdomain}.myclickfunnels.com/api/v2
  baseurl_source: declared
  description: The authoritative catalog of webhook event types available for subscription. Use this endpoint to discover the exact string keys to supply in `event_type_ids` when creating or updating a webhook endpo
  name: ClickFunnels Webhooks::Outgoing::Event Type API
  phrasing_intents:
  - id: listWebhooksOutgoingEventTypes
    intent: List webhook event types
    question: What event type IDs can I subscribe a webhook endpoint to?
  phrasing_ops: 1
  slug: clickfunnels-webhooks-outgoing-eventtype-api
- baseURL: https://{subdomain}.myclickfunnels.com/api/v2
  baseurl_source: declared
  description: Standalone automation workflows that enroll contacts and execute a sequence of action steps (send email, apply tag, delay, split, etc.). A workflow is either `draft` (no active triggers), `live` (enab
  name: ClickFunnels Workflow API
  phrasing_intents:
  - id: listWorkflows
    intent: List a workspace's workflows
    question: Which automation workflows exist in my workspace?
  - id: createWorkflow
    intent: Create a new workflow
    question: How do I create a new automation workflow?
  - id: getWorkflow
    intent: Fetch a workflow
    question: What is the name and state of a workflow?
  - id: updateWorkflow
    intent: Rename or archive a workflow
    question: Can I rename a workflow?
  - id: deleteWorkflow
    intent: Delete a workflow
    question: How do I permanently delete a workflow?
  - id: getWorkflowStructure
    intent: Get a workflow's full structure
    question: What triggers and steps make up a workflow?
  - id: enableWorkflow
    intent: Enable a workflow
    question: How do I make a draft workflow live?
  - id: disableWorkflow
    intent: Disable a workflow
    question: How do I stop a workflow from starting new runs?
  phrasing_ops: 8
  slug: clickfunnels-workflow-api
- baseURL: https://{subdomain}.myclickfunnels.com/api/v2
  baseurl_source: declared
  description: 'Execution records tracking a contact''s progress through a workflow. Status is derived: `active`, `paused`, `completed`, or `canceled`. Runs can be listed/filtered or manually created to enroll a conta'
  name: ClickFunnels Workflows::Run API
  phrasing_intents:
  - id: listWorkflowRuns
    intent: List a workflow's automation runs
    question: Which contacts have run a workflow automation?
  - id: createWorkflowRun
    intent: Enroll a contact into a workflow
    question: How do I start a workflow run for a contact?
  - id: getWorkflowRun
    intent: Get a workflow run
    question: What is the status of a workflow run?
  phrasing_ops: 3
  slug: clickfunnels-workflows-run-api
- baseURL: https://{subdomain}.myclickfunnels.com/api/v2
  baseurl_source: declared
  description: 'Action and split steps within a workflow. The step `type` (e.g. `send_email_step`, `delay_step`, `conditional_split_step`) is conveyed via the `step_type_settings` map — the single key in that map is '
  name: ClickFunnels Workflows::Step API
  phrasing_intents:
  - id: listWorkflowSteps
    intent: List the steps of a workflow
    question: What steps are in my workflow, in the order they run?
  - id: createWorkflowStep
    intent: Add a step to a workflow
    question: How do I add a new step to a workflow?
  - id: getWorkflowStep
    intent: Fetch a workflow step
    question: What type and settings does a particular workflow step have?
  - id: updateWorkflowStep
    intent: Update a workflow step
    question: Can I rename a step or change its settings?
  - id: deleteWorkflowStep
    intent: Delete a workflow step
    question: How do I remove a step from a workflow?
  - id: getWorkflowStepStats
    intent: Get stats for a workflow step
    question: How many contacts are at a step right now?
  phrasing_ops: 6
  slug: clickfunnels-workflows-step-api
- baseURL: https://{subdomain}.myclickfunnels.com/api/v2
  baseurl_source: declared
  description: 'Triggers attached to a workflow. Each trigger specifies an `event_type_key` (e.g. `$contact.tag_applied`) and optional condition FK ids that narrow which events fire the trigger. See [Triggers](https:'
  name: ClickFunnels Workflows::Trigger API
  phrasing_intents:
  - id: listWorkflowTriggers
    intent: List a workflow's triggers
    question: What triggers are attached to a workflow?
  - id: createWorkflowTrigger
    intent: Add a trigger to a workflow
    question: How do I add a new trigger to a workflow?
  - id: getWorkflowTrigger
    intent: Fetch a workflow trigger
    question: Can I look up one trigger on a workflow?
  - id: updateWorkflowTrigger
    intent: Update a workflow trigger
    question: Can I change the event type or conditions of an existing trigger?
  - id: deleteWorkflowTrigger
    intent: Delete a workflow trigger
    question: How do I remove a trigger from a workflow?
  phrasing_ops: 5
  slug: clickfunnels-workflows-trigger-api
- baseURL: https://{subdomain}.myclickfunnels.com/api/v2
  baseurl_source: declared
  description: Workspace
  name: ClickFunnels Workspace API
  phrasing_intents:
  - id: listWorkspaces
    intent: List workspaces in a team
    question: Which workspaces belong to my team?
  - id: getWorkspaces
    intent: Get a workspace
    question: How do I look up one workspace by ID?
  - id: updateWorkspaces
    intent: Update a workspace
    question: Can I rename a workspace or change its settings?
  - id: getWorkspaceStats
    intent: Get aggregated stats for a workspace
    question: How many contacts are in a workspace?
  phrasing_ops: 4
  slug: clickfunnels-workspace-api
- baseURL: https://{subdomain}.myclickfunnels.com/api/v2
  baseurl_source: declared
  description: Contact Activity Event reads, excluding MessageHub conversations.
  name: ClickFunnels Contacts::Event API
  phrasing_intents:
  - id: listContactsEvents
    intent: List a contact's activity events
    question: What has a contact done on my funnel recently?
  - id: getContactsEvents
    intent: Get a contact event
    question: What happened in one specific event on a contact's activity tab?
  phrasing_ops: 2
  slug: clickfunnels-contacts-event-api
- baseURL: https://{subdomain}.myclickfunnels.com/api/v2
  baseurl_source: declared
  description: Notes in a contact's Activity tab, with full CRUD.
  name: ClickFunnels Contacts::Events::Note API
  phrasing_intents:
  - id: listContactsEventsNotes
    intent: List a contact's activity notes
    question: What notes have been added to a contact's activity tab?
  - id: createContactsEventsNotes
    intent: Record a note on a contact's activity tab
    question: How do I leave a note on a contact's activity history?
  - id: getContactsEventsNotes
    intent: Fetch a contact activity note
    question: Who wrote a particular activity note and when?
  - id: updateContactsEventsNotes
    intent: Edit an existing contact activity note
    question: Can I change the text of an activity note on a contact?
  - id: removeContactsEventsNotes
    intent: Delete a contact activity note
    question: Can I permanently remove a note from a contact's activity tab?
  phrasing_ops: 5
  slug: clickfunnels-contacts-events-note-api
- baseURL: https://{subdomain}.myclickfunnels.com/api/v2
  baseurl_source: declared
  description: Read-only contact subscription-change history.
  name: ClickFunnels Contacts::Subscription Change API
  phrasing_intents:
  - id: listContactsSubscriptionChanges
    intent: List a contact's subscription change history
    question: What changes has a contact's subscription gone through over time?
  - id: getContactsSubscriptionChanges
    intent: Fetch one contact subscription change
    question: Who changed a contact's subscription and when?
  phrasing_ops: 2
  slug: clickfunnels-contacts-subscriptionchange-api
- baseURL: https://{subdomain}.myclickfunnels.com/api/v2
  baseurl_source: declared
  description: Contact topic opt-outs and consent-based resubscription.
  name: ClickFunnels Contacts::Unsubscribed Topic API
  phrasing_intents:
  - id: listContactsUnsubscribedTopics
    intent: List a contact's topic opt-outs
    question: Which topics has a particular contact opted out of?
  - id: createContactsUnsubscribedTopics
    intent: Opt a contact out of a topic
    question: How do I stop a contact from receiving emails about a specific topic?
  - id: listWorkspaceContactsUnsubscribedTopics
    intent: List contact topic opt-outs across a workspace
    question: Which topics has each contact unsubscribed from across my workspace?
  - id: getContactsUnsubscribedTopics
    intent: Fetch one contact topic opt-out
    question: What does a single contact topic opt-out record contain?
  - id: removeContactsUnsubscribedTopics
    intent: Resubscribe a contact to a topic
    question: How do I resubscribe a contact to a topic they opted out of?
  phrasing_ops: 5
  slug: clickfunnels-contacts-unsubscribedtopic-api
- baseURL: https://{subdomain}.myclickfunnels.com/api/v2
  baseurl_source: declared
  description: '> Duplicate a funnel asynchronously in its current workspace and poll the action for the copied funnel ID. Each action creates a new copy. See the [Funnels Skill](https://accounts.myclickfunnels.com/.'
  name: ClickFunnels Funnels::Clone Action API
  phrasing_intents:
  - id: listFunnelsCloneActions
    intent: List a funnel's duplicate attempts
    question: Which duplicate attempts have been made of a funnel?
  - id: createFunnelsCloneActions
    intent: Duplicate a funnel asynchronously
    question: How do I make a copy of a funnel?
  - id: getFunnelsCloneActions
    intent: Check a funnel duplicate attempt
    question: Has my funnel duplicate finished?
  phrasing_ops: 3
  slug: clickfunnels-funnels-cloneaction-api
- baseURL: https://{subdomain}.myclickfunnels.com/api/v2
  baseurl_source: declared
  description: Named contact audiences.
  name: ClickFunnels Segment API
  phrasing_intents:
  - id: listSegments
    intent: List contact segments
    question: Which contact segments exist in my workspace?
  - id: createSegments
    intent: Create a contact segment
    question: How do I create a contact segment from a saved filter?
  - id: getSegments
    intent: Fetch a contact segment
    question: What filter does a given segment use?
  - id: updateSegments
    intent: Update a contact segment
    question: Can I rename an existing segment?
  - id: removeSegments
    intent: Delete a contact segment
    question: How do I delete a segment without losing its filter?
  phrasing_ops: 5
  slug: clickfunnels-segment-api
- baseURL: https://{subdomain}.myclickfunnels.com/api/v2
  baseurl_source: declared
  description: Branded short links and tracked click statistics.
  name: ClickFunnels URL Redirect API
  phrasing_intents:
  - id: listUrlRedirects
    intent: List short links
    question: Which short links exist in my workspace?
  - id: createUrlRedirects
    intent: Create a short link
    question: How do I create a short link for a landing page?
  - id: getUrlRedirects
    intent: Fetch a short link
    question: What destination does a short link point to?
  - id: updateUrlRedirects
    intent: Update a short link
    question: Can I change the destination of an existing short link?
  - id: removeUrlRedirects
    intent: Delete a short link
    question: How do I delete a short link?
  - id: getUrlRedirectAvailability
    intent: Check if a short link path is free
    question: Is a short link path already taken?
  - id: getUrlRedirectStats
    intent: Get a short link's click stats
    question: How many clicks has a short link received?
  phrasing_ops: 7
  slug: clickfunnels-urlredirect-api
- baseURL: https://{subdomain}.myclickfunnels.com/api/v2
  baseurl_source: declared
  description: Endpoints that receive purchases from external commerce providers and turn them into ClickFunnels orders.
  name: ClickFunnels Webhooks::Incoming::External Purchase Endpoint API
  phrasing_intents:
  - id: listWebhooksIncomingExternalPurchaseEndpoints
    intent: List incoming purchase endpoints
    question: Which endpoints receive purchases from external commerce providers in my workspace?
  - id: createWebhooksIncomingExternalPurchaseEndpoints
    intent: Create an external purchase endpoint
    question: How do I receive purchases from an external commerce provider?
  - id: getWebhooksIncomingExternalPurchaseEndpoints
    intent: Fetch an external purchase endpoint
    question: What signing secret does an external purchase endpoint have?
  - id: updateWebhooksIncomingExternalPurchaseEndpoints
    intent: Update an external purchase endpoint
    question: Can I change the name or email suppression of an external purchase endpoint?
  - id: removeWebhooksIncomingExternalPurchaseEndpoints
    intent: Delete a purchase endpoint
    question: How do I delete an incoming purchase endpoint that has no event history?
  phrasing_ops: 5
  slug: clickfunnels-webhooks-incoming-externalpurchaseendpoint-api
- baseURL: https://{subdomain}.myclickfunnels.com/api/v2
  baseurl_source: declared
  description: Raw deliveries received by incoming external purchase endpoints and their processing outcomes.
  name: ClickFunnels Webhooks::Incoming::External Purchase Event API
  phrasing_intents:
  - id: listWebhooksIncomingExternalPurchaseEvents
    intent: List external purchase events for an endpoint
    question: What purchase events has my external purchase endpoint received?
  - id: getWebhooksIncomingExternalPurchaseEvents
    intent: Get one external purchase event
    question: What did my external purchase endpoint receive in a raw event?
  phrasing_ops: 2
  slug: clickfunnels-webhooks-incoming-externalpurchaseevent-api
- baseURL: https://{subdomain}.myclickfunnels.com/api/v2
  baseurl_source: declared
  description: Mappings from provider plan or SKU identifiers to ClickFunnels product variants and prices.
  name: ClickFunnels Webhooks::Incoming::External Purchase Product Mapping API
  phrasing_intents:
  - id: listWebhooksIncomingExternalPurchaseProductMappings
    intent: List external purchase product mappings
    question: Which external product, plan or SKU mappings are configured for an incoming external purchase endpoint?
  - id: createWebhooksIncomingExternalPurchaseProductMappings
    intent: Map an external purchase product to a variant
    question: How do I map a product a customer bought from a provider to a ClickFunnels variant and price?
  - id: getWebhooksIncomingExternalPurchaseProductMappings
    intent: Get an external purchase product mapping
    question: What ClickFunnels variant and price does a given external purchase mapping point to?
  - id: updateWebhooksIncomingExternalPurchaseProductMappings
    intent: Update an external purchase product mapping
    question: Can I change the external identifier or price on an existing purchase mapping?
  - id: removeWebhooksIncomingExternalPurchaseProductMappings
    intent: Delete an external purchase product mapping
    question: How do I delete a purchase product mapping without deleting the ClickFunnels product?
  phrasing_ops: 5
  slug: clickfunnels-webhooks-incoming-externalpurchaseproductmapping-api
artifact_total: 141
asyncapis:
- description: ''
  name: Clickfunnels Webhooks
  slug: clickfunnels-webhooks
collections:
- collection_type: open
  name: ClickFunnels API
  slug: open-clickfunnels-api
- collection_type: open
  name: ClickFunnels 2.0 API
  slug: open-clickfunnels
common:
- group: commercial
  title: MIT
  type: License
  url: https://github.com/clickfunnels/cli/blob/main/LICENSE
- group: other
  href: https://artifacts.apis.io/clickfunnels/capabilities/clickfunnels-capability-edges.yml
  title: ClickFunnels Business Capability Map
  type: CapabilityMap
  url: capabilities/clickfunnels-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/clickfunnels/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/clickfunnels/llms/clickfunnels-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/clickfunnels-llms.txt
- group: agent
  href: https://artifacts.apis.io/clickfunnels/well-known/clickfunnels-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/clickfunnels-well-known.yml
- group: other
  href: https://artifacts.apis.io/clickfunnels/well-known/clickfunnels-api-catalog.json
  title: ''
  type: APICatalog
  url: well-known/clickfunnels-api-catalog.json
- group: auth
  href: https://artifacts.apis.io/clickfunnels/authentication/clickfunnels-authentication.yml
  title: ''
  type: Authentication
  url: authentication/clickfunnels-authentication.yml
- group: auth
  href: https://artifacts.apis.io/clickfunnels/scopes/clickfunnels-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/clickfunnels-scopes.yml
- group: design
  href: https://artifacts.apis.io/clickfunnels/conventions/clickfunnels-conventions.yml
  title: ''
  type: Conventions
  url: conventions/clickfunnels-conventions.yml
- group: design
  href: https://artifacts.apis.io/clickfunnels/errors/clickfunnels-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/clickfunnels-problem-types.yml
- group: design
  href: https://artifacts.apis.io/clickfunnels/asyncapi/clickfunnels-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/clickfunnels-webhooks.yml
- group: design
  href: https://artifacts.apis.io/clickfunnels/lifecycle/clickfunnels-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/clickfunnels-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.myclickfunnels.com
- group: operate
  href: https://artifacts.apis.io/clickfunnels/changelog/clickfunnels-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/clickfunnels-changelog.yml
- group: operate
  href: https://artifacts.apis.io/clickfunnels/rate-limits/clickfunnels-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/clickfunnels-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/clickfunnels/plans/clickfunnels-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/clickfunnels-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/clickfunnels/packages/clickfunnels-packages.yml
  title: ''
  type: Packages
  url: packages/clickfunnels-packages.yml
- group: build
  href: https://artifacts.apis.io/clickfunnels/packages/clickfunnels-packages.yml
  title: ''
  type: SDKs
  url: packages/clickfunnels-packages.yml
- group: build
  href: https://artifacts.apis.io/clickfunnels/cli/clickfunnels-cli.yml
  title: ''
  type: CLI
  url: cli/clickfunnels-cli.yml
- group: design
  href: https://artifacts.apis.io/clickfunnels/components/clickfunnels-components.yml
  title: ''
  type: Components
  url: components/clickfunnels-components.yml
- group: start
  href: https://artifacts.apis.io/clickfunnels/sandbox/clickfunnels-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/clickfunnels-sandbox.yml
- group: design
  href: https://artifacts.apis.io/clickfunnels/data-model/clickfunnels-data-model.yml
  title: ''
  type: DataModel
  url: data-model/clickfunnels-data-model.yml
- group: design
  href: https://artifacts.apis.io/clickfunnels/conformance/clickfunnels-conformance.yml
  title: ''
  type: Conformance
  url: conformance/clickfunnels-conformance.yml
- group: other
  href: https://artifacts.apis.io/clickfunnels/overlays/clickfunnels-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/clickfunnels-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/clickfunnels/agentic-access/clickfunnels-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/clickfunnels-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/clickfunnels/security/clickfunnels-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clickfunnels-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.myclickfunnels.com
- group: docs
  title: ''
  type: Documentation
  url: https://developers.myclickfunnels.com/docs/intro
- group: docs
  title: ''
  type: APIReference
  url: https://developers.myclickfunnels.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.myclickfunnels.com/docs/getting-started
- group: operate
  title: ''
  type: ChangeLog
  url: https://developers.myclickfunnels.com/changelog
- group: operate
  title: ''
  type: Support
  url: https://support.myclickfunnels.com
- group: company
  title: ''
  type: Blog
  url: https://www.clickfunnels.com/blog/feed
- group: company
  title: ''
  type: Website
  url: https://www.clickfunnels.com
- group: commercial
  title: ''
  type: Pricing
  url: https://www.clickfunnels.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://signup.clickfunnels.com
- group: start
  title: ''
  type: Login
  url: https://accounts.myclickfunnels.com/users/sign_in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.clickfunnels.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.clickfunnels.com/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/clickfunnels
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/clickfunnels2
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/clickfunnels/cli
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/clickfunnels
- group: other
  title: ''
  type: Classic API
  url: https://apidocs.clickfunnels.com/
- group: commercial
  href: https://artifacts.apis.io/clickfunnels/terms/clickfunnels-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/clickfunnels-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/clickfunnels/privacy/clickfunnels-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/clickfunnels-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/clickfunnels/eligibility/clickfunnels-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/clickfunnels-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/clickfunnels/ai-preferences/clickfunnels-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/clickfunnels-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/clickfunnels/data-license/clickfunnels-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/clickfunnels-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/clickfunnels2/cursor-plugin
created: '2026-05-11'
description: 'ClickFunnels is a sales funnel and online business platform that lets entrepreneurs build landing pages, sales funnels, checkout flows, courses, membership sites, communities, blogs and email marketing campaigns without code. The ClickFunnels 2.0 REST API is a 418-operation OpenAPI 3.1 contract covering teams, workspaces, funnels, pages, blogs, products, discounts, orders, invoices, transactions, subscriptions, contacts, courses, communities, forms, workflows, email and analytics, authenticated with a team-scoped Bearer token or with workspace-scoped OAuth 2.0. It is discoverable the correct way: an RFC 9727 api-catalog links the spec, RFC 8414 metadata publishes the OAuth scopes, and sixteen Markdown Agent Skills are served from /.well-known/ for agents driving the API.'
finops:
- has_sources: true
  method: derived
  name: ClickFunnels Finops
  primary_unit: account
  service_category: ''
  slug: clickfunnels-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/clickfunnels.png
layout: provider
modified: '2026-08-13'
name: ClickFunnels
nav: Providers
network: true
overview: 'ClickFunnels publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 112 APIs, including Addresses::Country API, Addresses::Region API, Appointments::Scheduled Event API, and 109 more. Tagged areas include Sales Funnels, Landing Pages, E-Commerce, Marketing, and Checkout.


  The ClickFunnels catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  ClickFunnels'' developer surface includes authentication, changelog, CLI, sandbox, documentation, API reference, getting-started guide, and 43 more developer resources.'
plans:
- name: ClickFunnels Plans Pricing
  plan_count: 7
  slug: clickfunnels-plans-pricing
- name: ClickFunnels Price Estimates
  plan_count: 0
  slug: clickfunnels-price-estimates
random_paper: 1
rate_limits:
- limit_count: 0
  name: ClickFunnels Rate Limits
  slug: clickfunnels-rate-limits
rules:
- authorship: generated
  effective_rule_count: 129
  extends:
  - spectral:oas
  name: ClickFunnels API Rules
  rule_count: 88
  severity_counts:
    error: 66
    hint: 0
    info: 4
    warn: 18
  slug: clickfunnels-rules
scopes:
- name: ClickFunnels Scopes
  scope_count: 5
  slug: clickfunnels-scopes
  summary_line: 5 scopes · authorizationCode
score:
  band: exemplar
  composite: 71.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.22
      facet: regulatory
      mean: 19.5
      score: 27.6
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 67.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 71.27
  coverage:
    artifact_dirs: 43
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 31.8
    contract_quality: 68.9
    developer_ergonomics: 86.0
    discoverability: 73.2
    operational_transparency: 40.5
  previous_composite: 71.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 112
    mcp: derived
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 27.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/clickfunnels/clickfunnels-2026-06-20T174514.png
security:
- kind: authentication
  name: ClickFunnels Authentication
  slug: clickfunnels-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: ClickFunnels Domain Security
  slug: clickfunnels-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: ClickFunnels Vulnerability Disclosure
  slug: clickfunnels-vulnerability-disclosure
  summary_line: Hackerone
skill_count: 16
skills:
- name: clickfunnels-import-external-blog-post
  slug: clickfunnels-blogs-import-external-post-skill
  url: https://artifacts.apis.io/clickfunnels/skills/clickfunnels-blogs-import-external-post-skill.md
- name: clickfunnels-blogs
  slug: clickfunnels-blogs-skill
  url: https://artifacts.apis.io/clickfunnels/skills/clickfunnels-blogs-skill.md
- name: clickfunnels-courses
  slug: clickfunnels-courses-skill
  url: https://artifacts.apis.io/clickfunnels/skills/clickfunnels-courses-skill.md
- name: clickfunnels-emails
  slug: clickfunnels-emails-skill
  url: https://artifacts.apis.io/clickfunnels/skills/clickfunnels-emails-skill.md
- name: clickfunnels-funnels
  slug: clickfunnels-funnels-skill
  url: https://artifacts.apis.io/clickfunnels/skills/clickfunnels-funnels-skill.md
- name: clickfunnels-orders
  slug: clickfunnels-orders-skill
  url: https://artifacts.apis.io/clickfunnels/skills/clickfunnels-orders-skill.md
- name: clickfunnels-page-markup
  slug: clickfunnels-page-markup-skill
  url: https://artifacts.apis.io/clickfunnels/skills/clickfunnels-page-markup-skill.md
- name: clickfunnels-pages
  slug: clickfunnels-pages-skill
  url: https://artifacts.apis.io/clickfunnels/skills/clickfunnels-pages-skill.md
- name: clickfunnels-products
  slug: clickfunnels-products-skill
  url: https://artifacts.apis.io/clickfunnels/skills/clickfunnels-products-skill.md
- name: clickfunnels-refine-filters
  slug: clickfunnels-refine-filters-skill
  url: https://artifacts.apis.io/clickfunnels/skills/clickfunnels-refine-filters-skill.md
- name: clickfunnels-sdk-checkout
  slug: clickfunnels-sdk-add-checkout-skill
  url: https://artifacts.apis.io/clickfunnels/skills/clickfunnels-sdk-add-checkout-skill.md
- name: clickfunnels-sdk-external-page
  slug: clickfunnels-sdk-create-external-page-skill
  url: https://artifacts.apis.io/clickfunnels/skills/clickfunnels-sdk-create-external-page-skill.md
- name: clickfunnels-sdk-migrate-external-page-domain
  slug: clickfunnels-sdk-migrate-external-page-domain-skill
  url: https://artifacts.apis.io/clickfunnels/skills/clickfunnels-sdk-migrate-external-page-domain-skill.md
- name: clickfunnels-stats
  slug: clickfunnels-stats-skill
  url: https://artifacts.apis.io/clickfunnels/skills/clickfunnels-stats-skill.md
- name: clickfunnels-subscription-changes
  slug: clickfunnels-subscription-changes-skill
  url: https://artifacts.apis.io/clickfunnels/skills/clickfunnels-subscription-changes-skill.md
- name: clickfunnels-workflows
  slug: clickfunnels-workflows-skill
  url: https://artifacts.apis.io/clickfunnels/skills/clickfunnels-workflows-skill.md
slug: clickfunnels
tags:
- Sales Funnels
- Landing Pages
- E-Commerce
- Marketing
- Checkout
- CRM
- Email Marketing
- Online Courses
- Webhook
- Website Builder
- Subscription
- Marketing Automation
- Agent Skills
website: https://www.clickfunnels.com
---
