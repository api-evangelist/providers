---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    error_semantics: derived
    event_surface_described: verified
    idempotency: documented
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
    pagination_ratio: partial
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
  score: 29.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 95
  human_in_the_loop: 0
  name: DEV Community Agentic Access
  operation_count: 224
  slug: dev-to-agentic-access
  summary_line: 224 operations · 95 acting
api_count: 20
apis:
- baseURL: https://dev.to/api
  baseurl_source: declared
  description: The Dev.to Webhooks API allows developers to subscribe to real-time notifications for events occurring on the Dev.to platform. By creating webhook subscriptions, applications can receive HTTP callback
  name: Dev.to Webhooks API
  slug: webhooks-api
- baseURL: https://dev.to/api
  baseurl_source: declared
  description: Endpoints for creating, listing, retrieving, and deleting webhook subscriptions for real-time event notifications.
  name: dev-to Webhooks API
  phrasing_intents:
  - id: getWebhooks
    intent: List my webhook subscriptions
    question: Which webhooks have I subscribed to?
  - id: createWebhook
    intent: Subscribe a URL to events
    question: How do I get notified at my own URL when events happen?
  - id: getWebhookById
    intent: Get one webhook subscription
    question: What URL and events does one webhook subscribe to?
  - id: deleteWebhook
    intent: Delete a webhook subscription
    question: How do I stop a webhook from receiving events?
  phrasing_ops: 4
  slug: dev-to-webhooks-api
- baseURL: https://dev.to/api
  baseurl_source: declared
  description: The admin API from DEV Community — 16 operation(s) for admin.
  name: DEV Community Admin API
  phrasing_intents:
  - id: getApiAdminConcepts
    intent: List all content concepts
    question: Which content concepts, including drafts, exist in the system?
  - id: postApiAdminConcepts
    intent: Create a content concept
    question: How do I create a new concept for categorizing articles?
  - id: getApiAdminConceptsById
    intent: Get a content concept
    question: What are the details of one concept?
  - id: patchApiAdminConceptsById
    intent: Update a content concept
    question: Can I change a concept's name or description?
  - id: deleteApiAdminConceptsById
    intent: Delete a content concept
    question: How do I permanently delete a concept?
  - id: postApiAdminConceptsByIdTriggerLookback
    intent: Backfill articles against a concept
    question: How do I re-evaluate old articles against a concept?
  - id: patchApiFeedbackMessagesById
    intent: Update a user feedback message
    question: How do I mark a spam report as resolved?
  - id: getApiAdminRequestRedirects
    intent: List request redirects
    question: Which request redirects are configured on the platform?
  phrasing_ops: 26
  slug: dev-to-admin-api
- baseURL: https://dev.to/api
  baseurl_source: declared
  description: The agent_sessions API from DEV Community — 4 operation(s) for agent_sessions.
  name: DEV Community Agent Sessions API
  phrasing_intents:
  - id: getAgentSessions
    intent: List my agent sessions
    question: Which coding agent sessions have I uploaded?
  - id: createAgentSession
    intent: Upload an agent session transcript
    question: How do I upload a raw session transcript from my IDE?
  - id: getAgentSessionById
    intent: Show an agent session's details
    question: What messages and token counts are in one agent session?
  - id: presignAgentSession
    intent: Get a presigned URL to upload a transcript
    question: How do I upload a raw session transcript directly to S3?
  - id: getAgentSessionRawUrl
    intent: Get a download link for a raw transcript
    question: Can I download the original raw transcript file?
  phrasing_ops: 5
  slug: dev-to-agent-sessions-api
- baseURL: https://dev.to/api
  baseurl_source: declared
  conformant_ops: 0
  description: The analytics API from DEV Community — 8 operation(s) for analytics.
  name: DEV Community Analytics API
  phrasing_intents:
  - id: getApiAnalyticsTotals
    intent: Get lifetime views, reactions and comments
    question: How many views and reactions has a post gotten over its lifetime?
  - id: getApiAnalyticsHistorical
    intent: Get historical views and reactions over time
    question: How have a post's views trended over a date range?
  - id: getApiAnalyticsPastDay
    intent: Get hourly views for the last 24 hours
    question: What are the hourly views for a post in the last day?
  - id: getApiAnalyticsReferrers
    intent: Get traffic sources for a post
    question: Where is traffic to a post coming from?
  - id: getApiAnalyticsTopContributors
    intent: Get top contributors by engagement
    question: Who are the most engaged contributors to an organization?
  - id: getApiAnalyticsFollowerEngagement
    intent: Get follower growth and engagement over time
    question: How many new followers have I gained over a date range?
  - id: getApiAnalyticsDashboard
    intent: Get a bundled analytics dashboard
    question: Can I get totals, history and top posts in one bundle?
  - id: getApiAnalyticsHeatmap
    intent: Get a user activity heatmap
    question: How busy are users on my site by weekday and hour?
  phrasing_ops: 8
  slug: dev-to-analytics-api
