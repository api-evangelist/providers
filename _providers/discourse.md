---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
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
    pagination_ratio: partial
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
  score: 23.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 53
  human_in_the_loop: 2
  name: Discourse Agentic Access
  operation_count: 93
  slug: discourse-agentic-access
  summary_line: 93 operations · 53 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://meta.discourse.org
  baseurl_source: declared
  description: The Admin API from Discourse — 10 operation(s) for admin.
  name: Discourse Admin API
  phrasing_intents:
  - id: adminGetUser
    intent: Get a user's profile
    question: How do I look up a user's profile by ID?
  - id: deleteUser
    intent: Delete a user account
    question: How do I permanently delete a user account?
  - id: activateUser
    intent: Activate a deactivated user
    question: How do I reactivate a user who was deactivated?
  - id: deactivateUser
    intent: Deactivate a user account
    question: How do I deactivate a user account?
  - id: suspendUser
    intent: Suspend a user for a set time
    question: How do I suspend a user for a limited period?
  - id: silenceUser
    intent: Silence a user for a set time
    question: How do I silence a user so they can't post?
  - id: anonymizeUser
    intent: Anonymize a user's profile
    question: How do I anonymize a user's profile?
  - id: logOutUser
    intent: Log a user out of all sessions
    question: How do I force a user to log out everywhere?
  phrasing_ops: 11
  slug: discourse-admin-api
- baseURL: https://meta.discourse.org
  baseurl_source: declared
  description: The Backups API from Discourse — 2 operation(s) for backups.
  name: Discourse Backups API
  phrasing_intents:
  - id: getBackups
    intent: List site backups
    question: Which backups of my Discourse site are available?
  - id: createBackup
    intent: Create a backup
    question: How do I back up my Discourse site?
  - id: sendDownloadBackupEmail
    intent: Email a backup download link
    question: Can I email a download link for a backup?
  - id: downloadBackup
    intent: Download a backup
    question: How do I download a backup file?
  phrasing_ops: 4
  slug: discourse-backups-api
- baseURL: https://meta.discourse.org
  baseurl_source: declared
  description: The Badges API from Discourse — 3 operation(s) for badges.
  name: Discourse Badges API
  phrasing_intents:
  - id: adminListBadges
    intent: List badges
    question: Which badges are defined in my Discourse site?
  - id: createBadge
    intent: Create a badge
    question: How do I create a new gold, silver or bronze badge?
  - id: updateBadge
    intent: Update a badge
    question: Can I rename an existing badge?
  - id: deleteBadge
    intent: Delete a badge
    question: How do I remove a badge from my site?
  - id: listUserBadges
    intent: List a user's badges
    question: What badges has a particular user earned?
  phrasing_ops: 5
  slug: discourse-badges-api
- baseURL: https://meta.discourse.org
  baseurl_source: declared
  description: The Categories API from Discourse — 5 operation(s) for categories.
  name: Discourse Categories API
  phrasing_intents:
  - id: createCategory
    intent: Create a category
    question: How do I create a new category?
  - id: listCategories
    intent: List categories
    question: What categories exist on my Discourse site?
  - id: updateCategory
    intent: Update a category
    question: How do I rename or change a category's color?
  - id: listCategoryTopics
    intent: List topics in a category
    question: What topics are in a category?
  - id: getCategory
    intent: Show a category
    question: How do I view one category's details?
  - id: getSite
    intent: Get site information
    question: What categories and subcategories does my site have?
  phrasing_ops: 6
  slug: discourse-categories-api
- baseURL: https://meta.discourse.org
  baseurl_source: declared
  description: The Discourse Calendar - Events API from Discourse — 2 operation(s) for discourse calendar - events.
  name: Discourse Calendar - Events API
  phrasing_intents:
  - id: listEvents
    intent: List calendar events
    question: What events are scheduled on my Discourse calendar?
  - id: exportEventsICS
    intent: Export calendar events as iCalendar
    question: Can I download my calendar events as an .ics file?
  phrasing_ops: 2
  slug: discourse-discourse-calendar-events-api
- baseURL: https://meta.discourse.org
  baseurl_source: declared
  description: The Groups API from Discourse — 8 operation(s) for groups.
  name: Discourse Groups API
  phrasing_intents:
  - id: createGroup
    intent: Create a group
    question: How do I create a new group for a team or forum?
  - id: deleteGroup
    intent: Delete a group
    question: How do I delete a group I no longer need?
  - id: getGroup
    intent: Get a group by name
    question: How do I look up a group's details by its name?
  - id: updateGroup
    intent: Update a group
    question: How do I change a group's description or default status?
  - id: getGroupById
    intent: Get a group by ID
    question: How do I fetch a group's details when I only have its ID?
  - id: listGroupMembers
    intent: List a group's members
    question: Who are the members of a particular group?
  - id: addGroupMembers
    intent: Add members to a group
    question: How do I add several users to a group at once?
  - id: removeGroupMembers
    intent: Remove members from a group
    question: How do I take users out of a group?
  phrasing_ops: 9
  slug: discourse-groups-api