- baseURL: https://dev.to/api
  baseurl_source: declared
  conformant_ops: 6
  description: Endpoints for creating, reading, updating, and managing articles (blog posts, discussions, help threads) on the platform.
  name: DEV Community Articles API
  phrasing_intents:
  - id: createArticle
    intent: Publish an article
    question: How do I publish a blog post on DEV.to?
  - id: getArticles
    intent: List published articles
    question: What's the most popular article on DEV right now?
  - id: getLatestArticles
    intent: List articles by publication date
    question: What's the newest article on DEV?
  - id: getArticleById
    intent: Get an article by ID
    question: How do I fetch a single article when I only have its numeric ID?
  - id: updateArticle
    intent: Update an article
    question: Can I edit an article I already wrote?
  - id: getArticleByPath
    intent: Get an article by username and slug
    question: How do I fetch an article when I know the author's username and the article's slug?
  - id: getUserArticles
    intent: List all articles by me
    question: What articles have I written, both published and unpublished?
  - id: getUserPublishedArticles
    intent: List my published articles
    question: Which of my articles are published?
  phrasing_ops: 28
  slug: dev-to-articles-api
- baseURL: https://dev.to/api
  baseurl_source: declared
  description: The badge_achievements API from DEV Community — 2 operation(s) for badge_achievements.
  name: DEV Community Badge Achievements API
  phrasing_intents:
  - id: getApiBadgeAchievements
    intent: List awarded badge achievements
    question: Which badges have been awarded to users across the site?
  - id: postApiBadgeAchievements
    intent: Award a badge to a user
    question: How do I give a user a badge for an article they wrote?
  - id: getApiBadgeAchievementsById
    intent: Get a badge achievement
    question: Who was awarded a particular badge and when?
  - id: deleteApiBadgeAchievementsById
    intent: Revoke a badge award
    question: How do I take back a badge I awarded by mistake?
  phrasing_ops: 4
  slug: dev-to-badge-achievements-api
- baseURL: https://dev.to/api
  baseurl_source: declared
  description: The badges API from DEV Community — 2 operation(s) for badges.
  name: DEV Community Badges API
  phrasing_intents:
  - id: getApiBadges
    intent: List all badges
    question: What badges are available on the platform?
  - id: postApiBadges
    intent: Create a new badge
    question: How do I create a new badge for contributors on Forem?
  - id: getApiBadgesById
    intent: Get a badge's details
    question: What does a particular badge award for?
  - id: patchApiBadgesById
    intent: Update a badge
    question: Can I change the description of an existing badge?
  - id: deleteApiBadgesById
    intent: Delete a badge
    question: How do I remove a badge from the platform?
  phrasing_ops: 5
  slug: dev-to-badges-api
- baseURL: https://dev.to/api
  baseurl_source: declared
  description: The billboards API from DEV Community — 3 operation(s) for billboards.
  name: DEV Community Billboards API
  phrasing_intents:
  - id: getApiBillboards
    intent: List all billboards
    question: Which promotional billboards are configured on the site?
  - id: postApiBillboards
    intent: Create a billboard
    question: How do I add a new promotional banner to the site?
  - id: getApiBillboardsById
    intent: Get a billboard
    question: What are the full settings of one billboard?
  - id: putApiBillboardsById
    intent: Update a billboard
    question: Can I change the text or placement of an existing billboard?
  - id: putApiBillboardsByIdUnpublish
    intent: Unpublish a billboard
    question: How do I stop a banner from showing without deleting it?
  phrasing_ops: 5
  slug: dev-to-billboards-api
- baseURL: https://dev.to/api
  baseurl_source: declared
  description: Endpoints for retrieving comments on articles and podcast episodes, including threaded conversation views.
  name: DEV Community Comments API
  phrasing_intents:
  - id: getCommentsByArticleId
    intent: List comments on an article or podcast
    question: How do I get the threaded comments on a Dev.to article?
  - id: getCommentById
    intent: Get one comment with its replies
    question: How do I fetch a single comment and all of its replies?
  - id: getApiComments
    intent: List threaded comments on an article or podcast
    question: How do I list the top-level comments on an article as a threaded tree?
  - id: getApiCommentsById
    intent: Get a comment and its replies
    question: Can I see one comment and every reply nested under it?
  phrasing_ops: 4
  slug: dev-to-comments-api
- baseURL: https://dev.to/api
  baseurl_source: declared
  description: The concepts API from DEV Community — 7 operation(s) for concepts.
  name: DEV Community Concepts API
  phrasing_intents:
  - id: getApiConcepts
    intent: List accessible concepts
    question: What semantic concepts are available for categorizing articles?
  - id: getApiConceptsById
    intent: Get a concept's details
    question: What is the description and similarity threshold of a concept?
  - id: patchApiConceptsById
    intent: Update a concept's metadata
    question: Can I change a concept's similarity threshold?
  - id: getApiConceptsByIdArticles
    intent: List articles mapped to a concept
    question: Which articles are classified under a given concept?
  - id: getApiAdminConcepts
    intent: List all concepts (admin)
    question: As an admin, how do I see every concept, including draft ones?
  - id: postApiAdminConcepts
    intent: Create a concept (admin)
    question: How do I create a new concept with a semantic description?
  - id: getApiAdminConceptsById
    intent: Get a concept's full details (admin)
    question: As an admin, how do I see a concept's full details?
  - id: patchApiAdminConceptsById
    intent: Update a concept (admin)
    question: Can an admin edit a concept's properties?
  phrasing_ops: 11
  slug: dev-to-concepts-api
- baseURL: https://dev.to/api
  baseurl_source: declared
  conformant_ops: 1
  description: The events API from DEV Community — 2 operation(s) for events.
  name: DEV Community Events API
  phrasing_intents:
  - id: getEvents
    intent: List platform events
    question: What events have happened on the platform?
  - id: createEvent
    intent: Create a platform event
    question: How do I create a new event on the platform?
  - id: getEventById
    intent: Retrieve a platform event
    question: How do I look up one event by its ID?
  - id: updateEvent
    intent: Update a platform event
    question: How do I edit an existing event?
  - id: deleteEvent
    intent: Delete a platform event
    question: How do I remove an event from the platform?
  phrasing_ops: 5
  slug: dev-to-events-api
- baseURL: https://dev.to/api
  baseurl_source: declared
  description: The feedback_messages API from DEV Community — 1 operation(s) for feedback_messages.
  name: DEV Community Feedback Messages API
  phrasing_intents:
  - id: patchApiFeedbackMessagesById
    intent: Update a feedback message's status
    question: How do I mark a spam report as resolved?
  phrasing_ops: 1
  slug: dev-to-feedback-messages-api
- baseURL: https://dev.to/api
  baseurl_source: declared
  conformant_ops: 1
  description: The followed_tags API from DEV Community — 2 operation(s) for followed_tags.
  name: DEV Community Followed Tags API
  phrasing_intents:
  - id: getFollowedTags
    intent: List tags a user follows
    question: Which tags am I following on Dev.to?
  - id: getFollowedTags
    intent: List tags the signed-in user follows
    question: What topics am I currently subscribed to in my Forem feed?
  phrasing_ops: 2
  slug: dev-to-followed-tags-api
- baseURL: https://dev.to/api
  baseurl_source: declared
  conformant_ops: 1
  description: Endpoints for retrieving followers of the authenticated user.
  name: DEV Community Followers API
  phrasing_intents:
  - id: getFollowers
    intent: List users who follow me
    question: Who follows me on Dev.to?
  - id: getApiFollowersUsers
    intent: List followers via the API endpoint
    question: Can I get my followers through the API endpoint?
  phrasing_ops: 2
  slug: dev-to-followers-api
- baseURL: https://dev.to/api
  baseurl_source: declared
  description: The follows API from DEV Community — 1 operation(s) for follows.
  name: DEV Community Follows API
  phrasing_intents:
  - id: postApiFollows
    intent: Follow users or organizations in bulk
    question: How do I follow several users or organizations at once?
  phrasing_ops: 1
  slug: dev-to-follows-api
- baseURL: https://dev.to/api
  baseurl_source: declared
  description: The health_checks API from DEV Community — 3 operation(s) for health_checks.
  name: DEV Community Health Checks API
  phrasing_intents:
  - id: getApiHealthChecksApp
    intent: Check that the app is up
    question: Is the Rails application process running?
  - id: getApiHealthChecksDatabase
    intent: Check the database connection
    question: Is the primary PostgreSQL database reachable?
  - id: getApiHealthChecksCache
    intent: Check the cache connection
    question: Is the Redis cache responding?
  phrasing_ops: 3
  slug: dev-to-health-checks-api