- baseURL: https://meta.discourse.org
  baseurl_source: declared
  description: The Invites API from Discourse — 4 operation(s) for invites.
  name: Discourse Invites API
  phrasing_intents:
  - id: createInvite
    intent: Invite a user to the site
    question: How do I invite a new member to my Discourse site by email?
  - id: createMultipleInvites
    intent: Invite several users at once
    question: Can I send out a batch of invites to a list of email addresses?
  - id: inviteToTopic
    intent: Invite a user to a topic
    question: How do I invite a specific user to a discussion topic?
  - id: inviteGroupToTopic
    intent: Invite a group to a topic
    question: How do I invite an entire group to a topic discussion?
  phrasing_ops: 4
  slug: discourse-invites-api
- baseURL: https://meta.discourse.org
  baseurl_source: declared
  description: The Notifications API from Discourse — 2 operation(s) for notifications.
  name: Discourse Notifications API
  phrasing_intents:
  - id: getNotifications
    intent: List my notifications
    question: What notifications have I received in Discourse?
  - id: markNotificationsAsRead
    intent: Mark notifications as read
    question: How do I mark all my notifications as read?
  phrasing_ops: 2
  slug: discourse-notifications-api
- baseURL: https://meta.discourse.org
  baseurl_source: declared
  description: The Posts API from Discourse — 5 operation(s) for posts.
  name: Discourse Posts API
  phrasing_intents:
  - id: listPosts
    intent: List the latest posts across topics
    question: What are the newest posts across all topics?
  - id: createTopicPostPM
    intent: Create a topic, post or private message
    question: How do I start a new topic with a post?
  - id: getPost
    intent: Get a single post
    question: How do I read one post by its ID?
  - id: updatePost
    intent: Edit a single post
    question: How do I edit a post I already wrote?
  - id: deletePost
    intent: Delete a single post
    question: How do I delete a post?
  - id: postReplies
    intent: List replies to a post
    question: What replies have been posted to a given post?
  - id: lockPost
    intent: Lock a post from being edited
    question: How do I lock a post so it can't be edited?
  - id: performPostAction
    intent: Like or flag a post
    question: How do I like a post?
  phrasing_ops: 8
  slug: discourse-posts-api
- baseURL: https://meta.discourse.org
  baseurl_source: declared
  description: The Private Messages API from Discourse — 3 operation(s) for private messages.
  name: Discourse Private Messages API
  phrasing_intents:
  - id: createTopicPostPM
    intent: Send a private message
    question: How do I send a private message to a user?
  - id: listUserPrivateMessages
    intent: List a user's private messages
    question: What private messages has a user received?
  - id: getUserSentPrivateMessages
    intent: List a user's sent private messages
    question: Which private messages has a user sent?
  phrasing_ops: 3
  slug: discourse-private-messages-api
- baseURL: https://meta.discourse.org
  baseurl_source: declared
  description: The Search API from Discourse — 1 operation(s) for search.
  name: Discourse Search API
  phrasing_intents:
  - id: search
    intent: Search the forum for a term
    question: How do I search the forum for a term?
  phrasing_ops: 1
  slug: discourse-search-api
- baseURL: https://meta.discourse.org
  baseurl_source: declared
  description: The Site API from Discourse — 2 operation(s) for site.
  name: Discourse Site API
  phrasing_intents:
  - id: getSite
    intent: Get full site info and categories
    question: What categories and subcategories does this Discourse site have?
  - id: getSiteBasicInfo
    intent: Get basic site info
    question: What is the basic info of a Discourse site?
  phrasing_ops: 2
  slug: discourse-site-api
- baseURL: https://meta.discourse.org
  baseurl_source: declared
  description: The Tags API from Discourse — 4 operation(s) for tags.
  name: Discourse Tags API
  phrasing_intents:
  - id: listTagGroups
    intent: List tag groups
    question: What tag groups exist in my Discourse site?
  - id: createTagGroup
    intent: Create a tag group
    question: How do I create a new tag group?
  - id: getTagGroup
    intent: Get a tag group
    question: What are the settings of one tag group?
  - id: updateTagGroup
    intent: Rename a tag group
    question: Can I rename an existing tag group?
  - id: listTags
    intent: List topic tags
    question: What tags are available for tagging topics?
  - id: getTag
    intent: Get a tag
    question: What does a specific tag cover?
  phrasing_ops: 6
  slug: discourse-tags-api