- baseURL: https://dev.to/api
  baseurl_source: declared
  conformant_ops: 0
  description: The instance API from DEV Community — 1 operation(s) for instance.
  name: DEV Community Instance API
  phrasing_intents:
  - id: getApiInstance
    intent: Get the instance configuration
    question: What branding and community guidelines does this Forem instance use?
  phrasing_ops: 1
  slug: dev-to-instance-api
- baseURL: https://dev.to/api
  baseurl_source: declared
  description: Endpoints for retrieving organization details, members, and articles.
  name: DEV Community Organizations API
  phrasing_intents:
  - id: getOrganization
    intent: Get an organization by username
    question: How do I look up a Dev.to organization's profile by its username?
  - id: getOrgUsers
    intent: List an organization's members
    question: Who are the members of a Dev.to organization?
  - id: getOrgArticles
    intent: List articles published by an organization
    question: What articles has an organization published on Dev.to?
  - id: getApiOrganizationsByUsername
    intent: Get an organization's public profile
    question: Can I fetch an organization's tagline, story and website without logging in?
  - id: getApiOrganizationsByOrganizationIdOrUsernameUsers
    intent: List an organization's public members
    question: Can I get the public member directory of an organization by its ID?
  - id: getApiOrganizationsByOrganizationIdOrUsernameArticles
    intent: List an organization's published articles
    question: How do I get the blog posts an organization published?
  - id: getOrganizations
    intent: List Dev.to organizations
    question: Which Dev.to organizations exist?
  - id: createOrganization
    intent: Create an organization
    question: How do I create a new Dev.to organization?
  phrasing_ops: 11
  slug: dev-to-organizations-api
- baseURL: https://dev.to/api
  baseurl_source: declared
  description: Endpoints for managing static pages on the platform. Requires admin-level API key.
  name: DEV Community Pages API
  phrasing_intents:
  - id: getPages
    intent: List all static pages
    question: What static pages exist on the site?
  - id: createPage
    intent: Create a static page
    question: How do I add a new static page to the site?
  - id: getPageById
    intent: Get a static page by ID
    question: How do I fetch one static page by its ID?
  - id: updatePage
    intent: Update a static page
    question: How do I edit an existing static page?
  - id: deletePage
    intent: Delete a static page
    question: How do I remove a static page?
  - id: getApiPages
    intent: List all custom pages via the /api endpoint
    question: Which custom pages are in the system through the /api route?
  - id: postApiPages
    intent: Create a custom page via the /api endpoint
    question: How do I create a custom page using the /api route?
  - id: getApiPagesById
    intent: Get details of an API page
    question: How do I fetch the details of a specific API page?
  phrasing_ops: 10
  slug: dev-to-pages-api
- baseURL: https://dev.to/api
  baseurl_source: declared
  conformant_ops: 1
  description: The podcast_episodes API from DEV Community — 2 operation(s) for podcast_episodes.
  name: DEV Community Podcast Episodes API
  phrasing_intents:
  - id: getPodcastEpisodes
    intent: List podcast episodes from the API endpoint
    question: How do I get the latest episodes from the podcast API?
  - id: getPodcastEpisodes
    intent: List podcast episodes from the /podcast_episodes path
    question: Which endpoint returns podcast episodes in reverse chronological order?
  phrasing_ops: 2
  slug: dev-to-podcast-episodes-api
- baseURL: https://dev.to/api
  baseurl_source: declared
  description: The profile images API from DEV Community — 2 operation(s) for profile images.
  name: DEV Community profile images API
  phrasing_intents:
  - id: getProfileImage
    intent: Get a user or organization profile image URL
    question: How do I get the avatar URL for a user on Dev.to?
  - id: getProfileImagesByUsername
    intent: Get profile image info for a user or organization
    question: What profile image configuration does a user have?
  phrasing_ops: 2
  slug: dev-to-profile-images-api
- baseURL: https://dev.to/api
  baseurl_source: declared
  description: Endpoints for creating and toggling reactions on articles, comments, and users.
  name: DEV Community Reactions API
  phrasing_intents:
  - id: toggleReaction
    intent: Toggle a like or save on an article
    question: How do I like an article with a toggle endpoint?
  - id: createReaction
    intent: Add a like or save to an article
    question: How do I like an article with a create endpoint?
  - id: postApiReactionsToggle
    intent: Toggle a like or save on an article via the API
    question: Can I use the /api/reactions/toggle endpoint to like an article?
  - id: postApiReactions
    intent: Add a like or save to an article via the API
    question: How do I like an article with the /api/reactions endpoint?
  phrasing_ops: 4
  slug: dev-to-reactions-api
- baseURL: https://dev.to/api
  baseurl_source: declared
  conformant_ops: 0
  description: The Reading List API from DEV Community — 2 operation(s) for reading list.
  name: DEV Community Reading List API
  phrasing_intents:
  - id: getReadinglist
    intent: List articles on my reading list
    question: Which articles have I saved to my reading list?
  - id: getReadinglist
    intent: List articles saved to my reading list
    question: What articles have I bookmarked to read later on DEV?
  phrasing_ops: 2
  slug: dev-to-reading-list-api
- baseURL: https://dev.to/api
  baseurl_source: declared
  description: The recommended_articles_lists API from DEV Community — 2 operation(s) for recommended_articles_lists.
  name: DEV Community Recommended Articles Lists API
  phrasing_intents:
  - id: getApiRecommendedArticlesLists
    intent: List recommended articles lists
    question: Which curated article lists are configured for the main feed?
  - id: postApiRecommendedArticlesLists
    intent: Create or update a recommended articles list
    question: How do I pin a set of articles to the main feed?
  - id: getApiRecommendedArticlesListsById
    intent: Get a recommended articles list
    question: What articles are in a particular recommended list?
  - id: patchApiRecommendedArticlesListsById
    intent: Update a recommended articles list
    question: Can I change the articles in an existing recommended list?
  phrasing_ops: 4
  slug: dev-to-recommended-articles-lists-api
- baseURL: https://dev.to/api
  baseurl_source: declared
  description: The request_redirects API from DEV Community — 2 operation(s) for request_redirects.
  name: DEV Community Request Redirects API
  phrasing_intents:
  - id: getApiAdminRequestRedirects
    intent: List request redirects
    question: Which request redirects are configured on the platform?
  - id: postApiAdminRequestRedirects
    intent: Request a redirect for a page
    question: How does a page get redirected to a new URL?
  - id: getApiAdminRequestRedirectsById
    intent: Get a request redirect
    question: What destination does a specific request redirect point to?
  - id: patchApiAdminRequestRedirectsById
    intent: Update a request redirect
    question: Can I change the destination of an existing request redirect?
  - id: deleteApiAdminRequestRedirectsById
    intent: Delete a request redirect
    question: How do I remove a request redirect?
  phrasing_ops: 5
  slug: dev-to-request-redirects-api
- baseURL: https://dev.to/api
  baseurl_source: declared
  description: The segments API from DEV Community — 5 operation(s) for segments.
  name: DEV Community Segments API
  phrasing_intents:
  - id: getSegments
    intent: List manually managed audience segments
    question: Which user segments have site admins created for targeting announcements?
  - id: createSegment
    intent: Create a manually managed audience segment
    question: How do I create a new target cohort for announcements?
  - id: getSegment
    intent: Get a manually managed audience segment
    question: What type and configuration does a specific manual segment have?
  - id: deleteSegment
    intent: Delete a manually managed audience segment
    question: How do I delete an audience segment?
  - id: getUsersInSegment
    intent: List users in a manually managed segment
    question: Which users are enrolled in a particular manual segment?
  - id: addUsersToSegment
    intent: Add users to a manually managed segment
    question: How do I add users to a manual audience segment in bulk?
  - id: removeUsersFromSegment
    intent: Remove users from a manually managed segment
    question: How do I take users out of a manual audience segment?
  phrasing_ops: 7
  slug: dev-to-segments-api
- baseURL: https://dev.to/api
  baseurl_source: declared
  description: The subforems API from DEV Community — 1 operation(s) for subforems.
  name: DEV Community Subforems API
  phrasing_intents:
  - id: getApiSubforems
    intent: List discoverable subforems
    question: Which sub-communities or subforems exist on this Forem instance?
  phrasing_ops: 1
  slug: dev-to-subforems-api