- baseURL: https://meta.discourse.org
  baseurl_source: declared
  description: The Topics API from Discourse — 14 operation(s) for topics.
  name: Discourse Topics API
  phrasing_intents:
  - id: createTopicPostPM
    intent: Create a topic, post or private message
    question: How do I start a new discussion thread in Discourse?
  - id: getSpecificPostsFromTopic
    intent: Get specific posts from a topic
    question: Can I fetch only certain posts from a topic by their IDs?
  - id: getTopic
    intent: Get a single topic
    question: How do I read the full text of one discussion thread?
  - id: removeTopic
    intent: Delete a topic
    question: How do I delete a discussion thread?
  - id: updateTopic
    intent: Update a topic's title or other attributes
    question: Can I rename an existing discussion thread?
  - id: inviteToTopic
    intent: Invite a user to a topic
    question: How do I invite a specific member to a discussion thread?
  - id: inviteGroupToTopic
    intent: Invite a group to a topic
    question: Can I invite an entire group to a discussion thread?
  - id: bookmarkTopic
    intent: Bookmark a topic
    question: How do I mark a discussion thread as bookmarked?
  phrasing_ops: 15
  slug: discourse-topics-api
- baseURL: https://meta.discourse.org
  baseurl_source: declared
  description: The Uploads API from Discourse — 7 operation(s) for uploads.
  name: Discourse Uploads API
  phrasing_intents:
  - id: createUpload
    intent: Upload a file to Discourse
    question: How do I upload an image or file to Discourse for a post?
  - id: generatePresignedPut
    intent: Start a direct external upload
    question: How do I upload a file directly to S3 instead of through Discourse?
  - id: completeExternalUpload
    intent: Finish an external upload
    question: How do I finish an external upload once the file is in S3?
  - id: createMultipartUpload
    intent: Start a multipart external upload
    question: How do I upload a large file in parts to S3?
  - id: batchPresignMultipartParts
    intent: Get presigned URLs for multipart parts
    question: How do I get upload URLs for each part of a large file?
  - id: abortMultipart
    intent: Abort a multipart upload
    question: How do I cancel a multipart upload that failed?
  - id: completeMultipart
    intent: Complete a multipart upload
    question: How do I finalize a multipart upload once all parts are uploaded?
  phrasing_ops: 7
  slug: discourse-uploads-api
- baseURL: https://meta.discourse.org
  baseurl_source: declared
  description: The Users API from Discourse — 23 operation(s) for users.
  name: Discourse Users API
  phrasing_intents:
  - id: listUserBadges
    intent: List the badges a user has earned
    question: What badges has a particular user earned on the forum?
  - id: createUser
    intent: Create a new user account
    question: How do I create a new user account through the API?
  - id: getUser
    intent: Get a user's profile
    question: What profile information is stored for a user?
  - id: updateUser
    intent: Update a user's profile
    question: How do I change a user's name or external ID?
  - id: getUserExternalId
    intent: Find a user by external ID
    question: How do I look up a user when I only have their external ID?
  - id: getUserIdentiyProviderExternalId
    intent: Look up a user by external ID
    question: Can I find a user from my identity provider's external ID?
  - id: updateAvatar
    intent: Set a user's avatar from an upload
    question: How do I set a user's profile picture from an uploaded image?
  - id: updateEmail
    intent: Change a user's email address
    question: How do I change a member's email address?
  phrasing_ops: 25
  slug: discourse-users-api
artifact_total: 41
collections:
- collection_type: open
  name: Discourse API Documentation Admin API
  slug: open-discourse-admin-api
- collection_type: open
  name: Discourse API Documentation Admin Backups API
  slug: open-discourse-backups-api
- collection_type: open
  name: Discourse API Documentation Admin Badges API
  slug: open-discourse-badges-api
- collection_type: open
  name: Discourse API Documentation Admin Categories API
  slug: open-discourse-categories-api
- collection_type: open
  name: Discourse API Documentation Admin Discourse Calendar - Events API
  slug: open-discourse-discourse-calendar-events-api
- collection_type: open
  name: Discourse API Documentation Admin Groups API
  slug: open-discourse-groups-api
- collection_type: open
  name: Discourse API Documentation Admin Invites API
  slug: open-discourse-invites-api
- collection_type: open
  name: Discourse API Documentation Admin Notifications API
  slug: open-discourse-notifications-api
- collection_type: open
  name: Discourse API Documentation Admin Posts API
  slug: open-discourse-posts-api
- collection_type: open
  name: Discourse API Documentation Admin Private Messages API
  slug: open-discourse-private-messages-api
- collection_type: open
  name: Discourse API Documentation Admin Search API
  slug: open-discourse-search-api
- collection_type: open
  name: Discourse API Documentation Admin Site API
  slug: open-discourse-site-api
- collection_type: open
  name: Discourse API Documentation Admin Tags API
  slug: open-discourse-tags-api