- baseURL: https://dev.to/api
  baseurl_source: declared
  description: The surveys API from DEV Community — 4 operation(s) for surveys.
  name: DEV Community Surveys API
  phrasing_intents:
  - id: getSurveys
    intent: List surveys
    question: Which surveys are configured on the platform?
  - id: postApiSurveys
    intent: Create a survey
    question: How do I create a new survey with polls?
  - id: getSurveyByIdOrSlug
    intent: Get a survey with its polls
    question: What questions and options does a survey contain?
  - id: patchApiSurveysByIdOrSlug
    intent: Update a survey
    question: How do I edit an existing survey?
  - id: deleteApiSurveysByIdOrSlug
    intent: Delete a survey
    question: How do I delete a survey?
  - id: getSurveyPollVotes
    intent: List poll votes for a survey
    question: What did users vote in each multiple-choice poll?
  - id: getSurveyPollTextResponses
    intent: List text responses for a survey
    question: What did users write in the text-input questions?
  phrasing_ops: 7
  slug: dev-to-surveys-api
- baseURL: https://dev.to/api
  baseurl_source: declared
  description: The Tags API from DEV Community — 4 operation(s) for tags.
  name: DEV Community Tags API
  phrasing_intents:
  - id: getTags
    intent: List platform tags by popularity
    question: Which tags are most popular on the platform?
  - id: getFollowedTags
    intent: List tags I follow
    question: Which tags am I currently following?
  - id: getApiTags
    intent: List public tags for autocomplete
    question: What tags are used on the platform, for autocomplete in article editors?
  - id: getFollowsTags
    intent: List tags I follow (legacy)
    question: Is there an older endpoint that returns my followed tags?
  phrasing_ops: 4
  slug: dev-to-tags-api
- baseURL: https://dev.to/api
  baseurl_source: declared
  description: The trends API from DEV Community — 3 operation(s) for trends.
  name: DEV Community Trends API
  phrasing_intents:
  - id: getTrends
    intent: List trending topics
    question: What are the hottest topics on Dev.to right now?
  - id: getTrend
    intent: Get a trend's details
    question: What does a specific trend cover and how strong is it?
  - id: getTrendArticles
    intent: List articles in a trend
    question: Which articles belong to a particular trend?
  phrasing_ops: 3
  slug: dev-to-trends-api
- baseURL: https://dev.to/api
  baseurl_source: declared
  description: Endpoints for retrieving user profiles and managing user accounts.
  name: DEV Community Users API
  phrasing_intents:
  - id: getUserArticles
    intent: List my own articles
    question: How do I see all the articles I've written on DEV?
  - id: getUserPublishedArticles
    intent: List my published articles
    question: How do I see only the articles I've published on DEV, without drafts?
  - id: getUserUnpublishedArticles
    intent: List my unpublished draft articles
    question: Can I see the draft articles I've written but not published?
  - id: getUserAllArticles
    intent: List all my articles, published and draft
    question: Is there a single list of every article I've ever written?
  - id: getOrgUsers
    intent: List members of an organization
    question: Who are the members of a particular organization?
  - id: getUserMe
    intent: Get my own profile
    question: What profile information is available for the user I'm authenticated as?
  - id: getUser
    intent: Get a user by ID
    question: How do I look up a user when I know their numeric ID?
  - id: unpublishUser
    intent: Unpublish a user's articles and comments
    question: Can I unpublish every article and comment a user has written?
  phrasing_ops: 40
  slug: dev-to-users-api
- baseURL: https://dev.to/api
  baseurl_source: declared
  description: The videos API from DEV Community — 2 operation(s) for videos.
  name: DEV Community Videos API
  phrasing_intents:
  - id: videos
    intent: List articles that contain videos
    question: Which published articles on Dev.to include videos?
  phrasing_ops: 1
  slug: dev-to-videos-api
- baseURL: https://dev.to/api
  baseurl_source: declared
  description: Endpoints for managing display advertisements on the platform. Requires admin-level API key.
  name: DEV Community Display Ads API
  phrasing_intents:
  - id: getDisplayAds
    intent: List display ads
    question: Which display ads are currently published on the site?
  - id: createDisplayAd
    intent: Create a display ad
    question: How do I post a new display ad?
  - id: getDisplayAdById
    intent: Get a display ad
    question: What content and status does a specific display ad have?
  - id: updateDisplayAd
    intent: Update a display ad
    question: How do I edit an existing display ad?
  - id: unpublishDisplayAd
    intent: Unpublish a display ad
    question: How do I stop a display ad from showing?
  phrasing_ops: 5
  slug: dev-to-display-ads-api
- baseURL: https://dev.to/api
  baseurl_source: declared
  conformant_ops: 1
  description: The Open API API from DEV Community — 1 operation(s) for open api.
  name: DEV Community Open API
  phrasing_intents:
  - id: getOpenAPIDescription
    intent: Get the OpenAPI contract for this instance
    question: Where is the machine-readable OpenAPI contract for this Forem instance?
  phrasing_ops: 1
  slug: dev-to-open-api-api
artifact_total: 65
asyncapis:
- description: The Dev.to Webhooks event-driven interface allows applications to receive real-time HTTP POST callbacks when specific events occur on the Dev.to platform. Webhook subscriptions are managed via the For
  name: Dev.to Webhooks Events
  slug: dev-to-webhooks-asyncapi
collections:
- collection_type: open
  name: Dev.to Forem Articles API
  slug: open-dev-to-articles-api
- collection_type: open
  name: Dev.to Forem Articles Comments API
  slug: open-dev-to-comments-api
- collection_type: open
  name: Dev.to Forem Articles DisplayAds API
  slug: open-dev-to-displayads-api
- collection_type: open
  name: Dev.to Forem Articles FollowedTags API
  slug: open-dev-to-followedtags-api
- collection_type: open
  name: Dev.to Forem Articles Followers API
  slug: open-dev-to-followers-api
- collection_type: open
  name: Dev.to Forem API
  slug: open-dev-to-forem-api
- collection_type: open
  name: Dev.to Forem Articles Organizations API
  slug: open-dev-to-organizations-api
- collection_type: open
  name: Dev.to Forem Articles Pages API
  slug: open-dev-to-pages-api
- collection_type: open
  name: Dev.to Forem Articles PodcastEpisodes API
  slug: open-dev-to-podcastepisodes-api
- collection_type: open
  name: Dev.to Forem Articles ProfileImages API
  slug: open-dev-to-profileimages-api
- collection_type: open
  name: Dev.to Forem Articles Reactions API
  slug: open-dev-to-reactions-api
- collection_type: open
  name: Dev.to Forem Articles ReadingList API
  slug: open-dev-to-readinglist-api
- collection_type: open
  name: Dev.to Forem Articles Tags API
  slug: open-dev-to-tags-api
- collection_type: open
  name: Dev.to Forem Articles Users API
  slug: open-dev-to-users-api
- collection_type: open
  name: Dev.to Forem Articles Webhooks API
  slug: open-dev-to-webhooks-api
common:
- group: commercial
  href: https://artifacts.apis.io/dev-to/finops/dev-to-finops.yml
  title: ''
  type: FinOps
  url: finops/dev-to-finops.yml
- group: other
  href: https://artifacts.apis.io/dev-to/capabilities/dev-to-capability-edges.yml
  title: DEV Community Business Capability Map
  type: CapabilityMap
  url: capabilities/dev-to-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/dev-to/overlays/dev-to-display-ads-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/dev-to-display-ads-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/dev-to/agentic-access/dev-to-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/dev-to-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/dev-to/security/dev-to-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dev-to-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/dev-to/authentication/dev-to-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dev-to-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/forem
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/thepracticaldev
- group: design
  href: https://artifacts.apis.io/dev-to/json-ld/dev-to-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/dev-to-context.jsonld
- group: docs
  href: https://artifacts.apis.io/dev-to/json-schema/dev-to-article-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/dev-to-article-schema.json
- group: company
  title: ''
  type: Blog
  url: https://dev.to/feed/devteam
- group: company
  title: ''
  type: Website
  url: https://dev.to
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.forem.com
- group: docs
  title: ''
  type: Documentation
  url: https://developers.forem.com/api
- group: docs
  title: ''
  type: APIReference
  url: https://developers.forem.com/api/v1
- group: operate
  title: ''
  type: Support
  url: https://dev.to/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://dev.to/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dev.to/privacy
- group: start
  title: ''
  type: SignUp
  url: https://dev.to/enter
- group: operate
  title: ''
  type: StatusPage
  url: https://status.dev.to
- group: operate
  href: https://artifacts.apis.io/dev-to/lifecycle/dev-to-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/dev-to-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/dev-to/lifecycle/dev-to-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/dev-to-lifecycle.yml
- group: auth
  title: ''
  type: Security
  url: https://dev.to/security
- group: auth
  href: https://artifacts.apis.io/dev-to/security/dev-to-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/dev-to-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/dev-to/llms/dev-to-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dev-to-llms.txt
- group: agent
  href: https://artifacts.apis.io/dev-to/well-known/dev-to-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dev-to-well-known.yml
- group: build
  href: https://artifacts.apis.io/dev-to/packages/dev-to-packages.yml
  title: ''
  type: Packages
  url: packages/dev-to-packages.yml