- collection_type: open
  name: Discourse API Documentation Admin Topics API
  slug: open-discourse-topics-api
- collection_type: open
  name: Discourse API Documentation Admin Uploads API
  slug: open-discourse-uploads-api
- collection_type: open
  name: Discourse API Documentation Admin Users API
  slug: open-discourse-users-api
- collection_type: open
  name: Discourse API Documentation
  slug: open-discourse
common:
- group: other
  href: https://artifacts.apis.io/discourse/capabilities/discourse-capability-edges.yml
  title: Discourse Business Capability Map
  type: CapabilityMap
  url: capabilities/discourse-capability-edges.yml
- group: operate
  href: https://artifacts.apis.io/discourse/rate-limits/discourse-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/discourse-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/discourse/finops/discourse-finops.yml
  title: ''
  type: FinOps
  url: finops/discourse-finops.yml
- group: other
  href: https://artifacts.apis.io/discourse/vendor-facets/discourse-vendor-facets.yml
  title: ''
  type: VendorFacets
  url: vendor-facets/discourse-vendor-facets.yml
- group: commercial
  title: MIT
  type: License
  url: https://github.com/discourse/discourse_api/blob/main/LICENSE
- group: agent
  href: https://artifacts.apis.io/discourse/agentic-access/discourse-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/discourse-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/discourse/security/discourse-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/discourse-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/discourse/security/discourse-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/discourse-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/discourse/security/discourse-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/discourse-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/civilized-discourse-construction-kit-inc
- group: company
  title: ''
  type: Website
  url: https://www.discourse.org/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.discourse.org/
- group: operate
  title: ''
  type: Community
  url: https://meta.discourse.org/
- group: commercial
  title: ''
  type: Plans
  url: https://www.discourse.org/pricing
- group: company
  title: ''
  type: Blog
  url: https://blog.discourse.org/
- group: build
  title: ''
  type: Plugins
  url: https://www.discourse.org/plugins
- group: build
  title: ''
  type: Integrations
  url: https://www.discourse.org/integrations
- group: build
  title: ''
  type: GitHubRepo
  url: https://github.com/discourse/discourse
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/discourse
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.discourse.org/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.discourse.org/tos
- group: operate
  title: ''
  type: StatusPage
  url: https://status.discourse.org/
- group: operate
  title: ''
  type: Support
  url: https://meta.discourse.org/c/support/api/52
- group: other
  href: https://artifacts.apis.io/discourse/privacy/discourse-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/discourse-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/discourse/compliance/discourse-compliance.yml
  title: ''
  type: Attestations
  url: compliance/discourse-compliance.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/discourse/discourse-theme-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/discourse/skills
created: '2023-11-13'
description: At Discourse, our mission is to democratize online community and teamwork by raising the standard of civilized discourse on the Internet. We achieve this through delivering the best community and forum software. The Discourse API exposes administrative and content endpoints for categories, topics, posts, users, groups, tags, uploads, badges, and more.
finops:
- has_sources: false
  method: generated
  name: Discourse Finops
  primary_unit: request
  service_category: API
  slug: discourse-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/discourse.png
layout: provider
modified: '2026-09-16'
name: Discourse
nav: Providers
network: true
overview: 'Discourse publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Admin API, Backups API, Badges API, and 13 more. Tagged areas include Community, Forums, and Open Source.


  The Discourse catalog on APIs.io includes 1 Spectral governance ruleset.


  Discourse''s developer surface includes documentation, engineering blog, support, and 24 more developer resources.'
plans:
- name: Discourse Plans Pricing
  plan_count: 3
  slug: discourse-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 5
  name: Discourse Rate Limits
  slug: discourse-rate-limits
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Discourse API Rules
  rule_count: 42
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 6
  slug: discourse-rules
score:
  band: thin
  composite: 33.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.88
      facet: regulatory
      mean: 15.1
      score: 27.6
      weight: 0.15
    - against: base
      contribution: -3.61
      facet: open_source
      score: 0.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.65
  coverage:
    artifact_dirs: 20
    catalog_earned: 42.5
    catalog_earned_first_party: 0.0
    catalog_gap: 72.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 13.6
    contract_quality: 47.7
    developer_ergonomics: 22.6
    discoverability: 57.1
    operational_transparency: 35.7
  open_source:
    applies: true
    score: 0.0
  previous_composite: 33.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 16
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/discourse/discourse-2026-06-20T180038.png
security:
- kind: domain-security
  name: Discourse Domain Security
  slug: discourse-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Discourse Vulnerability Disclosure
  slug: discourse-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: Discourse Trust Center
  slug: discourse-trust-center
  summary_line: SOC 2, ISO 27001
slug: discourse
tags:
- Community
- Forums
- Open Source
website: https://www.discourse.org/
---