- group: build
  href: https://artifacts.apis.io/dev-to/packages/dev-to-packages.yml
  title: ''
  type: SDKs
  url: packages/dev-to-packages.yml
- group: design
  href: https://artifacts.apis.io/dev-to/conventions/dev-to-conventions.yml
  title: ''
  type: Conventions
  url: conventions/dev-to-conventions.yml
- group: design
  href: https://artifacts.apis.io/dev-to/conventions/dev-to-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/dev-to-conventions.yml
- group: design
  href: https://artifacts.apis.io/dev-to/errors/dev-to-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/dev-to-problem-types.yml
- group: design
  href: https://artifacts.apis.io/dev-to/conformance/dev-to-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dev-to-conformance.yml
- group: design
  href: https://artifacts.apis.io/dev-to/data-model/dev-to-data-model.yml
  title: ''
  type: DataModel
  url: data-model/dev-to-data-model.yml
- group: agent
  href: https://artifacts.apis.io/dev-to/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/dev-to/rate-limits/dev-to-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/dev-to-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/dev-to/plans/dev-to-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dev-to-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/dev-to/terms/dev-to-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/dev-to-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/dev-to/privacy/dev-to-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/dev-to-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/dev-to/eligibility/dev-to-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/dev-to-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/dev-to/data-license/dev-to-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/dev-to-data-license.yml
created: '2026-05-03'
description: Access Forem articles, users and other resources via API. For a real-world example of Forem in action, check out [DEV](https://www.dev.to). All endpoints can be accessed with the 'api-key' header and a accept header, but some of them are accessible publicly without authentication. Dates and date times, unless otherwise specified, must be in the [RFC 3339](https://tools.ietf.org/html/rfc3339) format.
finops:
- has_sources: true
  method: derived
  name: DEV Community Finops
  primary_unit: ''
  service_category: ''
  slug: dev-to-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/dev-to.png
json_schemas:
- name: Dev.to Article
  property_count: 29
  slug: dev-to-article
jsonld:
- class_count: 0
  name: Dev To Context
  property_count: 7
  slug: dev-to-context
layout: provider
modified: '2026-09-17'
name: DEV Community
nav: Providers
network: true
overview: 'DEV Community publishes 20 API contracts, indexed on the [APIs.io](https://apis.io/) network as 35 APIs, including Dev.to Webhooks API, dev-to Webhooks API, Admin API, and 32 more. Tagged areas include Developer Community, Content, Publishing, Social, and Blogging.


  The DEV Community catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  DEV Community''s developer surface includes authentication, engineering blog, documentation, API reference, support, signup flow, and 34 more developer resources.'
plans:
- name: DEV Community Plans Pricing
  plan_count: 0
  slug: dev-to-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 2
  name: DEV Community Rate Limits
  slug: dev-to-rate-limits
rules:
- authorship: generated
  effective_rule_count: 34
  extends:
  - spectral:asyncapi
  name: DEV Community — asyncapi rules
  rule_count: 7
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 6
  slug: dev-to-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: DEV Community — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: dev-to-jsonschema-spectral-rules
score:
  band: strong
  composite: 57.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 53.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.43
  coverage:
    artifact_dirs: 38
    catalog_earned: 57.5
    catalog_earned_first_party: 8.0
    catalog_gap: 57.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 66.5
    developer_ergonomics: 52.9
    discoverability: 78.6
    operational_transparency: 61.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 57.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 58.8
      total: 34
    mcp: derived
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
    score: 22.2
screenshot: https://apis.io/screenshots/dev-to/dev-to-2026-06-20T175954.png
security:
- kind: authentication
  name: DEV Community Authentication
  slug: dev-to-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: DEV Community Domain Security
  slug: dev-to-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: DEV Community Vulnerability Disclosure
  slug: dev-to-vulnerability-disclosure
  summary_line: contact published
skill_count: 3
skills:
- name: dev-to-manage-webhooks
  slug: dev-to-manage-webhooks
  url: https://artifacts.apis.io/dev-to/skills/dev-to-manage-webhooks.md
- name: dev-to-publish-article
  slug: dev-to-publish-article
  url: https://artifacts.apis.io/dev-to/skills/dev-to-publish-article.md
- name: dev-to-read-community
  slug: dev-to-read-community
  url: https://artifacts.apis.io/dev-to/skills/dev-to-read-community.md
slug: dev-to
tags:
- Developer Community
- Content
- Publishing
- Social
- Blogging
- Open Source
- Articles
- Webhook
website: https://dev.to
---
